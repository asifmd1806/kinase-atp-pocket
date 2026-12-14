#!/usr/bin/env python3
"""Fetch a kinase's 85-residue KLIFS pocket, its structures and their conformational labels.

KLIFS aligns every kinase structure in the PDB to a fixed 85-position pocket
schema, so position k is the same structural position in every kinase. That is
what makes kinases comparable as fixed-length vectors — see
docs/07-prediction-pipeline.md.

Three endpoints do the work:

    /api/kinase_ID        name -> kinase_ID, UniProt accession, 85-mer pocket
    /api/structures_list  kinase_ID -> one row per PDB structure, with DFG and
                          aC_helix labels and the bp_*/fp_* subsite flags
    /api/interactions_get_IFP  structure_ID -> the interaction fingerprint

Usage
-----
    python scripts/klifs_fetch.py --kinase EGFR
    python scripts/klifs_fetch.py --kinase ABL1 --with-ifp --out data/abl1

Writes <out>/kinase.json, <out>/structures.csv and, with --with-ifp,
<out>/fingerprints.csv.

Requires network access. No API key. Responses are cached under
data/.http-cache/, so a re-run costs nothing.

API shape checked against https://klifs.net/swagger/ on 2026-12-14. KLIFS states
its data is freely available but names no licence; cite doi:10.1093/nar/gkaa895
and doi:10.1021/jm400378w (the 85-residue definition).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from _common import get_json, write_table

API = "https://klifs.net/api"

# KLIFS pocket length, fixed by the schema. Asserted rather than assumed.
POCKET_LENGTH = 85
# 85 residues x 7 interaction types. Documented; assert at runtime because one
# live response transcribed to 589 characters, which is probably transport loss
# but might not be.
IFP_WIDTH = 595

# Columns worth keeping out of the 36 that structures_list returns.
STRUCTURE_COLUMNS = [
    "structure_ID",
    "pdb",
    "chain",
    "alt",
    "kinase",
    "kinase_ID",
    "species",
    "resolution",
    "quality_score",
    "missing_residues",
    "missing_atoms",
    "ligand",
    "allosteric_ligand",
    "DFG",
    "aC_helix",
    "pocket",
    # Subsite occupancy flags: cheap features, and a quick way to spot a
    # back-pocket binder (bp_*) versus a front-pocket one (fp_*).
    "fp_I",
    "fp_II",
    "bp_I_A",
    "bp_I_B",
    "bp_II_in",
    "bp_II_A_in",
    "bp_II_B_in",
    "bp_II_out",
    "bp_II_B",
    "bp_III",
    "bp_IV",
    "bp_V",
]


def fetch_kinase(name: str, species: str = "HUMAN") -> dict:
    """Resolve a kinase name to its KLIFS record, including the 85-mer pocket."""
    payload = get_json(f"{API}/kinase_ID", {"kinase_name": name, "species": species})
    if not payload:
        raise SystemExit(f"KLIFS returned nothing for kinase_name={name!r} species={species!r}")
    record = payload[0]
    pocket = record.get("pocket", "")
    if len(pocket) != POCKET_LENGTH:
        raise SystemExit(
            f"expected an {POCKET_LENGTH}-residue pocket for {name}, got {len(pocket)}: {pocket!r}"
        )
    return record


def fetch_structures(kinase_id: int) -> list[dict]:
    payload = get_json(f"{API}/structures_list", {"kinase_ID": kinase_id})
    if not payload:
        raise SystemExit(f"KLIFS returned no structures for kinase_ID={kinase_id}")
    return payload


def fetch_ifp(structure_id: int) -> str | None:
    """Return the interaction fingerprint bitstring, or None if KLIFS has none."""
    payload = get_json(f"{API}/interactions_get_IFP", {"structure_ID": structure_id})
    if not payload:
        return None
    record = payload[0] if isinstance(payload, list) else payload
    ifp = record.get("IFP")
    if ifp and len(ifp) != IFP_WIDTH:
        print(
            f"  warning: structure {structure_id} fingerprint is {len(ifp)} bits, "
            f"expected {IFP_WIDTH} ({POCKET_LENGTH} residues x 7 interaction types)"
        )
    return ifp


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--kinase", required=True, help="HGNC-style name, e.g. EGFR, ABL1, BRAF")
    parser.add_argument("--species", default="HUMAN")
    parser.add_argument("--out", default=None, help="output directory (default data/<kinase>)")
    parser.add_argument(
        "--with-ifp",
        action="store_true",
        help="also fetch one interaction fingerprint per structure (one request each, so slow)",
    )
    parser.add_argument(
        "--min-quality",
        type=float,
        default=None,
        help="drop structures below this KLIFS quality_score (max is 10)",
    )
    args = parser.parse_args()

    out = Path(args.out) if args.out else Path("data") / args.kinase.lower()
    out.mkdir(parents=True, exist_ok=True)

    kinase = fetch_kinase(args.kinase, args.species)
    print(f"{kinase['name']}  kinase_ID={kinase['kinase_ID']}  UniProt={kinase.get('uniprot')}")
    print(f"  group={kinase.get('group')}  family={kinase.get('family')}")
    print(f"  pocket ({POCKET_LENGTH} aa): {kinase['pocket']}")
    (out / "kinase.json").write_text(json.dumps(kinase, indent=2))

    structures = fetch_structures(kinase["kinase_ID"])
    if args.min_quality is not None:
        before = len(structures)
        structures = [s for s in structures if float(s.get("quality_score") or 0) >= args.min_quality]
        print(f"  quality_score >= {args.min_quality}: kept {len(structures)} of {before}")

    # The conformational breakdown is the thing worth seeing: a kinase whose
    # structures are all DFG-in has no type II complex to learn from.
    states: dict[tuple[str, str], int] = {}
    for s in structures:
        key = (str(s.get("DFG")), str(s.get("aC_helix")))
        states[key] = states.get(key, 0) + 1
    print(f"  {len(structures)} structures, by conformation:")
    for (dfg, ac), count in sorted(states.items(), key=lambda kv: -kv[1]):
        print(f"    DFG-{dfg:<6} aC-{ac:<6} {count}")

    write_table(structures, out / "structures.csv", STRUCTURE_COLUMNS)
    print(f"  wrote {out / 'structures.csv'}")

    if args.with_ifp:
        rows = []
        for i, s in enumerate(structures, 1):
            ifp = fetch_ifp(s["structure_ID"])
            if ifp:
                rows.append({"structure_ID": s["structure_ID"], "pdb": s["pdb"], "IFP": ifp})
            if i % 25 == 0:
                print(f"  fingerprints: {i}/{len(structures)}")
        if rows:
            write_table(rows, out / "fingerprints.csv", ["structure_ID", "pdb", "IFP"])
            print(f"  wrote {out / 'fingerprints.csv'} ({len(rows)} fingerprints)")
        else:
            print("  no fingerprints returned")


if __name__ == "__main__":
    main()
