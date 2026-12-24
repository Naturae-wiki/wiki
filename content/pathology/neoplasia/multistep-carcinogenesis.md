---
id: pathology/neoplasia/multistep-carcinogenesis
title: "Multistep carcinogenesis"
summary: "How cancer arises through accumulated mutations and clonal selection over years, from hyperplasia and dysplasia to carcinoma, aided by genomic instability and defective DNA repair."
prerequisites: [pathology/neoplasia/oncogenes-and-tumour-suppressor-genes]
tags: [pathology, neoplasia, carcinogenesis, clonal-evolution, dysplasia, genomic-instability, adenoma]
aliases: [cancerogenesi multistadio, cancerogenesi a più tappe, sequenza adenoma-carcinoma]
references:
  - title: "From Crypts to Cancer: A Holistic Perspective on Colorectal Carcinogenesis and Therapeutic Strategies"
    author: "E. Gharib, G. A. Robichaud"
    url: "https://doi.org/10.3390/ijms25179463"
    license: "CC-BY-4.0"
    note: "Adenoma-carcinoma sequence, APC, KRAS and TP53 with frequencies, serrated route, chromosomal and microsatellite instability, familial adenomatous polyposis."
  - title: "Carcinogenesis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carcinogenesis"
    license: "CC-BY-SA-4.0"
    note: "Driver and passenger mutations with numbers, clonal expansion, field defects, mutator phenotype, hyperplasia, dysplasia, carcinoma in situ."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A cancer is seldom the result of one accident. It is closer to a burglary in a house with several locked doors, except that nobody planned it. Each door is opened by chance, by one cell among many millions. What makes the whole sequence possible is that a cell which has opened one door leaves many descendants standing in front of the next. **Multistep carcinogenesis** is the idea that cancer develops through a series of heritable changes in one line of cells, separated by periods of growth, usually over many years. This page explains the steps, shows with numbers why the growth between them matters, and applies the idea to the colon.

## The two engines

**Mutation supplies variety.** Each time a cell copies its DNA a few errors remain, and carcinogens add others. Most changes do nothing for the cell. These are **passenger** mutations. A few give it an advantage in survival or division, and these are **drivers**. They affect the [oncogenes and tumour suppressor genes](oncogenes-and-tumour-suppressor-genes.md). One estimate for an average breast or colon cancer is 60 to 70 mutations that alter a protein, of which 3 or 4 are drivers; a review of many cancers gives two to eight. Counts differ widely between types of tumour and between methods. Drivers need not be changes of sequence: a gene silenced by methylation counts too.

**Selection chooses.** A cell with a driver leaves more descendants than its neighbours. Its **clone** expands, and is now the largest target for the next mutation. In this second round a sub-clone overtakes the first, and so on. This is evolution by natural selection inside a tissue, a view formulated by Peter Nowell in 1976. It explains why a cancer is *clonal* and at the same time *heterogeneous*: all its cells share the early changes, while the later ones differ from region to region.

## What the pathologist sees

The steps in the genes have a counterpart under the microscope, although the two do not match one to one.

| Stage | Appearance |
|---|---|
| **Hyperplasia** | more cells, orderly |
| **Dysplasia** | disordered growth and maturation: irregular nuclei, divisions in the wrong layers |
| **Carcinoma in situ** | cells that look malignant, still above the basement membrane |
| **Invasive carcinoma** | the basement membrane is crossed |

Dysplasia is not cancer, and it can go away. In a meta-analysis of untreated moderate dysplasia of the cervix (CIN2), after two years about 50 % of the lesions had regressed, 32 % persisted and 18 % had progressed to a higher grade. A stage is a *raised probability*, not a sentence.

![Above, four panels of epithelium on a basement membrane. Normal epithelium: one row of cells. Small adenoma, after loss of APC: some cells carry one dot and pile up. Large adenoma with dysplasia, after activation of KRAS: a taller heap of cells with two dots. Carcinoma, after loss of TP53: cells with three dots, some below a gap in the basement membrane. Below, bars on a log scale from the worked example: with growth of each hit cell into 1000 cells, 2000, 40 and 0.8 cells are expected with one, two and three hits; without growth, 2000, 0.04 and 8 in 10 million.](../../../figures/pathology/neoplasia/multistep-carcinogenesis.svg)

## Worked example: why clones matter

Suppose that $N = 10^8$ long-lived cells of a tissue are at risk, that three steps are needed, and that each step has a chance $k = 10^{-6}$ per cell per year. These round numbers are assumed for illustration. Let the first step fall in the first 20 years, the second in the next 20, the third in the 20 after that. In 20 years the chance of a given step in a given cell is

$$
u = kt = 10^{-6} \times 20 = 2\times10^{-5} .
$$

**Without growth** every hit cell stays single. The expected number of cells is

- with one hit: $10^8 \times 2\times10^{-5} = 2000$;
- with two hits: $2000 \times 2\times10^{-5} = 0.04$;
- with three hits: $0.04 \times 2\times10^{-5} = 8\times10^{-7}$.

Fewer than one person in a million would develop this cancer by the age of 60.

**With growth** each hit cell first multiplies into a clone of 1000, a heap too small to see.

- One hit: 2000 cells, which grow into $2\times10^6$.
- Two hits: $2\times10^6 \times 2\times10^{-5} = 40$ cells, which grow into $4\times10^4$.
- Three hits: $4\times10^4 \times 2\times10^{-5} = 0.8$.

Two expansions by 1000 have multiplied the outcome by $1000^2 = 10^6$, with no change at all in the rate of mutation. An event that was practically impossible has become likely.

**Now let repair fail.** If the second step also damages DNA repair, so that the third becomes ten times as frequent, the result is again ten times larger. This is why **genomic instability** speeds the process.

**Checks.** If clones do not grow (factor 1), the second calculation returns the first. Allowing the three steps to fall at any time within 60 years, in the right order, gives $N(k\times60)^3/3! = 3.6\times10^{-6}$ without growth: still negligible, so the division into 20-year blocks is not what makes the difference.

## The clue from age

In the 1950s, before any cancer gene was known, C. O. Nordling, and then Peter Armitage and Richard Doll, reasoned from statistics alone. If $n$ rare steps must occur in order in one cell, at constant rates, the expected number of cells that have completed them by age $t$ is $N(kt)^n/n!$. The rate of new cases is its derivative,

$$
I(t) = \frac{N k^n}{(n-1)!}\,t^{\,n-1} .
$$

Death rates from many cancers rose with about the sixth power of age, which suggested some six or seven steps. With $n = 6$, doubling the age multiplies the incidence by $2^5 = 32$; with $n = 1$ the incidence would not depend on age at all.

The number must not be taken literally. The formula leaves out the growth of clones, which steepens the curve by itself. A later study, combining sequencing with epidemiology, concluded that three driver genes are enough for adenocarcinomas of the lung and colon. Leukaemias that need a single driver also become more common with age, so the ageing of the tissue itself, which changes which clones have an advantage, probably contributes.

## The model case: the colon

Most colorectal cancers arise in an **adenoma**, a benign growth that can be seen and removed at many different sizes. This allowed the steps to be studied in order, above all by Bert Vogelstein and colleagues.

1. **APC is lost.** APC helps to destroy β-catenin, a protein that tells cells of the crypt to go on dividing. Without it the signal does not stop, and a small adenoma forms. *APC* is mutated in about 80 % of the non-hereditary cancers. Both copies are usually hit, so this "step" is itself two hits.
2. **KRAS is switched on**, in some 30 to 50 %. The adenoma grows, and dysplasia becomes more marked.
3. **TP53 is lost**, in about half. Damaged cells no longer stop or die, and the carcinoma invades. Loss of other suppressors, such as *SMAD4*, is common around this stage.

The order is a tendency. What counts is the accumulation, and few tumours have exactly this trio.

**Time.** From shared mutations, one group estimated about 17 years for a large benign tumour to become an advanced cancer, and less than two more for its cells to acquire the ability to metastasise. Most adenomas never get that far. Even for *advanced* adenomas, projections from German screening data gave a ten-year risk of cancer of about 25 % at age 55 and 40 to 43 % at age 80. The long interval is what gives screening its chance.

**Two kinds of instability.** Most colorectal cancers have **chromosomal instability**, gaining and losing large pieces of chromosomes. Some 15 to 20 % have **microsatellite instability** instead: the system that corrects copying errors, **mismatch repair**, has failed, and short repeated sequences change in length. Many of these arise by another road, through *serrated* lesions with *BRAF* mutations and widespread methylation.

**A head start by inheritance.** In familial adenomatous polyposis one copy of *APC* is defective from birth, and numerous polyps develop. In Lynch syndrome it is a mismatch repair gene. The first condition makes many clones start; the second makes each of them mutate faster.

## Misconceptions and limits

**"Mutated cells are cancer cells."** In the normal oesophagus of middle-aged and older donors, clones with mutations in *NOTCH1* covered 12 to 80 % of the epithelium, and those with mutations in *TP53* 2 to 37 %. The tissue looked healthy. Drivers are common; the full combination in the right cell is rare.

**"Every cancer passes through all the visible stages."** Many are found without any trace of a precursor, and some leukaemias need very few steps.

**"The tumour plans its evolution."** Mutations arise without regard to their use. Selection has no foresight.

**Limits of the calculation.** It treats steps as equal and independent. Real clones can shrink, compete with one another and be destroyed by immune cells, and rates of mutation vary along the genome.

## Place in the wiki

This page sets in time the genes of [oncogenes and tumour suppressor genes](oncogenes-and-tumour-suppressor-genes.md) and the capabilities listed in the [hallmarks of cancer](hallmarks-of-cancer.md). *Chemical and radiation carcinogenesis* explains where the mutations come from, and *invasion and metastasis* what follows the crossing of the membrane.
