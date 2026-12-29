---
id: developmental-biology/patterning-and-differentiation/drosophila-segmentation
title: "Segmentation in Drosophila"
summary: "The cascade of maternal, gap, pair-rule and segment polarity genes that divides the fly embryo into segments."
prerequisites: [developmental-biology/patterning-and-differentiation/morphogen-gradients]
tags: [developmental-biology, drosophila, segmentation, gene-regulation, enhancers]
aliases: [segmentazione in Drosophila, geni della segmentazione, segmentazione dell'embrione di drosofila]
references:
  - title: "Dynamic patterning by the Drosophila pair-rule network reconciles long-germ and short-germ segmentation"
    author: "Erik Clark"
    url: "https://doi.org/10.1371/journal.pbio.2002439"
    license: "CC-BY-4.0"
    note: "Tiers of the cascade, first 3 hours, seven pair-rule genes, stripe widths in nuclei, Odd-paired, moving gap domains, eve null phenotype, short-germ insects."
  - title: "Functional Evolution of a cis-Regulatory Module"
    author: "Michael Z. Ludwig, Arnar Palsson, Elena Alekseeva, Casey M. Bergman, Janaki Nathan, Martin Kreitman"
    url: "https://doi.org/10.1371/journal.pbio.0030093"
    license: "CC-BY-4.0"
    note: "Stripe 2 enhancer: activators, repressors and numbers of binding sites; five early enhancers; effect of deleting it and of replacing it with other species' versions."
  - title: "Drosophila embryogenesis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Drosophila_embryogenesis"
    license: "CC-BY-SA-4.0"
    note: "Thirteen divisions and about 6,000 nuclei, Bicoid, Nanos and Caudal, 14 parasegments, engrailed-wingless-hedgehog loop, 1995 Nobel Prize."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The body of a fruit fly larva is a row of repeated units, the segments. The egg contains no such repeats: it holds a few molecules that are more abundant at one end than at the other. In about three hours the embryo of *Drosophila melanogaster* turns these smooth gradients into stripes one nucleus wide. It does so in stages. Each group of genes reads the pattern left by the previous one and produces a finer pattern, and most of the genes encode transcription factors that act on the next group.

## One cytoplasm, many nuclei

After fertilisation the nuclei divide thirteen times without the cell dividing. The result is a **syncytial blastoderm**, a single layer of about 6,000 nuclei under the surface of the egg, sharing one cytoplasm. Transcription factors can therefore pass from the neighbourhood of one nucleus to that of the next. During the next nuclear cycle, the fourteenth, membranes grow in between the nuclei and close them into cells. Most of the pattern described here is laid down before the cells are complete. Later steps need signals between cells.

## The four tiers

**1. Maternal genes.** The mother places messenger RNAs in the egg. That of *bicoid* is held at the anterior end and that of *nanos* at the posterior. Bicoid protein forms a [gradient](morphogen-gradients.md) that falls towards the posterior. It activates *hunchback* and blocks the translation of *caudal* messenger RNA. Nanos, at the other end, blocks the translation of maternal *hunchback* messenger RNA. The outcome is Hunchback protein in front and Caudal protein behind. The two extreme ends are specified by a separate system, which acts through the receptor Torso.

**2. Gap genes.** *Hunchback*, *Krüppel*, *giant*, *knirps* and a few others are switched on in one or two broad, overlapping domains. Maternal factors place the domains approximately, and mutual repression between gap genes sharpens and moves their borders.

**3. Pair-rule genes.** These are the first genes with a periodic pattern: typically seven stripes, one for every *two* future units. There are seven classical ones, among them *even-skipped* (*eve*), *hairy*, *runt* and *fushi tarazu* (*ftz*). Stripes of different genes are offset from one another by a few nuclei.

**4. Segment polarity genes.** Genes such as *engrailed* and *wingless* are expressed in fourteen narrow stripes, one per unit. They give each unit a front and a back, and maintain its boundaries.

![The four tiers along the embryo, anterior to the left. Smooth maternal gradients come first, then broad gap domains, then seven stripes of even-skipped alternating with seven of fushi tarazu, then fourteen narrow stripes of engrailed, each with wingless just in front of it. The bottom row shows the fourteen parasegments: engrailed marks the front edge of each one.](../../../figures/developmental-biology/patterning-and-differentiation/segmentation-gene-cascade.svg)

The units laid down first are **parasegments**, not segments. A parasegment consists of the posterior part of one segment and the anterior part of the next, so the two series have the same period but are out of step. The groove that separates two segments of the larva forms behind the *engrailed* stripe, whereas the parasegment boundary lies in front of it.

## How one stripe is made

How can a gene respond to broad domains with a narrow stripe? The seven *eve* stripes are not produced by one periodic mechanism. The regulatory DNA of *eve* contains several separate **enhancers**, five for the early stripes, and each one drives one stripe or a pair of them.

The best known is the enhancer of stripe 2. It has binding sites for two activators, Bicoid and Hunchback, and for repressors, chiefly Giant and Krüppel. In words, its rule is:

*on* if Bicoid **and** Hunchback are present, **and not** Giant, **and not** Krüppel.

Bicoid and Hunchback cover the whole anterior half. Giant occupies a band in front of the future stripe and Krüppel one behind it. The stripe appears in the gap between them.

To make the rule quantitative, let $c$ be the concentration of a factor and $\theta$ the fraction of time for which its sites are effectively occupied:

$$
\theta = \frac{c^n}{c^n + K^n},
$$

where $K$ is the concentration that gives half occupancy and $n$ measures cooperativity. If the factors act independently, the activity of the enhancer, relative to its maximum, is

$$
a = \theta_\text{Bcd}\;\theta_\text{Hb}\;(1-\theta_\text{Gt})\,(1-\theta_\text{Kr}).
$$

A product behaves like "and"; each factor $1-\theta$ behaves like "not".

**Worked example.** With the input profiles drawn below, which are illustrative and not fitted to data, the occupancies at three positions are:

| Position (% of length) | $\theta_\text{Bcd}$ | $\theta_\text{Hb}$ | $\theta_\text{Gt}$ | $\theta_\text{Kr}$ | $a$ |
|---|---|---|---|---|---|
| 30 | 0.917 | 0.917 | 0.951 | 0.000 | 0.04 |
| 39 | 0.742 | 0.915 | 0.126 | 0.165 | 0.50 |
| 48 | 0.427 | 0.613 | 0.000 | 0.955 | 0.01 |

At 39% the calculation is $0.742\times0.915\times0.874\times0.835 = 0.50$. The activators alone would give $0.84$ at 30% and $0.26$ at 48%; the repressors cut these values to a few hundredths. The stripe, measured at half its maximum, runs from 36% to 41% of the length.

![Top: input profiles; the activators Bicoid and Hunchback cover the front, Giant and Krüppel leave a gap near 39 per cent of the length. Bottom: computed enhancer activity. The shaded curve is the normal stripe; without Giant (dotted) activity spreads forwards, without Krüppel (dash-dotted) it spreads backwards.](../../../figures/developmental-biology/patterning-and-differentiation/even-skipped-stripe-two.svg)

The model makes a prediction. Remove Giant and the front border disappears; remove Krüppel and the rear border, taken at the same activity, moves back from 41% to 48%. Mutant embryos show expansions in these two directions. The forward spread is exaggerated here, because the real enhancer also responds to Sloppy-paired, a repressor present further forward.

## From seven stripes to fourteen

One repeat of the pair-rule pattern is about 7 to 8 nuclei wide. Seven repeats thus cover $7\times7 = 49$ to $7\times8 = 56$ nuclei along the trunk, and each of the 14 parasegments starts out only about 4 nuclei wide.

Within one repeat, the overlapping stripes give almost every nucleus a different combination of pair-rule proteins. As gastrulation begins, a further transcription factor, Odd-paired, which is present throughout the trunk and not in stripes, changes how the pair-rule genes regulate one another. Several of them pass from seven stripes to fourteen, and together they switch on *engrailed* in a row about one nucleus wide at the front of each parasegment.

By now the nuclei are enclosed in cells, and the borders are kept by conversation. Cells with Engrailed secrete the protein Hedgehog. The cells just in front of them respond by producing Wingless, a secreted signal, which in turn keeps *engrailed* on. Each side of the boundary sustains the other, after the pair-rule proteins that created it have gone.

## Checks: what mutants show

The tiers were recognised from mutants, and the scale of the defect matches the scale of the expression pattern:

- **Maternal:** if the mother lacks functional *bicoid*, the embryo lacks a head and thorax. It is the mother's genotype that matters, because the messenger RNA is hers.
- **Gap:** a block of neighbouring segments is missing.
- **Pair-rule:** parts are missing with a period of two segments.
- **Segment polarity:** a part of every segment is lost or replaced, often by a mirror image of the rest.

A sharper test is to delete the stripe 2 enhancer alone. Eve protein is then lacking mainly in stripe 2, and the *engrailed* pattern is disturbed around the corresponding parasegment. Flies with this defect do not survive. So one stripe can be removed without the others, as separate enhancers imply. The work on the genes of early development earned Edward Lewis, Christiane Nüsslein-Volhard and Eric Wieschaus the Nobel Prize in 1995.

## Common mistakes and limits

- **"Pair-rule stripes are segments."** They have twice the period, and the units they lead to are parasegments.
- **"Each gene reads the Bicoid concentration."** Bicoid acts mostly in combination. Most borders further down depend on gap and pair-rule proteins.
- **"A mutant's name describes its full defect."** Embryos with no *eve* function at all lose the whole periodic pattern. The gene was named after a weaker allele that spares part of its function.
- **The pattern is not static.** Several gap domains, and the stripes that depend on them, move forwards while the cells form. The model above is a snapshot.
- **The fly is not the rule.** Many insects make segments one after another from a growing posterior zone, a mode regarded as ancestral in arthropods. Forms of the pair-rule genes are used there too, but in the species studied their expression oscillates in time.

## Connections

This page continues [morphogen gradients](morphogen-gradients.md): a graded input is turned into discrete states by enhancers that combine activators and repressors. Segmentation says how many units there are and where they lie, but not which unit becomes a wing-bearing segment. That identity is given by the *Hox genes*, which are themselves placed by gap and pair-rule proteins. *Evolutionary developmental biology* takes up the separate enhancers: they allow one stripe, or one organ, to change while the others stay the same.
