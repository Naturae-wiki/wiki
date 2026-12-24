---
id: genetics/mutation-and-repair/aneuploidy-and-polyploidy
title: "Aneuploidy and polyploidy"
summary: "Missing or extra chromosomes and whole extra sets: how they arise, why the first is usually harmful and the second common in plants."
prerequisites: [cell-biology/cell-division/meiosis]
tags: [genetics, aneuploidy, polyploidy, nondisjunction, gene-dosage, chromosomes]
aliases: [aneuploidia e poliploidia, mutazioni genomiche, non-disgiunzione]
references:
  - title: "Biology 2e, Chromosomal Basis of Inherited Disorders"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66494/index.cnxml"
    license: "CC-BY-4.0"
    note: "Nondisjunction in meiosis I and II, human monosomies and trisomies, maternal age, X inactivation, sex-chromosome aneuploidies, rarity of polyploid animals."
  - title: "Biology 2e, Formation of New Species"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66520/index.cnxml"
    license: "CC-BY-4.0"
    note: "Autopolyploidy and allopolyploidy; wheat, cotton and tobacco as allopolyploids; polyploid ancestry of more than half of plant species studied."
  - title: "Biology 2e, Early Plant Life"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66566/index.cnxml"
    license: "CC-BY-4.0"
    note: "Durum wheat is tetraploid and bread wheat hexaploid."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cell can have the wrong number of chromosomes in two ways. It may have one too many or one too few, like a recipe in which a single ingredient has been doubled or left out. Or it may have a whole extra set, like a recipe in which every ingredient has been multiplied by the same factor. The second change adds far more DNA, yet it is often the milder one. What matters most is the proportion between genes, not the total amount.

## Counting chromosomes and counting sets

Two symbols keep the cases apart. The number $n$ is the count of chromosomes in a normal gamete, and $2n$ the count in a body cell of the diploid phase. The number $x$ is the size of one basic set, in which each kind of chromosome occurs once. In a diploid $n = x$. In a tetraploid $2n = 4x$, so a gamete has $n = 2x$ chromosomes.

- **Euploid** cells contain complete sets. With three or more sets they are **polyploid**: triploid ($3x$), tetraploid ($4x$), hexaploid ($6x$).
- **Aneuploid** cells have a number that is not a whole multiple of the set. A diploid that lacks one chromosome is **monosomic** ($2n-1$), and one with an extra copy is **trisomic** ($2n+1$).

Bread wheat shows why both symbols are needed. It is hexaploid, with $2n = 6x = 42$, so $n = 21$ but $x = 7$.

## How one chromosome is gained or lost

The usual cause is **nondisjunction**: chromosomes that should part move to the same pole. The result depends on which division of [meiosis](../../cell-biology/cell-division/meiosis.md) fails.

- **Meiosis I.** The two homologues of a pair go to the same cell. The second division then proceeds normally. Two products have two copies, one of each homologue, and two have none. No product is normal for this chromosome.
- **Meiosis II.** The homologues part correctly, but in one of the two cells the sister chromatids stay together. One product receives two sister copies, one receives none, and the other two are normal.

After fertilisation by a normal gamete, an $n+1$ product gives a trisomic zygote and an $n-1$ product a monosomic one. The two kinds of $n+1$ gamete can be told apart. Close to the centromere, an error in meiosis I passes on two different homologues, and an error in meiosis II two copies of the same one. Farther away, crossing over mixes the pattern.

Loss by *lagging*, when a chromosome fails to reach a pole, gives $n-1$ cells without matching $n+1$ cells. Nondisjunction can also occur in mitosis after fertilisation. The individual is then a **mosaic** of normal and aneuploid cells.

![Left: in blue solid and red dashed, the two homologues of one pair. If they fail to part in meiosis I, all four products are abnormal; if sister chromatids fail to part in one cell in meiosis II, two of four are normal. Right: the probability that a triploid makes a gamete with only complete sets halves with each chromosome added to the set, and is about 0.001 for x = 11.](../../../figures/genetics/mutation-and-repair/nondisjunction-and-triploid-gametes.svg)

In humans the risk rises steeply with the mother's age. Human oocytes begin meiosis before birth and complete the first division only at ovulation, decades later. The cohesion that holds chromosomes together appears to weaken during that wait.

## Why aneuploidy is usually harmful

To a first approximation, a gene makes product in proportion to its number of copies. In a trisomic cell the genes on the extra chromosome give up to $3/2 = 150\%$ of the normal amount, and in a monosomic cell $1/2 = 50\%$. For most single genes such a change is tolerable. An entire chromosome, however, changes hundreds or thousands of genes at once, while their partners on other chromosomes stay as they were.

The damage comes from several sources. Proteins that work in complexes are made in the wrong ratio, and unpaired subunits must be degraded or they aggregate. Regulatory proteins that act according to their concentration shift the activity of genes elsewhere. A monosomy also exposes any harmful recessive allele on the single remaining copy.

The human pattern fits this picture:

- Monosomy of a whole autosome, when present in all cells, is practically never compatible with birth. Losing half the dose is generally worse than gaining half.
- Most autosomal trisomies also end in miscarriage. Trisomy 21, which causes Down syndrome, is the commonest among live births; chromosome 21 is the smallest autosome and has few genes. Trisomies 13 and 18 can also reach birth, with much shorter survival on average.
- Aneuploidies of the sex chromosomes, such as X0 (Turner syndrome), XXY (Klinefelter syndrome) and XXX, are milder in those who are born, although most X0 conceptions end in miscarriage. In mammals all X chromosomes but one are largely inactivated in each body cell, and the Y has few genes. Some genes escape inactivation, which is one reason why the effects are not zero.

## How whole sets are added

Polyploids arise by two main routes.

1. **Unreduced gametes.** Meiosis fails as a whole and gives a gamete with $2x$ chromosomes. With a normal gamete it forms a triploid, and with another unreduced gamete a tetraploid.
2. **Somatic doubling.** Chromosomes are copied but the cell does not divide. If this happens in a plant shoot that later flowers, the flowers produce $2x$ gametes.

If a diploid plant makes a fraction $f = 0.005$ of unreduced pollen and egg cells (an illustrative value), and gametes meet at random, triploid zygotes form with frequency $2f(1-f) = 0.00995$, and tetraploid ones with frequency $f^2 = 2.5\times10^{-5}$, some 400 times less often.

An **autopolyploid** has all its sets from one species. An **allopolyploid** combines sets from different species. The distinction matters in meiosis. A diploid hybrid with sets $A$ and $B$ is often sterile, because the $A$ chromosomes have no proper partners. Doubling gives $AABB$, in which every chromosome has one: $A$ pairs with $A$ and $B$ with $B$. Fertility can be restored in one step. Cultivated wheat, cotton and tobacco are allopolyploids.

## Why triploids are nearly sterile: a calculation

In a triploid each kind of chromosome is present three times. Suppose that in meiosis I two of the three go to one pole and one to the other, independently for each kind. A given gamete then receives one or two copies of each chromosome, with probability $1/2$ each. It is balanced only if the choice is the same for all $x$ kinds: all single, or all double. Therefore

$$P_\text{balanced} = \left(\tfrac12\right)^x+\left(\tfrac12\right)^x = 2^{\,1-x}.$$

Check: with $x = 1$ there is nothing to mismatch, and the formula gives $1$. For $x = 11$, the basic number of bananas, $P = 2^{-10} \approx 0.00098$. If the plant fertilised itself, both gametes would be balanced in about one case in a million ($9.5\times10^{-7}$). The other gametes are aneuploid and mostly give inviable seeds.

This agrees with observation: cultivated dessert bananas are typically triploid and practically seedless, and are propagated from shoots. The model is rough, since chromosomes may be lost or left unpaired, and gametes with one or two extra chromosomes sometimes work in plants. Triploids are therefore *nearly* sterile, and a few of their offspring can be tetraploid.

## Why polyploidy is common in plants

A polyploid keeps the ratio between genes, so its cells escape the main problem of aneuploids. They are often larger, and so sometimes are the organs. What remains is the problem of finding a mate: crossed with its diploid relatives, a new tetraploid gives triploids. Many plants can avoid this by self-fertilisation, or persist for years by vegetative growth. Many also add organs throughout life from meristems, so a doubled shoot can become a flower.

Most animals lack these ways out. Many have separate sexes, and a change of ploidy can upset sex determination or the dosage of sex chromosomes. Human triploids almost always die before birth. Even so, polyploid animals exist, particularly among fishes and amphibians, and some reproduce sexually.

More than half of the plant species studied descend from a polyploid ancestor. Over time the extra copies are lost or diverge, and the lineage behaves as a diploid again.

## Common mistakes

- **"Aneuploid means having extra chromosomes."** A tetraploid has many extra chromosomes and is euploid.
- **"Nondisjunction makes only abnormal gametes."** That holds, for the chromosome concerned, in meiosis I but not in meiosis II.
- **"All polyploids are sterile."** Odd numbers of sets are the main problem. Allotetraploids are often fully fertile; new autotetraploids often have reduced fertility, because four homologues may pair irregularly.
- **"Polyploidy is an improvement."** Most new polyploids probably disappear. Those we see are the survivors.

## Connections

This page builds on the two divisions of [meiosis](../../cell-biology/cell-division/meiosis.md). Changes of structure rather than number belong to *chromosomal rearrangements*. The barrier between a tetraploid and its diploid parents can make a new species within a few generations, a theme of the pages on speciation. Duplicated genes, whether from one segment or a whole genome, are raw material for the evolution of new functions.
