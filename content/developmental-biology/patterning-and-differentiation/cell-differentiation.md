---
id: developmental-biology/patterning-and-differentiation/cell-differentiation
title: "Cell differentiation"
summary: "How cells with the same genome become different: specification, determination, and the genes that keep a cell type stable."
prerequisites: [cell-biology/cell-division/cell-cycle, anatomy/tissues/tissue-types]
tags: [developmental-biology, cell-fate, gene-expression, transcription-factors, bistability, epigenetics]
aliases: [differenziamento cellulare, determinazione cellulare, destino cellulare]
references:
  - title: "Biology 2e, Introduction (Gene Expression)"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66502/index.cnxml"
    license: "CC-BY-4.0"
    note: "Somatic cells generally share the same DNA and express different subsets of genes; exceptions: red blood cells and antibody-producing cells."
  - title: "Biology 2e, Eukaryotic Epigenetic Gene Regulation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66505/index.cnxml"
    license: "CC-BY-4.0"
    note: "Histone modifications and DNA methylation control access to genes, persist through cell divisions and are reversible."
  - title: "Biology 2e, Biotechnology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66511/index.cnxml"
    license: "CC-BY-4.0"
    note: "Somatic cell nuclear transfer and the birth of Dolly the sheep in 1996."
  - title: "MyoD-Induced Trans-Differentiation: A Paradigm for Dissecting the Molecular Mechanisms of Cell Commitment, Differentiation and Reprogramming"
    author: "Cecilia Battistelli, Sabrina Garbo, Rossella Maione"
    url: "https://doi.org/10.3390/cells11213435"
    license: "CC-BY-4.0"
    note: "MyoD alone converts fibroblasts to muscle, activates its own transcription, myogenin and MEF2; conversion incomplete and impossible in some cell types."
  - title: "Cellular differentiation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cellular_differentiation"
    license: "CC-BY-SA-4.0"
    note: "Potency levels, terminal differentiation, Polycomb and Trithorax, induced pluripotent stem cells from adult fibroblasts with four factors."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A neuron and a muscle fibre of the same animal look and behave very differently, yet both descend from one fertilised egg and carry, with few exceptions, the same DNA. What differs is which genes are in use. **Cell differentiation** is the process by which the descendants of a cell acquire distinct, specialised patterns of gene expression, and with them distinct structures and functions. It poses two questions: how do cells become different, and why do they *stay* different after the cause has gone?

## Same genome, different genes in use

All cells need some proteins, such as the enzymes of basic metabolism. Others belong to one or a few cell types: haemoglobin in the precursors of red blood cells, or the contractile apparatus of skeletal muscle. Which genes are transcribed depends on **transcription factors**, proteins that bind particular DNA sequences and activate or repress genes nearby or at a distance. A cell type corresponds roughly to a combination of transcription factors that is present together and maintains itself.

There are real exceptions to "the same genome". Lymphocytes cut and rejoin the genes of their antigen receptors, and mammalian red blood cells lose their nucleus. In most cell types, however, the DNA sequence is essentially unchanged. The strongest evidence is cloning: Dolly the sheep, born in 1996, developed from an egg whose nucleus had been replaced by that of a cell from an adult. That nucleus still held what was needed to build a whole sheep.

## From many possible fates to one

The **fate** of a cell is what it will normally become in the undisturbed embryo. Its **potency** is the wider range of what it can become under some conditions. A mammalian zygote is *totipotent*: it gives rise to all the tissues of the body and the embryonic part of the placenta. *Pluripotent* cells can form all the cell types of the body, *multipotent* cells a group of related ones. During development potency usually shrinks step by step.

Embryologists distinguish stages of commitment by experiment, because nothing need be visible under the microscope:

1. **Specification.** The cell is isolated in a neutral environment, without signals from its neighbours. If it still forms its normal cell type, it is specified. The choice can still be reversed: placed in another region of the embryo, the cell may follow the signals found there.
2. **Determination.** The cell is moved to a different region of the embryo. If it keeps to its original fate in spite of the new signals, it is determined.
3. **Differentiation** in the narrow sense. The cell makes the characteristic proteins and takes on its final form.

Many differentiating cells also leave the [cell cycle](../../cell-biology/cell-division/cell-cycle.md). In *terminal* differentiation the exit is normally permanent, as in skeletal muscle fibres, whose nuclei no longer divide and which are repaired with the help of separate precursor cells that can still divide. Other specialised cells, such as those of the liver, can divide again.

## Where the first difference comes from

Two equal cells need a cause to become different. There are two main sources, and most animals use both:

- **Unequal inheritance.** Proteins or messenger RNAs are concentrated in one part of the egg or of a dividing cell. After division one daughter has more of them than the other.
- **Signals.** Cells receive different amounts of a signal molecule, depending on their position. The signal acts through receptors and changes the activity of transcription factors in the nucleus.

Such causes are often brief. The signal ends, and the molecules inherited from the egg are degraded. The difference survives only if the cell has a memory.

## A gene that remembers

The simplest memory is a transcription factor that activates its own gene. Let $x$ be its concentration, measured in units of the concentration that gives half-maximal activation, and measure time in units of the protein's mean lifetime. The concentration changes by production minus loss:

$$
\frac{\dd x}{\dd t} = s + b\,\frac{x^2}{1+x^2} - x .
$$

Here $s$ is the production caused by an external signal, $b$ is the maximal rate of self-activated production, and the square describes a cooperative response, for example when two copies of the protein must bind together. All the quantities are dimensionless.

Without a signal ($s = 0$), the steady states satisfy

$$
x\left(\frac{b\,x}{1+x^2} - 1\right) = 0
\quad\Rightarrow\quad
x = 0 \quad\text{or}\quad x^2 - b\,x + 1 = 0 .
$$

The quadratic has two distinct positive solutions if $b > 2$. For $b = 2.5$ they are $x = 0.5$ and $x = 2$. The slope of the right-hand side, $2bx/(1+x^2)^2 - 1$, tells whether a small deviation grows or dies out: it is $-1$ at $x = 0$, $+0.6$ at $x = 0.5$ and $-0.6$ at $x = 2$. So "off" ($x=0$) and "on" ($x=2$) are [stable](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md), and $0.5$ is an unstable threshold between them. The system is **bistable**: the same gene, in the same conditions, has two lasting states.

![Two graphs for a self-activating gene with b equal to 2.5. Left: the S-shaped production curve and the dashed straight line of loss cross at 0, 0.5 and 2; filled circles are stable states, the open circle is the threshold. Right: concentration against time. After a signal lasting 2 lifetimes the concentration is below the threshold and returns to zero; after a signal lasting 4 lifetimes it is above it and settles at 2 without the signal.](../../../figures/developmental-biology/patterning-and-differentiation/self-activating-gene-switch.svg)

**Worked example.** Suppose that the protein has a mean lifetime of $10\unit{h}$ and that a signal provides $s = 0.3$. Starting from $x = 0$, numerical integration gives:

| Signal lasts | $x$ when the signal stops | Final state |
|---|---|---|
| $20\unit{h}$ (2 lifetimes) | 0.44, below the threshold | off |
| $40\unit{h}$ (4 lifetimes) | 1.36, above the threshold | on ($x = 2$) |

The threshold is crossed after about $22\unit{h}$. Before that moment, removing the signal lets the cell return to its initial state; afterwards the signal is no longer needed. In this model, the crossing plays the role of determination.

**Check.** The memory should resist disturbances. If the protein in an "on" cell is suddenly halved, from 2 to 1, it is still above 0.5 and climbs back to 2. If instead self-activation is weak ($b < 2$), only $x = 0$ remains, and every cell forgets once the signal ends.

## Real networks: the example of muscle

Skeletal muscle provides a well-studied case. The transcription factor MyoD activates muscle genes, partly through other factors such as myogenin and MEF2, and it also stimulates transcription of its own gene, *MyoD*. When MyoD is artificially produced in fibroblasts, a cell type of [connective tissue](../../anatomy/tissues/tissue-types.md), many of them turn on muscle genes and take on features of muscle cells. A single protein can therefore start a whole programme.

The experiment also shows the limits of the idea of a "master gene". The conversion of fibroblasts is incomplete, and some cell types do not respond. The effect of a transcription factor depends on its partners and on whether its target genes are accessible.

Accessibility is the second layer of memory. DNA is wrapped around histones, and chemical marks on the histones and on the DNA itself favour open or closed chromatin. Proteins of the *Polycomb* group help to keep genes repressed, those of the *Trithorax* group help to keep them active, and methylation of cytosines near a promoter is usually associated with silencing. Many of these patterns are re-established after each DNA replication, so that a liver cell which divides gives two liver cells.

## Stable does not mean irreversible

Differentiated states are stable under normal conditions, but a strong enough disturbance can move a cell out of them. In Dolly's case the cytoplasm of the egg did so. In another experiment four transcription factors, Oct4, Sox2, Klf4 and c-Myc, turned adult fibroblasts into *induced pluripotent stem cells*. Partial reversals also occur naturally, for example during regeneration in some amphibians. In the language of the model, the state has been pushed across a threshold; the memory was never written into the DNA sequence.

## Common mistakes and limits

- **"Cells lose the genes they do not use."** As a rule they keep them unexpressed.
- **"Specified and determined mean the same."** They are defined by different tests, isolation and transplantation, and a cell can pass the first and fail the second.
- **"A differentiated cell never divides."** Some do not, many can.
- **"One gene makes one cell type."** Combinations matter, and so does the history of the cell.
- The model has one gene, no noise and no chromatin. Real networks have many genes, and cells that receive the same signal may respond differently. The value $b = 2.5$ was chosen for simple arithmetic, not measured.

## Connections

This page builds on the [cell cycle](../../cell-biology/cell-division/cell-cycle.md) and on the [basic tissue types](../../anatomy/tissues/tissue-types.md), which are the outcome of differentiation. *Embryonic induction* describes signals passing from one group of cells to another, and *Morphogen gradients* shows how the concentration of one signal can specify several fates. *Stem cells* deals with cells that both renew themselves and supply differentiated ones, while *Histone modifications* and *DNA methylation* explain the chemistry of the memory carried by chromatin.
