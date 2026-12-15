# 7. The prediction pipeline, as a design

This file is the **design**: the decisions worth arguing about before anything is built.
The models that implement each decision are in [10-models.md](10-models.md), and the
code for the parts that need no model weights is in [`notebooks/`](../notebooks/).

The task: given a kinase and a small molecule, predict whether and how tightly they bind.

Six decisions, in order. Each one has a cheap default and an expensive upgrade, and the honest
answer is that the cheap defaults get you most of the way and the evaluation design matters
more than any of them.

## In plain words

The problem in machine-learning terms: you have two things to turn into numbers — a protein
and a molecule — and one number to predict, how tightly they stick. Every decision below is
about how to do that encoding, and the only surprising thing in the file is that the
encoding matters much less than how you split the data for testing.

Vocabulary, some of it borrowed from ordinary ML and some of it specific to chemistry:

- **One-hot** — the usual trick for categories: twenty amino acids become twenty columns,
  nineteen zeros and a one.
- **Embedding** — a learned vector for each item, instead of one-hot. A protein language
  model produces these.
- **Fingerprint** — the same idea for a molecule. **ECFP4 / Morgan** walks out from each
  atom, writes down what it finds within two bonds, and hashes each of those fragments into
  one bit of a 2,048-bit vector. Two molecules sharing many fragments share many bits.
- **SMILES** — a molecule written as a line of text, like `CC(=O)Oc1ccccc1C(=O)O` for
  aspirin. The usual input format.
- **Graph neural network (GNN)** — treats the molecule as a graph, atoms as nodes and bonds
  as edges, and learns its own features instead of using a fingerprint.
- **Conformer** — one of the three-dimensional shapes a flexible molecule can fold into.
  A molecule is not one shape, which is why anything 3D is more work than it sounds.
- **Docking** — searching for where and how a molecule sits in a pocket, and scoring it.
- **Pose** — one candidate answer from docking: the molecule placed in the pocket at
  particular coordinates.

---

## Decision 1 — Where the protein comes from

| Option | Cost | Problem |
|---|---|---|
| **Sequence only** (UniProt) | free | no pocket geometry at all |
| **Experimental structure** (PDB) | free | not every kinase has one; each is one conformation |
| **KLIFS aligned pocket** (85 residues) | free | **best default** — comparable across all kinases |
| **Predicted structure** (AlphaFold 2) | free | measurably biased toward the active conformation |
| **Co-folded complex** (Boltz-2) | compute | slow; same conformational bias |

**Default: KLIFS 85-residue pocket.** It solves the problem that makes kinase ML awkward —
kinases have wildly different sequence lengths and insertions, so "residue 315" means a
different thing in each one. KLIFS pre-aligns every kinase structure to a fixed 85-position
schema, so position *k* is the same structural position in every kinase. A fixed-length vector
over a variable-length family, for free.

> **Engineering analogue.** It is a schema migration done once, centrally, so every consumer
> can assume the same column layout.

**The conformational-state problem is the one to take seriously.** The pocket is a state
machine (DFG-in/out, αC-in/out — see
[02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md)), and a type II inhibitor binds only one
of those states. A single structure per kinase throws that away. If your model is going to
distinguish type I from type II behaviour, the conformational label has to be a feature.
Kincore and KLIFS both supply it, so this is cheap to do and expensive to skip.

---

## Decision 2 — How the pocket is represented

| Representation | What it encodes |
|---|---|
| One-hot / embedded residues at 85 KLIFS positions | identity, aligned |
| ESM-2 embeddings of the pocket residues | evolutionary context |
| Residue–residue distance matrix | geometry |
| Voxel grid (3D pixels) or point cloud of pocket atoms | full 3D, expensive |
| **Explicit features: gatekeeper identity, DFG state, αC state** | the things that actually decide class |

**Default: KLIFS positions plus the explicit structural features.** The explicit features are
not redundant with the sequence — gatekeeper identity (Met/Leu/Phe/Thr) and DFG state are
exactly the two variables that determine which inhibitor classes are possible, and handing them
to the model directly beats hoping it rediscovers them from 85 one-hot vectors with a few
thousand training examples.

---

## Decision 3 — How the ligand is represented

| Representation | Cost | Note |
|---|---|---|
| **ECFP / Morgan fingerprints** (RDKit) | trivial | the baseline that refuses to die |
| RDKit descriptors — molecular weight, logP (greasiness), count of hydrogen-bond donors and acceptors, polar surface area | trivial | interpretable, weak alone |
| Graph neural network over the molecular graph | moderate | the fashionable choice |
| 3D conformer features | expensive | conformer generation is its own problem |
| Pretrained chemical language model | moderate | often no better than ECFP |

**Default: ECFP4 (Morgan radius 2, 2048 bits).** Start here and measure. On kinase affinity
data, fingerprints plus gradient boosting are a famously hard baseline to beat, and a GNN that
does not beat it is telling you something about your splits rather than about GNNs.

⚠️ One kinase-specific trap for 3D or covalent work: **covalent inhibitor ligands as deposited
in the PDB are the saturated adduct**, not the parent compound. Osimertinib bound to C797 is
chemically not osimertinib. Matching PDB ligand SMILES against ChEMBL compound SMILES will
silently fail for every covalent drug.

---

## Decision 4 — Docking, or a learned score, or both

Three genuinely different approaches:

**(a) Physics-based docking (Vina, smina).** Searches ligand poses in the pocket and scores
them with an empirical energy function. Gives you a *pose*, which is interpretable and
checkable. Correlates weakly with measured affinity — useful for ranking a library roughly,
not for predicting Kd.

**(b) Learned scoring on docked poses (gnina).** Dock first, then rescore with a trained model.
Better affinity correlation than Vina's function; inherits Vina's pose errors.

**(c) Ligand-and-sequence model with no 3D at all.** Take ECFP + pocket representation →
predict affinity. No poses, no structure needed, trains in minutes. This is where most
published kinase affinity work actually lives, and it is where you should start.

**Default: (c) first, because it is the only one you can iterate on in minutes, and because the
evaluation lessons transfer.** Add (a) when you want a pose to look at. (b) when (c) has
plateaued and you have a reason to believe geometry is the missing information.

**If you do generate poses, run [PoseBusters](https://github.com/maabuu/posebusters).** A
meaningful fraction of deep-learning docking poses are chemically impossible, and no accuracy
metric catches that on its own.

---

## Decision 5 — What the model predicts

| Target | Shape | Note |
|---|---|---|
| pKd / pKi / pIC50 (regression) | continuous | the honest target; see the censoring problem |
| Active / inactive at a threshold (classification) | binary | easier, throws away information, threshold is arbitrary |
| Rank within a target (learning-to-rank) | ordering | matches how the output is actually used |
| Selectivity profile across the kinome | vector | the interesting one; needs panel data |

**Default: regression on pKd, with censored values handled explicitly** rather than dropped or
clipped. See [06-data-sources.md](06-data-sources.md) — `>10 µM` is information, and both
common ways of handling it introduce bias.

The **selectivity-profile** version is worth flagging as the genuinely interesting target. The
public panel datasets (Davis, Metz, KIBA, Anastassiadis) measure one compound against many
kinases, which is exactly the shape of the question a medicinal chemist asks. It is also the
shape where a model can say something a lookup table cannot.

---

## Decision 6 — How it is evaluated

**This is the decision that determines whether the project teaches you anything.** It gets its
own file: [08-evaluation-and-leakage.md](08-evaluation-and-leakage.md).

The short version, because it should colour every decision above: on published kinase binding
data, correlation ρ drops from about **0.72 under a random split, to 0.60 under a scaffold split,
to ≤0.5 when the test set is genuinely held out by target**. Those three numbers describe the
same model. Only the third is a prediction.

And a result worth keeping in front of you: a reported concordance index of **0.763 on
real SMILES versus 0.768 on deliberately junk SMILES**. The model was not reading the
molecule at all. It was reading which target the row came from.

---

## The design, assembled

```
UniProt / PDB ──→ KLIFS 85-residue aligned pocket
                       + gatekeeper identity
                       + DFG state, αC state  ───┐
                                                  ├──→  model  ──→  pKd
ChEMBL / BindingDB ──→ compound SMILES ──→ ECFP4 ─┘                   │
        │                                                             │
        └──→ affinity labels (one assay type, deduplicated,            │
             censored values kept and marked) ──────────────────────→ loss
                                                      
evaluation: cold-target + cold-drug splits,
            similarity-thresholded,
            baseline-vs-model on identical splits
```

Everything on the left of that diagram is a download. The model is the small part. The
evaluation is the part that decides whether any of it is real.

## What this design deliberately leaves out

- **Kinetics.** Residence time (k_off) predicts covalent and slow-binding inhibitor behaviour
  better than affinity does, and essentially no public dataset supports modelling it. Named
  because it is a real gap, not because you should attempt it.
- **Mutant kinases.** Almost all training data is wild type. Predicting T315I or T790M
  behaviour is extrapolation, and the clinical table in
  [04-cancer-kinase-table.md](04-cancer-kinase-table.md) is the only labelled set you have.
- **Cellular potency.** Binding ≠ cell kill. Permeability, efflux, intracellular ATP and
  pathway redundancy all intervene.
- **Anything generative.** Designing molecules is a different problem and needs this one solved
  first.

Next: [08-evaluation-and-leakage.md](08-evaluation-and-leakage.md).
