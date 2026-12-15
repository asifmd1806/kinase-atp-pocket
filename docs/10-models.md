# 10. The models

What each model takes, what it returns, who may use it, and what it costs to
run. Checked **2026-12-14**; versions and licences move, so re-read the licence
attached to the artefact you download on the day you download it.

Licence is listed before accuracy on purpose. A model you cannot legally use is
not a model you can build on, and in this field the code licence and the
*weights* licence are routinely different.

## In plain words

The models here do four different jobs, and the names give no hint which, so this is the
map:

- **Folding** — given a protein's sequence of amino acids, predict the 3D shape it folds
  into. AlphaFold 2 and ColabFold.
- **Co-folding** — the same, but with a drug molecule included, so you get the protein's
  shape *and* where the drug sits, predicted together. AlphaFold 3, Boltz-2, Chai-1,
  OpenFold3, Protenix. This is the newer idea and the active research front.
- **Docking** — take a 3D protein you already have and search for where a molecule fits
  in it. Vina, smina, gnina, DiffDock. Older, far cheaper, and physics-based rather than
  learned, except gnina and DiffDock which mix the two.
- **Embedding** — turn a protein sequence into a vector you can feed to your own model,
  without predicting any structure. ESM-2 and ESM-3.

Plus one tool that checks the others: **PoseBusters** looks at a predicted pose and asks
whether the molecule is even chemically possible, which a surprising number are not.

Two terms in the table: **weights** are the trained numbers that make a model work, as
opposed to the **code** that runs them. They are licensed separately, and several models
here have open code and closed weights, which means you can read them and not use them.
A **checkpoint** is one saved set of weights.

The hardware column is the thing to read first if you plan to run anything. "A100/H100
80 GB" means a data-centre GPU you would rent by the hour. "CPU only" or "CPU fine" means
your laptop is enough — which is true of all the docking tools and the small ESM-2
models, and is why the [notebooks](../notebooks/) need no GPU at all.

---

A few more terms that the sections below assume:

- **MSA (multiple sequence alignment)** — the same protein from hundreds of other species,
  lined up. Which positions never change across species tells a folding model which parts
  matter, and building it is often the slow part of a prediction.
- **pLDDT, PAE** — the model's own confidence in what it predicted: pLDDT per residue,
  PAE for how sure it is about the relative position of two parts. High confidence is not
  the same as correct, but low confidence is reliably a warning.
- **kcal/mol** — the energy unit binding strengths are quoted in. More negative is tighter.
  A factor of ten in concentration is about 1.4 kcal/mol, so an error of 1.5 kcal/mol is
  roughly a tenfold error in predicted potency.
- **FEP (free energy perturbation)** — the slow, physics-based gold standard for predicting
  how much tighter one molecule binds than another. New models are measured against it.
- **Diffusion model** — the same family of model as image generators, applied to atom
  coordinates: start from noise and denoise into a structure.
- **Virtual screening** — scoring a large library of molecules computationally to pick a
  few worth testing in a lab.

## Summary

| Model | Does | Code | Weights | Hardware |
|---|---|---|---|---|
| **AlphaFold 3** v3.0.4 | co-folding | **Apache 2.0** | **request-only, non-commercial, no redistribution** | A100/H100 80 GB |
| **Boltz-2** v2.2.1 | co-folding **+ affinity** | **MIT** | **MIT** | GPU (CPU much slower) |
| **Chai-1** v0.6.1 | co-folding | Apache 2.0 | Apache 2.0 | A100/H100 80 GB, L40S 48 GB |
| **OpenFold3** v0.5.1 / **OpenBind-0** | co-folding | Apache 2.0 | Apache 2.0 | GPU, figure unpublished |
| **Protenix-v2** | co-folding | Apache 2.0 ⚠️ **contradicted** | ⚠️ "proprietary and confidential" | GPU |
| **ColabFold** v1.6.3 (AF2) | folding | MIT | AF2 weights, terms unchecked | free Colab GPU |
| **AutoDock Vina** 1.2.7 | docking | Apache 2.0 | n/a (no learned weights) | **CPU only** |
| **smina** | docking, scoring dev | GPLv2 | n/a | CPU only |
| **gnina** v1.3.3 | docking + CNN rescoring | Apache 2.0 / GPL 2.0 | included | GPU optional |
| **DiffDock-L** | diffusion docking | MIT | MIT | GPU preferred |
| **PoseBusters** 0.6.5 | **pose validity checking** | MIT ⚠️ (PyPI says BSD) | n/a | CPU, trivial |
| **ESM-2** | protein embeddings | MIT | MIT (per HF card) | **8M–35M run on CPU** |
| **ESM-3 / ESMC** | protein embeddings | ⚠️ **contested** — see below | ⚠️ contested | GPU |
| **DeepPurpose** | sequence DTA baseline | BSD-3 | pretrained DAVIS/KIBA checkpoints | CPU fine |
| **KDeep** | 3D-CNN affinity | **closed, hosted** | not distributed | vendor platform |

The [notebooks](../notebooks/) deliberately use none of these. The
baselines there — fingerprints and gradient boosting — are what any of these
models has to beat, and they run on a laptop.

---

## Co-folding: predicting the complex

### AlphaFold 3 — the one with the licence problem

- **Input:** a JSON job file (`fold_input.json`) with `name`, `sequences`,
  `modelSeeds`, `dialect`, `version`. A CPU-side MSA and template search runs
  first.
- **Returns:** mmCIF structures plus confidence JSON. **No binding affinity.**
- **Code: Apache 2.0.** This changed in v3.0.3 — it used to be CC BY-NC-SA.
  Anything you read saying the code is non-commercial is stale.
- **Weights: still restricted, and relicensing the code did not change this.**
  Request-only via a Google form; non-commercial use by non-commercial
  organisations only, explicitly excluding research on behalf of commercial
  organisations; **no redistribution**; **no distillation** — output may not be
  used to train a similar structure-prediction model. Google may revoke access.
  Commercial use routes through Gemini Enterprise on Google Cloud.
  ([weights terms](https://github.com/google-deepmind/alphafold3/blob/main/WEIGHTS_TERMS_OF_USE.md))
- **Hardware:** 1× A100 80 GB or H100 80 GB officially. 5,120 tokens fits one
  80 GB card. Inference, compile excluded: 1,024 tokens → 62 s (A100) / 34 s
  (H100); 5,120 tokens → 2,547 s / 1,416 s. The data pipeline is CPU-only and
  wants 64 GB RAM and a fast SSD. v3.0.4 added CPU-only and Apple Silicon
  execution, slowly.
- **Free hosted version: yes, with a catch that matters here.** AlphaFold Server
  is free for non-commercial research — roughly 30 jobs/day, 5,000 tokens/job,
  a fixed allow-list of ligands, no custom MSAs or templates. **Its output
  "cannot be used in docking or screening tools."** So it cannot be the first
  stage of the pipeline in [07-prediction-pipeline.md](07-prediction-pipeline.md).

⚠️ The v3.0.4 release page prints no year. 2026 is inferred from its JAX and
Blackwell changes, not stated.

### Boltz-2 — the one to actually build on

**MIT for code *and* weights**, academic and commercial, and it is the only
model in this table that predicts **affinity as well as structure**. For an
ATP-pocket project that combination makes it the default.

- **Input:** YAML. `sequences` entries typed `protein|dna|rna|ligand`; a ligand
  takes `smiles` **or** `ccd`, not both. Proteins need an MSA unless you pass
  `--use_msa_server`. Optional `constraints` (bond / **pocket** / **contact**),
  `templates`, and `properties: affinity`.
- **Returns:** ranked mmCIF models, confidence JSON (pTM, ipTM, ligand_ipTM,
  pLDDT, PAE/PDE matrices), and `affinity_[input].json` holding:
  - **`affinity_pred_value`** — **log10(IC50) with IC50 in µM.** Lower is
    stronger. −3 ≈ 1 nM, +2 ≈ 100 µM. **This is the error everyone makes:** it
    is µM-referenced, not molar, and it is not pIC50. The documented conversion
    to a kcal/mol-like scale is `(6 − y) × 1.364`.
  - **`affinity_probability_binary`** — 0–1, P(binder). For hit triage.
  - Constraints: exactly one ligand chain marked `binder`; ≤128 heavy+H atoms,
    with ~56 recommended; protein targets only.
- **Hardware:** GPU strongly preferred, CPU "significantly slower"; cuEquivariance
  kernels on Ampere or newer, `--no_kernels` for older cards. **No official VRAM
  figure is published.** One independent measurement: **~74–77 s per compound**
  on a single GPU in affinity mode.
- **If you want to steer the conformation, you need ≥ v2.2.0** — that release
  "fixes contact and pocket conditioning, which weren't fully working in
  Boltz-2." Earlier versions silently ignore the thing you are relying on.

**How good is the affinity head?** State both sides.

The authors report average **Pearson r = 0.66** on a four-target FEP+ subset —
CDK2, TYK2, JNK1, p38, **all four kinases**, which makes it the most directly
relevant figure here — at claimed ≥1000× FEP's speed, plus strong virtual
screening (enrichment factor 18.4 at the 0.5% threshold). On Recursion's
internal blinded assays, Pearson > 0.55 on only **3 of 8**.

Independent evaluation is consistently less flattering:

- On two **non-kinase** targets, r = 0.24–0.45 against free-energy calculations;
  the correlation between Boltz-2's own affinity value and its own binder
  probability was only **0.21–0.25**; predictions compress into a narrow band
  ("regression to the centre"); and **repeat runs with identical weights differ
  by up to ~1.5 kcal/mol, enough to reorder compounds.** The output is not
  deterministic. Runtime ~74–77 s/compound.
- On the **DAVIS-complete** kinase benchmark, Rp 0.57–0.61 on new-ligand splits,
  but **Rp < 0.3 for all models on same-ligand/different-modification** — i.e.
  it does **not** capture the effect of resistance mutations on affinity. That
  lands directly on experiment 3 in [09-experiments.md](09-experiments.md).
  The same work notes Boltz-2 was beaten by the plain DeepDTA baseline on some
  splits.

**Use it to triage and classify. Do not use it to rank close analogues or to
predict resistance-mutation shifts.**

Also from the same group: **BoltzGen** (announced October 2025), an all-atom
generative *binder design* model, MIT for code, weights, data and training
recipes. Relevant to the protein-binder thread in
[05-reframing-the-question.md](05-reframing-the-question.md), not to the ATP pocket.

### Chai-1

Apache 2.0 for code *and* weights, commercial drug discovery explicitly
permitted. Input is one FASTA with all sequences, ligands as SMILES; optional
MSAs, templates, restraints and covalent bonds. Returns 5 samples by default.
Linux, Python ≥3.10, bf16 CUDA; A100 80 GB / H100 80 GB / L40S 48 GB
recommended. **Does not predict affinity** — do not list it as an affinity model.

⚠️ Its free playground **shuts down 1 February 2027**. **Chai-2** is an
antibody-design model with no public weights, no public licence and no public
API; access appears to be by commercial partnership, though that is implied
rather than stated. It is off-topic for the ATP pocket either way.

### OpenFold3 / OpenBind-0 — the fully open stack

`openfold3` 0.5.1 (28 October 2026), **Apache 2.0, academic and commercial**.
Notably, **the default weights in 0.5.0+ are OpenBind-0** — a fully open-source
co-folding model built on OpenFold3, trained on the PDB through June 2025 and
optimised for protein–small-molecule complexes, with **Apache 2.0 code, weights,
data and training recipes**. Reported comparable to AlphaFold3 and Protenix-v1
on post-cutoff complexes, and inference-time chemical steering lifted joint
(pose + PoseBusters-valid) success from **48% → 61%**. Python ≥3.12, Linux. No
VRAM figure published. Also served as an NVIDIA NIM.

**If you want open weights with no gate and no affinity head, this is the pick.**
If you want the affinity head, Boltz-2.

### Protenix — read the licence files first

⚠️ **The repository contradicts itself.** It states code and model parameters are
Apache 2.0 and "free for both academic research and commercial use", *and*
separately that Protenix-v2 weights are "proprietary and confidential
information of the rights holder" requiring written consent to redistribute.
Do not assert either without reading the LICENSE files. Protenix-v2 released
2026-04-08; there is a free web server at protenix-server.com and a lower-cost
Protenix-Mini.

### ColabFold / AlphaFold 2 — still the only tunable conformational dial

v1.6.3, MIT. Free Colab GPU is enough; ~16 GB VRAM handles ~2,000 residues.
Why it is still in this table despite being a generation behind: **MSA
subsampling is the only published, tunable way to escape the active
conformation.** See the next section.

⚠️ AF2's own weights licence (believed CC BY 4.0) was not re-checked. Don't
assert it.

---

## The kinase-specific problem with all of them: conformational state

A type II inhibitor requires **DFG-out**. If a model only ever gives you DFG-in,
it has silently restricted you to type I before you write a line of docking code.
So: how bad is it?

**For AlphaFold 2 and ESMFold, the bias is measured and large.** Fraction of
predictions in the fully active DFG-in/αC-in state: **AF2 Database 73.6%,
ESMFold 82.9%, against 65.7% in the PDB** — the predictors are *more*
active-biased than an already active-biased PDB. Fraction DFG-out: **PDB 9.7%,
AF2 2.3%, ESMFold 0.8%**, a 4–12× under-representation.
([Herrington et al., PLoS Comput Biol 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11268620/))

**And the same paper gives the escape hatch.** MSA subsampling in ColabFold: at
MSA depth 512, 76.8% active and 1.7% DFG-out; at **depth 8, active falls to
45.2% and DFG-out rises to 12.3%** — above the PDB rate. At depth 2, 80.5% of
predictions become unassignable to any conformation. Custom MSAs and extra
random seeds did **not** shift the distribution; only depth did. The cost is
lower pLDDT and TM-score.

**For AF3-generation co-folding models, the picture is different from the one
everybody assumes.** A curated kinase benchmark tested Boltz-2, Chai-1, Protenix
and RoseTTAFold-All-Atom (AlphaFold3 was **not** benchmarked) over 2,225 human
kinase chains. Top-1 correct conformational state: **Boltz-2 67.9%, Protenix
67.8%, Chai-1 60.3%, RFAA 34.6%**, improving 11–17 points at top-20.

But its headline failure mode is **apo drift**, not DFG-out: all four models
"predominately predict the kinase to be in its ligand-free state", with **>40%
apo drift** even on training-set systems. And after geometric filtering the
diffusion models' predictions shift toward **both** DFG-in/BLAminus **and
DFG-out/BBAminus** — which actively does not support a blanket "DFG-out fails"
claim.

⚠️ **So the proposition "co-folding models are biased to DFG-in and cannot
produce DFG-out, which breaks type II modelling" is plausible, widely assumed,
and NOT quantified for AF3/Boltz/Chai in anything findable.** No source read for
this file reports per-conformation success rates for an AF3-generation model.
Earlier drafts of [07-prediction-pipeline.md](07-prediction-pipeline.md) stated
it more confidently than the evidence supports; this is the correction.

What the evidence does support is narrower and more interesting: these models
**over-stabilise whatever state dominated their training data, with incorrect
relative weights** — and for a given kinase that state may be active *or*
inactive. One study found Boltz-2's free-energy basin for Src sits 0.6 Å from
the **inactive** crystal and 7.8 Å from the active-like one, the opposite
direction from the AF2 bias. Another found AF3 and Boltz-2 both correctly
recovered DFG and αC states in four kinase complexes including **BRAF V600E in
DFG-out**, though with n = 4 and no PoseBusters check.

**Practical mitigation, model-agnostic and published:** supply a **DFG-out
template** (Boltz-2 `templates:`, Chai-1 `--template`) or use **pocket/contact
constraints** — remembering that Boltz pocket conditioning only works properly
from v2.2.0.

Two papers would settle this and could not be retrieved: *"Benchmarking
Protein–Ligand Cofolding Models: Correct Ligand Placement Is Decoupled From
Accurate Protein Conformation"* (J. Chem. Inf. Model. 66(21):14188) and
*"Benchmarking Boltz-2 for relative kinase-inhibitor interaction patterns across
conformational states and resistance mutations"* (doi 10.1038/s44386-026-00086-x).
The second one's title promises exactly this breakdown. **Worth chasing down
manually — it is the biggest open gap in this file.**

---

## Docking and scoring

### AutoDock Vina 1.2.7 — the baseline that keeps winning

- **Input:** receptor and ligand as PDBQT (prepare with Meeko or AutoDockTools),
  plus a search box. Scoring functions `vina`, `vinardo`, `ad4`.
- **Returns:** docked poses with a score in kcal/mol.
- **Apache 2.0** for ≥1.2.x. It was GPL before that line; cite accordingly.
- **CPU only**, embarrassingly parallel across ligands, roughly seconds to a
  couple of minutes per ligand. (~15 s/complex is *derived* from a GNINA
  comparison, not published directly.)
- **Why it is still here:** every modern benchmark uses it as the
  physical-validity reference point, and deep methods still struggle to match it
  without post-hoc minimisation.

### smina and gnina

**smina** is a Vina fork for scoring-function development: takes SDF/MOL2/PDB
directly with no PDBQT conversion, supports custom scoring terms and
`--minimize`. GPLv2, CPU only, still maintained, no published version number.

**gnina** v1.3.3 forks smina and adds CNN scoring. **Dual Apache 2.0 / GPL 2.0**
— GPL applies because of the OpenBabel dependency. v1.3 moved Caffe → PyTorch,
retrained on CrossDocked2020, added knowledge-distilled models (`--cnn=fast`)
and **covalent docking**. Output sorts by **CNNscore** (pose quality, 0–1,
trained to classify poses within 2 Å RMSD) or **CNNaffinity** (⚠️ the paper does
not define its units — treat as pK-like and unverified).

Per-complex on 4 CPU cores: default ensemble ≈23 s, `--cnn=fast` ≈16 s. **With a
GPU the fast model gains under a second** — for high-throughput work, a GPU buys
almost nothing here. Redocking top-1 on the PoseBusters set 67–69%; cross-docking
37→40%; covalent redocking 36–67% against 15.8% for Vina scoring.

### DiffDock-L

MIT for code and weights. Takes a protein PDB **or** a bare sequence (folded with
ESMFold), ligand as SMILES or any RDKit-readable file. Returns ranked poses plus
a **confidence score** — and the repo is explicit that it **does not predict
affinity**. GPU preferred but not required for PDB input; ~25 s/complex for 10
poses. PDBBind top-1 under 2 Å: 43.0% (DiffDock-L) against 35.0% (DiffDock).

### PoseBusters 0.6.5 — run this on every pose

CPU-only, trivially cheap, 19 checks across chemical validity, intramolecular
geometry and intermolecular clashes. ⚠️ GitHub says MIT, PyPI metadata says BSD;
both permissive, but read the LICENSE file before quoting one.

**Why it exists, in one table.** The original PoseBusters paper, 308 complexes:

| Method | RMSD ≤ 2 Å | **and** physically valid |
|---|---|---|
| AutoDock Vina | 60% | **58%** |
| CCDC Gold | 58% | **54%** |
| **DiffDock** | 38% | **12%** |
| DeepDock | 19% | 5.2% |
| Uni-Mol | 22% | 1.9% |
| TankBind | 16% | 3.2% |
| EquiBind | 2.0% | **0%** |

**Roughly two-thirds of DiffDock's near-native poses were physically
impossible.** And below 30% sequence identity to training data, the deep methods
produced almost no valid poses within 2 Å, while the classical ones held steady.

> **Engineering analogue.** A test suite that passes with the implementation
> deleted. The suite was asserting on fixtures, not behaviour.

**Where this stands in 2026 — three things have changed and one has not.**

The attrition is still there and still enormous. On a strict cold-ligand split
across 3,173 targets, near-native top-1 → near-native **and** valid:
**SurfDock 83.08% → 43.07%; Uni-Mol Docking v2 72.39% → 6.33%; gnina 1.3 71.01%
→ 59.68%; smina 62.74% → 53.47%.** ⚠️ A different benchmark reports Uni-Mol v2
at 60.58% valid; the two disagree sharply and the cause is not established.
**Report both, and always report the joint metric.**

What has changed:

1. **Validity baked into sampling works.** Boltz-1x reaches high validity
   *without* relaxation, where its siblings need it. Interformer is the only
   end-to-end ML tool reported to produce valid poses unrefined (64.78% joint).
2. **RL fine-tuning for physical validity works.** DiffDock-Pocket + RL: top-1
   validity **58.8% → 78.1%**.
3. **Plain hybrid rescoring beats most of the fancy methods.** A logistic
   regression over smina + gnina 1.3 scores reached **61.93% joint**, beating 3
   of 4 end-to-end ML dockers, and recovered more real interactions than the one
   that beat it.

The field's own conclusion: *"future progress will depend more on better pose
scoring and selection than on pose generation alone."* Which is why
[07-prediction-pipeline.md](07-prediction-pipeline.md) puts scoring before pose
generation, and why [notebook 3](../notebooks/03-featurisation-and-evaluation.ipynb) is about evaluation rather than
architecture.

---

## Affinity models without structure

### DeepPurpose — the usable sequence baseline

BSD-3-Clause. Input is arrays of SMILES and amino-acid sequences plus labels;
auto-detects regression vs classification. **Pretrained checkpoints download
directly**, several trained on DAVIS and KIBA — both kinase panels — which makes
it the fastest route to a real kinase DTA baseline. PyTorch, CPU is fine.
⚠️ Maintenance is a concern: Releases tab empty, install instructions still say
Python 3.6.

### DeepDTA — read the paper, don't run the code

The canonical sequence-based baseline: SMILES and protein sequence each through
a 1D CNN, one scalar out. The repo is **Keras 2 / TensorFlow 1 / Python ≤3.4**,
effectively unrunnable now without a container. ⚠️ No LICENSE file. Still worth
knowing because it is the baseline modern models are measured against — and the
DAVIS-complete work found Boltz-2 losing to it on some splits.

### KDeep — closed

A commercial/hosted 3D-CNN affinity model from Acellera; weights are not openly
distributed, and as of December 2026 Acellera's site routes its functionality
into the PlayMolecule platform rather than documenting KDeep directly. ⚠️ Its
current access model and whether the product still exists under that name could
not be confirmed. Don't state a licence or a price.

---

## Protein language models

### ESM-2 — the right default here

Code MIT; weights MIT per the Hugging Face card (the GitHub repo states no
separate weights licence, and was **archived read-only on 2026-11-20** — the
weights are stable and `transformers` supports ESM natively, so the archive is
not a blocker).

| Checkpoint | Params | Embedding dim |
|---|---|---|
| `esm2_t6_8M_UR50D` | 8M | 320 |
| `esm2_t12_35M_UR50D` | 35M | 480 |
| `esm2_t30_150M_UR50D` | 150M | 640 |
| `esm2_t33_650M_UR50D` | 650M | 1280 |
| `esm2_t36_3B_UR50D` | 3B | 2560 |
| `esm2_t48_15B_UR50D` | 15B | 5120 |

650M is the usual sweet spot on one mid-range GPU. **But the KLIFS pocket is
only 85 residues, so the 8M and 35M checkpoints are viable on CPU** — which is
exactly what makes a pocket-embedding experiment runnable from a laptop.

### ESM-3 / ESM Cambrian — ⚠️ licence genuinely unsettled

EvolutionaryScale is now part of Biohub, and services moved to `biohub.ai`.
Live pages disagree with each other:

- The **Cambrian Non-Commercial License Agreement** covers the ESM-3 and
  ESMC 600M models, restricting use to non-commercial organisations — and that
  same page says current ESM models are governed by Biohub's terms, describing
  itself as legacy.
- The **current repo** says ESMC 6B, ESMFold2 and the ESMC SAEs "are available
  under the MIT license", code and weights.
- `huggingface.co/EvolutionaryScale/esm3-sm-open-v1` now reads MIT, ungated,
  where it used to be gated.
- `huggingface.co/biohub/ESMC-6B` carries **`License: mit` and `License: other`
  at the same time.**

**Do not assert either "ESM-3 is non-commercial" (outdated) or "ESM-3 is MIT"
(contested).** Anyone relying on commercial use must read the licence attached to
the specific artefact, on the day they download it. For this project ESM-2
sidesteps the whole question.

Also worth knowing: the Biohub platform **screens submitted sequences for
controlled pathogen and toxin sequences**.

### ProtT5

`Rostlab/prot_t5_xl_uniref50`, ~3B params, 1024-dim per-residue embeddings.
⚠️ No licence tag on the model card. Traps: uppercase only, residues must be
**space-separated**, map U/Z/O/B → X, and use the **encoder** stack for features
— the card's own example reads the full seq2seq output, which the card itself
flags as inconsistent.

---

## Benchmarks and datasets

**TDC / PyTDC** 1.1.15, MIT code with per-dataset licences. The loader is three
lines and the splits include **cold-protein**, which is the honest one:

```python
from tdc.multi_pred import DTI
data = DTI(name="DAVIS")              # or KIBA, BindingDB_Kd/Ki/IC50
split = data.get_split()              # random | cold drug | cold protein
data.harmonize_affinities(mode="max_affinity")   # BindingDB only
```

| Dataset | Pairs | Drugs | Proteins | Licence |
|---|---|---|---|---|
| BindingDB_Kd | 52,284 | 10,665 | 1,413 | CC BY 3.0 US |
| BindingDB_Ki | 375,032 | 174,662 | 3,070 | CC BY 3.0 US |
| BindingDB_IC50 | 991,486 | 549,205 | 5,078 | CC BY 3.0 US |
| DAVIS | 25,772 | 68 | 379 | ⚠️ "Not Specified; CC BY 4.0" |
| KIBA | 117,657 | 2,068 | 229 | ⚠️ "Not Specified; CC BY 4.0" |

⚠️ DAVIS and KIBA row counts **changed at PyTDC 0.3.2** — published numbers are
version-dependent, so pin the version and record the count. Their licence is
listed ambiguously, which is not a clean grant. DAVIS and KIBA are kinase panels
by construction, but that framing comes from the source papers, not from TDC.

**DAVIS-complete** (November 2025) argues standard DAVIS is "oversimplified"
because it omits naturally occurring protein modifications, and adds 4,032 pairs
covering substitutions, insertions, deletions and **phosphorylation**. Since
kinase activity is phospho-state-dependent, that is a conceptual gap rather than
bookkeeping. ⚠️ Licence not stated.

**kinodata-3D** v2.0.0 (March 2024), **MIT** — the cleanest licence of any
kinase 3D set. 118,577 deduplicated kinase–ligand pairs, ~80,000 compounds, ~254
kinase structures, from ChEMBL v31 kinase binding assays, with **KLIFS pocket
sequences included** so it joins straight onto the KLIFS output in [notebook 1](../notebooks/01-pocket-and-structures.ipynb).
Each docked pose carries a neural-network-predicted RMSD — a built-in pose
confidence filter; use it. ⚠️ These are *in silico* complexes, not crystals, and
the poses were generated with commercial OpenEye software, so the data is MIT
but the pipeline is not reproducible without a licence.

**KinCo** — >137,000 kinase–compound pairs across 393 kinases, homology models
plus QVina docking, affinities from Drug Target Commons. ⚠️ Licence unstated,
and the docked structures are **~2 TB via Globus**, which rules it out as a first
dataset. Use its affinities and its PDBBind-kinase subset.

**MoleculeACE** 3.0.1, MIT — evaluates models specifically on **activity
cliffs**, reporting overall RMSE and cliff-subset RMSE separately. The gap
between the two is the finding, and kinase SAR is cliff-dense. Best affordance:
`calc_cliff_rmse` accepts your own predictions given SMILES and labels, so you
can score a kinase model on cliffs without adopting its datasets. ⚠️ Whether any
of its 30 targets are kinases was not confirmed.

---

## Where to start, given all of this

For a laptop and no weights: the baselines in [notebook 3](../notebooks/03-featurisation-and-evaluation.ipynb), then
DeepPurpose's pretrained DAVIS checkpoints as a real published comparison.

For one GPU and open licences: **Boltz-2** for structure plus affinity triage,
**gnina** for docking with CNN rescoring, **PoseBusters** on every pose, and
**ESM-2 35M** over the 85-residue pocket for sequence features.

Avoid, for now: AlphaFold 3 weights (terms), Protenix-v2 weights (contradictory
terms), ESM-3 for anything commercial (unsettled), KinCo's full download (2 TB).

Back to [README.md](../README.md), or the [glossary](GLOSSARY.md).
