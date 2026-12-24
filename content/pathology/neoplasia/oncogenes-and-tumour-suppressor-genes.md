---
id: pathology/neoplasia/oncogenes-and-tumour-suppressor-genes
title: "Oncogenes and tumour suppressor genes"
summary: "How gain-of-function mutations turn proto-oncogenes into oncogenes, how loss of both copies of tumour suppressor genes such as TP53 and RB removes growth brakes, and the two-hit model."
prerequisites: [pathology/neoplasia/hallmarks-of-cancer]
tags: [pathology, neoplasia, oncogene, tumour-suppressor, tp53, rb1, two-hit-model]
aliases: [oncogeni e geni oncosoppressori, oncosoppressori, ipotesi dei due colpi]
references:
  - title: "Exploring the Genetic Orchestra of Cancer: The Interplay Between Oncogenes and Tumor-Suppressor Genes"
    author: "S. R. Singh, R. Bhaskar, S. Ghosh, B. Yarlagadda, K. K. Singh, P. Verma, S. Sengupta, M. Mladenov, N. Hadzi-Petrushev, R. Stojchevski, J. K. Sinha, D. Avtanski"
    url: "https://doi.org/10.3390/cancers17071082"
    license: "CC-BY-4.0"
    note: "Ways of activating oncogenes with KRAS, HER2, MYC and BCR-ABL, RB and E2F, p53 and MDM2, gatekeepers and caretakers, silencing by methylation, frequencies."
  - title: "Genetics of Retinoblastoma: An Overview and Significance of Genetic Testing in Clinical Practice"
    author: "K. K. Abu-Amero, A. A. Kondkar, N. A. M. Almontashiri, A. M. Khan, A. M. Y. Maktabi, S. Hameed, S. AlMesfer"
    url: "https://doi.org/10.3390/genes16091031"
    license: "CC-BY-4.0"
    note: "Incidence, heritable and non-heritable forms, share of bilateral and multifocal tumours, ages, penetrance, loss of heterozygosity, MYCN amplification without RB1 mutation."
  - title: "p53, A Victim of the Prion Fashion"
    author: "O. Billant, G. Friocourt, P. Roux, C. Voisset"
    url: "https://doi.org/10.3390/cancers13020269"
    license: "CC-BY-4.0"
    note: "p53 acts as a tetramer, is kept low by MDM2, is mutated in about half of tumours mostly by single substitutions; dominant-negative effect of mutants on the normal protein."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A car runs away for one of two reasons: the accelerator is jammed down, or the brakes have failed. Cells have both kinds of control, and cancer uses both kinds of failure. A gene that normally pushes the cell to divide becomes an **oncogene** when a change leaves it permanently active. A gene that normally restrains division, or repairs DNA, or orders a damaged cell to die, is a **tumour suppressor gene**, and the danger lies in losing it. The [hallmarks of cancer](hallmarks-of-cancer.md) describe what the cells can do. This page describes the genes behind it, and why one kind of failure usually needs one hit and the other two.

## Definitions

- A **proto-oncogene** is a normal gene whose product promotes growth, division or survival: a growth factor, its receptor, a relay inside the cell, a transcription factor.
- An **oncogene** is the altered version, with a **gain of function**. It acts when, or as strongly as, it should not.
- A **tumour suppressor gene** is one whose product holds growth back or protects the genome. Cancer is favoured by its **loss of function**.

Most cells of the body have two copies, or **alleles**, of most genes. A jammed accelerator works even if a second, sound one sits beside it, so one altered allele is enough: at the level of the cell, an oncogene is *dominant*. If one brake fails, the other still stops the car, so as a rule both alleles must be lost: at the level of the cell, a tumour suppressor is *recessive*.

![Above left, oncogene: a cell with two working copies receives one hit, one copy is stuck on, and the signal is always on. Above right, tumour suppressor: after the first hit the brake still holds, after the second there is no brake. Below left, retinoblastoma: if the first hit is inherited every cell carries it, one more hit is enough and several tumours arise early; without an inherited hit both must fall in one cell line, and there is almost always one tumour, later. Below right, bars for carriers of the inherited hit, calculated for a mean of 3 tumours: 5 % no tumour, 35 % one eye, 60 % both eyes.](../../../figures/pathology/neoplasia/one-hit-two-hits.svg)

## How a proto-oncogene is switched on

| Change | What happens | Example |
|---|---|---|
| Point mutation | the protein can no longer be switched off | *KRAS*, in about 90 % of pancreatic cancers |
| Amplification | many copies of the gene, too much normal protein | *ERBB2* (HER2) in some breast cancers; *MYC* |
| Translocation | a piece of one chromosome joins another; two genes fuse, or a gene comes under a stronger switch | *BCR-ABL1* in chronic myeloid leukaemia |

**RAS step by step.** RAS is a switch on the inner face of the cell membrane.

1. A growth factor binds its receptor, and the receptor makes RAS exchange GDP for GTP. RAS is now on.
2. RAS passes the message to a chain of kinases (RAF, MEK, ERK), which carries it to the nucleus.
3. RAS cuts its GTP to GDP, helped by proteins called GAPs, and is off again.

The common mutations block step 3. The switch stays on, and the cell behaves as though the growth factor were always present. One of the GAPs, neurofibromin, is itself the product of a tumour suppressor gene, *NF1*: losing the helper and jamming the switch have similar effects. RAS genes are mutated in about a fifth of human cancers; one survey of the large databases puts the figure at 19 %.

## Two brakes: RB and p53

**RB** guards the entry to DNA replication. In a resting cell it holds the transcription factors called **E2F**, and the genes for copying DNA stay silent. When growth signals arrive, cyclin-dependent kinases 4 and 6 attach phosphate to RB, which lets E2F go. Without RB this hold is lost, and the cell can enter replication without waiting for a signal.

**p53** answers to damage. Normally the protein MDM2 has it destroyed as fast as it is made. Broken DNA and other stresses stabilise it. It then switches on genes that stop the cycle, so that repair can take place, or that lead to permanent arrest or to [apoptosis](../cell-injury/apoptosis.md). *TP53* is altered in some 40 to 50 % of human cancers, depending on the collection of tumours studied. A tumour can also disable p53 without touching its gene, by making too much MDM2.

Genes of the RB kind that restrain division directly are often called **gatekeepers**. **Caretakers**, such as *BRCA1*, maintain DNA: their loss does not itself make a cell divide, but raises the rate at which other genes are hit.

Function can be lost by mutation, by deletion, or without any change of sequence when the gene is silenced by methylation. The second hit is often the loss of a whole stretch of chromosome with the sound allele on it. Neighbouring genes lose their second version too, and this **loss of heterozygosity** in a tumour is a clue that a suppressor gene lies near.

## Worked example: Knudson and the two hits

Retinoblastoma is a rare tumour of the eye in young children, about 1 in 15 000 to 20 000 births. In 1971 Alfred Knudson noted that children from affected families often had several tumours in both eyes, while the others had one tumour, and usually later. He proposed that two mutations are needed. In the hereditary form the first is present in every cell, and only the second is left to chance.

If tumours in a carrier are rare, independent events with a mean number $m$, the probability of having none is $e^{-m}$ (Poisson statistics). Knudson estimated $m = 3$. Each eye then has a mean of $1.5$ and is affected with probability

$$
p = 1 - e^{-1.5} = 0.777 .
$$

- No tumour in either eye: $(1-p)^2 = e^{-3} = 0.05$.
- One eye only: $2p(1-p) = 0.35$.
- Both eyes: $p^2 = 0.60$.

**Checks.** The three add up to 1. The first says that 95 % of carriers are affected; a recent review gives a penetrance above 90 %. It also reports tumours in both eyes in about 80 % of heritable cases, more than the 60 to 64 % found here, which a mean of 4 to 5 tumours would fit better.

**The other children.** Suppose that $N = 10^7$ retinal cells are at risk (an assumed round number). Three tumours per carrier mean a chance of $3/10^7 = 3\times10^{-7}$ of a hit on the remaining allele, per cell. For two independent hits in the same cell the expected number is

$$
N\,(3\times10^{-7})^2 = 9\times10^{-7},
$$

about 1 child in a million. The true figure for the non-hereditary form is near 1 in 20 000 to 35 000, some 30 to 50 times higher. The simple sum omits that a cell hit early multiplies, and all its descendants need only one more hit. But it makes the main point: two separate tumours in a child without the inherited hit are most improbable, so several tumours suggest that the first hit was present from the start.

The example also resolves a paradox. *RB1* is recessive in the cell, yet the disease is passed on as a dominant trait, to half the children on average. With so many cells at risk, a second hit somewhere is nearly certain.

## Misconceptions and limits

**"An oncogene is a gene for cancer."** The normal version is indispensable. Nobody has a proto-oncogene in order to get cancer.

**"One oncogene makes a cancer."** One activated gene may cause a benign growth or push the cell into arrest or death through p53. Usually several changes of both kinds are needed.

**"Inheriting a mutated suppressor means inheriting cancer."** What is inherited is one hit and a raised risk, whose size depends on the gene. Most cancers arise from hits acquired during life.

**"It always takes two hits."** The rule has exceptions. p53 works as a group of four molecules. If a cell makes normal and mutant p53 in equal amounts and they mix at random, only $(1/2)^4 = 1/16$ of the groups are wholly normal. One mutated allele can thus cripple most of the protein, a **dominant-negative** effect. For some other genes, half the normal amount is not enough. Some p53 mutants also seem to gain new harmful activities, which blurs the line between the two classes.

**"Retinoblastoma always needs *RB1* loss."** In a small share of cases, 1 to 3 % of the unilateral ones, the tumour has amplified *MYCN* and intact *RB1*.

## Place in the wiki

This page gives the genes behind the first three [hallmarks of cancer](hallmarks-of-cancer.md). *Multistep carcinogenesis* shows how such hits accumulate, *chemical and radiation carcinogenesis* what causes them, and *oncogenic viruses* how some viruses disable RB and p53 with their own proteins.
