# 9. Open questions and experiments to run

Ranked by what they teach per unit of effort. The first three are the ones worth doing; the
rest are there so the ladder is visible.

Nothing here needs a GPU until experiment 6.

## In plain words

Each entry below is one question you could answer in a few days, with what to do, what you
need, and what you would learn. They are in order: the first one teaches the lesson the
whole repo is about, and each later one assumes you have done the earlier ones.

What the six are asking, in one line each:

1. **Split gap** — how much of this field's reported accuracy is an artefact of how the
   data was divided. Start here; it needs only a laptop.
2. **Conformational state** — can you tell which shape a kinase is in from the drug bound
   to it, which would mean the shape is learnable rather than something you must look up.
3. **Resistance** — does a model trained on normal kinases predict which mutations break
   which drugs, or has it only memorised the drugs it was shown.
4. **Selectivity profiles** — predicting the whole row (one drug against many kinases)
   instead of one number at a time.
5. **Docking** — how good the free, physics-based tools are as a baseline, and whether the
   3D poses they produce are even chemically possible.
6. **Co-folding** — whether the newest structure-prediction models help, and this is the
   one that needs a GPU.

A word that recurs: **wild type** means the normal, unmutated version of a protein. It is
what "the kinase" means unless a mutation is named.

---

## 1. The split-gap table *(start here)*

**Question.** How much of published binding-prediction performance is the split?

**Do.** Take ChEMBL kinase bioactivities, one assay type, deduplicated. Build three splits of
the same data: random, cold-target-by-kinase-group, and time (train pre-2018, test post-2018).
Train ECFP4 + gradient boosting. Also run three baselines: target-mean, compound-mean, and
nearest neighbour by fingerprint similarity. Report every method on every split in one table.
Then re-run the best model on scrambled SMILES.

**Needs.** ChEMBL download, RDKit, scikit-learn. A laptop. A day or two, most of it on the data
rather than the model.

**Already written.** [notebook 3](../notebooks/03-featurisation-and-evaluation.ipynb) does all of
this — five splits, five methods, the scrambled control and the noise-floor check — and
[notebook 2](../notebooks/02-data-and-models.ipynb) does the filtered download. Run it
first on the synthetic data from that notebook's section 5 to see the machinery work
(`results/demo-split-gap.md` is a committed example, showing ρ 0.763 → 0.174), then point it
at a real ChEMBL pull. The remaining work is the data curation, which is where it always is.

**Teaches.** Everything in [08-evaluation-and-leakage.md](08-evaluation-and-leakage.md), by
reproducing it rather than reading it. You should expect to see the gap yourself — roughly
0.72 → 0.60 → ≤0.5 — and to find at least one baseline that embarrasses the model on at least
one split.

**Why first.** It is the only experiment whose result is useful regardless of outcome, and it
builds the harness every later experiment runs in. It is also the one that would make the
strongest impression in a protein-AI interview, because the finding is a methodological one.

---

## 2. Does conformational state predict inhibitor class?

**Question.** Given a kinase–inhibitor complex, can the DFG/αC state be predicted from the
ligand alone — and does supplying the state improve affinity prediction?

**Do.** Pull all kinase–ligand complexes from KLIFS with their conformational labels. Two
tasks: (a) classify DFG-in vs DFG-out from ligand features only; (b) add the conformational
label as a feature to the experiment-1 model and measure the change.

**Needs.** KLIFS API, RDKit, scikit-learn. A couple of days.
[notebook 1](../notebooks/01-pocket-and-structures.ipynb) already pulls the structures with their
`DFG` and `aC_helix` labels and prints the conformational breakdown, and
[notebook 3](../notebooks/03-featurisation-and-evaluation.ipynb) already encodes the gatekeeper and DFG
positions explicitly, so (b) is a flag on an existing run.

**Teaches.** Whether the state machine in
[02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md) is learnable from chemistry. Type II
inhibitors have a recognisable pharmacophore — heterocyclic head, linker crossing the
gatekeeper, hydrophobic tail in the back pocket — so (a) should work, and if it doesn't, that
is informative about your features. (b) is the question of whether structural knowledge beats
raw data volume at this scale.

**Why this one.** It is the experiment where kinase biology actually enters the model, rather
than kinases being an arbitrary protein family. It is also small enough to finish.

---

## 3. Can resistance mutations be predicted, or only memorised?

**Question.** Does a model trained on wild-type kinase affinity data predict the clinical
resistance table in [04-cancer-kinase-table.md](04-cancer-kinase-table.md)?

**Do.** Take the ten-kinase table as a labelled set: (kinase, mutation, drug, resistant or not).
Represent the mutant by substituting the residue in the KLIFS pocket. Ask the
experiment-1 model to score each drug against wild type and mutant. Check whether the predicted
affinity *drop* matches the clinical label.

**Needs.** Experiment 1's model plus the curated table. A day.

**Teaches.** Almost certainly that it fails — training data is overwhelmingly wild type, so this
is extrapolation. **The interesting part is the failure pattern.** Does it get T790M wrong in
the right direction? (It should: gefitinib binds T790M EGFR *tighter* in absolute terms, and
resistance comes from the ATP affinity shift, not from the drug losing grip. See the kinetics
table in [02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md).) Does it get the gatekeeper cases
right and the allosteric ones wrong? That diagnostic is more valuable than a good score.

**And the cases it cannot possibly get:** CDK4/6 (resistance is RB1 loss, not a pocket
mutation), BRAF (MAPK reactivation), JAK2 (non-genetic persistence via JAK1/TYK2
heterodimerisation). Three of ten resistance mechanisms are invisible to any
structure-based model, which is itself the lesson.

---

## 4. Selectivity profiles rather than single affinities

**Question.** Can the shape of a compound's kinome-wide selectivity profile be predicted?

**Do.** Use a public panel dataset (Davis, Metz, KIBA, Anastassiadis — one compound against many
kinases). Predict the whole vector rather than individual entries. Evaluate on held-out
compounds, and ask whether the model gets the *pattern* right even where individual values are
off.

**Needs.** Panel data, a multi-output model. A week.

**Teaches.** This is the question a medicinal chemist actually asks, and it is where a model can
beat a lookup table. It is also where phylogeny leakage bites hardest — related kinases have
correlated entries, so a model can predict the profile by predicting the family.

---

## 5. Docking as a baseline, with pose validity checked

**Question.** How well does free physics-based docking rank kinase inhibitors, and are the poses
physically valid?

**Do.** Take a set of kinase structures with known co-crystallised ligands. Re-dock with Vina.
Measure pose RMSD against the crystal pose, and rank-correlate docking score with measured
affinity. **Run PoseBusters on every pose.**

**Needs.** Vina, PDB structures, PoseBusters. A few days, mostly on structure preparation,
which is tedious and where most of the real learning is.

**Teaches.** What docking is and is not good at — decent at reproducing known poses, poor at
predicting affinity. And it gives experiment 1 a physics-based baseline to sit beside, which
makes both results more meaningful.

---

## 6. Co-folding with Boltz-2

**Question.** Does a co-folding model predict kinase–ligand complexes well enough to be useful,
and does it respect conformational state?

**Do.** Run Boltz-2 (MIT-licensed; AlphaFold3's weights are restricted) on kinase–ligand pairs
with known structures. Check pose accuracy. **Then specifically test whether it predicts
DFG-out for type II complexes** or collapses everything to DFG-in.

**Needs.** A GPU. Boltz-2. A week or more.

**Teaches.** Whether the PDB's bias toward active conformations propagates into co-folding
predictions. The hypothesis — that it does — is worth testing because it determines whether
co-folding is usable for type II work at all.

**Why last.** It is the only item needing real compute, and the earlier experiments tell you
what to look for.

---

## Open questions nobody has settled

Worth knowing these are open, so you don't mistake them for solved:

- **Is structure actually necessary?** Sequence-only models are competitive with
  structure-based ones on kinase affinity. Nobody has cleanly shown structure helps once
  leakage is controlled.
- **Why is ECFP so hard to beat?** Twenty years on, fingerprints plus a tree ensemble remain a
  strong baseline. The honest possibilities are that the data is too small for representation
  learning, or that the labels are too noisy for finer features to matter.
- **Can mutant behaviour be predicted at all** without mutant training data?
- **Does residence time matter more than affinity** for covalent and slow-binding inhibitors?
  Probably yes — see the reversible-covalent residence times in
  [03-inhibitor-classes.md](03-inhibitor-classes.md), which range from minutes to seven days and
  are not predicted by IC50. There is no dataset to test it on.
- **Is conformational state learnable from sequence alone,** without a structure?
- **How much does the ATP-concentration problem** (see [06-data-sources.md](06-data-sources.md))
  actually cost in model performance? Nobody has quantified it cleanly.

## And for the protein side

If the protein-binder thread from
[05-reframing-the-question.md](05-reframing-the-question.md) is where you want to end up:
the monobody and pseudosubstrate literature is small, the structures are in the PDB, and the
question "which kinase surfaces are blockable by a protein" has far less work on it than the
ATP pocket does. That is an advantage, not a gap — but do experiment 1 first, because the
evaluation discipline is the transferable part.

---

Back to [README.md](../README.md), or the [glossary](GLOSSARY.md).
