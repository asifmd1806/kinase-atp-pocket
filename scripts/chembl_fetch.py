#!/usr/bin/env python3
"""Pull bioactivity data for one kinase from ChEMBL, filtered honestly.

The filtering is the point of this script. A naive pull mixes censored bounds,
flagged outliers and four incomparable assay types into one column and calls it
a label. See docs/06-data-sources.md for why that matters, in particular why an
IC50 from one lab is not comparable to an IC50 from another.

What it does:
  1. resolves a UniProt accession to a ChEMBL target id
  2. pages through that target's activities for one standard_type
  3. drops censored values (standard_relation other than '=')
  4. drops rows ChEMBL itself flagged in data_validity_comment
  5. requires pchembl_value, which is the pre-computed -log10(molar) label
  6. aggregates duplicate compound-target pairs by median
  7. writes the kept rows AND, separately, the censored ones

Step 7 matters: `>10 uM` means the experiment stopped, not that the value is
10 uM. Keeping those rows in a separate file means you can model them properly
later with a censored loss instead of pretending they never existed.

Usage
-----
    python scripts/chembl_fetch.py --uniprot P00519 --type IC50
    python scripts/chembl_fetch.py --uniprot P00533 --type Kd --out data/egfr
    python scripts/chembl_fetch.py --target CHEMBL1862 --type IC50 --max-pages 5

Writes <out>/activities_<type>.csv and <out>/censored_<type>.csv, where <out>
defaults to data/<chembl target id>.

Requires network access. No API key. Responses are cached under
data/.http-cache/, so a re-run costs nothing and an interrupted paging run
resumes cheaply.

API shape checked on 2026-12-14 against
https://chembl.gitbook.io/chembl-interface-documentation/web-services/chembl-data-web-services
ChEMBL is CC BY-SA 3.0 - share-alike, which is viral: a derived dataset must be
released under compatible terms.
"""

from __future__ import annotations

import argparse
import statistics
from collections import defaultdict
from pathlib import Path

from _common import get_json, write_table

API = "https://www.ebi.ac.uk/chembl/api/data"
PAGE_SIZE = 1000  # ChEMBL does not document a maximum; 1000 is the usual ceiling.

KEEP = [
    "molecule_chembl_id",
    "canonical_smiles",
    "target_chembl_id",
    "standard_type",
    "standard_relation",
    "standard_value",
    "standard_units",
    "pchembl_value",
    "assay_chembl_id",
    "assay_description",
    "assay_variant_mutation",
    "document_year",
    "data_validity_comment",
]


def resolve_target(uniprot: str) -> str:
    """UniProt accession -> ChEMBL target id, preferring a SINGLE PROTEIN target."""
    payload = get_json(
        f"{API}/target.json",
        {"target_components__accession": uniprot, "limit": 20},
    )
    targets = payload.get("targets", [])
    if not targets:
        raise SystemExit(f"no ChEMBL target for UniProt {uniprot}")
    single = [t for t in targets if t.get("target_type") == "SINGLE PROTEIN"]
    chosen = (single or targets)[0]
    if len(targets) > 1:
        print(f"  {len(targets)} ChEMBL targets map to {uniprot}; using the SINGLE PROTEIN one:")
        for t in targets:
            mark = "->" if t is chosen else "  "
            print(f"   {mark} {t['target_chembl_id']}  {t.get('target_type')}  {t.get('pref_name')}")
    return chosen["target_chembl_id"]


def fetch_activities(target: str, standard_type: str, max_pages: int | None) -> list[dict]:
    """Page through activity records for one target and assay type."""
    rows: list[dict] = []
    offset = 0
    page = 0
    while True:
        payload = get_json(
            f"{API}/activity.json",
            {
                "target_chembl_id": target,
                "standard_type": standard_type,
                "limit": PAGE_SIZE,
                "offset": offset,
                "only": ",".join(KEEP),
            },
        )
        batch = payload.get("activities", [])
        meta = payload.get("page_meta", {})
        rows.extend(batch)
        page += 1
        total = meta.get("total_count")
        print(f"  page {page}: +{len(batch)} rows ({len(rows)}/{total})")
        if not meta.get("next") or (max_pages and page >= max_pages):
            break
        offset += PAGE_SIZE
    return rows


def clean(rows: list[dict]) -> tuple[list[dict], list[dict], dict[str, int]]:
    """Split rows into (usable, censored) and report what was dropped and why."""
    usable: list[dict] = []
    censored: list[dict] = []
    dropped = defaultdict(int)

    for row in rows:
        if not row.get("canonical_smiles"):
            dropped["no SMILES"] += 1
            continue
        relation = row.get("standard_relation")
        if relation and relation != "=":
            censored.append(row)
            dropped[f"censored ({relation})"] += 1
            continue
        if row.get("data_validity_comment"):
            dropped[f"flagged: {row['data_validity_comment']}"] += 1
            continue
        if row.get("pchembl_value") in (None, ""):
            dropped["no pchembl_value"] += 1
            continue
        usable.append(row)

    return usable, censored, dict(dropped)


def deduplicate(rows: list[dict]) -> list[dict]:
    """Median-aggregate repeated measurements of the same compound-target pair.

    Do this BEFORE splitting, or the same pair lands on both sides of the line.
    """
    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in rows:
        groups[(row["molecule_chembl_id"], row["target_chembl_id"])].append(row)

    out = []
    for (mol, target), members in groups.items():
        values = [float(m["pchembl_value"]) for m in members]
        first = dict(members[0])
        first["pchembl_value"] = round(statistics.median(values), 3)
        first["n_measurements"] = len(members)
        first["pchembl_spread"] = round(max(values) - min(values), 3) if len(values) > 1 else 0.0
        out.append(first)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--uniprot", help="UniProt accession, e.g. P00519 (ABL1)")
    source.add_argument("--target", help="ChEMBL target id directly, e.g. CHEMBL1862")
    parser.add_argument("--type", default="IC50", choices=["IC50", "Ki", "Kd", "EC50"])
    parser.add_argument("--out", default=None)
    parser.add_argument("--max-pages", type=int, default=None, help="stop early, for a smoke test")
    args = parser.parse_args()

    target = args.target or resolve_target(args.uniprot)
    print(f"target {target}, standard_type {args.type}")

    out = Path(args.out) if args.out else Path("data") / target.lower()
    out.mkdir(parents=True, exist_ok=True)

    raw = fetch_activities(target, args.type, args.max_pages)
    usable, censored, dropped = clean(raw)

    print(f"\n  {len(raw)} rows fetched")
    for reason, count in sorted(dropped.items(), key=lambda kv: -kv[1]):
        print(f"    dropped {count:>6}  {reason}")
    print(f"    kept    {len(usable):>6}  usable measurements")

    deduped = deduplicate(usable)
    repeated = [r for r in deduped if r["n_measurements"] > 1]
    print(f"    {len(deduped)} unique compound-target pairs after median aggregation")
    if repeated:
        spreads = [r["pchembl_spread"] for r in repeated]
        print(
            f"    {len(repeated)} pairs had repeats; median spread between repeats "
            f"{statistics.median(spreads):.2f} log units"
        )
        print("    (compare that with the ~0.68 log-unit noise floor in docs/06-data-sources.md)")

    columns = KEEP + ["n_measurements", "pchembl_spread"]
    write_table(deduped, out / f"activities_{args.type.lower()}.csv", columns)
    print(f"\n  wrote {out / f'activities_{args.type.lower()}.csv'}")

    if censored:
        write_table(censored, out / f"censored_{args.type.lower()}.csv", KEEP)
        print(f"  wrote {out / f'censored_{args.type.lower()}.csv'} ({len(censored)} bounded values)")
        print("  these are information, not noise: model them with a censored loss, do not clip them")


if __name__ == "__main__":
    main()
