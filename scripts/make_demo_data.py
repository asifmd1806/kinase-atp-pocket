#!/usr/bin/env python3
"""Generate a SYNTHETIC kinase-inhibitor dataset so the rest of the pipeline runs offline.

This data is fabricated. It is not experimental, it is not downloaded, and no
number in it means anything about real chemistry. Its only purpose is to let
featurize.py and split_gap_table.py be run and checked without network access,
and to make the leakage effect visible in something you can inspect end to end.

It is built so that the leakage is real rather than asserted:

  * kinases are organised into groups, and kinases in the same group SHARE most
    of their 85-residue pocket. That is the phylogeny structure described in
    docs/08-evaluation-and-leakage.md.
  * affinity depends on an interaction between compound fragments and specific
    pocket positions, plus a per-kinase offset.
  * Gaussian noise is added at sigma = 0.68 log units, the published noise floor
    for heterogeneous public affinity data.

So a model can score well on a random split by learning the per-kinase offset
and the group-level pocket signature, and must do worse when a whole group is
held out. Run split_gap_table.py and watch it happen.

For real data use klifs_fetch.py and chembl_fetch.py instead.

Usage
-----
    python scripts/make_demo_data.py
    python scripts/make_demo_data.py --out data/demo/activities.csv --seed 7
"""

from __future__ import annotations

import argparse
import math
import random
from pathlib import Path

from _common import write_table

AMINO_ACIDS = "ACDEFGHIKLMNPQRSTVWY"
POCKET_LENGTH = 85

# Fragment pieces, combined into plausible-looking SMILES. These are shapes, not
# real drugs; do not read anything into them.
CORES = {
    "quinazoline": "c1ccc2ncncc2c1",
    "pyrimidine": "c1cnc(nc1)N",
    "indazole": "c1ccc2[nH]ncc2c1",
    "pyrazolopyrimidine": "n1cnc2[nH]ncc2c1",
    "imidazopyridine": "c1ccc2nccn2c1",
}
LINKERS = {
    "none": "",
    "amide": "C(=O)N",
    "amine": "N",
    "ether": "O",
    "alkyne": "C#C",
}
TAILS = {
    "morpholine": "C1COCCN1",
    "piperazine": "C1CNCCN1",
    "phenyl": "c1ccccc1",
    "trifluoromethylphenyl": "c1ccc(cc1)C(F)(F)F",
    "methylpiperidine": "C1CCN(C)CC1",
    "none": "",
}

# Groups loosely named after real kinase groups so the output reads sensibly.
GROUPS = ["TK", "CMGC", "AGC", "STE", "CAMK"]


def build_pockets(rng: random.Random, kinases_per_group: int) -> dict[str, dict]:
    """One 85-residue pocket per kinase, with kinases in a group sharing most of it."""
    pockets: dict[str, dict] = {}
    for group in GROUPS:
        # A group consensus pocket. Members differ from it at a few positions.
        consensus = [rng.choice(AMINO_ACIDS) for _ in range(POCKET_LENGTH)]
        for index in range(kinases_per_group):
            residues = list(consensus)
            for position in rng.sample(range(POCKET_LENGTH), k=rng.randint(4, 12)):
                residues[position] = rng.choice(AMINO_ACIDS)
            name = f"{group}{index + 1}"
            pockets[name] = {
                "kinase": name,
                "kinase_group": group,
                "pocket": "".join(residues),
                # A per-kinase offset: some kinases are simply easier to hit.
                "offset": rng.gauss(0.0, 0.7),
                # KLIFS position 45 is the gatekeeper. Bulky here blocks the
                # back pocket, which is the single most load-bearing residue.
                "gatekeeper": residues[44],
            }
    return pockets


def build_compounds(rng: random.Random, n: int) -> list[dict]:
    """Enumerate core-linker-tail combinations, keeping only valid molecules.

    Every string is parsed with RDKit before it is kept. Concatenating SMILES
    fragments is not guaranteed to give a valid molecule — append to an atom
    with no free valence and you get a string that looks fine and is not a
    molecule. Validating here means featurize.py never has to drop rows.
    """
    from rdkit import Chem, RDLogger

    RDLogger.DisableLog("rdApp.*")

    compounds = []
    seen: set[str] = set()
    attempts = 0
    while len(compounds) < n and attempts < n * 50:
        attempts += 1
        core_name, core = rng.choice(list(CORES.items()))
        linker_name, linker = rng.choice(list(LINKERS.items()))
        tail_name, tail = rng.choice(list(TAILS.items()))
        smiles = core + linker + tail
        if smiles in seen:
            continue
        if Chem.MolFromSmiles(smiles) is None:
            continue
        seen.add(smiles)
        compounds.append(
            {
                "compound_id": f"DEMO{len(compounds) + 1:05d}",
                "canonical_smiles": smiles,
                "core": core_name,
                "linker": linker_name,
                "tail": tail_name,
            }
        )
    return compounds


def affinity(compound: dict, kinase: dict, rng: random.Random, noise_sigma: float) -> float:
    """A fabricated structure-activity relationship, in pKd-like units."""
    value = 6.0 + kinase["offset"]

    # Core contributes a baseline.
    value += {"quinazoline": 0.6, "pyrimidine": 0.3, "indazole": 0.1,
              "pyrazolopyrimidine": 0.45, "imidazopyridine": 0.0}[compound["core"]]

    # A bulky tail reaching the back pocket only helps when the gatekeeper is
    # small. This is the one piece of real kinase logic in the generator.
    bulky_tail = compound["tail"] in ("trifluoromethylphenyl", "phenyl")
    small_gatekeeper = kinase["gatekeeper"] in "AGSTCV"
    if bulky_tail:
        value += 1.1 if small_gatekeeper else -0.8

    # A long linker is needed to cross the gatekeeper at all.
    if compound["linker"] in ("amide", "alkyne") and bulky_tail:
        value += 0.5

    # Solubilising tails help a little, everywhere.
    if compound["tail"] in ("morpholine", "piperazine", "methylpiperidine"):
        value += 0.25

    # Group-level signal: each group favours a particular core. This is the
    # phylogeny signal a random split lets a model memorise.
    favoured = {"TK": "quinazoline", "CMGC": "pyrazolopyrimidine", "AGC": "pyrimidine",
                "STE": "imidazopyridine", "CAMK": "indazole"}[kinase["kinase_group"]]
    if compound["core"] == favoured:
        value += 0.8

    return value + rng.gauss(0.0, noise_sigma)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", default="data/demo/activities.csv")
    parser.add_argument("--compounds", type=int, default=120)
    parser.add_argument("--kinases-per-group", type=int, default=6)
    parser.add_argument("--density", type=float, default=0.45,
                        help="fraction of compound-kinase pairs measured")
    parser.add_argument("--noise", type=float, default=0.68,
                        help="label noise in log units (0.68 is the published floor)")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    pockets = build_pockets(rng, args.kinases_per_group)
    compounds = build_compounds(rng, args.compounds)

    rows = []
    for compound in compounds:
        for kinase in pockets.values():
            if rng.random() > args.density:
                continue
            # Published years, so a time split has something to split on.
            # Later years favour the favoured core, as real chemistry series do.
            year = rng.choices(range(2012, 2025), weights=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 6])[0]
            rows.append(
                {
                    "compound_id": compound["compound_id"],
                    "canonical_smiles": compound["canonical_smiles"],
                    "kinase": kinase["kinase"],
                    "kinase_group": kinase["kinase_group"],
                    "pocket": kinase["pocket"],
                    "pchembl_value": round(affinity(compound, kinase, rng, args.noise), 3),
                    "document_year": year,
                }
            )

    out = Path(args.out)
    write_table(
        rows,
        out,
        ["compound_id", "canonical_smiles", "kinase", "kinase_group", "pocket",
         "pchembl_value", "document_year"],
    )

    values = [r["pchembl_value"] for r in rows]
    mean = sum(values) / len(values)
    sd = math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))
    print(f"wrote {out}")
    print(f"  {len(rows)} rows, {len(compounds)} compounds, {len(pockets)} kinases, "
          f"{len(GROUPS)} groups")
    print(f"  pchembl_value mean {mean:.2f}, sd {sd:.2f}, range {min(values):.2f}-{max(values):.2f}")
    print(f"  label noise sigma {args.noise} log units")
    print("  SYNTHETIC DATA. Nothing here is experimental.")


if __name__ == "__main__":
    main()
