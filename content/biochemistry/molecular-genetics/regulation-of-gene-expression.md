---
id: biochemistry/molecular-genetics/regulation-of-gene-expression
title: "Regulation of gene expression"
summary: "How cells control which genes are read, from the lac operon to eukaryotic transcription factors and chromatin."
prerequisites: [biochemistry/molecular-genetics/genetic-code-and-translation]
tags: [gene-regulation, lac-operon, transcription-factors, chromatin, histones]
aliases: ["Regolazione dell'espressione genica", "Controllo dell'espressione genica", "Operone lac"]
references:
  - title: "The secondary messenger ppGpp interferes with cAMP-CRP regulon by promoting CRP acetylation in Escherichia coli"
    author: "Chunghwan Ro, Michael Cashel, Llorenç Fernández-Coll"
    url: https://doi.org/10.1371/journal.pone.0259067
    license: CC0-1.0
    note: "Read in full through PubMed: release of LacI by the inducer, cAMP-CRP helping the polymerase to bind, glucose lowering cAMP and lactose uptake through EIIA, diauxic growth."
  - title: "The Bromodomain and Extra-Terminal Domain (BET) Family: Functional Anatomy of BET Paralogous Proteins"
    author: "Yasushi Taniguchi"
    url: https://doi.org/10.3390/ijms17111849
    license: CC-BY-4.0
    note: "Abstract, read through PubMed: bromodomains bind acetylated lysines of histones and so target regulatory proteins to chromatin."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A nerve cell and a liver cell of the same person have practically the same DNA, yet they look and behave differently because they make different sets of proteins. A bacterium has one genome but changes its enzymes within minutes when its food changes. In both cases the difference lies in which genes are **expressed**, that is, copied into RNA and, for most of them, translated into protein. The control of this choice is the **regulation of gene expression**.

The picture to keep in mind is that of molecular switches. A protein binds a short DNA sequence near a gene and makes the start of transcription easier or harder. A small molecule or a chemical signal changes the protein, and so carries news from the environment to the DNA.

## Where control can act

The amount of a protein depends on several steps: [transcription](transcription.md), RNA processing, the lifetime of the mRNA, [translation](genetic-code-and-translation.md), and the lifetime of the protein. A minimal model shows how they combine. Let $m$ and $p$ be the numbers of mRNA and protein molecules per cell, $k_m$ the rate of transcription, $k_p$ the number of proteins made per mRNA and unit time, and $\gamma_m$ and $\gamma_p$ the first-order rate constants of loss (degradation plus dilution by growth):

$$\frac{\dd m}{\dd t} = k_m - \gamma_m m, \qquad \frac{\dd p}{\dd t} = k_p m - \gamma_p p$$

In the steady state both derivatives are zero. The first equation gives $m = k_m/\gamma_m$, and putting this in the second gives

$$p = \frac{k_m\,k_p}{\gamma_m\,\gamma_p}$$

Dimensions: each $k$ and each $\gamma$ is an inverse time, so $p$ is a pure number, as it must be. All four constants matter equally for the level, and cells do regulate all of them. Control of $k_m$, at the initiation of transcription, is very common, and it avoids spending energy on RNA and protein that are not needed.

**Example.** Take $k_m = 0.5\unit{min^{-1}}$, $\gamma_m = 0.2\unit{min^{-1}}$, $k_p = 10\unit{min^{-1}}$ and $\gamma_p = 0.02\unit{min^{-1}}$. Then $m = 2.5$ and $p = 2.5 \times 10/0.02 = 1250$ molecules per cell. If transcription stops, half of the mRNA is gone after $\ln 2/0.2 = 3.5\unit{min}$, but the protein, once the mRNA has disappeared, halves only every $\ln 2/0.02 = 35\unit{min}$. Short-lived mRNA lets synthesis respond quickly; stable proteins respond slowly.

## The lac operon: two questions, one answer

In bacteria, genes that work together often lie side by side and are copied into a single mRNA from one promoter. Such a unit, with its control sequences, is an **operon**. The *lac* operon of *Escherichia coli* has three genes. *lacZ* codes for β-galactosidase, which splits lactose into glucose and galactose; *lacY* codes for the permease that brings lactose into the cell; *lacA* codes for a transacetylase that is not needed for growth on lactose.

These proteins are worth making if lactose is present and a better sugar, glucose, is not. The cell checks the two conditions separately.

**Is there lactose?** The **lac repressor**, the product of the separate gene *lacI*, binds a DNA sequence called the **operator**, which overlaps the start of transcription, and hinders the polymerase. When lactose is available, a little of it is converted by β-galactosidase into the isomer allolactose. This binds the repressor and changes its shape, so that its affinity for the operator falls. Allolactose is called an **inducer**. This is **negative control**: the protein bound to DNA prevents transcription.

Repression is not perfect. A few molecules of permease and β-galactosidase are always present, and without them neither the entry of lactose nor its conversion to the inducer could begin.

**Is glucose missing?** The *lac* promoter is weak by itself. It works well when the protein **CRP** (cAMP receptor protein, also called CAP) is bound next to it and helps the polymerase to bind. CRP does so only in complex with cyclic AMP (cAMP). While the cell is taking up glucose, a protein of the glucose transport system, EIIA, is mostly in its unphosphorylated form. In this form it blocks the lactose permease and does not stimulate the enzyme that makes cAMP. When glucose runs out, EIIA stays phosphorylated and cAMP rises. This is **positive control**: the protein bound to DNA promotes transcription.

![The four states of the lac operon. Without lactose the repressor sits on the operator and transcription is very low, with or without glucose. With lactose the repressor leaves: transcription is low if glucose is present, and high if glucose is absent, because CRP with cyclic AMP helps the polymerase.](../../../figures/biochemistry/molecular-genetics/lac-operon-four-states.svg)

The result is close to a logical AND: high expression needs lactose AND no glucose. Given both sugars in limited glucose, the bacteria first grow on glucose, pause while the new enzymes are made, and then grow on lactose. This two-phase curve is called **diauxic growth**.

## How tightly can a repressor close a gene?

Binding equilibrium explains how a few protein molecules control a gene. For a repressor R and an operator O,

$$\mathrm{RO} \rightleftharpoons \mathrm{R} + \mathrm{O}, \qquad K_\text{d} = \frac{c_\mathrm{R}\,c_\mathrm{O}}{c_\mathrm{RO}}$$

with concentrations in $\mathrm{mol/L}$, so that the dissociation constant $K_\text{d}$ has the same unit. The fraction of time the operator is free is

$$f = \frac{c_\mathrm{O}}{c_\mathrm{O} + c_\mathrm{RO}} = \frac{1}{1 + c_\mathrm{R}/K_\text{d}}$$

**Example.** Suppose a cell of volume $1 \times 10^{-15}\unit{L}$ contains 10 free repressors. Their concentration is

$$c_\mathrm{R} = \frac{10}{(6.022 \times 10^{23}\unit{mol^{-1}})(1 \times 10^{-15}\unit{L})} = 1.66 \times 10^{-8}\unit{mol/L}$$

or $16.6\unit{nmol/L}$. With an assumed $K_\text{d} = 0.02\unit{nmol/L}$, the operator is free for a fraction $f = 1/(1 + 830) = 0.0012$ of the time. If the inducer makes binding 1000 times weaker, $K_\text{d} = 20\unit{nmol/L}$ and $f = 0.55$. The operator goes from almost always closed to open about half of the time, a change by a factor of 450.

Limits: for $c_\mathrm{R} \to 0$, $f \to 1$ (a cell without repressor cannot switch the gene off), and for $c_\mathrm{R} = K_\text{d}$, $f = 1/2$. The model leaves out important facts: most repressor in a real cell is loosely bound to other DNA, and the *lac* repressor, a tetramer, can hold two operators at once by bending the DNA into a loop, which strengthens repression.

## Eukaryotic transcription factors

In eukaryotes a gene typically has its own promoter, and many proteins decide together. The **general transcription factors** place RNA polymerase II on the promoter. **Specific transcription factors** recognise short sequences, usually some 6 to 12 base pairs long. They bind near the promoter or at **enhancers**, regions that can lie many thousands of base pairs away. The DNA between them forms a loop, which brings the bound factors close to the promoter.

Many transcription factors have separate parts: one domain that reads the DNA, mostly through contacts with the edges of the bases in the major groove, and another that recruits partners. Among the partners are **Mediator**, a large complex that connects them to the polymerase, and enzymes that modify chromatin. Since each gene responds to a combination of factors, a limited number of them can specify many patterns. Signals act by changing the factors: steroid hormones bind some of them directly, while other signals lead to their phosphorylation or move them into the nucleus.

## Chromatin: access to the DNA

Eukaryotic DNA is wrapped around proteins. About 147 base pairs make some 1.7 turns around eight **histones** to form a **nucleosome**. A promoter packed in this way is hard to reach, so many eukaryotic genes are silent unless something opens them. Three kinds of change matter:

- **Histone modification.** Enzymes add acetyl groups to lysines in the histone tails. A lysine side chain carries a positive charge near neutral pH, and the amide formed by acetylation does not, so the attraction to the negative DNA is weaker. Acetylated lysines are also recognised by protein modules called bromodomains, which bring in further regulators. Acetylation is generally associated with active genes, and deacetylases reverse it. Methylation of lysine keeps the charge, and its effect depends on which lysine is modified.
- **Remodelling.** Complexes that use ATP slide or remove nucleosomes.
- **DNA methylation.** In vertebrates, cytosines followed by guanine are often methylated. In promoters this is usually linked to stable silencing.

Some of these states are copied when a cell divides, so daughter cells can keep a pattern of expression without any change in the DNA sequence. This is the core meaning of **epigenetic** inheritance.

## Control after transcription

Regulation continues on the RNA. Alternative splicing selects which protein a gene yields. **MicroRNAs**, about 22 nucleotides long, guide a protein complex to mRNAs with a partly complementary sequence and reduce their translation or lifetime. In terms of the model above, they lower $k_p$ or raise $\gamma_m$.

## Common mistakes

- *"Lactose switches the operon on, so lactose activates transcription."* Lactose removes a block. Without the help of CRP the level stays low.
- *"The inducer is lactose."* In the cell it is mainly allolactose, made from lactose.
- *"Glucose binds the repressor."* It acts through cAMP and lactose transport, not on the repressor.
- *"The amount of mRNA gives the amount of protein."* The steady-state formula shows that $k_p$ and $\gamma_p$ count as much.
- *"Transcription factors are on or off."* They bind reversibly, and expression varies by degrees and from cell to cell.

## Connections

This page adds the control layer to [transcription](transcription.md) and [translation](genetic-code-and-translation.md). The change of the repressor's shape by a small molecule is a case of the behaviour treated in *Cooperativity and allosteric regulation*. The amount of a given mRNA can be measured with the quantitative version of the *Polymerase chain reaction*.
