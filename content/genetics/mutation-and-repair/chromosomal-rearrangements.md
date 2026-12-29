---
id: genetics/mutation-and-repair/chromosomal-rearrangements
title: "Chromosomal rearrangements"
summary: "Deletions, duplications, inversions and translocations: how they pair in meiosis and why they reduce fertility."
prerequisites: [cell-biology/cell-division/meiosis, genetics/classical-genetics/linkage-and-recombination]
tags: [genetics, chromosomes, inversion, translocation, meiosis, fertility]
aliases: [riarrangiamenti cromosomici, mutazioni cromosomiche, aberrazioni cromosomiche strutturali]
references:
  - title: "Biology 2e, Chromosomal Basis of Inherited Disorders"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66494/index.cnxml"
    license: "CC-BY-4.0"
    note: "Duplications, deletions (5p), pericentric and paracentric inversions, pairing loop, reciprocal translocations, role of position relative to regulatory sequences."
  - title: "Chromosomal inversion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chromosomal_inversion"
    license: "CC-BY-SA-4.0"
    note: "Dicentric and acentric chromatids after a crossover in a paracentric loop, duplications and deletions in a pericentric one, lower fertility of heterozygotes."
  - title: "Risk Factors Affecting Alternate Segregation in Blastocysts From Preimplantation Genetic Testing Cycles of Autosomal Reciprocal Translocations"
    author: "Xie, Hu, Peng, Tan, Luo, Gong, Lu and Lin"
    url: "https://doi.org/10.3389/fgene.2022.880208"
    license: "CC-BY-4.0"
    note: "Quadrivalent, segregation classes and their counts in 10,846 human blastocysts, 0.14% of newborns."
  - title: "Frequency, Origins, and Evolutionary Role of Chromosomal Inversions in Plants"
    author: "Kaichi Huang, Loren H. Rieseberg"
    url: "https://doi.org/10.3389/fpls.2020.00296"
    license: "CC-BY-4.0"
    note: "Bridge that breaks and acentric fragment that is lost; little effect of inversions on fertility in Drosophila; inviable gametes of translocation heterozygotes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A chromosome can break. If the broken ends are rejoined to the wrong partners, the result is a chromosome whose genes are intact, or nearly so, but lie in a new arrangement. An individual with one such chromosome and one ordinary partner is often healthy, because all the genes are there. The trouble comes a generation later. [Meiosis](../../cell-biology/cell-division/meiosis.md) pairs chromosomes by matching their sequences, and two homologues with different arrangements can match only by bending into loops or crosses.

The picture to keep in mind is of balance. A **balanced** rearrangement has every segment in the right number of copies. An **unbalanced** one does not. Balanced parents can make unbalanced gametes.

## Four kinds of change

Write a chromosome as a row of segments, A B C D E F, with a centromere somewhere.

- **Deletion**: a segment is lost, as in A B E F.
- **Duplication**: a segment is present twice, as in A B C D C D E F when the copies lie side by side (in *tandem*).
- **Inversion**: a segment is turned round in place, as in A B E D C F. It is **paracentric** if the centromere lies outside the inverted segment and **pericentric** if it lies inside.
- **Translocation**: a segment moves to a non-homologous chromosome. In a **reciprocal** translocation two chromosomes exchange their ends.

Deletions and duplications are unbalanced from the start. Inversions and reciprocal translocations are normally balanced.

There are two main routes to them. One is breakage of the DNA followed by faulty rejoining. The other starts from repeated sequences. If two similar repeats on homologous chromatids pair out of register, a crossover between them leaves one chromatid with a duplication and the other with the matching deletion. This is **unequal crossing over**.

A balanced change can still alter the phenotype. A break may fall inside a gene, fuse parts of two genes, or bring a gene near the regulatory sequences of another. In chronic myelogenous leukaemia, for example, a translocation in a body cell creates such a fusion.

## Deletions and duplications in meiosis

In a deletion heterozygote the normal homologue has a stretch with nothing to pair with. It bulges out as a loop. In a duplication heterozygote the loop is on the altered chromosome.

Half of the gametes receive the altered chromosome. The harm depends on how many genes are involved and how sensitive they are to the number of copies. A large deletion is usually worse than a duplication of the same size, for two reasons. One copy instead of two is a larger relative change than three instead of two. And any recessive harmful allele in the remaining copy is now expressed. In humans the loss of a large part of the short arm of chromosome 5 causes cri-du-chat syndrome.

## Inversions: a crossover in the loop

In an inversion heterozygote, one homologue forms a loop so that the inverted segment lies next to its partner in the same direction. Segments outside the loop pair normally. Now let one crossover fall inside the loop.

![Left: pairing in an inversion heterozygote, with one line for each homologue: the normal one solid, the inverted one dashed. Black dots are centromeres and the short bar is a crossover. Right: the four chromatids that result, white where the segment comes from the normal chromosome and dark where it comes from the inverted one. In both cases two of the four are unbalanced.](../../../figures/genetics/mutation-and-repair/inversion-loop-and-crossover-products.svg)

**Paracentric case.** Follow the normal chromatid from its centromere: A, B, C. At the crossover pass to the inverted one and keep the direction of travel along the loop: D, E. There the inverted chromosome leaves the loop towards B, A and its own centromere. The product has two centromeres and no F. The reciprocal product, F E D C F, has none. In anaphase I the first chromatid is pulled both ways, forms a bridge and may break. The second is not attached to the spindle and is generally lost.

**Pericentric case.** The same tracing gives chromatids with one centromere each, so they separate normally. But one has A twice and lacks E and F, and the other has the reverse. The segments outside the inversion are the ones that become unbalanced.

The two chromatids that did not take part in the exchange are balanced, one normal and one inverted.

### How much fertility is lost?

Let $c$ be the probability that a meiosis has one crossover in the loop, and neglect double ones. Such a meiosis gives two unbalanced products of four, so the unbalanced fraction is

$$u = \tfrac12\,c .$$

This has the same form as the [recombination fraction](../classical-genetics/linkage-and-recombination.md) between the ends of a segment. If a segment with $r = 0.20$ in normal homozygotes is inverted, and crossovers still occur there with the usual frequency $c = 0.40$, then $u = 0.20$: one gamete in five is unbalanced. A short inversion, with $r = 0.01$, costs only about 1%.

The recombinants of a single crossover are precisely the products that are lost. Among surviving offspring, genes within the inversion therefore appear almost completely linked. This is why inversions are often called suppressors of recombination, although crossovers can still occur in them. Two crossovers between the same two strands inside the loop still give balanced recombinants.

## Reciprocal translocations: a cross of four

Call the normal chromosomes N1 and N2, and the translocated ones T1 and T2, numbered by their centromeres. T1 has the centromere of chromosome 1 and the end of 2; T2 the opposite. For all homologous parts to pair, four chromosomes must come together in a cross-shaped **quadrivalent**.

![Left: the cross. N1 runs from the left arm to the upper one, T2 from the right arm to the upper one, N2 from the right arm to the lower one and T1 from the left arm to the lower one. Solid lines are material of chromosome 1, dashed lines of chromosome 2, dots are centromeres. Right: how often each kind of segregation was inferred in 10,846 human embryos of translocation carriers. Alternate segregation, the balanced one, accounts for less than half.](../../../figures/genetics/mutation-and-repair/translocation-quadrivalent-segregation.svg)

In anaphase I the four can part in several ways:

- **Alternate**: N1 and N2 go to one pole, T1 and T2 to the other. Both sets are complete.
- **Adjacent-1**: N1 goes with T2, and N2 with T1. Homologous centromeres separate, but one gamete has the end of chromosome 1 twice and lacks the end of 2. The other has the reverse.
- **Adjacent-2**: N1 goes with T1, and N2 with T2. Homologous centromeres stay together, and the regions around them are unbalanced.
- **3:1**: three chromosomes go to one pole and one to the other.

Consider first the simplest model. Homologous centromeres always separate, and the two pairs orient independently. N1 then goes to the same pole as N2 half of the time (alternate) and with T2 the other half (adjacent-1). The model predicts 50% unbalanced gametes.

**Check against data.** Among 10,846 five-to-six-day human embryos from carriers, 5,005 fitted alternate segregation (46.1%), 3,397 adjacent-1 (31.3%), 1,349 adjacent-2 (12.4%) and 585 the 3:1 type (5.4%); the rest were mostly undetermined. The three unbalanced classes together make 49.2%. The total is close to one half, but not for the reason in the model. Adjacent-1 is rarer than alternate, and classes that the model excludes make up the difference. Embryos are not gametes, moreover: some unbalanced ones may have stopped developing before they could be counted.

About 0.14% of human newborns carry a reciprocal translocation.

## Where the loss appears

In plants, unbalanced pollen often fails to develop, so a translocation heterozygote may show about half of its pollen aborted. In animals the unbalanced sperm or egg usually works, and it is the embryo that dies or develops abnormally. In *Drosophila* inversions typically have little effect on fertility. The classical explanation, for paracentric ones, is that males have no crossing over and that in females the bridged chromatids tend to be left out of the egg nucleus.

## Common mistakes and limits

- **"The carrier is ill because genes are missing."** A balanced carrier has them all. The imbalance arises in the gametes.
- **"Rearrangements always reduce fertility."** Homozygotes pair normally, without loops or crosses. The cost falls on heterozygotes. For the same reason, populations with different arrangements may produce hybrids of reduced fertility.
- **"The inverted segment is what gets lost."** After a crossover in the loop, it is the flanking segments that are duplicated or missing.
- **Limits of the diagrams.** Small inversions may not form a loop: the region can stay unpaired or pair without matching, and few crossovers then occur. In translocations, a crossover between centromere and breakpoint produces further combinations.

## Connections

Changes of whole chromosomes are treated in [aneuploidy and polyploidy](aneuploidy-and-polyploidy.md), and changes of a few bases in *point mutations*. The human syndromes are described in [chromosomal disorders](../../pathology/genetic-and-developmental-disease/chromosomal-disorders.md). In evolution, duplications supply extra gene copies that can diverge, inversions keep sets of alleles together, and differences in arrangement can contribute to [reproductive isolation](../../evolutionary-biology/speciation-and-phylogeny/reproductive-isolation.md).
