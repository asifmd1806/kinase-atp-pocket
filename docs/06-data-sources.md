# 6. Where the data lives

## In plain words

To train anything you need rows of "this molecule binds this kinase this tightly". Nobody
has one clean table of that. What exists is a handful of public databases, each with its
own idea of what it is recording, and the work is knowing which to use and what its
numbers mean.

The four numbers you will see, all of them concentrations, and for all of them **smaller
means binds tighter**:

- **IC50** — how much drug halves the kinase's activity in a particular experiment. The
  catch, which is the subject of half this file, is that the answer depends on how much
  ATP that experiment used, so two labs measuring the same drug can honestly report
  different numbers.
- **Ki** — the drug's intrinsic strength, with the competition mathematically removed. The
  number you actually want, and rarer.
- **Kd** — how tightly the two stick together, measured by binding rather than by activity.
- **EC50** — like IC50 but measured on living cells, so it also depends on whether the drug
  can get into the cell.

Because these span many orders of magnitude, they are usually stored logged:
**pChEMBL = −log10(molar concentration)**, so pChEMBL 9 is 1 nM and pChEMBL 6 is 1 µM, and
**higher pChEMBL means tighter**. That is the label almost every model in this field
predicts.

Two other terms: **bioactivity** is just "a measured number for a compound against a
target", and an **assay** is one experiment that produced one such number.

Licences matter here more than in most software work, because a dataset's licence can
follow your output around. The three to know are in the section below.

---

Everything here is public. The differences that matter are **licence**, **what the numbers
actually mean**, and **whether the records are comparable to each other**. The licence column
matters more than it looks: ChEMBL is share-alike, which is viral, and AlphaFold's kinome
subset is non-commercial.

## The table

| Source | What it gives | Scale | Access | Licence |
|---|---|---|---|---|
| **[RCSB PDB](https://www.rcsb.org/)** | experimental 3D structures, kinase–ligand complexes | ~240k structures; thousands of kinase–ligand pairs | free download, REST + GraphQL API, mmCIF/PDB | **CC0** (public domain) |
| **[UniProt](https://www.uniprot.org/)** | sequences, domain boundaries, variants, cross-refs | all reviewed proteins | free, REST API, FASTA/XML/TSV | **CC BY 4.0** |
| **[ChEMBL](https://www.ebi.ac.uk/chembl/)** | curated bioactivity from the literature: IC50, Ki, Kd, EC50 | ~20M+ activities, ~2.4M compounds | free, web + REST + full DB dump (PostgreSQL/SQLite) | **CC BY-SA 3.0 ⚠️ share-alike** |
| **[BindingDB](https://www.bindingdb.org/)** | measured binding affinities, heavy kinase coverage | ~2.9M+ data points | free download (TSV, SDF), web query | **mixed CC BY 4.0 / CC BY-SA** ⚠️ |
| **[KLIFS](https://klifs.net/)** | kinase pocket **aligned to 85 residues**, conformation labels | all PDB kinase structures | free web + REST API | **no named licence** ⚠️ |
| **[Kincore](http://dunbrack.fccc.edu/kincore/)** | DFG/αC conformational classification by dihedral | all PDB kinase structures | free web + download | not verified |
| **[Pharos / TCRD](https://pharos.nih.gov/)** | target "illumination level" — how studied a kinase is | whole druggable genome | free web + GraphQL API | not verified |
| **[AlphaFold DB](https://alphafold.ebi.ac.uk/)** | predicted structures, incl. kinases | 200M+ structures | free download, API | **CC BY 4.0 — but the *kinome* subset is CC BY-NC 4.0** ⚠️ |
| **[PDBbind+](https://www.pdbbind-plus.org.cn/)** | curated structure + affinity pairs | ~20k complexes | registration | **licence unverified** ⚠️ |
| **[DrugBank](https://go.drugbank.com/)** | approved drug annotations, targets | ~16k drugs | web; **downloads currently paused** | **CC BY-NC** (non-commercial) |
| **[COSMIC](https://cancer.sanger.ac.uk/cosmic)** | somatic mutations in cancer | millions of variants | **registration mandatory**; free for academic | academic-only without licence |
| **[cBioPortal](https://www.cbioportal.org/)** | mutation + clinical data by study | hundreds of studies | free web + REST API | per-study |

## Licence, in plain terms

Three things to internalise before you build anything you might publish:

1. **ChEMBL is CC BY-SA 3.0, and share-alike is viral.** A derived dataset — a cleaned table,
   a train/test split, extracted features — must be released under a compatible share-alike
   licence. A *model trained on it* is a grey area that no one has definitively settled, but
   the dataset is not grey. If the plan is ever a permissively licensed release, start from
   BindingDB's CC BY 4.0 portions instead.
2. **AlphaFold's kinome subset is CC BY-NC 4.0, not CC BY 4.0 like the rest of AlphaFold DB.**
   This is the single easiest licence mistake to make here, because the main database is
   permissive and the kinase-specific release is not.
3. **PDB is CC0.** Structures are the one thing you can use entirely freely.

For a learning project none of this is urgent. Note it now anyway, because the cost of
discovering it after you've built on the wrong source is a rebuild.

## What the numbers mean, and why they are not comparable

This is the part that quietly ruins models.

| Measurement | What it is | Comparable across labs? |
|---|---|---|
| **Kd** | thermodynamic dissociation constant | reasonably, if the method is stated |
| **Ki** | inhibition constant | only after Cheng–Prusoff correction |
| **IC50** | concentration giving 50% inhibition | **no — depends on assay ATP concentration** |
| **EC50** | 50% effect in cells | no — cell line, time, readout all differ |
| **% inhibition @ 1 µM** | single-point screen | no, and it is not an affinity at all |

**The IC50 problem is the important one, and it is specific to kinases.** For an
ATP-competitive inhibitor, IC50 depends on how much ATP the assay used, via Cheng–Prusoff:

```
Ki = IC50 / (1 + [ATP]/Km)
```

Labs run kinase assays at anything from ATP = Km to ATP = 1 mM. Intracellular ATP is 1–10 mM
while kinase Km for ATP is typically 10–100 µM, so the discrepancy between an assay IC50 and
in-cell potency can be one to two orders of magnitude, and the discrepancy between two labs'
IC50s for the same compound can be large even when both are correct.

> **Engineering analogue.** It is a benchmark number without the machine spec. Two teams
> reporting "2.3 seconds" tells you nothing until you know what hardware each ran on.

**Practical consequence:** either filter to one measurement type, or model the assay
conditions as features, or accept that part of your model's error is the data's variance and
not yours. Published estimates put the experimental **noise floor at σ ≈ 0.68 log units** for
heterogeneous affinity data. A model whose RMSE is near 0.7 log units has not failed — it has
hit the ceiling the data imposes.

### Four more data traps

- **Censored values.** `IC50 > 10000 nM` means "we stopped looking", not "10 µM". Dropping
  them biases toward actives; treating them as 10000 biases the regression. Survival-style
  censored loss is the correct handling and is almost never done.
- **There are no true negatives.** Nobody publishes "compound X does not bind kinase Y".
  Negatives in these datasets are either weak actives or synthetic decoys, and both are
  distinguishable from actives by features that have nothing to do with binding.
- **Activity cliffs.** Pairs of near-identical molecules with 100× different potency are
  common and are exactly the cases a similarity-based model gets wrong. The
  [MoleculeACE](https://github.com/molML/MoleculeACE) benchmark exists because standard
  metrics hide this: a model can look good overall and be useless precisely where chemistry
  gets interesting.
- **Duplicate measurements.** The same compound–target pair appears many times with different
  values. Aggregate (median, usually) before splitting, or the same pair ends up in train and
  test.

## Tools, and what each is for

| Tool | Does | Licence | Note |
|---|---|---|---|
| **[RDKit](https://www.rdkit.org/)** | cheminformatics: SMILES, fingerprints, descriptors | BSD | the standard; nothing else needed to start |
| **[AutoDock Vina](https://vina.scripps.edu/)** | physics-based docking | Apache 2.0 | fast, free, the baseline |
| **[smina](https://github.com/mwojcikowski/smina)** | Vina fork with custom scoring | GPL | easier scoring-function work |
| **[gnina](https://github.com/gnina/gnina)** | CNN-rescored docking | Apache 2.0 | learned scoring on top of Vina poses |
| **[PoseBusters](https://github.com/maabuu/posebusters)** | checks whether a pose is *physically valid* | BSD | **use this; see below** |
| **[Boltz-2](https://github.com/jwohlwend/boltz)** | open co-folding model | **MIT** | the usable open AlphaFold3 alternative |
| **AlphaFold3** | co-folding with ligands | **weights restricted, non-commercial, by request** | cannot be freely redistributed |
| **[ESM-2](https://github.com/facebookresearch/esm)** | protein language model embeddings | MIT | sequence-side features |
| **[KinCoRe / KLIFS APIs]** | conformational labels, aligned pockets | see table | how you get DFG/αC state without computing it |

**PoseBusters deserves its own paragraph.** Deep-learning docking methods reported
state-of-the-art pose accuracy until PoseBusters checked whether the poses were chemically
possible — correct bond lengths, no steric clashes, ligand actually inside the pocket. A large
fraction were not. The lesson generalises past docking: **a metric that does not include a
validity check can be optimised by producing invalid output.** Any pose-generation work in
this project runs PoseBusters, or the numbers mean nothing.

## On AlphaFold3 specifically

You mentioned AlphaFold3 for the plant-compound idea in the main channel, so it is worth
being precise here: **its code is Apache 2.0, but the weights are not open.** They are
request-only, non-commercial, non-redistributable and may not be used to train a similar
model. If you want co-folding you can actually build on, **Boltz-2 is MIT for both code and
weights** and also predicts affinity; **OpenFold3/OpenBind-0 is Apache 2.0** if you want
open weights with no affinity head. Full comparison in [10-models.md](10-models.md).

One more thing before leaning on co-folding for kinases, stated carefully because the
popular version of it is stronger than the evidence. For **AlphaFold 2 and ESMFold** the
active-state bias is measured and large: 2.3% and 0.8% of their predictions are DFG-out
against 9.7% in the PDB. For **AF3-generation co-folding models the specific claim that
they cannot produce DFG-out is not established** — the one curated kinase benchmark reports
~60–68% top-1 conformational accuracy and names **apo drift (>40%)**, not DFG-out, as the
dominant failure. What the evidence does support is that these models over-stabilise
whichever state dominated their training data, which for a given kinase may be active or
inactive. See [10-models.md](10-models.md) for the numbers and the two papers that would
settle it.

## Minimum viable starting set

For a first experiment you need three things and no more:

1. **ChEMBL** (or BindingDB) for compound–kinase affinities — one bulk download, SQLite is
   easiest.
2. **UniProt** for kinase sequences and domain boundaries.
3. **KLIFS** for the 85-residue aligned pocket and the conformational label.

PDB structures when you move from sequence-based to structure-based. Everything else is later.

Next: [07-prediction-pipeline.md](07-prediction-pipeline.md).
