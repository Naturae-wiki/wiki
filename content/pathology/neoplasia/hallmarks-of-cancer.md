---
id: pathology/neoplasia/hallmarks-of-cancer
title: "Hallmarks of cancer"
summary: "The capabilities cancer cells acquire, such as sustained growth signalling, evading growth suppressors and cell death, unlimited replication, angiogenesis, invasion and immune evasion."
prerequisites: [pathology/neoplasia/benign-and-malignant-tumours, pathology/cell-injury/apoptosis]
tags: [pathology, neoplasia, cancer, telomerase, angiogenesis, immune-evasion]
aliases: [caratteristiche distintive del cancro, segni distintivi del cancro, hallmarks del cancro]
references:
  - title: "The Hallmarks of Cancer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/The_Hallmarks_of_Cancer"
    license: "CC-BY-SA-4.0"
    note: "The six hallmarks of 2000, additions of 2011, mechanisms and examples, telomerase and alternative lengthening, criticisms by Lazebnik and by Sonnenschein and Soto."
  - title: "Current and Emerging Treatment Paradigms in Colorectal Cancer: Integrating Hallmarks of Cancer"
    author: "C. Salva de Torres, I. Baraibar, N. Saoudi González, J. Ros, F. Salva, M. Rodríguez-Castells, A. Alcaraz, A. García, J. Tabernero, E. Élez"
    url: "https://doi.org/10.3390/ijms25136967"
    license: "CC-BY-4.0"
    note: "Hallmarks applied to colorectal cancer, later additions to the list, RAS signalling, aerobic glycolysis, VEGF, PD-1 and PD-L1, mismatch repair."
  - title: "Cell Immortalization: In Vivo Molecular Bases and In Vitro Techniques for Obtention"
    author: "J. C. de Bardet, C. R. Cardentey, B. L. González, D. Patrone, I. L. Mulet, D. Siniscalco, M. L. A. Robinson-Agramonte"
    url: "https://doi.org/10.3390/biotech12010014"
    license: "CC-BY-4.0"
    note: "Limit of about 50 to 60 divisions, telomere erosion, share of cancers with telomerase or alternative lengthening, role of p53 and Rb."
  - title: "Vascular Endothelial Cells: Heterogeneity and Targeting Approaches"
    author: "J. K. Hennigs, C. Matuszcak, M. Trepel, J. Körbelin"
    url: "https://doi.org/10.3390/cells10102712"
    license: "CC-BY-4.0"
    note: "Tumour vessels: excessive random branching and gaps between endothelial cells, with poorly supplied, hypoxic areas."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
There are hundreds of kinds of cancer, and the mutations found in them differ from one person to the next. Yet all the tumours must solve the same problems. A body has many locks that stop a cell from multiplying at the expense of the others, and a cancer is a lineage that has opened a whole series of them. In 2000 Douglas Hanahan and Robert Weinberg proposed to describe cancer by these solutions, which they called **hallmarks**: not which genes are altered, but what the cells have become able to do. This page goes through the list, shows with a calculation why one lock is not enough, and discusses what the scheme leaves out.

## The idea

A **hallmark** is a capability, acquired during the development of a tumour, that helps the cells to survive, multiply or spread. The first paper named six. A second, in 2011, added two more, and two **enabling characteristics**, conditions that make it easier to acquire the others.

![Above, three boxes. Keep dividing: growth signals always on, growth brakes ignored, cell death resisted, unlimited divisions. Keep supplied: new blood vessels, energy use rewired. Spread and hide: invasion and metastasis, escape from immune attack. Below them a dashed box: enabled by genome instability and mutation, and by inflammation that promotes the tumour. Lower panel, a graph of the rounds of division needed to go from 1 to a billion cells against the share of new cells lost in each round: 30 at no loss, 62 at 30 %, without limit at 50 %. A band marks 50 to 60 divisions, where normal human cells in culture stop.](../../../figures/pathology/neoplasia/hallmarks-and-division-limit.svg)

## Keep dividing

**1. Sustained growth signalling.** A normal cell divides only when growth factors tell it to. A cancer cell supplies the signal itself: it makes its own growth factor, displays too many receptors, or has a relay stuck in the "on" position. The classic relay is **RAS**, a protein that passes the message on from receptors and should switch itself off after a moment; common mutations prevent this.

**2. Evading growth suppressors.** Brakes exist beside the accelerators. The protein **RB** holds the cell before DNA replication, and **p53** halts it when DNA is damaged. Many cancers lose one or both. Normal cells also stop when they touch their neighbours, and cancer cells often ignore this contact.

**3. Resisting cell death.** Excess growth signals and broken DNA should trigger [apoptosis](../cell-injury/apoptosis.md). Loss of p53 removes the alarm, and an excess of BCL-2 blocks the execution.

**4. Unlimited replication.** Normal human cells in culture stop after some 50 to 60 divisions (some sources say up to 70), the **Hayflick limit**. The ends of the chromosomes, the **telomeres**, shorten each time DNA is copied, and very short ones are read as damage. An estimated 85 to 90 % of cancers escape by switching on **telomerase**, the enzyme that rebuilds telomeres; most of the others copy telomeres from one another.

## Keep supplied

**5. Angiogenesis.** Oxygen diffuses only a fraction of a millimetre through living tissue. A larger tumour needs vessels, and obtains them by releasing signals such as **VEGF**. The new vessels are often irregular and leaky, so parts of the tumour remain short of oxygen.

**6. Rewired metabolism.** Many cancer cells turn much glucose into lactate even when oxygen is available: **aerobic glycolysis**, or the Warburg effect. This yields 2 ATP per glucose instead of about 30 (see [cellular energy metabolism](../../physiology/cell-physiology/cellular-energy-metabolism.md)). It looks wasteful, but a cell about to divide also needs building material, and intermediates of glycolysis provide it. Mitochondria usually still work. The high uptake of glucose is what makes many tumours visible in PET scans with a labelled glucose analogue.

## Spread and hide

**7. Invasion and metastasis.** Cells loosen their contacts, for instance by losing the adhesion protein E-cadherin, digest the matrix and move. This is the capability that defines malignancy, as explained under [benign and malignant tumours](benign-and-malignant-tumours.md).

**8. Evading the immune system.** Altered proteins can betray a cancer cell to T cells. Cells survive if they stop displaying fragments of them on MHC class I molecules, or if they carry **PD-L1**, which engages a natural brake on T cells.

## What makes the rest possible

**Genome instability.** Mutations are rare in normal cells because DNA is repaired. If a repair system fails, as mismatch repair does in some colorectal cancers, variation increases, and with it the chance that some cell acquires the next capability.

**Tumour-promoting inflammation.** Immune cells attracted to a tumour can feed it with growth factors, vessel-forming signals and enzymes that open the matrix.

A later revision proposed further candidates: plasticity of cell identity, epigenetic change without mutation, the microbes of the body, and senescent cells in the tissue.

## Worked example: why immortality is needed

Take $10^9$ cells, roughly a cubic centimetre, as the size of a small detectable tumour. If one cell divides and all descendants survive, the number of rounds is $\log_2 10^9 = 29.9$, well below the limit of 50 to 60. Why, then, would a tumour need telomerase?

Because cells die. Suppose that in each round a share $f$ of the newly formed cells is lost. The population is multiplied by $2(1-f)$ per round, and the number of rounds becomes

$$
n = \frac{\ln 10^9}{\ln\,[\,2(1-f)\,]} .
$$

| Share lost $f$ | Factor per round | Rounds $n$ |
|---|---|---|
| 0 | 2.0 | 30 |
| 0.20 | 1.6 | 44 |
| 0.30 | 1.4 | 62 |
| 0.40 | 1.2 | 114 |
| 0.45 | 1.1 | 217 |

With a loss of 30 % the tumour already reaches the limit before it is a centimetre across.

**Checks.** For $f = 0$ the formula returns the plain doubling. At $f = 0.5$ the factor is 1: every division replaces one loss, the logarithm vanishes and $n$ is infinite. That is the state of a normal tissue in balance. For $f > 0.5$ the clone dies out.

The table shows how hallmarks work together. Resisting death lowers $f$, and so saves divisions. Telomerase removes the ceiling. The model assumes that all cells divide in step and with the same $f$, which no real tumour does, and that the limit measured in culture applies in the body.

## Misconceptions and limits

**"Eight hallmarks mean eight mutations."** One change can confer several capabilities, as loss of p53 does, and one capability may need several changes. Some arise without a mutation at all.

**"They are acquired in a fixed order."** The order varies among tumours, and not every cell of a tumour has them all.

**"Each hallmark is found only in cancer."** Placenta and healing wounds invade and grow vessels, stem cells have telomerase, and activated lymphocytes use aerobic glycolysis. Yuri Lazebnik pointed out in 2010 that five of the original six also occur in benign tumours, and that only invasion and metastasis set cancer apart.

**"Cancer is only a matter of the cancer cell."** A tumour also contains fibroblasts, vessels and immune cells, which can help or hinder it. Some critics go further and regard cancer as a disease of tissue organisation rather than of single cells.

**"A hallmark is a target, so blocking it cures."** Treatments have been designed against most of them, with results that vary greatly by tumour, and cells can find another way to the same capability.

**A list, not a theory.** The scheme organises knowledge. It does not predict which tumour will arise, or when, and the number of items is partly a matter of choice.

## Place in the wiki

The page gathers what [benign and malignant tumours](benign-and-malignant-tumours.md) and [apoptosis](../cell-injury/apoptosis.md) prepared. *Oncogenes and tumour suppressor genes* treats the genes behind points 1 to 3, *multistep carcinogenesis* the succession of changes, and *invasion and metastasis* point 7.
