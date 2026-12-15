# 3. Inhibitor classes

## In plain words

An **inhibitor** is a molecule that stops an enzyme working. For kinases, almost all of
them are small molecules — a few dozen atoms, the size of aspirin or a bit larger, not
proteins — and they work by occupying part of the pocket described in
[02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md) so ATP cannot get in, or by holding
one of the pocket's two switches in its off position.

The field sorts them into types. Reading the types is easier if you know they are just
answers to three questions:

1. **Where does it sit?** In the ATP slot itself, in the side cavity behind the
   gatekeeper, or somewhere else on the protein entirely.
2. **What shape of kinase does it need?** Only the working shape, only a switched-off
   shape, or either.
3. **Does it stick permanently?** Most drugs come off again after a while. A few form a
   real chemical bond and never come off — those are the *covalent* ones.

Roughly, in the order they appear below:

| Type | One-line version |
|---|---|
| **I** | Sits where ATP sits, in the working shape of the kinase. The commonest, and the least selective. |
| **I½** | Sits where ATP sits but also reaches into the back cavity, with switch 1 (αC) out. |
| **II** | Sits where ATP sits and reaches into the back cavity that only exists with switch 2 (DFG) out. Imatinib. |
| **III** | Does not touch the ATP slot at all; sits in a pocket beside it. |
| **IV** | Binds somewhere else on the protein completely. |
| **V** | Touches two places at once. |
| **Covalent** | Any of the above, but chemically welded to one residue. |

**Why anyone cares about the distinction:** a drug that needs a switched-off shape can
only hit kinases that adopt it, which is a minority — so those drugs are more selective,
and selectivity is what decides whether a drug is tolerable in a patient. The trade-off
is that there are fewer targets you can attack that way.

One term used throughout: **selectivity** means how few other kinases a drug hits
besides the intended one. There are 500-odd kinases and they all bind ATP, so hitting
one and not the others is the central difficulty of the field.

## First, a warning about the taxonomy

**The type I–VI numbering is not consistently defined across the literature.** Multiple
authoritative reviews use the same numbers to mean different things:

| Source | Type I½ means | Type II means |
|---|---|---|
| [Arter & Bayliss 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9382423/) | DFG-in, **αC-out**, reaches the RS3 pocket (e.g. lapatinib) | **DFG-out**, reaches the RS2 pocket (e.g. imatinib, nilotinib) |
| [Min & Lee 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9636149/) | "ATP pocket of inactive enzyme, DFG-Asp-in" — but its table lists **imatinib under type I½**, contradicting every other source | "…DFG-Asp-out" |
| [Vijayan & Dunbrack 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4326797/) | not defined | DFG-out only; **explicitly notes type I is NOT restricted to DFG-in kinases** |

So: don't present the numbering as settled. **The real variables are three:**

1. Does the drug touch the ATP pocket at all?
2. What conformation is the kinase in (DFG-in/out, αC-in/out)?
3. Does the drug reach past the gatekeeper into the back pocket?

The type numbers are a lossy summary of those three. This file follows Arter & Bayliss,
and says so where another source disagrees.

Also worth knowing: the I½A/I½B and IIA/IIB subdivisions (A reaches the back pocket, B
does not) come from [Roskoski 2016](https://pubmed.ncbi.nlm.nih.gov/26529477/) — paywalled
and unverified here, so cite it as the origin of the subtyping only.

---

## Type I — ATP-competitive, active conformation

*ATP-competitive* means the drug and ATP want the same space, so they compete: whichever
is present in greater quantity wins, and in a cell ATP is present in vast quantity. That
is the recurring problem of this class.

**Binds the ATP pocket of the active (DFG-in, αC-in) enzyme and hydrogen-bonds to the
hinge, mimicking adenine.** *Adenine* is the flat ring-shaped end of ATP; mimicking it
means the drug has a flat ring that makes the same two backbone hydrogen bonds.

| Drug | Target | PDB |
|---|---|---|
| Erlotinib | EGFR | [1M17](https://www.rcsb.org/structure/1M17) |
| Gefitinib | EGFR | [2ITY](https://www.rcsb.org/structure/2ITY) |
| Dasatinib | ABL1 | [2GQG](https://www.rcsb.org/structure/2GQG) |

2GQG is the cleanest single piece of evidence for "type I = active conformation": its
RCSB title is literally *"Dasatinib Bound to **Activated** ABL Kinase Domain"*.

**Selectivity: generally the worst of any class.** The adenine pocket is the most conserved
feature of the kinome, so an adenine mimic hits many kinases. Dasatinib and sunitinib are
both named as agents with "poor kinase selectivity in vitro, yet clinically successful"
([Anastassiadis 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3230241/), 178 inhibitors ×
300 kinases).

**Resistance:** gatekeeper mutations, and activation-loop mutations that stabilise the
active state.

⚠️ **Type I ≠ DFG-in.** Dasatinib and sunitinib bind DFG-out kinases in a type I mode
(PDB [3OHT](https://www.rcsb.org/structure/3OHT),
[3GOF](https://www.rcsb.org/structure/3GOF)) — the class describes the drug's binding
mode, not a guarantee about the protein's state
([Vijayan 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4326797/)).

## Type I½ — DFG-in but αC-out, reaching the back pocket

Keeps hinge contact (so, potency) but extends past the gatekeeper into the RS3 pocket
opened when the αC helix swings out (so, selectivity).

- **Lapatinib / EGFR** — [1XKK](https://www.rcsb.org/structure/1XKK)
- **Vemurafenib / BRAF V600E** — [3OG7](https://www.rcsb.org/structure/3OG7)

**The BRAF inhibitors are the best-documented case, and they show that conformation
determines clinical behaviour.** Vemurafenib, dabrafenib and encorafenib are type I½ and
bind the **αC-out / DFG-in** conformation. That conformation is **sterically disallowed in
the second protomer of a RAF dimer** — so binding to one protomer is *negatively allosteric*
for the other, and these drugs are **RAF monomer-selective**
([Poulikakos 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9616966/)).

That single structural fact explains BRAF's paradoxical activation (see
[04-cancer-kinase-table.md](04-cancer-kinase-table.md)) and why BRAF inhibitors fail
against non-V600 BRAF mutants, which signal as dimers.

## Type II — DFG-out, extends into the allosteric back pocket

**The canonical pharmacophore, which is worth memorising** — a *pharmacophore* is the
arrangement of parts a molecule needs in order to bind, the chemist's equivalent of an
interface rather than an implementation: a **heterocyclic head** (a flat ring containing
at least one non-carbon atom) that
binds the hinge, an **amide or urea linker that crosses the gatekeeper**, and a **tail
that fills the allosteric pocket** opened by the DFG flip
([Vijayan 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4326797/)).

| Drug | Target | PDB |
|---|---|---|
| Imatinib | ABL (mouse) | [1IEP](https://www.rcsb.org/structure/1IEP) |
| Imatinib | human ABL1 | [2HYY](https://www.rcsb.org/structure/2HYY) |
| Nilotinib | ABL1 | [3CS9](https://www.rcsb.org/structure/3CS9) |
| Ponatinib | ABL1 | [3OXZ](https://www.rcsb.org/structure/3OXZ), [3IK3](https://www.rcsb.org/structure/3IK3) |

⚠️ **Both ponatinib structures above are native ABL1, not T315I.** The RCSB pages report
no T315I mutation and 3IK3's sequence has threonine at the gatekeeper, despite the entry
title mentioning T315I. Do not caption either as "ponatinib bound to T315I".

**Selectivity: better than type I, as a class** — it hits fewer kinases besides the
intended one. The strongest evidence is
[Davis 2011](https://www.nature.com/articles/nbt.1990) (72 inhibitors × 442 kinases,
>80% of the catalytic kinome), which states verbatim that *"as a class, type II inhibitors
are more selective than type I inhibitors,"* with "important exceptions". The mechanistic
reason: not every kinase can adopt DFG-out at all, and the back pocket is poorly conserved.

**Resistance:** gatekeeper mutations blocking the linker, and — distinctively —
**mutations that destabilise DFG-out**. A type II drug fails if the kinase can no longer
reach the conformation the drug requires. FLT3 D835 activation-loop mutations do exactly
this ([Zhao 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC9846716/)).

## Type III — allosteric, adjacent to but not in the ATP pocket

Non-ATP-competitive — ATP and the drug are not fighting for the same space, so flooding
the cell with ATP does not push the drug off. Binds a pocket **next to** the ATP site, makes **no hinge hydrogen
bonds**, and typically forces the kinase into an inactive conformation. Often highly
kinase-specific.

**Trametinib / MEK1 — [PDB 7JUR](https://www.rcsb.org/structure/7JUR).** This structure is
the proof-by-picture that allosteric ≠ ATP-competitive: **trametinib, AMP-PNP (an ATP
analogue) and Mg²⁺ are all bound to the same kinase at the same time.** Paper:
[Khan et al., *Nature* 2020](https://www.nature.com/articles/s41586-020-2760-4). Same class:
cobimetinib, binimetinib, selumetinib.

⚠️ The MEKINIST FDA label opens by calling trametinib "a reversible inhibitor of MEK1 and
MEK2" — **the word "allosteric" is not in that sentence**
([label](https://www.accessdata.fda.gov/drugsatfda_docs/label/2022/204114s025lbl.pdf)).
Attribute the allosteric mechanism to the structural literature, not the label.

**EAI045 / EGFR — [PDB 6P1L](https://www.rcsb.org/structure/6P1L)** (also with AMP-PNP and
Mg²⁺ bound). This is the most interesting case in the whole file, from
[Jia et al., *Nature* 2016](https://dash.harvard.edu/bitstream/handle/1/29626153/4929832.pdf?sequence=1):

- binds an allosteric pocket next to the ATP site that opens **when the αC helix is pushed
  outward**, and is kinetically confirmed non-ATP-competitive
- EAI001: IC50 **0.024 µM** against L858R/T790M, **>50 µM** against wild type. EAI045:
  ~3 nM against L858R/T790M, **~1000-fold selective over wild type**
- **the T790M gatekeeper contacts the compound directly** — the resistance mutation becomes
  the selectivity handle
- but it needs **cetuximab** to work: in the asymmetric EGFR dimer the receiver subunit's
  αC helix is pinned in place, so the allosteric pocket stays shut. The antibody blocks
  dimerisation and makes the receptor uniformly sensitive. The combination gave tumour
  regression in L858R/T790M **and** L858R/T790M/C797S mouse models.

That last point is the clearest example of an antibody and a small molecule being
*mechanistically coupled* rather than merely combined.

## Type IV — allosteric, remote from the ATP pocket

A site genuinely distant from the ATP cleft. The two canonical examples are the **ABL1
myristate pocket** and the **PDK1 PIF pocket**
([Arter & Bayliss](https://pmc.ncbi.nlm.nih.gov/articles/PMC9382423/)).

### Asciminib, and where sources disagree

Asciminib is worth doing carefully because it is the most conceptually elegant kinase drug
approved, and because the literature labels it inconsistently.

**What is uncontroversial:** it is an **allosteric, non-ATP-competitive** inhibitor that
binds the **myristoyl pocket of ABL1**, in the C-lobe.

**What it actually does is lovely.** Normal ABL1 carries a myristoylated N-terminus that
folds back into that pocket and autoinhibits the kinase. **The BCR-ABL1 fusion deletes that
N-terminus**, destroying the autoinhibition. Asciminib occupies the vacated pocket.
**It restores an autoinhibitory mechanism that the oncogenic fusion deleted.**
([Hughes et al., *NEJM* 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC7724923/))

**What sources disagree on — the label:**

| Source | Calls it |
|---|---|
| [Arter & Bayliss 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9382423/) | **type IV** |
| [NEJM 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC7724923/) | "allosteric inhibitor that binds a myristoyl site" — no type number |
| [Andorsky 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11246988/) | "the first **STAMP** inhibitor" (Specifically Targeting the ABL Myristoyl Pocket) |
| [Innes & Milojkovic 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11518997/) | "allosteric BCR::ABL1 inhibitor" — no STAMP, no type number |
| [FDA approval page](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-asciminib-philadelphia-chromosome-positive-chronic-myeloid-leukemia) | indications only — **no mechanism language at all** |

"STAMP" is Novartis/clinical vocabulary; "type IV" is structural-biology vocabulary. Since
the myristoyl pocket is in the C-lobe and genuinely remote from the ATP cleft, type IV is
the better structural fit.

**Structure: [PDB 5MO4](https://www.rcsb.org/structure/5MO4)** — asciminib bound to ABL1
**alongside nilotinib**. Another same-structure-two-drugs proof of allostery, and the
structural basis for combining an allosteric with an ATP-site inhibitor.

Also in this class: **GNF-2 / GNF-5** at the same ABL1 myristate pocket
([PDB 3K5V](https://www.rcsb.org/structure/3K5V), with imatinib also bound).

**Selectivity: the best in the field.** Allosteric pockets are idiosyncratic, so type III
and IV drugs are near-mono-specific. The cost: you cannot find them by starting from an
ATP mimic, so discovery is much harder.

## Type V — bivalent / bisubstrate

⚠️ **"Type V" is not used in the primary bivalent-inhibitor literature.** The field says
**bivalent** (an active-site ligand tethered to a second ligand targeting a region outside
the active site) and **bisubstrate** (the subcase where the second ligand is a
pseudosubstrate peptide occupying the protein-substrate site)
([review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4627631/)).

Real examples from that review: JNK1 (ATP-site indazole + JIP1 docking-groove peptide);
Src (active-site peptide + a pYEEIE phosphopeptide targeting the SH2 domain); PKA
(staurosporine + a phage-selected cyclic peptide; also ATPγS + kemptide as a true
bisubstrate).

**Honest status: no approved bivalent kinase inhibitor exists.** These are
chemical-biology tools — the peptide half destroys cell permeability and oral
bioavailability.

Min & Lee list **lenvatinib** as type V with a footnote that another reference calls it
type I½, which is a fair illustration of how unstable the numbering is.

## Covalent inhibitors

Form a permanent chemical bond with a reactive residue — almost always a **non-catalytic
cysteine in or near the ATP site**. Cysteine is the one amino acid with a sulfur atom
willing to form that bond, which is why every drug here targets one. "Non-catalytic"
means the cysteine is not doing any job in the enzyme, so it is free to be used as a
handle.

| Drug | Target | Cysteine | PDB |
|---|---|---|---|
| Osimertinib | EGFR | **C797** | [4ZAU](https://www.rcsb.org/structure/4ZAU) |
| Afatinib | EGFR | C797 | [4G5J](https://www.rcsb.org/structure/4G5J) |
| Ibrutinib | BTK | **C481** | [5P9J](https://www.rcsb.org/structure/5P9J) |

Osimertinib is third-generation, irreversible, and **~200-fold more potent against
L858R/T790M than against wild-type EGFR**
([He 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8562388/)).

⚠️ The RCSB pages for 4ZAU and 5P9J do **not** themselves state the cysteine or the
covalent bond; cite the reviews for that.

**A nice forensic detail for reading PDB entries:** 4G5J contains *both* ligand 0WM (the
unsaturated butenamide, i.e. afatinib as administered) and 0WN (the saturated butanamide).
5P9J's ibrutinib ligand 8E8 is a **propan-1-one** while ibrutinib itself is a
**prop-2-en-1-one**. Those two extra hydrogens are exactly what a thiol (the sulfur group on a cysteine)
adding across an acrylamide produces — the reaction is called a Michael addition, and it
leaves the drug two hydrogens heavier than the drug in the bottle — **the deposited ligand is the covalent adduct form.** If
you are parsing PDB ligands programmatically, covalent adducts will not match the parent
drug's SMILES.

**The mechanistic payoff, stated plainly: a covalent drug converts affinity into time.**
Potency stops depending on an occupancy equilibrium; the only route back is resynthesis of
the protein. That is why covalent drugs tolerate millimolar cellular ATP, which otherwise
outcompetes reversible ATP-site binders (see
[02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md)).

### Reversible-covalent — residence time as the design variable

*Residence time* is how long the drug stays stuck before falling off. For ordinary drugs
nobody measures it, because potency is the usual number; for a drug that bonds and then
un-bonds, it is the number that matters, and as the bullets below show it is not
predictable from potency.

[Bradshaw et al., *Nat Chem Biol* 2015](https://tauntonlab.ucsf.edu/sites/g/files/tkssra7801/f/wysiwyg/research_pdf/Bradshaw_NatChemBiol2015.pdf)
is the paper worth reading:

- chemistry: a **cyanoacrylamide** electrophile *inverted* relative to the scaffold, with
  branched-alkyl capping groups that tune the adduct's lifetime. An *electrophile* is the
  reactive part that the cysteine's sulfur attacks; the *adduct* is the joined-together
  product
- target: BTK Cys481. Co-crystal [PDB 4YHF](https://www.rcsb.org/structure/4YHF)
- **residence times spanned minutes to ~7 days across 21 analogues and were not predicted
  by enzymatic IC50** — for covalent drugs, IC50 is the wrong metric
- lead compound: ~167 h (≈1 week) residence time, orally bioavailable, 41% BTK occupancy
  at 24 h; at 1 µM it strongly inhibited only **6 of 254 kinases**, sparing EGFR, ERBB2,
  ITK and JAK3 **which all carry the homologous cysteine**
- compare: dasatinib, non-covalent, residence time ~0.46 h

That last bullet is the important one — reversible-covalent chemistry achieved selectivity
*among* cysteine-bearing kinases, which steric design alone struggles with.

---

## Selectivity vs potency, honestly

Rough ordering of selectivity: **type I < type I½ < type II < type III/IV**. Three caveats
that matter:

1. **Type II > type I holds as a class, with "important exceptions"**
   ([Davis 2011](https://www.nature.com/articles/nbt.1990)).
2. **Binding mode is not destiny** — type I inhibitors bind DFG-out kinases.
3. **Promiscuity is not automatically bad.** Dasatinib's SRC-family activity is part of its
   clinical profile, not purely an off-target liability.

⚠️ Methodological note: [Anastassiadis 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3230241/)
criticise the commonly used **S(x) selectivity score** — the fraction of tested kinases a
drug hits above some cutoff — because rankings shift with the chosen cutoff, and use a
**Gini coefficient** instead, which measures how unevenly a drug's activity is spread
across the kinases without needing a cutoff. If you see an "S-score" quoted,
the metric is contested.

## How resistance arises, by class

| Mechanism | Defeats | Example |
|---|---|---|
| **Gatekeeper mutation** | type I, I½, II — anything reaching hinge or back pocket | ABL1 T315I, EGFR T790M, KIT T670I, ALK L1196M, FLT3 F691L |
| **Covalent-site mutation** | covalent drugs only — swaps the cysteine for something with no sulfur, so there is nothing to bond to | EGFR C797S |
| **Conformational / activation-loop mutation** | conformation-selective drugs | FLT3 D835 defeats type II but not type I |
| **Bypass / pathway reactivation** | everything — not a pocket problem | BRAF (MAPK reactivation), CDK4/6 (RB1 loss, CCNE1) |
| **Non-genetic "persistence"** | everything, reversibly | JAK2 via JAK1/TYK2 heterodimer transactivation |

The gatekeeper is a *conserved* vulnerability: a 2005 PNAS study showed the analogous
mutants ABL1 T315I, KIT V559D/T670I and EGFR L858R/T790M in parallel, noting the
gatekeeper threonine is "one of the most common mutation sites across all three kinases"
([source](https://pubmed.ncbi.nlm.nih.gov/16046538/)).

⚠️ MET and RET gatekeeper residue identities (MET L1195/F1200, RET V804) are described as
gatekeeper/type-II-resistance positions in their respective reviews but were not confirmed
against a dedicated gatekeeper table here.

Next: [04-cancer-kinase-table.md](04-cancer-kinase-table.md).
