# Glossary

Terms in this repo, in plain words. Biology terms first, then data and modelling.

## The pocket and the protein

**Activation loop** — the stretch from the DFG motif to the APE motif. Extended and
phosphorylated in the active state; folded into the pocket when inactive.

**Allosteric** — binding somewhere other than the active site and changing activity from there.

**αC helix** — a helix in the N-lobe carrying the glutamate that pairs with the β3 lysine. Its
in/out position is one of the two conformational switches.

**ATP pocket** — the cleft between the N- and C-lobes where ATP binds. ~500–700 Å³. The target
of almost every kinase drug.

**β3 lysine** — the lysine of the VAIK motif. Positions ATP's phosphates; forms a salt bridge
with the αC glutamate when the kinase is active.

**Bilobal fold** — the kinase catalytic domain's architecture: a small β-sheet N-lobe and a
helical C-lobe, with the ATP cleft between them.

**Catalytic spine (C-spine)** — a stack of hydrophobic residues spanning both lobes. **ATP's
adenine ring completes it** — the substrate is structurally part of the assembled enzyme.

**DFG motif** — Asp-Phe-Gly at the start of the activation loop. **DFG-in** = active-competent;
**DFG-out** = the phenylalanine has swung into the ATP site and opened the back pocket, which is
what type II inhibitors bind.

**Gatekeeper** — the residue controlling access from the ATP site to the hydrophobic back
pocket. Met in ~40% of kinases, Leu ~18%, Phe ~16%, Thr ~15%. Mutation to a bulkier residue
(T315I, T790M, T670, F691L) is the commonest resistance mechanism.

**Glycine-rich loop (P-loop)** — GxGxxG, folds over ATP's phosphates.

**Hinge** — the linker between the lobes. Its **backbone** atoms hydrogen-bond to ATP's adenine,
and to nearly every ATP-competitive inhibitor. Because the bonds are to backbone rather than
side chains, they are nearly identical across the kinome — which is why selectivity is hard.

**HRD motif** — His-Arg-Asp; the aspartate is the catalytic base.

**Kinase** — an enzyme that transfers a phosphate from ATP to a substrate.

**Kinome** — the full set of kinases in an organism. ~518 human protein kinases by the classical
count, ~535 by more recent ones, with ~50–56 pseudokinases.

**Myristoyl pocket** — a site in ABL1's C-lobe that normally receives the protein's own
myristoylated N-terminus, autoinhibiting it. BCR-ABL deletes that N-terminus; **asciminib** binds
the empty pocket and restores the brake.

**N-lobe / C-lobe** — the two halves of the kinase domain.

**Phosphorylation** — adding a phosphate group. Changes charge, often changes conformation, and
often creates or destroys a binding site. In humans, ~86% on serine, ~12% threonine, ~2%
tyrosine.

**Pseudokinase** — a kinase-fold protein that has lost catalytic residues. Often still
functional as a scaffold or allosteric regulator.

**Pseudosubstrate** — a protein or peptide that occupies the **substrate** groove and cannot be
phosphorylated, usually because an alanine replaces the target residue. PKI/IP20 is the
canonical example.

**Regulatory spine (R-spine)** — four residues (HRD histidine, DFG phenylalanine, an αC residue,
a β4 residue) that align only in the active state. Assembled R-spine = active kinase.

**Solvent front** — the pocket's opening to solvent. Mutations here (ALK G1202R, RET G810) cause
resistance to drugs that extend out through it.

## Inhibitors

**Type I** — binds the ATP site of the active conformation. Most approved kinase drugs.
⚠️ Type I does not strictly mean DFG-in; the definitions are contested.

**Type I½** — ATP site plus part of the back pocket, with DFG-in. Vemurafenib, dabrafenib.

**Type II** — spans the ATP site and the back pocket, requires **DFG-out**. Imatinib, nilotinib,
ponatinib.

**Type III** — binds an allosteric pocket adjacent to the ATP site, not the ATP site itself.
Trametinib; EAI045.

**Type IV** — binds a site remote from the ATP pocket. Asciminib, though sources disagree on
whether to call it type IV or a separate "STAMP" class.

**Type V** — bivalent, spanning two sites. ⚠️ Not used much in the primary literature; no
approved example.

**Covalent inhibitor** — forms a bond with a residue, usually a cysteine. Osimertinib (C797),
ibrutinib (C481), afatinib. Converts affinity into **time**: what matters is residence time, not
Kd.

**Residence time** — how long a drug stays bound (1/k_off). For covalent and slow-binding
inhibitors it predicts behaviour better than affinity, and it is not inferable from IC50.

**Chemical probe** — a selective tool compound used to interrogate a target, not to treat
anyone.

**Companion diagnostic** — an approved test that decides whether a patient gets a particular
drug. For kinases these read DNA (mutation) or protein expression, **not** kinase activity.

## Measurements

**Kd** — dissociation constant. Lower = tighter.

**Ki** — inhibition constant.

**IC50** — concentration giving 50% inhibition. **For ATP-competitive inhibitors this depends
on the assay's ATP concentration**, so IC50s from different labs are not comparable.

**EC50** — concentration giving 50% of maximal effect in cells.

**Cheng–Prusoff** — the correction relating IC50 to Ki given the substrate concentration and Km:
`Ki = IC50 / (1 + [ATP]/Km)`.

**Km** — substrate concentration at half-maximal rate. Kinase Km for ATP is typically
10–100 µM; intracellular ATP is 1–10 mM.

**pKd / pKi / pIC50** — the negative log10. pKd 9 = 1 nM.

**Censored value** — a measurement reported as a bound (`>10 µM`), meaning the experiment
stopped rather than that the value is 10 µM.

**Noise floor** — the irreducible experimental variance. For heterogeneous affinity data,
σ ≈ 0.68 log units. Beating it on held-out data means leakage.

## Data and modelling

**AVE bias** — Asymmetric Validation Embedding: a measure of how much a split lets a model
succeed by exploiting the distributional difference between actives and decoys.

**Activity cliff** — two near-identical molecules with very different potency. Where
similarity-based models fail, and where the chemistry is.

**ChEMBL** — curated bioactivity database. CC BY-SA 3.0 (share-alike, viral).

**BindingDB** — measured binding affinities, strong kinase coverage. Mixed CC BY 4.0 / CC BY-SA.

**KLIFS** — Kinase–Ligand Interaction Fingerprints and Structures. Aligns every kinase structure
to a fixed **85-residue** pocket schema and labels its conformation, which makes kinases
comparable as fixed-length vectors.

**Kincore** — classifies kinase conformations by backbone dihedrals (BLAminus = active,
BLBplus = Src-like inactive, BBAminus = DFG-out type-II-compatible).

**Cold-target / cold-drug split** — test set contains kinases (or compounds) absent from
training. The honest evaluation.

**Scaffold split** — split by chemical core so test compounds are from unseen series.

**Phylogeny leakage** — holding out a kinase whose close relatives remain in training. A random
split in disguise; the kinase-specific leakage trap.

**ECFP / Morgan fingerprint** — a circular molecular fingerprint. The baseline that is hard to
beat.

**Docking** — searching for a ligand's pose in a pocket and scoring it. Reasonable at poses,
poor at affinity.

**Co-folding** — predicting protein and ligand structure together (AlphaFold3, Boltz-2).
AlphaFold3's weights are restricted; Boltz-2 is MIT.

**PoseBusters** — checks whether a predicted pose is physically possible. A large share of
deep-learning docking poses are not.

**Monobody** — a small engineered binding protein (~10 kDa) built on a fibronectin scaffold.
Binds surfaces, not the ATP cleft.

**Nanobody** — a single-domain antibody fragment (~12–15 kDa). Also binds surfaces.

**Ectodomain** — the extracellular part of a receptor. What cetuximab and trastuzumab bind —
outside the cell, nowhere near the kinase domain.
