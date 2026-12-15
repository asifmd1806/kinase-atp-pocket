# 4. Cancer-relevant kinases

Ten kinases, their driver alterations, approved drugs, and what resistance does next.

## In plain words

Some cancers are caused by one kinase being stuck in the on position. Those are the ones
worth attacking with a kinase drug, because switching that kinase off switches the cancer
off — for a while. This file is ten such kinases and what happens when the drug stops
working.

The story is the same shape every time:

1. **A driver alteration** — a change in the DNA that leaves the kinase permanently on.
   It may be a single letter changed (a *point mutation*, written as `T315I`: residue 315
   was a threonine, T, and is now an isoleucine, I), or two genes joined into one that was
   never meant to exist (a *fusion*, written `BCR-ABL1`), or a piece of the gene skipped
   when it is read, or simply too many copies of a normal gene (*amplification*).
2. **A drug** that blocks it, and works.
3. **Resistance** — the tumour changes again, and the drug stops working. Usually within
   one to three years.
4. **A next drug**, designed around the specific way the first one failed.

The useful thing for prediction work is step 3, because resistance comes in a handful of
kinds that you can see in the structure:

- **The gatekeeper mutates.** The residue at the mouth of the back cavity becomes bigger,
  or changes ATP affinity, and drugs that reached past it stop working. This is the
  commonest kind, and the same position across different kinases.
- **The covalent handle disappears.** A drug that welds itself to a cysteine has nothing
  to weld to once that cysteine is mutated away.
- **The shape the drug needs stops happening.** A drug that only fits the switched-off
  shape fails if a mutation stops the kinase adopting it.
- **The cancer routes around the kinase entirely.** The kinase is still blocked; the
  signal arrives by another path. Nothing about the pocket can fix this, which is why
  it matters that you can tell these apart.

The tables below use clinical shorthand. The key:

| Abbreviation | Means |
|---|---|
| CML, ALL, AML | chronic myeloid, acute lymphoblastic, acute myeloid leukaemia — blood cancers |
| NSCLC, lung adeno | non-small-cell lung cancer, and its commonest subtype |
| CRC | colorectal cancer |
| GIST | gastrointestinal stromal tumour |
| MPN, PV, ET, MF | myeloproliferative neoplasms — bone-marrow disorders: polycythaemia vera, essential thrombocythaemia, myelofibrosis |
| MTC, MEN2 | medullary thyroid carcinoma, and the inherited syndrome it occurs in |
| HR+/HER2− | a breast-cancer subtype defined by which receptors the tumour carries |
| **TKI** | tyrosine kinase inhibitor — i.e. the drug |
| ITD, TKD | internal tandem duplication (a stretch of gene copied twice over), tyrosine kinase domain |
| Ph+ | carrying the Philadelphia chromosome, the BCR-ABL1 fusion |
| exon | one of the pieces a gene is made of; "exon 11" names which piece is altered |

Two measurements recur: **IC50** is how much drug it takes to halve the kinase's activity,
and an **IC50 shift** of 100× means the mutant needs a hundred times more drug than the
original did — which is the quantitative form of "the drug stopped working".

## Summary table

| Kinase | Cancer | Driver alteration | Approved inhibitors | Key resistance | What beats it |
|---|---|---|---|---|---|
| **BCR-ABL1** | CML, Ph+ ALL | BCR-ABL1 fusion, t(9;22) | imatinib, dasatinib, nilotinib, bosutinib, ponatinib, asciminib | **T315I** (gatekeeper) | **ponatinib**, **asciminib** |
| **EGFR** | NSCLC | exon 19 del, L858R (~90% of EGFR-mutant) | gefitinib, erlotinib → afatinib → **osimertinib** | **T790M** → then **C797S** | osimertinib for T790M; C797S largely unsolved |
| **ALK** | NSCLC | EML4-ALK fusion (~5% of NSCLC) | crizotinib → ceritinib, alectinib, brigatinib → lorlatinib | **L1196M**, **G1202R** | lorlatinib (broadest) |
| **BRAF** | melanoma, CRC, others | **V600E** | vemurafenib, dabrafenib, encorafenib | MAPK reactivation (not a pocket mutation) | add MEK inhibitor; + cetuximab in CRC |
| **CDK4/6** | HR+/HER2− breast | **no activating mutation** — amplification/dependency | palbociclib, ribociclib, abemaciclib | RB1 loss, CCNE1, CDK6 overexpression | nothing matched; all bypass |
| **KIT** | GIST | exon 11 (~60%), exon 9 (9–10%) | imatinib, sunitinib, regorafenib, ripretinib, avapritinib | V654, **T670** (gatekeeper), D816V | varies by exon — see below |
| **FLT3** | AML | **FLT3-ITD** (~25% of adult AML), TKD (~10%) | midostaurin, gilteritinib, quizartinib | **F691L** (gatekeeper), D835 | **nothing approved for F691L** |
| **MET** | NSCLC | **METex14 skipping** (3–4% of lung adeno) | capmatinib, tepotinib | D1228, Y1230 (type I); L1195, F1200 (type II) | **switch inhibitor class** |
| **RET** | thyroid, NSCLC | fusions (PTC, LUAD); point mutations (MTC/MEN2) | selpercatinib, pralsetinib | **G810** (*solvent front* — the rim of the pocket facing the water, where the drug pokes out) | nothing selective yet |
| **JAK2** | MPNs (PV, ET, MF) | **V617F** | ruxolitinib, fedratinib, pacritinib, momelotinib | **non-genetic "persistence"** | type II JAK2 (preclinical only) |

Now the detail, because the interesting part is always *why*.

---

## BCR-ABL1 — the template case

**Driver.** The Philadelphia chromosome translocation t(9;22) fuses BCR to ABL1. The
mechanistic detail worth knowing: **the fusion deletes ABL1's myristoylated N-terminus**,
which normally folds back into a C-lobe pocket and autoinhibits the kinase
([NEJM 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC7724923/)). The oncogene is as much
a deletion of a brake as an addition of an accelerator.

**Resistance mutations by drug** — the best-verified table is
[Soverini 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6894351/), Table 1 ("mutations
poorly sensitive to each TKI"):

| Drug | Resistant mutations |
|---|---|
| Imatinib | M244V, G250E, Q252H, Y253F/H, E255K/V, D276G, F311L, **T315I**, F317L, M351T, E355G, F359V, L384M, L387F, H396R/P, E459K, F486S |
| Dasatinib | V299L, **T315I**, T315A, F317L/V/I/C |
| Nilotinib | Y253H, E255K/V, **T315I**, F359V/I/C |
| Bosutinib | E255V, E255K, V299L, **T315I** |
| Ponatinib | T315M, T315L |

T315I appears in every row but ponatinib's. Soverini state it verbatim: T315I *"impairs the
binding of imatinib and all second-generation TKIs, and may be overcome only by
ponatinib."* It accounts for roughly **20% of mutated cases**.

**What beats T315I, and how:**

- **Ponatinib** — its rigid alkyne (ethynyl) linker threads past the bulky isoleucine where
  an amide linker cannot.
- **Asciminib** — binds the myristoyl pocket, which T315I does not touch. Its in vitro IC50
  shift for T315I is only **~8–12×**, versus **100–1000×** for imatinib, bosutinib,
  dasatinib and nilotinib
  ([Innes & Milojkovic 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11518997/)).
  Clinically it needed escalated dosing (200 mg twice daily); NEJM reported major molecular
  response in **5/18 (28%)** of chronic-phase T315I patients at 12 months.

**Asciminib resistance — the second-order story.** Because asciminib binds a different
pocket, resistance lands in different places: **A337V (>500×), P465S (>500×), I502L (~50×)**,
plus V468F, P465L, A337T and M244V (~20×) in or near the myristoyl pocket. Kinase-domain
mutations also matter: F359I (>500×), F317L (~20 to >300×), and the compound T315I/M351T
(>500×). NEJM separately reported **G463S** emerging, with myristoyl-pocket mutations in
4/86 asciminib-treated patients.

**And the reciprocal result is the whole argument for combination therapy:** asciminib
resistance via the myristoyl-pocket mutant **A337V can be overcome with dasatinib**
([source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11854241/)). ATP-site and allosteric
resistance are **non-overlapping** — which is exactly why
[PDB 5MO4](https://www.rcsb.org/structure/5MO4) has asciminib and nilotinib bound to the
same protein.

⚠️ F497L is sometimes cited as an asciminib-resistance mutation; it could not be verified
here. Don't state it.

Asciminib (Scemblix) was approved **29 Oct 2021** — accelerated approval for Ph+ CML-CP
after ≥2 TKIs, and a separate full approval for CML-CP **with T315I**
([FDA](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-asciminib-philadelphia-chromosome-positive-chronic-myeloid-leukemia)).

## EGFR — escalation, and allelic phase

*Allelic phase* means which copy of the gene a mutation sits on. Everyone has two copies
of each gene. Two mutations on the **same** copy (*cis*) are in the same protein molecule;
on **opposite** copies (*trans*) they are in different molecules, and the cell makes some
of each. That distinction decides whether two drugs together can work, as below.

Source for this section unless noted:
[He 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8562388/).

**Drivers.** ~20% of NSCLC carries activating EGFR mutations; **exon 19 deletions plus
L858R are ~90% of those**. Exon 20 insertions are ~9% and a primary-resistance problem.
Uncommon activating variants: G719X, L861Q, S768I.

**Generations.** 1st (gefitinib, erlotinib) reversible ATP-competitive → 2nd (afatinib,
dacomitinib) irreversible, broader HER-family, more toxicity → 3rd (osimertinib)
irreversible, covalently binds C797, ~200× more potent against L858R/T790M than wild type.

**Step 1: T790M.** ~50–60% of first/second-generation resistance. Mechanism is increased
ATP affinity plus some steric hindrance — see the numbers in
[02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md). Osimertinib was designed against it.

**Step 2: C797S** — deletes the cysteine osimertinib bonds to. **And here the allelic
configuration decides the treatment:**

| Configuration | Frequency | Consequence |
|---|---|---|
| **cis** with T790M | ~85% | resistant to 1st, 2nd **and** 3rd generation |
| **trans** | ~10% | **sensitive to a combination of 1st- and 3rd-generation TKIs** |

> **Engineering analogue.** Same two mutations, different phase, completely different
> behaviour. If they are on the same copy of the gene, no existing drug binds that
> molecule; if on opposite copies, each drug handles one copy and the combination works.
> Genotype alone is insufficient — you need the phase.

**Fourth-generation attempts against C797S:** EAI045 (allosteric, needs cetuximab;
ineffective against Ex19del/C797S/T790M), BLU-945 (preclinical), TQB3804 (Phase I),
brigatinib + cetuximab (5-patient series, median PFS 14 months).

## ALK — and resistance that runs backwards

Source: [Elshatlawy & Bayliss 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10257413/).

**Driver:** EML4-ALK fusion from a chromosome 2p inversion, identified 2007, driver in
~5% of all NSCLC.

**Resistance matrix** (Table 3; "—" where the paper did not assess):

| Mutation | Resistant to | Still active |
|---|---|---|
| **L1196M** (gatekeeper) | crizotinib, alectinib | ceritinib |
| **G1202R** (solvent front) | crizotinib, ceritinib, alectinib, brigatinib | — |
| I1171T/N/S | crizotinib, alectinib | ceritinib |
| V1180L | crizotinib, alectinib | ceritinib |
| C1156Y, L1152P/R, I1151T | crizotinib, ceritinib | — |
| G1269A | crizotinib | ceritinib |
| S1206C/Y, E1210K, D1203N | crizotinib, brigatinib | ceritinib, alectinib |
| **L1198F** | **lorlatinib** | **crizotinib** |
| **L1256F** | **lorlatinib** | **alectinib** |
| G1202R + S1206Y (cis) | lorlatinib | — |

**The beautiful result: L1198F causes lorlatinib resistance but restores crizotinib
sensitivity.** Resistance can run backwards. That argues for re-biopsy and sequencing
rather than monotonic escalation to the newest drug.

⚠️ Lorlatinib inhibits more ALK mutants than the others, but Table 3 marks **no specific
mutation as "active" for lorlatinib** — don't overstate it.

Structures: [2XP2](https://www.rcsb.org/structure/2XP2) (crizotinib),
[4CLJ](https://www.rcsb.org/structure/4CLJ) (lorlatinib on L1196M — the page names the
compound PF-06463922, not lorlatinib).

## BRAF — where resistance is not a pocket mutation

Source: [Poulikakos 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9616966/).

Recurrent BRAF mutations occur in ~6% of human cancers. ⚠️ Per-cancer frequencies
(melanoma ~50%, CRC ~10%) are widely quoted but were not verified here.

**The class I/II/III scheme is the key nuance, and it means "BRAF-mutant" is not one
thing:**

- **Class I (V600)** — signals as a **hyperactive monomer**. The target of all current
  inhibitors.
- **Class II/III (non-V600)** — activate RAF by **dimerisation**, and are **predicted
  resistant to current clinical RAF inhibitors**, because those inhibitors are
  monomer-selective (see [03-inhibitor-classes.md](03-inhibitor-classes.md)).

**Paradoxical MAPK activation — get this right, it is commonly misstated.** In cells with
**wild-type BRAF**, inhibitor binding recruits inactive RAF to active RAS; the inhibitor
cannot occupy both protomers of the resulting dimer; and RAS/MAPK signalling is *activated*.
Clinical correlate: secondary cutaneous squamous cell cancers, which BRAF+MEK combination
reduces.

**Resistance is MAPK reactivation, not a gatekeeper mutation:** RTK upregulation, acquired
RAS mutations, splice variants that dimerise constitutively, BRAF amplification, and relief
of ERK-mediated negative feedback.

**Why CRC is different:** RAF inhibition releases EGFR feedback, reactivating the pathway.
**Encorafenib + cetuximab** was approved for BRAF V600E metastatic CRC in 2020 (BEACON
doublet ORR 20%). The trametinib label states plainly it **is not indicated for colorectal
cancer** because of known intrinsic resistance to BRAF inhibition
([label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0002ad27-779d-42ab-83b5-bc65453412a1)).

## CDK4/6 — the one that breaks the pattern

Source: [Gomes 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10571967/).

**There is no typical activating point mutation.** The driver mechanism is
**amplification/overexpression of CDK4, CDK6 and cyclin D** plus upstream pathway
dysregulation. These are not mutation-matched drugs in the BCR-ABL sense; they exploit a
**pathway dependency**.

**Biology:** CDK4 and CDK6 are the kinases that let a cell start copying its DNA. Paired
with a partner protein (cyclin D) they phosphorylate a brake protein called Rb; the
phosphate makes Rb let go of a transcription factor called E2F, and E2F starts the copying.
In short: cyclin D + CDK4/6 phosphorylate **Rb** → release **E2F** → the cell passes the
G1→S checkpoint and divides.
E2F targets include cyclin E1/E2, which activate CDK2, which further phosphorylates Rb.
That feed-forward loop is exactly why CCNE1 amplification causes resistance.

**Why HR+/HER2− breast cancer:** ER/PR signalling raises cyclin D1 activity, and **Rb is
generally still functional** — the drug acts *through* Rb, so it needs Rb intact.

| Drug | CDK4 IC50 | CDK6 IC50 | Approved |
|---|---|---|---|
| Palbociclib | 11 nM | 16 nM | Feb 2015 |
| Ribociclib | 10 nM | 39 nM | Mar 2017 |
| Abemaciclib | 2 nM | 10 nM (+ CDK9 at 57 nM) | Feb 2018 |

⚠️ The paper does not assign a type number; calling them type I is a reasonable inference,
not a citation.

**Resistance is all bypass** — nothing happens to the pocket, the cell just stops needing
the kinase: RB1 loss-of-function — the brake itself is gone, so there is nothing left to
phosphorylate and nothing a drug could usefully block (6/127, 4.7% of PALOMA-3 ctDNA),
CCNE1 high expression (associated in NeoPalAna and PALOMA-3 but **not** in PALOMA-2 or
MONALEESA-2 — inconsistent), CDK6 overexpression driven partly by FAT1 loss, and
PI3K/AKT/mTOR activation. CCND1 amplification was **not** associated with PFS. Acquired
CDK4/CDK6 point mutations are not established.

**Why this file includes it:** a prediction pipeline built around "driver mutation →
matched inhibitor → resistance mutation" will produce nothing useful for CDK4/6, and
CDK4/6 inhibitors are among the most commercially successful kinase drugs ever. Dependency
targets are a different problem shape.

## KIT — resistance clusters in two places

Source: [Mathias-Machado 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9656487/).

**Primary activating mutations** (KIT and PDGFRA are mutually exclusive):
KIT exon 11 **~60%** of GISTs (deletions at codons 557/558 are more aggressive);
KIT exon 9 **9–10%** (mainly small/large bowel, **less responsive to standard-dose
imatinib** — a dose problem, not a drug problem); exon 13 and 17 each <1%;
**PDGFRA exon 18 13–14%**, mostly **D842V**.

**Secondary resistance clusters into exactly two regions, and that is itself the lesson:**
the **ATP-binding pocket** (exons 13–14: V654, T670) and the **activation loop**
(exons 17–18: D816, D820, N822, Y823, A829). Resistance lands either where the drug binds
or where the conformation is set.

| Mutation | Covered by | Not covered |
|---|---|---|
| exon 13 (V654) | sunitinib, ripretinib | imatinib, regorafenib |
| exon 14 (**T670**, gatekeeper) | sunitinib, regorafenib, ripretinib, ponatinib, avapritinib | imatinib |
| exon 17 **D816V** | ponatinib, ripretinib, avapritinib | all other TKIs |
| exon 17 D820, N822, Y823 | regorafenib, ripretinib | imatinib, sunitinib |
| exon 18 A829 | regorafenib, ripretinib | imatinib, sunitinib |
| **PDGFRA D842V** | **avapritinib only** | imatinib, sunitinib, regorafenib, ripretinib |

Avapritinib in PDGFRA D842V GIST: **ORR 84%** (NAVIGATOR). ⚠️ The paper's Table 1 and text
disagree slightly on regorafenib/ripretinib versus D816.

## FLT3 — the clearest clinical type I vs type II distinction

Source: [Zhao 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC9846716/).

**Drivers:** FLT3-ITD (internal tandem duplication) in ~25% of adult AML; FLT3-TKD point
mutations in ~10%.

**This is the best kinase for seeing why binding class matters clinically:**

| Class | Drugs | Active against |
|---|---|---|
| **Type I** (ATP site, binds active *and* inactive) | midostaurin, gilteritinib, crenolanib, lestaurtinib | **ITD and TKD** (gilteritinib explicitly covers D835Y) |
| **Type II** (adjacent site, inactive conformation only) | sorafenib, quizartinib | **reduced or no affinity for TKD**; fails on ITD + TKD co-mutation |

⚠️ This source says "adjacent site in the inactive conformation", **not "DFG-out"** — don't
quote it as saying DFG-out.

**Resistance: F691L (gatekeeper) defeats both type I and type II, and no approved drug
overcomes it.** Preclinical answer: **FF-10101**, which covalently binds C695 and is
unaffected by F691L.

⚠️ This review predates quizartinib's approval. **FDA approved quizartinib (VANFLYTA)
20 July 2023** for newly diagnosed FLT3-ITD-positive AML, alongside the LeukoStrat CDx
FLT3 Mutation Assay
([FDA](https://www.fda.gov/drugs/drug-approvals-and-databases/fda-approves-quizartinib-newly-diagnosed-acute-myeloid-leukemia)).

## MET — a deleted garbage collector, and reciprocal resistance

Source: [Drusbosky 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8381548/).

**The driver mechanism is genuinely elegant.** MET exon 14 encodes **Y1003, the binding
site for the ubiquitin ligase CBL**, which marks MET for degradation. Splice-site
alterations that skip exon 14 remove that regulation, so MET accumulates and signals.

> **Engineering analogue.** It is not a broken accelerator. It is a deleted garbage
> collector — the object is never freed.

**Frequency:** ~3–4% of lung adenocarcinomas. MET *amplification* is separate, associated
with EGFR-TKI resistance, and responds poorly to MET inhibitors.

**Inhibitors** (this review uses its own Ia/Ib/II taxonomy, worth noting as yet another
numbering scheme): crizotinib = type Ia; capmatinib, tepotinib, savolitinib = type Ib;
cabozantinib, glesatinib, merestinib = type II.

**Resistance is reciprocal — and this is the best counterpoint to the ALK/EGFR "escalate
forever" narrative:**

| Mutation | Defeats | Does not defeat |
|---|---|---|
| D1228, Y1230 | **type I** | type II (cabozantinib retains activity) |
| G1163R (solvent front) | crizotinib only | type Ib, type II |
| L1195, F1200 | **type II** | type I |

Type I resistance mutations and type II resistance mutations sit at **different residues**,
so you can alternate classes rather than escalate. That is a structurally grounded
sequencing strategy, not a guess.

⚠️ The paper names residues D1228, Y1230, G1163R, L1195, F1200 but does not individually
name the specific substitutions (D1228N/V/H, Y1230C/H) in the text read.

## RET — two diseases, two mechanisms, and resistance that moved house

Source: [Liu 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC8992479/).

**Two completely different driver mechanisms:**

- **Fusions** — ~20% of papillary thyroid carcinoma, 1–2% of lung adenocarcinoma. Most
  common: CCDC6-RET, KIF5B-RET, NCOA4-RET.
- **Point mutations in MTC/MEN2** — MEN2A mutations cluster in **extracellular
  cysteine-rich-domain cysteines** (C609, C611, C618, C620, C630, C634), which force
  ligand-independent disulfide dimerisation and **do not touch the ATP pocket at all**.
  MEN2B mutations are in the kinase domain, notably **M918T**.

**Drugs:** selpercatinib (ORR 68% in RET-fusion+ NSCLC, 85% treatment-naïve), pralsetinib
(ORR 58% NSCLC, 56% MTC). Multikinase: cabozantinib, vandetanib.

**The narrative worth keeping:**

| Mutation | Defeats | Survives |
|---|---|---|
| **V804L/M** (gatekeeper) | cabozantinib, vandetanib, lenvatinib, nintedanib | **selpercatinib, pralsetinib — designed to tolerate V804** |
| **G810C/S/R** (solvent front) | **selpercatinib** | — |

The selective RET inhibitors **solved** the gatekeeper problem by design, and resistance
promptly moved to a **different structural location — the solvent front**. Resistance
follows the drug.

## JAK2 — resistance without mutation

**Diseases are myeloproliferative neoplasms, not solid tumours**: polycythaemia vera,
essential thrombocythaemia, myelofibrosis. **JAK2, CALR or MPL mutations are present in
>90% of myelofibrosis patients**
([Waksal 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8387309/)). **JAK2 V617F** is the
gain-of-function driver, identified 2005.

⚠️ Per-disease V617F frequencies (~95% PV, ~50–60% ET/MF) are widely quoted but were not
verified here.

**Drugs:** ruxolitinib (JAK1/JAK2, approved 2011), fedratinib (JAK2/FLT3, approved Aug
2019), pacritinib, momelotinib. ⚠️ The last two are now approved but their dates and
indications were not verified here.

**The conceptually important point: JAK2 resistance is mainly NOT by kinase-domain
mutation.** The mechanism is **"persistence"** — a reversible, non-genetic adaptation
([Meyer & Levine, *Cancer Cell* 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4503933/)):

- type I inhibitors (ruxolitinib, CYT387, BMS911543, SAR302503) drove MPN cells into a
  persistent state with **5–30× higher IC50**, and cells were **cross-persistent to other
  type I inhibitors**
- mechanism — and note that nothing here is a mutation, which is why a sequencing test
  cannot see it coming: **JAK2 pairs up with its relatives JAK1 or TYK2, each partner
  phosphorylates the other (that is what "in trans" means here), and
  is reactivated.** The pathway routes around the drug without mutating the target
- **CHZ868**, which binds JAK2 in the inactive conformation (type II), retained potency
  (IC50 5–16× lower than type I in persistent cells), abolished activation-loop
  phosphorylation within the heterodimers, and **reduced mutant allele burden** in PV and
  MF mouse models — which type I inhibitors did not

⚠️ All preclinical. **There is no approved type II JAK2 inhibitor.** The paper applies the
"DFG-out" label to an earlier compound (BBT594), not to CHZ868, whose type II mechanism is
inferred from phosphorylation patterns.

> **Engineering analogue.** This is a failover path, not a code change. The system detects
> that one component is blocked and routes the same signal through a sibling. Nothing in the
> genome changed, so sequencing the target tells you nothing.

Why it matters here: ruxolitinib shrinks spleens and relieves symptoms without eradicating
the clone. "Inhibits the driver kinase" ≠ "cures the disease", and **conformational class
can change the depth of response, not just the spectrum**.

---

## What this table is, for the project

Part B is effectively a **labelled dataset**: (kinase, mutation, inhibitor, resistant or
not). It is small, hand-curated and biased toward well-studied kinases — but it is real,
checkable, and the labels are clinical rather than assay artefacts. See
[09-experiments.md](09-experiments.md) for what to do with it.

Next: [05-reframing-the-question.md](05-reframing-the-question.md).
