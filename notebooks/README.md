# notebooks

Three notebooks. Between them they cover every concept in [`docs/`](../docs/) and carry all
the code in this repository.

```bash
pip install -r ../requirements.txt
jupyter lab
```

Run them from this directory or from the repository root — each resolves `ROOT` itself, so
the `data/` and `results/` paths come out the same either way.

## The notebooks

| Notebook | Covers | Needs | Writes |
|---|---|---|---|
| [01-pocket-and-structures.ipynb](01-pocket-and-structures.ipynb) | kinase biology, every part of the ATP pocket, the inhibitor classes, ten cancer kinases and their escape mutations — with the structures on screen | network for sections 2–5 | `data/kinase-domains.fasta`, `data/<kinase>/kinase.json`, `data/<kinase>/structures.csv`, `data/cancer-kinases.csv`, `data/structures/*.pdb` |
| [02-data-and-models.ipynb](02-data-and-models.ipynb) | the data sources and their licences, honest filtering of ChEMBL, the pipeline as six design decisions, every model in the field with its licence and hardware | network for sections 2–3 | `data/<target>/activities_<type>.csv`, `data/<target>/censored_<type>.csv`, `data/demo/activities.csv` |
| [03-featurisation-and-evaluation.ipynb](03-featurisation-and-evaluation.ipynb) | ECFP4 and two pocket encodings, the five splits and what each asks, five models with a scrambled-ligand control, the leakage traps | `data/demo/activities.csv` | `data/demo/features.npz`, `results/demo-split-gap.md`, `results/demo-split-gap-no-pocket.md` |

Run notebook 2 before notebook 3: section 5 of notebook 2 writes the table notebook 3
reads. Notebook 1 stands alone.

Nothing here downloads model weights, and nothing needs a GPU. No API key either — the
three public APIs (UniProt, KLIFS, ChEMBL) are called anonymously, and every response is
cached under `data/.http-cache/`, so a second run costs nothing and an interrupted run
resumes cheaply. Delete that directory to force a refetch.

## The offline path

Notebook 2 section 5 and all of notebook 3 need no network. Together they generate a
synthetic activity table with real leakage structure and reproduce the central result of
this repository on it: the same model and the same data scoring Spearman ρ **0.763** on a
random split and **0.174** when a whole kinase group is held out, with a scrambled-ligand
control at 0.152. The generator is seeded, so `data/demo/activities.csv` and both tables in
`results/` come out identical every time.

## The 3D views

Notebook 1 renders structures two ways, and section 1 of that notebook draws the same
fragment in both so you can see which your setup supports before anything depends on it.

- **nglview** is the one to drive: selections, representations and colour schemes are
  Python calls. It renders in JupyterLab, Jupyter Notebook 7 and VS Code. Its output is a
  widget reference rather than markup, so it appears while the kernel is running and leaves
  nothing in the saved file — reopen the notebook and the viewer is gone until you re-run
  the cell. In Colab, call `google.colab.output.enable_custom_widget_manager()` first.
- **py3Dmol** writes a self-contained HTML block instead. It survives saving, exporting to
  HTML and nbviewer.

`show_structure(pdb_id, highlight, viewer="ngl" | "py3dmol")` takes either, so use nglview
while you work and py3Dmol for anything you want to keep.

GitHub's own notebook preview strips the JavaScript out of both, so neither viewer is
interactive there. Open the notebook in Jupyter or VS Code for the structures.

## Conventions

- `data/` and `results/` are gitignored apart from the synthetic demo table and its two
  split-gap reports, which are committed as worked examples.
- Downloaded coordinate files go to `data/structures/` and are kept, so the viewer cells
  re-run without a round trip.
- Clear outputs before committing a notebook whose stored output you do not mean to keep;
  the three here are committed with the outputs that belong with them.

See [docs/10-models.md](../docs/10-models.md) for the models these notebooks stop short of —
what each takes, what it returns, its licence and what hardware it needs.
