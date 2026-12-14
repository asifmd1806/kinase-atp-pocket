#!/usr/bin/env python3
"""Turn an activity table into model-ready features. Importable and runnable.

Ligand side: ECFP4 (Morgan radius 2, 2048 bits) from RDKit. Plain fingerprints
plus a tree ensemble are a famously hard baseline to beat on kinase affinity
data, which is exactly why they are the default here rather than a graph net.

Protein side: the 85-residue KLIFS pocket, encoded two ways.
  * one-hot: 85 x 20 = 1700 columns. Honest, sparse, needs data.
  * reduced: 85 x 5 columns using a physicochemical grouping, plus explicit
    features for the gatekeeper (KLIFS position 45) and the DFG motif. Far
    smaller, and it hands the model the two variables that actually decide
    which inhibitor classes are possible.

Position 45 is the gatekeeper and positions 81-83 are the DFG motif in the
KLIFS numbering; both are given as explicit features in the reduced encoding
because the structural write-up in docs/02-atp-pocket-anatomy.md says they
matter and a few thousand rows is not enough for a model to rediscover that.

Usage
-----
    python scripts/featurize.py data/demo/activities.csv
    python scripts/featurize.py data/demo/activities.csv --pocket-encoding onehot --out feats.npz

Import
------
    from featurize import load_table, featurize
    rows = load_table("data/demo/activities.csv")
    X, y, meta = featurize(rows)

Runs on a laptop, CPU only. No model weights, no network.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np

# KLIFS pocket positions, 1-based, as used in the literature.
GATEKEEPER_POSITION = 45
DFG_POSITIONS = (81, 82, 83)
POCKET_LENGTH = 85

AMINO_ACIDS = "ACDEFGHIKLMNPQRSTVWY"
AA_INDEX = {aa: i for i, aa in enumerate(AMINO_ACIDS)}

# A coarse physicochemical grouping. Collapsing 20 letters to 5 classes cuts the
# pocket encoding from 1700 to 425 columns and loses less than you would expect,
# because most pocket positions are conserved anyway.
AA_CLASS = {
    **{aa: 0 for aa in "AVLIMC"},   # hydrophobic
    **{aa: 1 for aa in "FWY"},      # aromatic
    **{aa: 2 for aa in "STNQ"},     # polar
    **{aa: 3 for aa in "KRH"},      # basic
    **{aa: 4 for aa in "DE"},       # acidic
    **{aa: 2 for aa in "GP"},       # treat as polar/small
}
N_CLASSES = 5

# Small side chains at the gatekeeper leave the back pocket reachable; bulky
# ones close it. This is the T315I / T790M / T670 / F691L story in one feature.
SMALL_GATEKEEPERS = set("AGSTCV")


def load_table(path: str | Path) -> list[dict]:
    with Path(path).open() as handle:
        return list(csv.DictReader(handle))


def ecfp_matrix(smiles: list[str], n_bits: int = 2048, radius: int = 2) -> tuple[np.ndarray, list[int]]:
    """Morgan fingerprints. Returns (matrix, indices of rows RDKit could parse)."""
    from rdkit import Chem, RDLogger
    from rdkit.Chem import rdFingerprintGenerator

    RDLogger.DisableLog("rdApp.*")  # RDKit is chatty about every bad SMILES
    generator = rdFingerprintGenerator.GetMorganGenerator(radius=radius, fpSize=n_bits)

    vectors = []
    kept = []
    for i, smi in enumerate(smiles):
        mol = Chem.MolFromSmiles(smi)
        if mol is None:
            continue
        vectors.append(np.frombuffer(generator.GetFingerprintAsNumPy(mol), dtype=np.uint8))
        kept.append(i)

    if not vectors:
        raise SystemExit("RDKit could not parse a single SMILES string")
    return np.vstack(vectors).astype(np.float32), kept


def pocket_matrix(pockets: list[str], encoding: str = "reduced") -> tuple[np.ndarray, list[str]]:
    """Encode 85-residue pockets. Returns (matrix, column names)."""
    for pocket in pockets:
        if len(pocket) != POCKET_LENGTH:
            raise SystemExit(
                f"expected {POCKET_LENGTH}-residue pockets, found one of length {len(pocket)}. "
                "KLIFS pockets are fixed-length; a short one means a parsing problem upstream."
            )

    if encoding == "onehot":
        matrix = np.zeros((len(pockets), POCKET_LENGTH * len(AMINO_ACIDS)), dtype=np.float32)
        for row, pocket in enumerate(pockets):
            for position, residue in enumerate(pocket):
                if residue in AA_INDEX:
                    matrix[row, position * len(AMINO_ACIDS) + AA_INDEX[residue]] = 1.0
        names = [f"pos{p + 1}_{aa}" for p in range(POCKET_LENGTH) for aa in AMINO_ACIDS]
        return matrix, names

    if encoding != "reduced":
        raise SystemExit(f"unknown pocket encoding {encoding!r}; use 'reduced' or 'onehot'")

    width = POCKET_LENGTH * N_CLASSES
    # + 1 small-gatekeeper flag, + 5 gatekeeper class, + 15 DFG classes
    extra = 1 + N_CLASSES + 3 * N_CLASSES
    matrix = np.zeros((len(pockets), width + extra), dtype=np.float32)

    for row, pocket in enumerate(pockets):
        for position, residue in enumerate(pocket):
            klass = AA_CLASS.get(residue)
            if klass is not None:
                matrix[row, position * N_CLASSES + klass] = 1.0

        gatekeeper = pocket[GATEKEEPER_POSITION - 1]
        offset = width
        matrix[row, offset] = 1.0 if gatekeeper in SMALL_GATEKEEPERS else 0.0
        offset += 1
        klass = AA_CLASS.get(gatekeeper)
        if klass is not None:
            matrix[row, offset + klass] = 1.0
        offset += N_CLASSES
        for n, position in enumerate(DFG_POSITIONS):
            klass = AA_CLASS.get(pocket[position - 1])
            if klass is not None:
                matrix[row, offset + n * N_CLASSES + klass] = 1.0

    names = [f"pos{p + 1}_class{c}" for p in range(POCKET_LENGTH) for c in range(N_CLASSES)]
    names += ["gatekeeper_small"]
    names += [f"gatekeeper_class{c}" for c in range(N_CLASSES)]
    names += [f"dfg{p}_class{c}" for p in DFG_POSITIONS for c in range(N_CLASSES)]
    return matrix, names


def featurize(
    rows: list[dict],
    *,
    pocket_encoding: str = "reduced",
    n_bits: int = 2048,
    smiles_column: str = "canonical_smiles",
    pocket_column: str = "pocket",
    label_column: str = "pchembl_value",
    include_pocket: bool = True,
) -> tuple[np.ndarray, np.ndarray, dict]:
    """Build (X, y, metadata) from activity rows.

    Rows whose SMILES RDKit cannot parse, or whose label is missing, are
    dropped, and the count is reported in metadata rather than swallowed.
    """
    labelled = [r for r in rows if r.get(label_column) not in (None, "")]
    dropped_unlabelled = len(rows) - len(labelled)

    ligand, kept = ecfp_matrix([r[smiles_column] for r in labelled], n_bits=n_bits)
    kept_rows = [labelled[i] for i in kept]
    dropped_unparseable = len(labelled) - len(kept_rows)

    blocks = [ligand]
    names = [f"ecfp_{i}" for i in range(ligand.shape[1])]

    if include_pocket and pocket_column in (kept_rows[0] if kept_rows else {}):
        pocket, pocket_names = pocket_matrix(
            [r[pocket_column] for r in kept_rows], encoding=pocket_encoding
        )
        blocks.append(pocket)
        names += pocket_names

    X = np.hstack(blocks)
    y = np.array([float(r[label_column]) for r in kept_rows], dtype=np.float32)

    metadata = {
        "feature_names": names,
        "n_ligand_features": ligand.shape[1],
        "n_pocket_features": X.shape[1] - ligand.shape[1],
        "rows": kept_rows,
        "dropped_unlabelled": dropped_unlabelled,
        "dropped_unparseable_smiles": dropped_unparseable,
        "pocket_encoding": pocket_encoding if include_pocket else None,
    }
    return X, y, metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("table", help="activity CSV from chembl_fetch.py or make_demo_data.py")
    parser.add_argument("--pocket-encoding", default="reduced", choices=["reduced", "onehot"])
    parser.add_argument("--bits", type=int, default=2048)
    parser.add_argument("--no-pocket", action="store_true", help="ligand features only")
    parser.add_argument("--out", default=None, help="write features to this .npz")
    args = parser.parse_args()

    rows = load_table(args.table)
    X, y, meta = featurize(
        rows,
        pocket_encoding=args.pocket_encoding,
        n_bits=args.bits,
        include_pocket=not args.no_pocket,
    )

    print(f"{args.table}: {len(rows)} rows in")
    if meta["dropped_unlabelled"]:
        print(f"  dropped {meta['dropped_unlabelled']} rows with no label")
    if meta["dropped_unparseable_smiles"]:
        print(f"  dropped {meta['dropped_unparseable_smiles']} rows RDKit could not parse")
    print(f"  X = {X.shape[0]} x {X.shape[1]}  "
          f"({meta['n_ligand_features']} ligand + {meta['n_pocket_features']} pocket)")
    print(f"  y: mean {y.mean():.2f}, sd {y.std():.2f}, range {y.min():.2f}-{y.max():.2f}")
    density = X.mean()
    print(f"  feature density {density:.4f} (fingerprints are meant to be sparse)")

    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(out, X=X, y=y, feature_names=np.array(meta["feature_names"]))
        print(f"  wrote {out}")


if __name__ == "__main__":
    main()
