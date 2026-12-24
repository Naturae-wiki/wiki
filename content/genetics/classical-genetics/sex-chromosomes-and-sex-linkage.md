---
id: genetics/classical-genetics/sex-chromosomes-and-sex-linkage
title: "Sex chromosomes and sex linkage"
summary: "Genes on the X chromosome and their inheritance, other systems of sex determination, and dosage compensation."
prerequisites: [genetics/classical-genetics/mendels-law-of-segregation, cell-biology/cell-division/meiosis]
tags: [genetics, sex-chromosomes, x-linkage, sex-determination, dosage-compensation]
aliases: [cromosomi sessuali, eredità legata al sesso, eredità legata all'X]
references:
  - title: "Biology 2e, Characteristics and Traits"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66487/index.cnxml"
    license: "CC-BY-4.0"
    note: "X and Y chromosomes, white eyes in Drosophila and reciprocal crosses, hemizygous males, human X-linked recessive disorders and carriers."
  - title: "Biology 2e, Chromosomal Basis of Inherited Disorders"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66494/index.cnxml"
    license: "CC-BY-4.0"
    note: "X inactivation, Barr bodies, tortoiseshell cats, genes still expressed on the inactive X, X0 and XXY in humans."
  - title: "Sex Determination: Why So Many Ways of Doing It?"
    author: "Doris Bachtrog et al."
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4077654/"
    license: "CC-BY-4.0"
    note: "Sry in mammals, XY, ZW, X0 and haplodiploid systems, about 12% of animal species haplodiploid, sex reversal by temperature, degeneration of the Y. PLoS Biology 2014."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Mendel's crosses give the same result whichever parent contributes a given allele. For some genes this symmetry fails: a trait passes from a father to none of his sons, or appears mostly in males. The reason is that in many species one pair of chromosomes is not a matched pair. The two sexes carry different sets, so a gene on such a chromosome is present in two copies in one sex and in one copy in the other. Segregation works as usual, but the chromosome a gamete carries can also influence the sex of the offspring.

## An unequal pair

In humans, 22 pairs of chromosomes are **autosomes**, alike in both sexes. The remaining pair are the **sex chromosomes**: typically two X in females, one X and one Y in males. The Y is much shorter than the X and carries far fewer genes. The two share small regions of similar sequence, the **pseudoautosomal regions**, which allow them to pair in male [meiosis](../../cell-biology/cell-division/meiosis.md). Genes there are present on both chromosomes and are inherited nearly like autosomal ones.

A gene is **X-linked** if it is on the X and has no counterpart on the Y. A male has a single allele of it and is called **hemizygous**. Dominance, a relation between two alleles, does not arise for him: the allele he has is the one that shows.

In the meiosis of an XY male, X and Y separate at the first division, so half of the sperm carry X and half Y. Every egg of an XX female carries an X. Hence:

- a son receives his X from his mother and his Y from his father;
- a daughter receives one X from each parent;
- a father passes his X to every daughter and to no son.

These rules, together with the [law of segregation](mendels-law-of-segregation.md) for the two X of the mother, are all that is needed for X-linked inheritance. They assume the normal separation of chromosomes.

## Reciprocal crosses: white eyes in the fruit fly

The fruit fly *Drosophila melanogaster* also has XX females and XY males. In 1910 Thomas Morgan assigned the gene for white eyes to what became known as the X chromosome. Write $X^+$ for the X with the dominant allele for red eyes and $X^w$ for that with the recessive allele for white. Two crosses are **reciprocal** if the sexes of the two parental types are exchanged.

![Reciprocal crosses for white eyes. Shaded bars marked + are X chromosomes with the red allele, white bars marked w are X with the white allele, short bars with a grey outline are Y. (a) Red mother and white father: the F1 is all red, and in the F2 only half of the males are white. (b) White mother and red father: F1 females are red and F1 males white, and in the F2 half of each sex is white.](../../../figures/genetics/classical-genetics/reciprocal-crosses-white-eyes.svg)

**Red mother, white father.** The cross is $X^+X^+\times X^wY$. Daughters are $X^+X^w$ and sons $X^+Y$: all red. In the next cross, $X^+X^w\times X^+Y$, every daughter gets $X^+$ from her father and is red. Sons get $X^+$ or $X^w$ from their mother with probability $\tfrac12$. In total $\tfrac34$ of the $F_2$ are red and $\tfrac14$ white, which looks like Mendel's $3:1$, but all the white flies are male.

**White mother, red father.** The cross is $X^wX^w\times X^+Y$. Daughters are $X^+X^w$, red; sons are $X^wY$, white. The trait has passed from mother to sons, "criss-cross". The $F_1$ intercross, $X^+X^w\times X^wY$, gives half red and half white in both sexes.

For an autosomal gene the two crosses would give the same offspring. A difference between reciprocal crosses, with a different ratio in each sex, is the signature of sex linkage.

## Worked example: a recessive X-linked condition

Haemophilia A and B and common forms of red–green colour blindness in humans are X-linked recessive. Let $X^h$ carry the recessive allele.

**In a family.** A woman is a carrier, $X^HX^h$; her partner is $X^HY$. Each son has probability $\tfrac12$ of being affected, and each daughter $\tfrac12$ of being a carrier. For a child of unknown sex, the probability of an affected son is $\tfrac12\cdot\tfrac12=\tfrac14$. With three sons, the probability that none is affected is $(\tfrac12)^3=\tfrac18$, so three healthy sons do not prove that a woman is not a carrier.

**In a population.** Suppose a fraction $q=0.08$ of the X chromosomes carry a recessive allele, equally in both sexes, and that mating is random. A male needs one copy, a female two:

$$P(\text{affected male})=q=0.08,\qquad P(\text{affected female})=q^2=0.0064 .$$

The ratio is $q/q^2=1/q=12.5$ males for each female. For a rarer allele, $q=10^{-4}$, it would be $10\,000$. The excess of affected males is thus stronger the rarer the allele. This agrees with observation: X-linked recessive disorders appear mostly in males, and more extremely so when they are rare. For an X-linked dominant allele the direction reverses. Females are affected with probability $1-(1-q)^2=2q-q^2$, nearly twice as often as males when $q$ is small.

## What decides the sex

An XY pair does not work in the same way everywhere. In nearly all mammals the switch is a gene on the Y, *Sry*. Its expression in the early embryo starts the development of testes; without it, ovaries develop. In *Drosophila* the Y does not determine maleness, although it is needed for male fertility: the signal is the number of X chromosomes. Unusual sets of chromosomes show the contrast. A human with a single X and no Y develops as female, and one with XXY as male; in the fly, X0 is male and XXY female.

Other animals use other systems:

| System | Females | Males | Examples |
|---|---|---|---|
| XY | XX | XY | almost all mammals, many flies |
| X0 | XX | X, no Y | many grasshoppers |
| ZW | ZW | ZZ | birds, butterflies, many snakes |
| Haplodiploidy | diploid | haploid | ants, bees, wasps |
| Temperature | no fixed difference | no fixed difference | alligators, many turtles |

In the ZW system the female has the unequal pair. For Z-linked genes the rules are reversed: females are hemizygous and show recessive alleles more often. In haplodiploid species males normally develop from unfertilised eggs, so every gene of a male is hemizygous. Such systems have changed many times in evolution, and none is a stage on the way to another.

Differentiated X and Y chromosomes derive from an ordinary pair of autosomes. After one acquired a sex-determining gene, recombination around it stopped, and the Y lost many of its genes. This is why so many genes are present on the X alone.

## Dosage compensation

The loss of genes from the Y leaves a quantitative problem. If each copy of an X-linked gene gave the same amount of product, XX cells would make twice as much as XY cells, while autosomal genes would give equal amounts. **Dosage compensation** is the set of mechanisms that reduce this difference, and they differ between lineages:

- **Placental mammals** silence most of one X in each cell of the female. This *X inactivation* occurs early in the embryo; the inactive X condenses into a **Barr body**.
- ***Drosophila*** raises transcription from the single X of the male about twofold.
- **The nematode *Caenorhabditis elegans*** lowers transcription from both X of the XX animal (a hermaphrodite) by about half.
- **Birds** compensate only partly, gene by gene.

In placental mammals the choice between maternal and paternal X in the embryo itself is random in each cell, and is then inherited by the cell's descendants. A heterozygous female is therefore a mosaic. In cats, a gene for orange coat is X-linked, and a female with two different alleles has patches of two colours, the tortoiseshell coat. A male with one X normally cannot have it; the rare tortoiseshell males are mostly XXY.

The mosaic has a medical consequence. A carrier of haemophilia has on average half of her cells using the normal allele, usually enough. If by chance most cells have inactivated the X with the normal allele, she can have symptoms.

Inactivation is not complete. Some genes on the inactive X are still expressed. This helps to explain why X0 and XXY differ from XX and XY, even though one X is active in each case.

## Common mistakes

- **"A father can pass an X-linked trait to his son."** He gives his son a Y. An affected son has the allele from his mother, or from a new mutation.
- **"X-linked means only in males."** Females with two recessive alleles are affected, and heterozygotes sometimes are.
- **"Sex-linked genes are genes for sex."** Most genes on the X, such as those for clotting factors, have nothing to do with sex determination.

## Connections

The page applies the [law of segregation](mendels-law-of-segregation.md) to an unequal pair of chromosomes, separated in [meiosis](../../cell-biology/cell-division/meiosis.md). *Pedigree analysis* uses the absence of father-to-son transmission to recognise X-linked traits in families. *X-chromosome inactivation* explains how a whole chromosome is silenced and how the state is inherited. *Linkage and recombination* follows several genes on one chromosome.
