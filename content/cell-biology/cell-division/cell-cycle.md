---
id: cell-biology/cell-division/cell-cycle
title: "Cell cycle"
summary: "The phases between one division and the next, their typical lengths, and how they are measured from cell populations."
prerequisites: [cell-biology/organelles-and-compartments/nucleus-and-nuclear-pores]
tags: [cell-biology, cell-cycle, interphase, dna-replication, flow-cytometry]
aliases: [ciclo cellulare, interfase]
references:
  - title: "Biology 2e, The Cell Cycle"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66478/index.cnxml"
    license: "CC-BY-4.0"
    note: "Order and content of G1, S, G2 and M, centrosome duplication in S, cytokinesis optional, G0; the stage-counting method that takes fraction times cycle length."
  - title: "Biology 2e, Control of the Cell Cycle"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66479/index.cnxml"
    license: "CC-BY-4.0"
    note: "Phase lengths of rapidly dividing human cells (9, 10, 4.5 and 0.5 h in a 24 h cycle), about 8 min cycles in early fruit fly embryos."
  - title: "Cell cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cell_cycle"
    license: "CC-BY-SA-4.0"
    note: "G1 is the most variable phase, intestinal crypt cells cycle in 9 to 10 h, DNA doubles in S while chromosome number stays the same, G0, FUCCI reporters."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A cell that divides must do two things in the right order: copy its genome once, and then share the two copies between two daughters. The **cell cycle** is the sequence of events from the birth of a cell by division to its own division. The picture to keep in mind is a loop with two landmarks, DNA synthesis and mitosis, separated by two intervals in which the cell grows, checks its state and prepares.

Under a microscope only mitosis is conspicuous, because the chromosomes condense and move. For the rest of the time the nucleus looks quiet, and so that whole stretch received a single name, interphase. Finding what happens within it, and how long each part lasts, takes measurements on many cells and a little care with statistics. That is the second half of this page.

## The phases

The standard cycle has four phases.

1. **$\mathrm{G_1}$ (first gap).** The newborn cell grows, makes RNA and proteins, and builds up what replication will need. Each chromosome is a single DNA molecule.
2. **S (synthesis).** The nuclear DNA is replicated, each part normally once. Each chromosome now consists of two **sister chromatids** held together. Histones pour in from the cytoplasm through the [nuclear pores](../organelles-and-compartments/nucleus-and-nuclear-pores.md) to package the new DNA. In animal cells the centrosome is also duplicated around this time.
3. **$\mathrm{G_2}$ (second gap).** Growth continues, replication is completed and checked, and proteins for division are made.
4. **M (mitotic phase).** Mitosis separates the sister chromatids into two nuclei, and **cytokinesis** divides the cytoplasm.

$\mathrm{G_1}$, S and $\mathrm{G_2}$ together form **interphase**. "Gap" refers only to DNA synthesis: these are gaps between S and M, not pauses. Most growth happens in interphase, and transcription and protein synthesis run through it.

A cell may also leave the loop. From $\mathrm{G_1}$ it can enter $\mathrm{G_0}$, a **quiescent** state in which it lives and works without preparing to divide. Some cells return when a signal arrives; many liver cells do so after injury. Others, such as most neurons, do not normally return.

It helps to follow the DNA with a number. Let $C$ be the DNA content of one haploid set of chromosomes. A diploid cell has $2C$ in $\mathrm{G_1}$, rises to $4C$ during S, stays at $4C$ through $\mathrm{G_2}$ and mitosis, and each daughter gets $2C$. The number of *chromosomes* does not change in S: a human cell has 46 in $\mathrm{G_1}$ and 46 in $\mathrm{G_2}$, each now with two chromatids.

## Typical lengths

For rapidly dividing human cells in culture, a round figure is a cycle of $24\unit{h}$, with about $9\unit{h}$ in $\mathrm{G_1}$, $10\unit{h}$ in S, $4.5\unit{h}$ in $\mathrm{G_2}$ and only $0.5\unit{h}$ in M. These are typical values, not constants.

- **$\mathrm{G_1}$ varies most.** Between mammalian cell types, S, $\mathrm{G_2}$ and M differ less than $\mathrm{G_1}$, and long cycles are mostly long because of $\mathrm{G_1}$.
- **Tissues differ.** Cells of the intestinal crypts are among the fastest in adult mammals, with cycles of around $9$ to $10\unit{h}$ measured in culture. Other cells divide rarely or not at all.
- **Early embryos can almost skip the gaps.** In the first cycles of the fruit fly *Drosophila melanogaster*, nuclei divide about every $8\unit{min}$ in a shared cytoplasm. The egg was stocked with proteins and RNA by the mother, so the cycle can alternate S and M without growth in between.

## From counting cells to timing phases

Phase lengths can be estimated without watching any single cell. Take a population that grows freely and is unsynchronised, and count the fraction of cells in each phase. A longer phase should hold more cells. The simplest rule, length = fraction × cycle time, is only approximate, because a growing population always contains more young cells than old ones: each division removes one old cell and adds two newborn ones.

Assume that every cell cycles with the same period $T$, that none dies, and that growth is exponential:

$$
N(t) = N_0\,e^{kt}, \qquad k = \frac{\ln 2}{T}.
$$

Each division adds one cell to the total, so divisions occur at the rate $\dd N/\dd t = kN$ and births at $2kN$. The cells of age $a$ today are those born a time $a$ ago, when the population was smaller by the factor $e^{-ka}$. Their number per unit of age is $2kN e^{-ka}$, so the share of cells per unit of age is

$$
n(a) = 2k\,e^{-ka}, \qquad 0 \le a \le T .
$$

The total is $\int_0^T n\,\dd a = 2(1 - e^{-kT}) = 2(1-\tfrac12) = 1$, as it must be. Newborn cells are twice as common as cells about to divide, since $n(0)/n(T) = 2$.

Now let $f$ be the fraction of cells within a time $b$ of division, that is with ages from $T-b$ to $T$:

$$
f = \int_{T-b}^{T} 2k\,e^{-ka}\,\dd a = 2\left(e^{-k(T-b)} - e^{-kT}\right) = 2^{b/T} - 1 .
$$

Solving for the time,

$$
b = T\log_2(1+f).
$$

Applied to the fraction in M this gives the length of M; applied to $\mathrm{G_2}$ and M together it gives their sum, and so on backwards through the cycle.

![Left, computed age distribution of a growing population with a 22 hour cycle: the curve falls to half from birth to division, and the areas under it are the shares of cells in each phase, 52% in G1, 33% in S, 12% in G2 and 3% in M. Right, the DNA histogram of the same population with a 5% measurement spread: a tall peak at one unit of DNA, a small peak at two units for G2 and M together, and S phase cells spread between and partly hidden under the peaks.](../../../figures/cell-biology/cell-division/cell-age-and-dna-content.svg)

## Worked example

A culture grows from $1.5\times10^{5}$ to $6.0\times10^{5}$ cells in $44\unit{h}$. That is a factor of 4, or two doublings, so $T = 22\unit{h}$. Staining shows $52\%$ of the cells in $\mathrm{G_1}$, $33\%$ in S, $12\%$ in $\mathrm{G_2}$ and $3\%$ in M (the invented culture of the figure). Then

$$
\begin{aligned}
t_\text{M} &= 22\log_2(1.03) = 0.94\unit{h},\\
t_\text{G2} + t_\text{M} &= 22\log_2(1.15) = 4.44\unit{h},\\
t_\text{S} + t_\text{G2} + t_\text{M} &= 22\log_2(1.48) = 12.44\unit{h}.
\end{aligned}
$$

Subtracting gives the phases one by one, and $\mathrm{G_1}$ is what remains of $T$.

| Phase | Fraction | Fraction × $T$ | With the age correction |
|---|---|---|---|
| $\mathrm{G_1}$ | 0.52 | $11.4\unit{h}$ | $9.6\unit{h}$ |
| S | 0.33 | $7.3\unit{h}$ | $8.0\unit{h}$ |
| $\mathrm{G_2}$ | 0.12 | $2.6\unit{h}$ | $3.5\unit{h}$ |
| M | 0.03 | $0.7\unit{h}$ | $0.9\unit{h}$ |

The simple rule makes early phases look too long and late phases too short.

**Checks.** If all cells were in the last stage, $f = 1$ and $b = T\log_2 2 = T$, as expected. For a very short final phase, $\log_2(1+f) \approx f/\ln 2$, so its true length is about $1.44$ times the simple estimate; here $0.94/0.66 \approx 1.42$. In the other direction, the typical 24-hour cycle above predicts that $1.5\%$ of the cells are in M at any moment, against $0.5/24 = 2.1\%$ from the simple rule. Either way, a microscope field of cultured cells shows mostly interphase.

## How the fractions are measured

- **Mitotic index.** Cells with condensed chromosomes are counted under the microscope. This gives M only.
- **DNA content.** A dye that fluoresces in proportion to bound DNA is read cell by cell in a flow cytometer. The histogram has a peak at $2C$ ($\mathrm{G_1}$ and $\mathrm{G_0}$) and one at $4C$ ($\mathrm{G_2}$ and M), with S between them. DNA alone cannot separate $\mathrm{G_1}$ from $\mathrm{G_0}$, nor $\mathrm{G_2}$ from M; that needs a second marker.
- **Labelled nucleotides.** A short pulse of a thymidine analogue such as EdU marks the cells that are in S at that moment.
- **Pulse and chase.** After such a pulse, one watches the mitotic cells. At first none is labelled. Labelled mitoses appear after a time $t_\text{G2}$, when the cells that were at the end of S reach M, and disappear again roughly $t_\text{S}$ later. This gives S and $\mathrm{G_2}$ without assuming an age distribution.
- **Live reporters.** Fluorescent proteins that are destroyed in particular phases show the progress of single cells in a film, and reveal how much one cell differs from the next.

## Common mistakes and limits

- **Treating all cells as cycling.** If part of the population is in $\mathrm{G_0}$, its cells add to the $2C$ peak and make $\mathrm{G_1}$ look longer. The doubling time of the population is then longer than the cycle time of the cells that do divide. Cell death has a similar effect on the doubling time.
- **Using the correction everywhere.** The formula holds for steady exponential growth. In an adult tissue of constant size, where on average one daughter of each division stops cycling, the cycling cells that remain have no excess of young ones, and the simple proportional rule is the better one.
- **Confusing the mitotic index with speed.** A high fraction in M can mean fast division, or cells held up in M, as happens with drugs that disturb the spindle.
- **Equating mitosis with the cycle, or with division.** Mitosis is a small part of the cycle, and nuclei can divide without cytokinesis, which gives cells with several nuclei. Some cells replicate their DNA repeatedly without dividing at all.
- **Assuming the scheme is universal.** Bacteria have no mitosis, and fast-growing ones can start a new round of replication before the last has ended.

## Connections

The cycle is built around the [nucleus](../organelles-and-compartments/nucleus-and-nuclear-pores.md), whose envelope is taken apart and rebuilt in M in most animal cells. The exponential growth used here is the same as in the [bacterial growth curve](../../microbiology/bacteria/bacterial-growth-curve.md). *Control of the cell cycle* explains what drives a cell from one phase to the next and what stops it; *mitosis* describes the stages of M; *chromosomes and chromatin* explains what is copied in S. When control fails, cells divide when they should not, the starting point of [multistep carcinogenesis](../../pathology/neoplasia/multistep-carcinogenesis.md).
