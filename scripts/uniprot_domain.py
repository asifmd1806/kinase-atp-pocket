#!/usr/bin/env python3
"""Fetch a kinase's sequence and its catalytic domain boundaries from UniProt.

Useful when you need the kinase domain rather than the whole protein: ABL1 is
1130 residues, of which the kinase domain is 242-493. Feeding the full sequence
to a protein language model buries the pocket in SH3, SH2 and a long tail.

Usage
-----
    python scripts/uniprot_domain.py P00519
    python scripts/uniprot_domain.py P00533 P00519 P15056 --fasta data/kinases.fasta

Note the request/response asymmetry: you ASK for fields=ft_domain, but the
string "ft_domain" never appears in the response. Features come back with
type == "Domain". Grepping the response for ft_domain finds nothing.

Prints one block per accession: the UniProt entry name, the sequence length,
and the start and end of each catalytic domain. With --fasta it also writes
those domain sequences to the given file, one record per domain.

Requires network access. No API key. Responses are cached under
data/.http-cache/, so a re-run costs nothing.

API shape checked against https://rest.uniprot.org/uniprotkb/api/docs on
2026-12-14. UniProt is CC BY 4.0.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from _common import get_json

API = "https://rest.uniprot.org/uniprotkb"

# UniProt's own wording for a catalytic kinase domain. Pseudokinases and some
# dual-domain kinases (JAK1/2, which have two) use the same description, so a
# protein can legitimately return more than one.
KINASE_DOMAIN_NAMES = {"Protein kinase", "Protein kinase 1", "Protein kinase 2"}


def fetch(accession: str) -> dict:
    return get_json(
        f"{API}/{accession}.json",
        {"fields": "accession,id,protein_name,gene_names,sequence,ft_domain"},
    )


def kinase_domains(entry: dict) -> list[tuple[str, int, int]]:
    """Return [(description, start, end)] for each catalytic kinase domain."""
    found = []
    for feature in entry.get("features", []):
        if feature.get("type") != "Domain":
            continue
        description = feature.get("description", "")
        if description in KINASE_DOMAIN_NAMES:
            location = feature["location"]
            found.append((description, location["start"]["value"], location["end"]["value"]))
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("accessions", nargs="+", help="UniProt accessions, e.g. P00519")
    parser.add_argument("--fasta", default=None, help="write the kinase domains to this FASTA file")
    args = parser.parse_args()

    records = []
    for accession in args.accessions:
        entry = fetch(accession)
        sequence = entry["sequence"]["value"]
        name = entry.get("uniProtkbId", accession)
        domains = kinase_domains(entry)

        print(f"{accession}  {name}  {len(sequence)} aa")
        if not domains:
            all_domains = [
                f.get("description") for f in entry.get("features", []) if f.get("type") == "Domain"
            ]
            print(f"  no catalytic kinase domain annotated. Domains present: {all_domains or 'none'}")
            print("  (a pseudokinase, or a non-kinase accession)")
            continue

        for description, start, end in domains:
            segment = sequence[start - 1 : end]
            print(f"  {description}: {start}-{end} ({len(segment)} aa)")
            records.append((f"{accession}|{name}|{description}|{start}-{end}", segment))

    if args.fasta and records:
        path = Path(args.fasta)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w") as handle:
            for header, segment in records:
                handle.write(f">{header}\n")
                for i in range(0, len(segment), 60):
                    handle.write(segment[i : i + 60] + "\n")
        print(f"\nwrote {path} ({len(records)} domains)")


if __name__ == "__main__":
    main()
