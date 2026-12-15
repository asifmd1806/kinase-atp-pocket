# 5. Reframing the question

Your original framing was:

> We need to evaluate what the proteins are that can easily get bound to this, given the
> target cell, and also the kinase-related ATP docking. We need the prediction of which sort
> of protein gets bound to this kinase to not get this ATP docked to that kinase, which will
> help us with cancer detection.

Two parts of that need correcting before they shape the code. Both corrections open up more
interesting problems than they close.

## In plain words

The short version of this file: the things that plug a kinase's ATP hole are **small
molecules**, not proteins, because a protein is far too big to reach into it. Proteins can
switch a kinase off, but they do it by grabbing a different part of the kinase. And
everything in doc 04 is **treatment**, not detection; detection already exists and is done
by reading DNA.

Units and words used below:

- **Da (dalton)** — the unit of molecular weight, roughly the weight of one hydrogen atom.
  A **kDa** is a thousand of them. ATP is 507 Da; a protein is tens of thousands.
- **Monobody, nanobody, antibody** — engineered or natural proteins that stick to a chosen
  target. They differ in size and how they are made, and all three are proteins, so all
  three are far bigger than a drug.
- **Ectodomain** — the part of a receptor that sticks out of the cell, on the outside. The
  kinase part of a receptor is on the inside, so a drug reaching one cannot reach the other.
- **Epitope** — the particular patch on a protein that an antibody grabs.
- **SH2 domain** — a separate module on the same protein chain as the kinase, which binds
  phosphorylated tyrosines. ABL1 has one, and it helps hold the kinase in its active shape.
- **Pseudosubstrate** — a decoy that looks exactly like what the kinase wants to
  phosphorylate, but with the phosphorylatable residue swapped for one that cannot be
  phosphorylated. It sits in the slot and nothing happens.
- **Genotype** — what the DNA says. Distinct from how active the protein actually is, and
  that gap is the whole of tier 3 below.
- **IHC (immunohistochemistry)** — staining a slice of tumour with an antibody to see
  whether a protein is present. A lab technique, not a prediction.

---

## Correction 1: the things that block the ATP pocket are small molecules, not proteins

**Every approved drug that competes with ATP in a kinase pocket is a small molecule.**

The reason is physical, not historical. The ATP pocket is a **cleft between two lobes**,
roughly 500–700 Å³ — see [02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md). ATP itself is
507 Da. A typical kinase inhibitor is 300–600 Da. The smallest useful antibody fragment
(a nanobody) is **~12–15 kDa**; a monobody is ~10 kDa; a full IgG is ~150 kDa. A protein
cannot reach into that cleft, because its binding surface is a *face*, not a *finger*.

| | Mass | Binds | Can enter the ATP cleft? |
|---|---|---|---|
| ATP | 507 Da | the cleft | — (it is the native ligand) |
| Imatinib | 494 Da | the cleft + back pocket | yes |
| Monobody | ~10 kDa | a surface patch | no |
| Nanobody | ~12–15 kDa | a surface patch or groove | no |
| IgG antibody | ~150 kDa | an exposed epitope | no |

> **Engineering analogue.** You are trying to jam a keyhole. A key fits. A door does not,
> however well shaped.

**And the antibodies people associate with kinase-driven cancers do not touch the kinase.**
Cetuximab and trastuzumab target EGFR and HER2 — but they bind the **extracellular
ectodomain**, outside the cell. They block ligand binding or receptor dimerisation, which
shuts the kinase off *indirectly*. Both are ~150 kDa; neither crosses the membrane; neither
goes near the ATP site. Calling them "EGFR inhibitors" is true at the pathway level and
false at the pocket level, and the distinction decides what you can model.

### Where protein binders genuinely do apply

This is not "proteins don't matter". It is "proteins bind somewhere else", and that somewhere
else is real, published and in the PDB:

| Binder | Target | Where it binds | What it does |
|---|---|---|---|
| **Monobody AS25 / AS27** | ABL1 SH2 domain | SH2–kinase interface | disrupts the activating SH2–N-lobe interaction |
| **Monobody 7c12 / HA4** | ABL1 SH2 | SH2 phosphotyrosine surface | blocks SH2 engagement |
| **Mirror-image monobodies DAM21 / DAM27** | — | — | built from mirror-image (D-) amino acids, so the body's protein-chewing enzymes do not recognise them and they survive longer |
| **PKI / IP20 pseudosubstrate** | PKA substrate groove | the **substrate** groove, not the ATP site | occupies where the peptide would sit, with **Ala replacing the phosphorylatable residue** |

Two things are worth taking from that table.

**First, the pseudosubstrate is the clean mental model for a protein that competes with
catalysis.** PKI is a natural peptide that sits in the substrate groove with an alanine where
a serine should be. It is a perfect substrate that cannot be phosphorylated — a competitive
inhibitor by *mimicry*. It blocks the peptide site, not the nucleotide site. If you want
"a protein that prevents the kinase from working", that is the shape of the real answer.

**Second, monobodies work on regulatory interfaces, not the catalytic cleft.** Blocking the
ABL1 SH2–kinase interface removes an activating interaction. The kinase still binds ATP; it
is just no longer held in the active arrangement. Allostery, not occlusion — it is holding
a switch rather than plugging a hole.

⚠️ A nanobody called **"NbL"** is sometimes cited in this context. It could not be verified
and appears not to exist. Do not repeat it.

### So what should the project actually predict?

Three honest versions of your question, in increasing order of how feasible they are:

1. **Which small molecules bind which kinase pockets, and how tightly.** This is the
   well-posed version. The data exists (ChEMBL, BindingDB, PDB), the task is standard
   (binding-affinity regression or active/inactive classification), and the failure modes are
   documented. See [07-prediction-pipeline.md](07-prediction-pipeline.md).
2. **Which protein–protein interfaces on a kinase, if blocked, would shut it down.** Harder,
   much less labelled data, but structurally tractable and genuinely under-explored.
3. **Which engineered protein binds a given kinase surface.** This is protein design, not
   docking, and it is a different field with different tools.

Your instinct to think about proteins is not wrong — it is aimed one domain to the left of
the ATP pocket. (And given you want to end up in protein AI, version 2 or 3 is closer to
where you want to be. Version 1 is where you should start, because it teaches you the
evaluation discipline that versions 2 and 3 assume.)

---

## Correction 2: this is treatment, not detection

Kinase inhibitors are drugs. They are given to shrink tumours. Almost none of this is
diagnostic. But "detection" is not entirely absent either — it is present in a weaker form
than the framing implies, and it is worth being precise about the three tiers.

### Tier 1 — treatment (where essentially all of this sits)

The whole of [04-cancer-kinase-table.md](04-cancer-kinase-table.md) is treatment. Approved
drugs, approved indications, measured response rates.

### Tier 2 — companion diagnostics, which test the *genotype*, not the kinase activity

This is the part that genuinely is detection, and it is real and FDA-approved. But note
carefully what is being measured:

| Test | Measures | Decides |
|---|---|---|
| cobas EGFR Mutation Test v2 | EGFR exon 19 del / L858R / T790M **in DNA** | erlotinib, osimertinib |
| LeukoStrat CDx FLT3 Mutation Assay | **FLT3-ITD in DNA** | quizartinib, midostaurin |
| Ventana ALK (D5F3) CDx | ALK **protein expression** by IHC | ALK inhibitors |
| THxID-BRAF, cobas 4800 BRAF V600 | **BRAF V600E in DNA** | dabrafenib, vemurafenib |

These are **sequencing and immunohistochemistry**, not binding prediction. The question they
answer is "does this tumour carry the mutation", not "what binds this pocket". A binding
model contributes nothing to them. The detection already works, and it works by reading DNA.

### Tier 3 — kinase activity profiling, which is research-grade only

There is a real research literature on measuring **kinase activity** (rather than genotype) as
a biomarker — a *biomarker* being anything measurable in a patient that tells you what to do.
The techniques: peptide-array kinome profiling (give a tumour extract a chip covered in
candidate substrate peptides and see which get phosphorylated), phosphoproteomics (use mass
spectrometry to find which proteins in the sample carry phosphates), and kinase activity
signatures inferred from that phosphosite data. The idea is that two tumours with the same mutation can have
different pathway activity, and activity predicts response better than genotype.

**This is where your framing could be made real** — but it is early, it is not clinically
validated, and the measurement is mass spectrometry or peptide arrays, not docking.

### The one honest bridge between binding prediction and detection

If you model *which compounds bind which kinases*, you are implicitly modelling **selectivity
profiles**. Selectivity profiles are what make a chemical probe useful, and chemical probes
are what activity-profiling assays are built from. So a good binding model is an input to
tool-compound design, and tool compounds are an input to activity profiling, and activity
profiling is the research-grade detection story.

That is three hops. It is a real chain, and it is worth saying out loud rather than
pretending the link is direct.

---

## What to say instead

If you want one sentence to replace the original framing:

> **Predict which small molecules bind which kinase ATP pockets and how tightly, using public
> structural and bioactivity data — because that is the well-posed version of the question,
> the data exists, and the known failure modes are what make it a real learning project.**

And keep the two corrected facts nearby:

- Pocket blockers are small molecules; protein binders work on **regulatory interfaces and
  substrate grooves** (monobodies, pseudosubstrates), which is a separate and genuinely
  interesting problem.
- This line of work is **treatment**; detection is done by sequencing DNA, and kinase-activity
  profiling is a research-only third tier.

Next: [06-data-sources.md](06-data-sources.md).
