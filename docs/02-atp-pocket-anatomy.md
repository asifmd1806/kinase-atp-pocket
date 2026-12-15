# 2. The ATP pocket, part by part

This is the core file. Everything about kinase inhibitors is downstream of the geometry
described here.

## In plain words

Doc 01 said a kinase is an enzyme that takes a phosphate off ATP and sticks it onto
another protein. This file is about **the hole in the kinase that the ATP sits in**,
because almost every kinase drug works by sitting in that hole instead of the ATP.

Five words that appear throughout:

- **Residue** — one amino acid in the protein chain. `K72` means "residue number 72,
  which is a lysine". The letters are the standard one-letter amino-acid codes: M is
  methionine, T threonine, F phenylalanine, D aspartate, E glutamate, G glycine.
- **Motif** — a short run of residues that is the same in most kinases, named after
  those letters. `DFG` is an aspartate, a phenylalanine and a glycine, side by side.
- **Loop, helix, strand** — the three shapes a stretch of chain can take. A helix is a
  corkscrew, a strand is flat and lines up beside other strands to make a sheet, a loop
  is everything else and is usually the flexible part. Greek letters name them: the αC
  helix is the third helix, β3 is the third strand.
- **Side chain** — the part of a residue that sticks out and differs between the twenty
  amino acids. The **backbone** is the repeating part that is identical in every residue
  of every protein. That distinction decides why kinase drugs are hard to make
  selective, which is the single most important point in this file.
- **Å (ångström)** — a tenth of a nanometre. A hydrogen bond is about 3 Å across; this
  whole pocket is roughly 10 Å wide.

The pocket is a slot between the kinase's two halves, and **two switches sit beside it**.
Each has two positions, and the position changes the shape of the slot:

- **Switch 1, the αC helix**: `in` or `out`. `in` is the only position in which the
  kinase can do its job.
- **Switch 2, the DFG motif**: `in` or `out`. `out` kills the enzyme, and at the same
  time opens a side cavity that does not exist when the switch is `in`.

A drug shaped for the `out` cavity can only bind a kinase sitting in that position. That
one sentence is the basis of the whole drug taxonomy in
[03-inhibitor-classes.md](03-inhibitor-classes.md).

> **Engineering analogue.** The pocket is a socket with two latches next to it. Flipping
> a latch changes which plugs fit, and one of them exposes a second socket that was not
> there before.

The rest of this file walks the pocket part by part, roughly in the order ATP meets
them, then covers why drugging it selectively is so hard, and ends with KLIFS — a scheme
that gives every kinase's pocket the same 85 numbered positions so they can all go in
one table.

## A note on residue numbers

Kinases are numbered from the start of their own sequence, so the same structural
position has a different number in every kinase. That is why the table below lists three
kinases side by side, and why KLIFS exists at all.

Worse, **PKA has two numbering conventions offset by
exactly one**, depending on whether the initiator methionine is counted. The classic
convention (K72, E91, D166, D184, T197) is what the structural-biology literature uses and
is what this file uses; UniProt and Kincore give K73, E92, D167, D185.
([M-CSA](https://www.ebi.ac.uk/thornton-srv/m-csa/entry/757),
[Kincore 1ATP](https://dunbrack.fccc.edu/kincore/PDB/1ATPE?advanced=1)) ABL1 numbers here
are the 1a splice form, which is standard; the 1b form is 19 residues longer
([Hantschel 2012](https://pmc.ncbi.nlm.nih.gov/articles/3513796/)).

## The parts

| Element | Motif | PKA | EGFR | ABL1 (1a) | KLIFS # |
|---|---|---|---|---|---|
| Glycine-rich loop (P-loop) | GxGxxG | G50–G52–G55 | around F723 | contains Y253 | 4–9 |
| β3 lysine | VAIK / AxK | **K72** | **K745** | **K271** | 17 |
| αC glutamate | — | **E91** | **E762** | **E286** | 24 |
| Regulatory spine 3 | — | L95 | — | — | 28 |
| **Gatekeeper** | — | **M120** | **T790** | **T315** | **45** |
| Hinge | — | 121–123 | Q791, M793 | M318 | 46–48 |
| Catalytic loop | HRD (YRD in PKA) | Y164-R165-**D166** | H835-R836-**D837** | H361-R362-**D363** | 68–75 (Asp at 70) |
| DFG motif | DFG | **D184**-F185-G186 | **D855**-F856-G857 | **D381**-F382-G383 | 80–83 |
| Activation-loop phosphosite | — | **T197** | Y845 / Y869 ⚠️ | **Y393** | — |
| APE (end of activation segment) | APE | A206-P207-E208 | …E884 | …E409 | 84–85 |

⚠️ EGFR's activation-loop tyrosine is written **Y845** in older papers and **Y869** in
modern full-length precursor numbering (which includes the 24-residue signal peptide and
gives T790/L858/C797). The +24 offset is the standard explanation but was not verified
against a primary source here — check before quoting a number.

Each element below, in roughly the order ATP encounters them.

---

### Glycine-rich loop (P-loop)

A flexible loop between β1 and β2 with a **GxGxxG** consensus. It folds over the top of
ATP's β- and γ-phosphates like a clamp.
([Taylor & Kornev](https://pmc.ncbi.nlm.nih.gov/articles/PMC3084033),
[Kornev & Taylor](https://pmc.ncbi.nlm.nih.gov/articles/PMC3435107))

In PKA, Gly50/52/55 are the conserved glycines, Phe54 shields the γ-phosphate, and the
Ser53 backbone amide orients the terminal phosphoryl group
([Taylor 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6690480),
[Kovalevsky 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3388813)).

It is also a **regulatory hot spot** in its own right — several kinases are switched off
by phosphorylating residues in this loop. CDKs are held inactive by Tyr15/Thr14
phosphorylation in a `GEGTYG` motif; ABL1's loop contains Tyr253; Src has a
redox-sensitive Cys277 at its tip; BRAF has two inhibitory autophosphorylation serines
in `GSGSFG` ([review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6440208)).

### The β3 lysine and the αC glutamate — switch #1

This pair is the single most important regulatory feature in the kinase domain.

The β3 lysine (PKA **K72**, EGFR **K745**, ABL1 **K271**) sits in a `VAIK`/`AxK` motif
and **anchors ATP's α- and β-phosphates**. The αC helix carries a conserved glutamate
(PKA **E91**, EGFR **E762**, ABL1 **E286**) that **positions that lysine correctly** by
forming a salt bridge with it. A *salt bridge* is just two oppositely charged side
chains holding onto each other — lysine is positive, glutamate is negative — and it acts
here as a clip that only closes when the helix is in the right place.

**The K–E salt bridge is the signature of an active kinase.** It forms in the closed
state and breaks in the open state
([Kornev & Taylor](https://pmc.ncbi.nlm.nih.gov/articles/PMC3435107),
[Taylor 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4577442)).

This gives the **αC-in / αC-out** switch. The operational definition used by Dunbrack's
group is a single measurement: how far apart the two side chains are, taken at their
first carbon atom (the Cβ) so that the answer does not depend on how the flexible tips
happen to be pointing. The αC glutamate to β3 lysine Cβ–Cβ distance:
**≤ 10 Å is αC-in, > 10 Å is αC-out**; 98% of structures with an intact salt bridge are
under 10 Å ([Modi & Dunbrack 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6452665)).
Worked examples from Kincore: PKA 1ATP = 9.16 Å (in), ABL1 1IEP = 8.31 Å (in),
EGFR 7JXW = 13.18 Å (out).

αC-out does two things at once: it breaks the salt bridge **and** pulls the αC helix's
hydrophobic residue out of the regulatory spine (below), disassembling it. So αC position
is the hinge between "spine assembled" and "spine broken".

### Hinge

The stretch immediately after the gatekeeper, connecting the two lobes. This is where
**ATP's adenine ring hydrogen-bonds to the protein backbone**, and it is the most
important interaction for drug design.

The canonical pattern, in gatekeeper-relative numbering:

- adenine's exocyclic amino nitrogen **donates** an H-bond to the backbone carbonyl of
  **gatekeeper+1**
- adenine's N1 **accepts** an H-bond from the backbone amide of **gatekeeper+3**
- optionally, adenine's C2–H donates a weak contact to the gatekeeper+3 carbonyl

([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC7641297), reference structure
[PDB 3G51](https://www.rcsb.org/structure/3G51))

The rule holds exactly in real kinases. EGFR: gatekeeper T790, so gk+1 = **Q791** and
gk+3 = **M793** — and the literature confirms the adenine H-bonds to Q791 and M793
([Damghani 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10445336)). ABL1: gatekeeper
T315, gk+3 = **M318** — and imatinib's carboxamide pyridine ring makes two hydrogen bonds
to M318 ([Chan 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3077923)).

**This is why kinase selectivity is hard.** Those contacts are to **main-chain** atoms —
the backbone, not side chains — so they are available in essentially every kinase
regardless of sequence. Hence: *"most inhibitor scaffolds mimic the interaction of adenine
with the hinge"* ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC7641297)). It buys
affinity and binding orientation, and sacrifices selectivity.

### Gatekeeper — the most consequential single residue

One residue at the start of the hinge, sitting between the adenine pocket and a
**hydrophobic back pocket** behind it. Its side-chain size controls whether a drug can
reach through into that back pocket.

Frequencies across the human kinome: **Met 40%, Leu 18%, Phe 16%, Thr 15%**
([Shevchenko & Pantsar 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9022976)). A small
gatekeeper (threonine) leaves the back pocket accessible. That is a minority of kinases —
and it is exactly why EGFR (T790) and ABL1 (T315), both threonine, became the two most
successfully drugged back-pocket targets. Threonine was the gatekeeper in **68% of
type-II-bound structures**
([Vijayan 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4326797/)).

**The T790M resistance story is more subtle than "the big residue blocks the drug", and
it is the best teaching example in the whole field.**

Two measurements in the table below, both of which are *concentrations*, and for both of
them **smaller means tighter binding**:

- **Km[ATP]** — roughly, how much ATP has to be around before the kinase runs at half
  speed. A low Km means the kinase grabs ATP easily.
- **Kd** — how much drug has to be around for half the kinase to have drug stuck to it.
  A low Kd means the drug grabs the kinase easily. `nM` is a nanomolar, a thousand times
  smaller than a micromolar (`µM`), which is a thousand times smaller than a millimolar
  (`mM`).
- **kcat** — how many phosphates one kinase molecule transfers per second. Higher is a
  faster enzyme.

Measured values
([Yun 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2538882)):

| EGFR variant | Km[ATP] | Gefitinib Kd | kcat |
|---|---|---|---|
| wild type | 5.2 µM | 35.3 nM | 0.026 s⁻¹ |
| T790M | 5.9 µM | **4.6 nM** | 0.137 s⁻¹ |
| L858R | 148 µM | 2.4 nM | — |
| L858R/T790M | **8.4 µM** | 10.9 nM | — |

Read that carefully. **T790M binds gefitinib more tightly than wild type does** (4.6 nM
vs 35.3 nM). It does not sterically exclude the drug. What it does is restore ATP
affinity — adding T790M to the L858R mutant improves Km[ATP] ~17-fold, from 148 µM to
8.4 µM. The drug then loses the competition against millimolar cellular ATP.

The authors' own conclusion: *"the increased ATP affinity is the primary mechanism by
which the T790M mutation confers drug resistance."*

Structurally, the gatekeeper also sits between the catalytic spine and the regulatory
spine without being part of either
([Kornev & Taylor](https://pmc.ncbi.nlm.nih.gov/articles/PMC3435107)) — it mediates
between the two, which is part of why mutating it reverberates through the whole domain.

### Catalytic loop: HRD and the catalytic aspartate

The motif is **HRD** (His-Arg-Asp) in most kinases, **YRD** in PKA — a common source of
confusion. The **aspartate is the catalytic base**: it deprotonates the substrate's
hydroxyl so it can attack ATP's γ-phosphate
([Jura 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3175429)).

Two neighbours matter: a lysine that hydrogen-bonds the γ-phosphate (PKA K168) and an
asparagine that coordinates magnesium (PKA N171).

In KLIFS numbering the catalytic aspartate is pinned at position **c.l:70** — and stays
there even in lipid kinases where the motif runs backwards (DRH rather than HRD)
([source](https://missense-kinase-toolkit.readthedocs.io/en/latest/generated/mkt.schema.constants.STR_KLIFS_CATALYTIC_ASP.html)).
That stability is the whole argument for a standard pocket numbering.

### DFG motif — switch #2

Asp-Phe-Gly, at the start of the activation loop, bridging strands β8 and β9. It was
originally called the **magnesium-positioning loop**, which is the clearest description of
what it does: **the aspartate coordinates both Mg²⁺ ions in the active site**
([Taylor 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4577442),
[Kornev & Taylor](https://pmc.ncbi.nlm.nih.gov/articles/PMC3435107)).

**DFG-in → DFG-out is the flip that creates a new drug pocket.** Roughly, the Asp and
the Phe swap places: the phenylalanine rotates *into* the ATP pocket, and the aspartate
swings away, losing its magnesium geometry
([Jura 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3175429)).

Two consequences:

1. **DFG-out is catalytically dead**, because the magnesium-coordinating aspartate has
   left its position.
2. The volume the phenylalanine vacated becomes an **allosteric back pocket that simply
   does not exist in the active state**. *Allosteric* means "somewhere other than the
   working site" — a drug binding here is not competing with ATP for the same space, it
   is holding the switch down. That pocket is what type II inhibitors
   (imatinib) occupy.

> **Engineering analogue.** It is a latch, not a dial. Flipping it both disables the
> catalytic path and opens a cavity that was not addressable in the other state. The
> drug that fits the open cavity can only bind a protein in the latched state.

**Operational definition.** Modi & Dunbrack classify DFG state geometrically, from two
distances to the DFG-phenylalanine ring, and get three spatial groups across 4,834
structures ([PNAS 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6452665)):

| Group | Where the Phe is | Share | Kinases |
|---|---|---|---|
| **DFGin** | packed under the αC helix | **89.6%** | 227 |
| DFGinter | in between, pointing at the β-sheet | 2.3% | 27 |
| **DFGout** | in the ATP pocket | **8.0%** | 60 |

A second level of classification uses backbone dihedrals plus the Phe rotamer, giving
named states. A *dihedral* is a rotation angle at one joint of the backbone, and a
*rotamer* is which way a side chain is twisted; together they describe the shape far
more precisely than "in" or "out" can. The names below are codes for combinations of
those angles, not words with meanings. The ones worth knowing:

- **BLAminus** — 55.6% of structures, and **the active state**. All of the paper's
  "catalytically primed" structures are here.
- **BLBplus** — 9.5%, 77% αC-out. This is what people loosely call the "Src-like inactive"
  state.
- **BBAminus** — 5.1%, DFG-out, and **82% of type-II-inhibitor-bound structures** are here.

Worked examples from Kincore: PKA 1ATP = DFGin/BLAminus (active). ABL1 1IEP (imatinib) =
**DFGout/BBAminus**. EGFR 7JXW = DFGin/BLBplus.

⚠️ *"Src-like inactive"* is folk nomenclature. Modi & Dunbrack say so explicitly, and
show that a widely cited "Src-like" EGFR structure (2GS7) is actually a different
dihedral class. That imprecision is why the geometric classification exists.

### Activation loop

The 15–30 residue stretch between the **DFG** and **APE** motifs
([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC6440208)). Three functional parts:

1. the magnesium-positioning loop (the five residues from DFG),
2. the loop proper, carrying the phosphorylation site,
3. a C-terminal part forming the **substrate docking platform**.

**Phosphorylating the activation loop is how many kinases are switched on.** The
mechanism is usually that the phosphate staples the loop to the αC helix, enforcing
αC-in. The cleanest example: in CDK2, Arg50 on the αC helix forms a salt bridge with
phospho-Thr160 on the activation loop
([Arter 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9382423)). In PKA, His87 at the
N-terminus of αC interacts with phospho-Thr197.

**Not universal, and the exception matters.** EGFR does *not* require activation-loop
phosphorylation. It is activated by forming an **asymmetric head-to-tail dimer**, where
one kinase acts as an allosteric activator that pushes the other's αC helix into the
active position ([Jura 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3175429)). That
dimer geometry is why the allosteric EGFR inhibitor EAI045 needs an antibody to work
(see [03-inhibitor-classes.md](03-inhibitor-classes.md)).

### Regulatory and catalytic spines

Two stacks of non-consecutive hydrophobic side chains that run through both lobes and
**only assemble when the kinase is active**. Both are anchored to the αF helix
([Taylor & Kornev](https://pmc.ncbi.nlm.nih.gov/articles/PMC3084033)).

**Regulatory spine (R-spine)** — four residues. Consensus identities:

| Label | Identity | PKA |
|---|---|---|
| RS1 | the HRD histidine (tyrosine in PKA) | Y164 |
| RS2 | **the DFG phenylalanine** | F185 |
| RS3 | a hydrophobic on the αC helix (KLIFS 28) | L95 |
| RS4 | a residue on β4 | L106 |

([Taylor 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6690480),
[Shevchenko & Pantsar](https://pmc.ncbi.nlm.nih.gov/articles/PMC9022976))

Notice that RS2 is the DFG phenylalanine and RS3 is on the αC helix. **Both conformational
switches act by making or breaking the regulatory spine.** That is the unifying idea:
DFG-out pulls RS2 out of the stack, αC-out pulls RS3 out of the stack, and either one
disassembles the spine and kills catalysis.

⚠️ R-spine numbering is inconsistent *within* the Taylor group's own papers — figure
legends contradict main text in at least two. The consensus above (RS1 = HRD His, RS2 =
DFG Phe, RS3 = αC, RS4 = β4) is what the independent reviews use. Don't cite the figure
legends.

**Catalytic spine (C-spine)** — and here is the detail that reframes everything:
**ATP's adenine ring is itself part of the catalytic spine.**
([Arter 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9382423)) The adenine is sandwiched
between PKA Val57/Ala70 above and Leu173 below, completing a hydrophobic column that links
the two lobes.

> **Engineering analogue.** ATP is not merely the substrate; it is a **structural
> component that completes the assembly**. An ATP-competitive inhibitor is a replacement
> part for that slot. This also explains why inhibitor scaffolds are flat aromatic
> heterocycles: the slot wants a planar hydrophobic plate.

---

## How ATP actually sits in the pocket

Working from the back of the cleft outward:

1. **Adenine** sits at the back against the hinge, making the two backbone hydrogen bonds
   described above, sandwiched hydrophobically as part of the C-spine.
2. **Ribose** sits in a more solvent-exposed sub-pocket toward the front — KLIFS calls
   this general region the **front pocket**.
3. **The phosphates** point out of the mouth of the cleft toward solvent, clamped from
   above by the glycine-rich loop and held from the side by the β3 lysine (α and β
   phosphates) and the catalytic-loop lysine (γ phosphate).
4. **Two Mg²⁺ ions** sit between the phosphates and the DFG aspartate. Mg1 bridges the β
   and γ phosphates and chelates the DFG aspartate; Mg2 binds the α and γ phosphates plus
   the catalytic asparagine and the same aspartate
   ([Kovalevsky 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3388813)).
5. **The hydrophobic back pocket** lies *behind* the adenine, past the gatekeeper, in the
   direction of adenine's N7 lone pair. **ATP does not occupy it.** That unused volume,
   gated by the gatekeeper side chain, is the basis of all back-pocket selectivity.

## Why ATP-competitive selectivity is hard

Three compounding reasons.

**(a) The pocket is conserved exactly where it touches ATP.** The glycine-rich loop, the
K–E pair, the HRD aspartate, the DFG aspartate — all conserved. And the hinge contacts
are to backbone atoms, which are sequence-independent. A drug that binds those features
binds everything.

**(b) Cellular ATP is millimolar; kinase Km[ATP] is micromolar.** An ATP-competitive drug
has to compete against **1–10 mM** intracellular ATP, while most kinases bind ATP with Km
in the **10–100 µM** range
([Vasta 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5814754)). Measured consequence:
several putative crizotinib targets are "unexpectedly disengaged in live cells", and
depleting ATP increases crizotinib engagement for LCK and EPHB6.

**(c) What that implies for the affinity you need** *(this calculation is inference, not
a cited result — the inputs are sourced, the arithmetic is mine)*.

The Cheng–Prusoff equation is the standard way to convert a drug's intrinsic strength into the potency you actually measure when
something else is competing for the same site. For competitive inhibition, apparent
IC50 = Ki × (1 + [ATP]/Km), where Ki is the intrinsic strength — so the more ATP there
is relative to the kinase's Km, the weaker the drug looks. At 1–10 mM ATP:

| Kinase Km[ATP] | Affinity shift factor |
|---|---|
| 10 µM | ~100–1000× |
| 100 µM | ~10–100× |
| EGFR WT (5.2 µM) | ~200–2000× |

To hit a meaningful ~10 nM cellular potency against a tight-ATP-binding kinase, you need
single-digit **picomolar** biochemical Ki. That is the whole difficulty of the field in
one line.

**(d) And this is why selectivity and resistance are the same problem.** T790M works
*through* mechanism (b): it restores ATP affinity rather than blocking the drug. Both
"why is my drug unselective" and "why did my drug stop working" reduce to **competition
against ATP**.

## KLIFS: a fixed 85-residue pocket schema

[KLIFS](https://klifs.net/) analysed the kinase structures in the PDB and defined a
consistent binding site of **85 pocket residues** — the residues that contact any known
kinase inhibitor across the front cleft, gate area and back cleft
([de Graaf 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4702798),
[KLIFS FAQ](https://klifs.net/faq.php)).

The region map (sums to exactly 85):

| Region | Indices | Note |
|---|---|---|
| β1 | 1–3 | |
| glycine-rich loop | 4–9 | |
| β2 | 10–13 | |
| β3 | 14–19 | **β3 Lys = 17** |
| αC helix | 20–30 | **αC Glu = 24**, **RS3 = 28** |
| αC–β4 loop | 31–37 | |
| β4 | 38–41 | |
| β5 | 42–44 | |
| **gatekeeper** | **45** | |
| hinge | 46–48 | H-bond backbone atoms at 46 and 48 |
| linker | 49–52 | |
| αD | 53–59 | |
| αE | 60–64 | |
| β6 | 65–67 | |
| catalytic loop | 68–75 | **catalytic Asp = 70** |
| β7 | 76–78 | |
| β8 | 79 | |
| xDFG | 80–83 | D = 81, F = 82 |
| activation loop | 84–85 | |

([region map via OpenCADD / missense-kinase-toolkit](https://missense-kinase-toolkit.readthedocs.io/en/latest/_modules/mkt/databases/klifs.html),
anchor positions corroborated in [Zhu & Hu 2022](https://www.mdpi.com/1420-3049/27/20/7124/htm))

**Why this matters more than it looks.** It turns every kinase–ligand complex in the PDB
into a row in one table with a fixed schema. One index means one *structural role*
regardless of sequence or insert length. KLIFS computes interaction fingerprints over
these 85 positions × 7 interaction types = a 595-bit fixed-width vector, **zero-filling
positions with missing coordinates**. In other words: for each of the 85 positions it
records which of 7 kinds of contact the drug makes there (hydrogen bond, hydrophobic
contact and so on), giving one fixed-length row of 595 ones and zeros per complex,
whatever kinase it came from. For anyone who has built feature pipelines, that is
the thing you would have had to invent.

It also makes structures superposable — you can lay one kinase on top of another and
have the parts line up. The usual measure of how well they line up is RMSD, the average
distance between corresponding atoms after the best fit; lower is a better match. KLIFS
reports RMSD 0.8 ± 0.1 Å over the superposing residues and 2.2 ± 0.2 Å over the full
85-residue pocket, which is around the width of one atom.

KLIFS subdivides the pocket further into three regions — **front cleft, gate area, back
cleft** — and twelve sub-pockets, plus 13 conserved water positions.

⚠️ KLIFS's own caveat: the master alignment is optimised for the 85 pocket residues and
is **not** meant for whole-kinase alignment. For that, KLIFS points to the Manning
alignment.

Cite [J Med Chem 2014, doi:10.1021/jm400378w](https://doi.org/10.1021/jm400378w) for the
pocket definition itself.

## Reference structures

| PDB | What | Why it's useful |
|---|---|---|
| [1ATP](https://www.rcsb.org/structure/1ATP) | PKA + Mg₂ATP + PKI peptide | the canonical active complex; source of all PKA numbering |
| [1J3H](https://www.rcsb.org/structure/1J3H) | PKA apoenzyme (*apo* = nothing bound), open | pair with 1ATP to see lobe closure and salt-bridge formation |
| [1IEP](https://www.rcsb.org/structure/1IEP) | ABL1 + imatinib | the canonical DFG-out / type II structure |
| [7JXW](https://www.rcsb.org/structure/7JXW) | EGFR T790M | an αC-out EGFR (K–E distance 13.2 Å) |
| [3G51](https://www.rcsb.org/structure/3G51) | RSK2 + AMPPNP, 1.8 Å | reference geometry for the adenine–hinge hydrogen bonds |

[Kincore](https://dunbrack.fccc.edu/kincore/) will give you the conformational labels and
structure-derived residue numbers for any of these directly, e.g.
`https://dunbrack.fccc.edu/kincore/PDB/1IEPA?advanced=1`. It was the most reliable source
consulted for this file.

Next: [03-inhibitor-classes.md](03-inhibitor-classes.md) — what drugs do with all this.
