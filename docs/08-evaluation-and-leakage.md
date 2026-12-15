# 8. Evaluation, and the ways it goes wrong

If you read one file in this repo, read this one. The modelling in
[07-prediction-pipeline.md](07-prediction-pipeline.md) is a weekend. Getting the evaluation
right is the actual skill, and it is the thing that distinguishes someone who has done this
work from someone who has read about it.

The claim of this file: **most published performance numbers in binding prediction measure the
split, not the model.**

## In plain words

A *split* is how you divide your data into the part the model learns from and the part you
test it on. In most machine-learning work you split at random and nobody argues about it.
Here, splitting at random gives a number two or three times better than the truth, because
the same kinase appears on both sides of the split and the model learns the kinase rather
than the chemistry. *Leakage* is the general name for that: the test set quietly containing
the answer.

The scores quoted below:

- **Correlation ρ** — how well the predicted ranking matches the measured one, from 0 (no
  relationship) to 1 (perfect). Also written as Spearman (rank-based) or Pearson (value-based).
- **Concordance index (CI)** — pick two pairs at random; how often does the model put them in
  the right order. 0.5 is coin-flipping, 1.0 is perfect.
- **RMSE** — the typical size of the error, in the same units as the label, so in log units.
  Lower is better, and unlike the correlations it has a floor set by the experiments
  themselves, which the "noise floor" section below explains.
- **Scaffold** (Bemis-Murcko) — a molecule's core skeleton with its decorations stripped off.
  Splitting by scaffold means the test molecules are structurally unlike the training ones.
- **Decoy** — a molecule assumed not to bind, used as a negative example because nobody
  publishes real non-binders.

---

## The number that should reset your expectations

The same model, evaluated three ways on kinase binding data:

| Split | Correlation ρ |
|---|---|
| Random | **~0.72** |
| Scaffold | **~0.60** |
| Genuinely held-out target | **≤0.5** |

Nothing about the model changed. Only the question changed — and only the third question is
the one you would ask in practice ("here is a kinase we have no data for; what binds it?").

And the result that explains why:

> A deep binding-affinity model scored concordance index **0.763 on real SMILES and 0.768 on
> deliberately scrambled, chemically meaningless SMILES.**

It scored *better* on junk. The model was not reading the molecule. It was memorising which
target each row came from, and the target identity alone carries enough signal — because
affinities cluster by target — to produce a respectable-looking metric.

> **Engineering analogue.** A test suite that passes with the implementation deleted. The
> suite was asserting on fixtures, not behaviour.

---

## The split types, and what each actually asks

| Split | Question it answers | Honest? |
|---|---|---|
| **Random** | "can you interpolate within data you have seen?" | no, for this problem |
| **Scaffold** | "can you generalise to a new chemical series?" | partly |
| **Cold-drug** | "new compound, known target" | yes |
| **Cold-target** | "known compound, new kinase" | yes |
| **Cold-both** | "new compound, new kinase" | yes, and brutal |
| **Time** | "would this have worked when deployed?" | yes, the most realistic |
| **Similarity-thresholded** | random, but with near-duplicates removed across the boundary | yes |

**Use cold-target and cold-drug as the default, and report random alongside only to show the
gap.** The gap itself is the most informative number you will produce.

**Time splits are underrated.** Train on everything published before a cut-off date, test on
what came after. It is exactly the deployment condition, it needs no similarity computation,
and ChEMBL carries the dates. It is also the split that most clearly exposes the fact that
chemistry is non-stationary — new series appear, and a model trained on old ones does not know
about them.

---

## The leakage traps, individually

### AVE bias

AVE (asymmetric validation embedding) is a measure of how far apart the training and test
sets really are in chemical space; a high score means the split only looks hard. Even a
"clean" split can be biased if actives and decoys are differently distributed in
chemical space. A model can separate them by exploiting that distributional difference rather
than by learning binding. The *Asymmetric Validation Embedding* metric quantifies it, and
large published benchmarks turn out to have substantial AVE bias.

### DUD-E decoy bias

DUD-E is a widely used benchmark that pairs actives with property-matched decoys. Models
trained on it have been shown to classify actives from decoys **using the decoys' synthetic
origin**, not the target. A model can get a good DUD-E number while being blind to the
protein entirely.

### LP-PDBBind

The standard PDBbind splits leak. LP-PDBBind re-split the data with leakage controls and
performance dropped substantially. If a paper reports a PDBbind number without saying which
split, the number is not comparable to anything.

### Phylogeny leakage

**The kinase-specific one, and it is the subtlest.** Kinases are an evolutionary family. Two
kinases in the same group (see [01-kinase-biology.md](01-kinase-biology.md)) share pocket
residues because they share ancestry. Holding out a kinase whose close relatives are in the
training set is not a cold-target split — it is a random split wearing a disguise.

**Fix:** split by kinase *group* or by pocket-sequence identity threshold, not by individual
kinase. Hold out whole branches.

### Activity cliffs

Pairs of near-identical molecules with 100× different potency. Similarity-based models get
these systematically wrong, and because such pairs are a minority, overall metrics hide it.
[MoleculeACE](https://github.com/molML/MoleculeACE) evaluates specifically on cliff pairs.
Worth running, because the cliffs are where the chemistry is.

### No true negatives

Nobody publishes non-binding. Your negatives are weak actives, or decoys, or absences.
Precision and recall against fabricated negatives are fabricated numbers.

### Censored values

`>10 µM` dropped → biased toward actives. `>10 µM` set to 10000 → biased regression. Both are
standard practice. Censored-aware loss is correct and rare.

### Duplicates

Same pair, many rows, different values. Deduplicate (median) **before** splitting. Otherwise
the same compound–target pair sits on both sides of the line.

---

## The noise floor

Repeat the same measurement in two labs and you get two different answers. The spread of
those answers is the floor on how accurate any model can be: predict better than the
experiments agree with each other and you are fitting noise, not chemistry. Experimental
affinity data has an estimated standard deviation (σ, the usual symbol for spread) of
**σ ≈ 0.68 log units** across
heterogeneous sources. That is the ceiling: a model with RMSE near 0.7 log units is as good as
the data permits, and anything materially below that on a held-out set should be assumed to be
leakage until proved otherwise.

**A reported RMSE of 0.4 log units is not a better model. It is a leak.** Treating the noise
floor as a hypothesis test — "is this number too good to be true?" — catches more problems than
any amount of inspecting the architecture.

---

## Baselines that must be beaten

Before believing any model result, check it against these. Each is a few lines and each has
embarrassed a published method:

| Baseline | Why it matters |
|---|---|
| **Predict the target's mean affinity** | targets differ; this alone scores respectably |
| **Predict the compound's mean affinity** | promiscuous compounds exist |
| **Nearest neighbour by ECFP similarity** | hard to beat; often the de facto state of the art |
| **ECFP + gradient boosting** | the baseline most papers don't run |
| **Scrambled input** | if it still works, the model isn't reading the input |

**Run the scrambled-input check every time.** It is the single cheapest diagnostic in this
field, and it is how the 0.763-vs-0.768 result was found.

---

## The minimum viable honest evaluation

Entirely runnable on a laptop, no GPU:

1. Download ChEMBL kinase bioactivities. Filter to one assay type (Kd, or IC50 with the ATP
   concentration recorded). Deduplicate by median. Keep censored values, marked — a *censored*
value is one where the experiment only established a bound, like `>10 µM`, meaning the drug
did not work up to the highest dose tried. Treating that as "the answer is 10" is wrong, and
throwing it away loses the information that it is weak.
2. Fetch KLIFS pockets and conformational labels for the kinases involved.
3. Build three splits of the same data: random, cold-target-by-group, and time.
4. Train ECFP + gradient boosting. Train the mean-predictor and nearest-neighbour baselines.
5. Report all of them on all three splits, in one table.
6. Re-run the model on scrambled SMILES.
7. Check the best RMSE against the 0.68 log-unit noise floor.

**Step 5 is the deliverable.** A table of three splits × four methods tells you more about
binding prediction than any single-number result, and it is the artefact that would make a
protein-AI hiring conversation go well — because it shows you know what the numbers mean, which
is rarer than knowing how to train a model.

## Three framings worth keeping

1. **The pocket is a state machine, not a shape.** DFG-in/out and αC-in/out are discrete states
   that determine which inhibitor classes are even possible. Any model treating a kinase as one
   static structure has already discarded the organising variable.
2. **Published numbers are a split artefact.** 0.72 → 0.60 → ≤0.5 is one model, three
   questions. Always ask which question a number answers.
3. **The noise floor is a hypothesis test.** σ ≈ 0.68 log units. Beating it on held-out data
   means you have a leak, not a breakthrough.

Next: [09-experiments.md](09-experiments.md).
