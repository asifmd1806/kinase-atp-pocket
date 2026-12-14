# 1. What a kinase is and why it matters

## The reaction

A protein kinase takes the terminal (γ) phosphate off ATP and attaches it to a
serine, threonine or tyrosine side chain on another protein. ADP leaves. That is the
whole job.

```
substrate-OH  +  ATP  →  substrate-O-PO₃²⁻  +  ADP  +  H⁺
```

Mechanistically it is an in-line nucleophilic substitution on the γ-phosphorus. A
conserved aspartate (the "HRD aspartate", see
[02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md)) acts as a catalytic base: it pulls
the proton off the substrate's hydroxyl so the oxygen can attack the phosphate.
([M-CSA entry 757](https://www.ebi.ac.uk/thornton-srv/m-csa/entry/757))

## What the phosphate does to the target protein

Attaching a phosphate does three things, and the third is the one people usually
under-rate:

**It adds charge.** The phosphoryl group carries roughly −2 at physiological pH and can
form salt bridges and hydrogen-bond networks with nearby residues. Arginine binds a
phosphorylated side chain more strongly than lysine does.
([Nishi 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4124799))

**It sometimes changes shape.** Sometimes dramatically — phosphorylating Ser14 of
glycogen phosphorylase displaces its N-terminal region by nearly 50 Å. But a large
survey found only **13% of proteins showed backbone RMSD ≥ 2 Å** between the
phosphorylated and unphosphorylated forms. So conformational switching is the exception,
not the rule. (same source)

**It creates a binding site.** This is the main mechanism. Phospho-tyrosine is read by
SH2 and PTB domains; phospho-serine and phospho-threonine by 14-3-3, FHA and BRCT
domains. The phosphate is a **recognition tag**, and the domains that read it are
*readers*, the kinases are *writers*, and phosphatases are *erasers*.

> **Engineering analogue.** Phosphorylation is closer to setting a flag or a header field
> than to recompiling a function. Most of the time the protein's shape barely changes;
> what changes is which other components will now bind to it. The signalling network is
> built out of write/read/erase on these flags.

## Ser/Thr versus Tyr

In human cells the measured split of phosphosites is roughly **86% serine, 12%
threonine, 2% tyrosine**
([Olsen 2006, via BioNumbers 111946](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=111946)).
Serine/threonine phosphorylation is evolutionarily older and far more common;
tyrosine phosphorylation expanded with the first multicellular animals
([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3415845)).

Tyrosine kinases are over-represented in cancer drug targets relative to their numbers,
which is why most of [04-cancer-kinase-table.md](04-cancer-kinase-table.md) is tyrosine
kinases.

## How many kinases are there

The landmark census (Manning et al., *Science* 2002) counted **518** human protein
kinases: 478 "eukaryotic protein kinase" (ePK) superfamily members plus 40 atypical
kinases, about 1.7% of all predicted human genes
([via Hanks 2003](https://pmc.ncbi.nlm.nih.gov/articles/PMC156577)).

Later counts differ, and the differences are worth knowing because papers quote them
interchangeably:

| Count | What it counts | Source |
|---|---|---|
| 518 | Manning 2002 census (478 ePK + 40 atypical) | [Hanks 2003](https://pmc.ncbi.nlm.nih.gov/articles/PMC156577) |
| 535 | later kinome count | [Wilson et al.](https://researchonline.ljmu.ac.uk/id/eprint/21685/1/New%20perspectives%20opportunities%20and%20challenges%20in%20exploring%20the%20human%20protein%20kinome.pdf) |
| 437 | catalytically *competent* kinase domains | [Faezov & Dunbrack 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10401967) |
| ~50–56 | pseudokinases (fold without catalytic activity) | Wilson et al.; [Kincore](https://dunbrack.fccc.edu/kincore/) |

Safest phrasing: **"around 500, counted differently by different sources."** Don't
quote a precise number without saying which denominator it uses.

### The seven groups

The kinome splits into groups by sequence similarity of the catalytic domain. Counts
below are of the 428 ePKs with known or likely kinase function
([Hanks 2003, Table 2](https://genomebiology.biomedcentral.com/track/pdf/10.1186/gb-2003-4-5-111)):

| Group | n | What it is | Examples |
|---|---|---|---|
| **TK** | 84 | tyrosine kinases | ABL1, EGFR, ALK, JAK2 |
| **CAMK** | 66 | calmodulin-dependent | CaMK2α, CHK1 |
| **AGC** | 61 | PKA, PKG, PKC families | PKA, AKT1, ROCK1 |
| **CMGC** | 61 | CDK, MAPK, GSK, CLK | CDK2, ERK1, GSK3B |
| **STE** | 45 | MAPK-cascade kinases | MEK1, PAK1 |
| **TKL** | 37 | "tyrosine kinase-like" | BRAF, RAF1, TGFβR1 |
| **CK1** | 11 | casein kinase 1 | CK1α, CK1δ |
| Other | 81 | outside the main branches | — |
| Atypical | 40 | little ePK sequence similarity | PI3K-family |

⚠️ The TK count is given as **84** here but **90** in Hunter 2014's version of the same
kinome tree ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3996475)) — both trace
back to Manning 2002, counted over different denominators.

**Why the groups matter for this project:** they are the only sane basis for a
cold-target data split. Kinase catalytic domains within a group are homologous by
construction, so a random train/test split on kinases leaks heavily. See
[08-evaluation-and-leakage.md](08-evaluation-and-leakage.md).

## The drug landscape, in one line

Around **80 FDA-approved drugs target about two dozen protein kinases, 69 of them for
cancer** ([Roskoski 2024](https://doaj.org/article/37a596467db74f7cab452973739ae8d5)).
Approved plus investigational agents between them cover only about **30% of the human
kinome** ([Attwood 2021](https://link.springer.com/article/10.1038/s41573-021-00252-y)).

So: a mature, commercially huge field, built on a small fraction of the available
targets. The unexplored 70% is partly biology (many kinases are not disease drivers) and
partly data scarcity — see the structural coverage numbers in
[06-data-sources.md](06-data-sources.md).

## The shape of a kinase domain

Every protein kinase catalytic domain has the same **bilobal fold**
([Taylor & Kornev 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3084033)):

- **N-lobe** — five β-strands in a fairly rigid antiparallel sheet, plus the **αC helix**.
  Smaller, and it moves.
- **C-lobe** — mostly α-helical (helices αD through αI) plus a small β-sheet. Larger and
  more stable; holds the catalytic machinery and the substrate docking surface.
- **The cleft between them** is the ATP binding site.

> **Engineering analogue.** The C-lobe is the stable platform holding the catalytic
> machinery and the substrate-docking surface. The N-lobe is a hinged lid that clamps
> down over ATP. Catalysis requires the lid closed and a specific set of internal
> contacts assembled; everything about kinase regulation and kinase drugs comes down to
> whether that assembly happens.

Lobe closure is what builds a competent active site. In PKA it depends on
phosphorylation of Thr197 in the activation loop
([Jura 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3175429)) — i.e. the kinase itself
is switched on by a phosphate written by another kinase. Kinase cascades are built this
way.

Next: [02-atp-pocket-anatomy.md](02-atp-pocket-anatomy.md) — what is actually inside
that cleft.
