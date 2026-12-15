# kinase-atp-pocket

Protein kinases, the ATP binding pocket, the inhibitors that compete for it, the models
people use to predict that binding, and working code to go with all of it.

This repo covers the key items **and** the models **and** the code. The written docs
explain the biology and the data landscape; [docs/10-models.md](docs/10-models.md)
covers the models themselves — what each takes, what it returns, its licence and what
hardware it needs; and [`scripts/`](scripts/) holds code that runs.

Written for a reader with a strong software background and no biology background.
Where a biological idea has a clean computing analogue, the analogue is given.

## Quick start

```bash
pip install -r requirements.txt

python scripts/make_demo_data.py                        # synthetic data, no network
python scripts/featurize.py data/demo/activities.csv    # ECFP4 + 85-residue pocket
python scripts/split_gap_table.py data/demo/activities.csv --out results/demo-split-gap.md
```

That last command reproduces the central result of this repo on data you generated
yourself: the same model and the same data scoring Spearman ρ **0.763** on a random
split and **0.174** when a whole kinase group is held out.

For real data, [`scripts/README.md`](scripts/README.md) has the KLIFS, ChEMBL and
UniProt path, and is explicit about which scripts have actually been run and which
have not.

## Read in this order

| File | What it covers |
|---|---|
| [docs/01-kinase-biology.md](docs/01-kinase-biology.md) | What a kinase does, what phosphorylation is for, the shape of the kinase domain, how big the kinome is |
| [docs/02-atp-pocket-anatomy.md](docs/02-atp-pocket-anatomy.md) | Every structural part of the ATP pocket, how ATP sits in it, the DFG and αC switches, why selectivity is hard |
| [docs/03-inhibitor-classes.md](docs/03-inhibitor-classes.md) | Type I, I½, II, III, IV, covalent — what each exploits, with real drugs and PDB structures |
| [docs/04-cancer-kinase-table.md](docs/04-cancer-kinase-table.md) | Ten cancer-driving kinases: driver alteration, approved drugs, resistance mutations, what beats each |
| [docs/05-reframing-the-question.md](docs/05-reframing-the-question.md) | **Read this one.** Where the original framing of this project needs correcting, and what the well-posed versions of it are |
| [docs/06-data-sources.md](docs/06-data-sources.md) | PDB, ChEMBL, BindingDB, KLIFS, Kincore, UniProt, Pharos and the rest — contents, APIs, licences |
| [docs/07-prediction-pipeline.md](docs/07-prediction-pipeline.md) | What a binding prediction pipeline needs end to end, as design decisions |
| [docs/08-evaluation-and-leakage.md](docs/08-evaluation-and-leakage.md) | Metrics, splits, and the leakage traps that make most published numbers meaningless |
| [docs/09-experiments.md](docs/09-experiments.md) | Open questions and a ranked list of small experiments to run next |
| [docs/10-models.md](docs/10-models.md) | **The models.** AlphaFold 3, Boltz-2, Chai-1, OpenFold3, Vina, gnina, DiffDock, PoseBusters, ESM-2 — input, output, licence, weights, hardware |
| [docs/GLOSSARY.md](docs/GLOSSARY.md) | Every term and abbreviation used here |
| [scripts/README.md](scripts/README.md) | **The code.** What each script does, what it needs and how to run it |

Every file from 02 onward opens with an **In plain words** section: what the thing is and
why it matters, in everyday language, before any of the dense material. Terms are defined
where they first appear, and [docs/GLOSSARY.md](docs/GLOSSARY.md) collects them. Read
[01-kinase-biology.md](docs/01-kinase-biology.md) first and the rest will follow from it.

## The three things worth knowing before anything else

**1. The pocket is not a shape, it is a state machine.**
The ATP cleft changes shape depending on two conformational switches: the DFG motif
and the αC helix. Different switch positions open different side pockets, and each
inhibitor class exists because of one of those pocket states. A structure prediction
hands you one conformer — usually the active one — so "predict the structure, then dock"
quietly restricts you to one inhibitor class before any code is written.

**2. Most published performance numbers in this field are a split artefact.**
The same architecture on the same kinase data scores correlation ρ ≈ 0.72 on a random split,
≈ 0.60 on a scaffold split, and ≤ 0.5 on a cold-target split
([kinodata-3D](https://www-live.dfki.de/fileadmin/user_upload/import/14716_guided-docking-as-a-data-generation-approach-facilitates-structure-based-machine-learning-on-kinases.pdf)).
Worse: one published kinase affinity model scored concordance index 0.763 normally and
**0.768 with the ligand replaced by random tokens**
([Poor Generalization, 2023](https://www.biorxiv.org/content/10.1101/2023.09.04.556234.full.pdf)).
It was not using the drug at all. This is a familiar bug class: the test set is in the
training set, transitively, through protein homology.

**3. Know the noise floor before chasing accuracy.**
Public pIC50 measurements agree with each other to σ ≈ 0.68 log units — a factor of 4.8
([Kalliokoski 2013](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0061007)).
Any kinase affinity model reporting RMSE well under 0.7 log units on public data is
reporting a leak, not a result.

## On sources

Facts here carry the URL they were checked against. Where sources disagree, or a claim
could not be verified, it says so in the text rather than quietly picking one. That
matters more than usual in this field: the inhibitor "type" taxonomy is genuinely
contested between reviews, and residue numbering differs between conventions for the
same protein.

Nothing here is medical advice, and none of it is a substitute for reading the primary
papers linked throughout.
