# scripts

Working code. Nothing here downloads model weights or needs a GPU.

```bash
pip install -r requirements.txt
```

Run everything from the repository root, so the relative `data/` paths work.

## The scripts

| Script | What it does | Needs | Writes |
|---|---|---|---|
| `uniprot_domain.py` | sequence and catalytic domain boundaries | network | stdout; `--fasta FILE` for the domain sequences |
| `klifs_fetch.py` | the 85-residue pocket, every structure, DFG and αC labels | network | `data/<kinase>/kinase.json`, `structures.csv`, and with `--with-ifp` `fingerprints.csv` |
| `chembl_fetch.py` | bioactivities for one target and assay type | network | `data/<target>/activities_<type>.csv` and `censored_<type>.csv` |
| `make_demo_data.py` | synthetic activity table with real leakage structure | nothing | `data/demo/activities.csv` |
| `featurize.py` | ECFP4 plus pocket features | an activity CSV | stdout; `--out FILE.npz` for the matrix |
| `split_gap_table.py` | five splits × five methods, with a scrambled control | an activity CSV | stdout; `--out FILE.md` for the report |

No API key is needed for any of them, and the three that fetch call public
endpoints anonymously. `--help` on any script lists its options.

The network scripts cache every response under `data/.http-cache/`, so a re-run
costs nothing and an interrupted run resumes cheaply.

## The offline path, start to finish

```bash
python scripts/make_demo_data.py                        # synthetic data
python scripts/featurize.py data/demo/activities.csv    # ECFP4 + pocket features
python scripts/split_gap_table.py data/demo/activities.csv --out results/demo-split-gap.md
```

The demo data is **fabricated**. No number in it means anything about real
chemistry. It exists so the pipeline can be run and checked without network
access, and it is built with real leakage structure: kinases in a group share
most of their 85-residue pocket, and affinity depends on a fragment–gatekeeper
interaction plus a per-kinase offset, with noise at σ = 0.68 log units.

That is enough to reproduce the effect the whole repo is about. From the run in
`results/demo-split-gap.md`, gbdt Spearman ρ:

| random | cold-drug | cold-target | cold-group |
|---|---|---|---|
| 0.763 | 0.766 | 0.443 | **0.174** |

Same data, same model, four questions. And on the cold-group split the
scrambled-ligand control scores r = 0.152 against the real model's r = 0.178 —
on that split the model is barely using the molecule at all.

Two further readings from the same run, both worth noticing:

- `target-mean` — just predicting each kinase's training mean — reaches ρ = 0.634
  on the random split. Any model that does not clearly beat that has shown
  nothing.
- On cold-target and cold-group, `target-mean`'s Pearson r is `nan`, not zero.
  Held-out kinases have no training mean, so it predicts a constant, and a
  constant has no correlation. Reporting that as 0 would be a lie of convenience.

`nearest-neighbour` does poorly here, which is a property of the demo (only 120
distinct compounds, built from 5 cores) rather than a finding. On real ChEMBL
data expect it to be competitive.

## The real path

```bash
# 1. kinase domain boundaries and sequence
python scripts/uniprot_domain.py P00519 --fasta data/abl1.fasta

# 2. the 85-residue pocket, structures, DFG and alphaC labels
python scripts/klifs_fetch.py --kinase ABL1 --min-quality 6
python scripts/klifs_fetch.py --kinase ABL1 --with-ifp     # slower: one call per structure

# 3. bioactivities, filtered honestly
python scripts/chembl_fetch.py --uniprot P00519 --type IC50

# 4. then featurize and evaluate exactly as above
python scripts/split_gap_table.py data/chembl1862/activities_ic50.csv
```

To build a multi-kinase table, run steps 2 and 3 per kinase and concatenate,
adding a `kinase` and `kinase_group` column from `kinase.json` so the
cold-target and cold-group splits have something to split on. Without
`kinase_group`, `split_gap_table.py` silently skips the cold-group split — which
is the honest one, so check the split list it prints.

## Script by script

**`_common.py`** — HTTP with retries, exponential backoff, a polite 0.34 s delay
and an on-disk cache under `data/.http-cache/`. A re-run costs nothing. None of
these APIs publishes a rate limit, which is a reason for caution, not licence.
It raises on failure rather than returning `None`, because a script that
silently returns nothing produces an empty dataset that looks like a result.

**`klifs_fetch.py`** — resolves a kinase name to its KLIFS record, asserts the
pocket is exactly 85 residues, pulls every structure with its `DFG` and
`aC_helix` labels and the `bp_*`/`fp_*` subsite flags, and prints the
conformational breakdown. That breakdown is the first thing to look at: a kinase
whose structures are all DFG-in has no type II complex to learn from.

**`chembl_fetch.py`** — resolves UniProt → ChEMBL target, pages through
activities for one assay type, then drops censored values, rows ChEMBL itself
flagged, and rows with no `pchembl_value`; median-aggregates duplicate pairs
*before* any split; and writes the censored rows to a **separate** file. `>10 µM`
means the experiment stopped, not that the value is 10 µM — keeping those rows
separately means you can model them with a censored loss later instead of
pretending they never existed. It prints what it dropped and why, and the median
spread between repeated measurements, which is a direct look at the noise floor
in your own data.

**`uniprot_domain.py`** — sequence and catalytic domain boundaries. ABL1 is 1,130
residues of which the kinase domain is 242–493; feeding the whole protein to a
language model buries the pocket in SH3, SH2 and a long tail. Note the
request/response asymmetry: you ask for `fields=ft_domain`, but the response
calls it `type: "Domain"` — grepping the response for `ft_domain` finds nothing.

**`make_demo_data.py`** — the synthetic generator described above. Validates
every SMILES with RDKit before keeping it, because concatenating fragments can
produce a string that looks like a molecule and is not.

**`featurize.py`** — ECFP4 (Morgan radius 2, 2048 bits) plus the 85-residue
pocket. Two pocket encodings: `onehot` (85 × 20 = 1,700 columns) and `reduced`
(85 × 5 physicochemical classes, plus explicit gatekeeper and DFG features —
446 columns). The explicit features are not redundant with the sequence:
gatekeeper identity and DFG state are the two variables that decide which
inhibitor classes are possible, and a few thousand rows is not enough for a
model to rediscover that from one-hot vectors. Importable as well as runnable.

**`split_gap_table.py`** — five splits (random, cold-drug by Murcko scaffold,
cold-target, cold-group, time) × five methods (target-mean, compound-mean, 1-NN
by Tanimoto, gradient boosting, and gradient boosting on scrambled ligand
features). The scrambled control is the cheapest diagnostic in this field and it
runs every time.

## Conventions

- Scripts import `_common` and `featurize` as siblings, so run them as
  `python scripts/x.py` from the repo root, not from inside `scripts/`.
- `data/` and `results/` are gitignored apart from this layout. Nothing large is
  committed.
- Cached HTTP responses live in `data/.http-cache/`. Delete it to force a refetch.

See [docs/10-models.md](../docs/10-models.md) for the models these scripts stop
short of — what each takes, what it returns, its licence and what hardware it
needs.
