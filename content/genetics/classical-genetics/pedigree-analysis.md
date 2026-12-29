---
id: genetics/classical-genetics/pedigree-analysis
title: "Pedigree analysis"
summary: "Reading a family tree to infer how a trait is inherited, and computing the probability that a relative carries an allele."
prerequisites: [genetics/classical-genetics/dominance-and-multiple-alleles, genetics/classical-genetics/sex-chromosomes-and-sex-linkage]
tags: [genetics, pedigrees, inheritance-patterns, carriers, conditional-probability]
aliases: [analisi dei pedigree, analisi degli alberi genealogici, albero genealogico genetico]
references:
  - title: "Biology 2e, Characteristics and Traits"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66487/index.cnxml"
    license: "CC-BY-4.0"
    note: "Why pedigrees replace test crosses in humans, alkaptonuria as a recessive disorder, unaffected parents of an affected child are heterozygous, X-linked recessive inheritance and carriers."
  - title: "Pedigree chart"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pedigree_chart"
    license: "CC-BY-SA-4.0"
    note: "Symbols, sibship lines, birth order, numbering of generations and individuals, proband arrow, usual patterns of the modes of inheritance."
  - title: "Incomplete Penetrance and Variable Expressivity: From Clinical Studies to Population Cohorts"
    author: "Rebecca Kingdom, Caroline F. Wright"
    url: "https://doi.org/10.3389/fgene.2022.920390"
    license: "CC-BY-4.0"
    note: "Incomplete penetrance and late onset; apparently unaffected parents can pass on a disease variant."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A breeder who wants to know whether a pea plant carries a recessive allele makes a test cross and counts the offspring. With humans this is neither ethical nor practical, and families are small. What can be done is to collect the families that already exist, draw who is related to whom and who has the trait, and ask which rule of inheritance could have produced the pattern. The drawing is a **pedigree**. It serves two purposes: to infer the mode of inheritance, and then to calculate the probability that a given relative carries the allele.

## Reading the diagram

The symbols are conventional:

- a square is a male, a circle a female, a diamond a person of unknown or unspecified sex;
- a filled symbol is a person with the trait, called *affected*;
- a horizontal line joins two parents, and a double line joins parents who are relatives;
- a vertical line leads down to their children, listed from left to right in order of birth;
- generations have Roman numerals and persons in a generation Arabic ones, so II-3 is the third person of the second generation;
- an arrow marks the **proband**, the person through whom the family came to attention.

![Two pedigrees. Numbers in red under the symbols are probabilities of carrying one copy of the recessive allele. (a) The affected woman II-3 has unaffected parents, so both are carriers; her unaffected siblings are carriers with probability 2/3, and the first cousins III-1 and III-2 with probability 1/3. (b) The woman II-2 has a carrier mother; two unaffected sons lower her probability from 1/2 to 1/5.](../../../figures/genetics/classical-genetics/carrier-probabilities-in-two-pedigrees.svg)

## Inferring the mode of inheritance

The method is elimination. For each mode, try to assign genotypes to everyone. If one person cannot be given a genotype, that mode is excluded, provided that its assumptions hold. Assume for now **full penetrance** (everyone with the genotype shows the trait) and no new mutation. Three observations are especially informative.

1. **An affected child of two unaffected parents.** The allele was present in the parents without showing, so the trait is recessive. If the affected child is a daughter, X-linked recessive inheritance is excluded too: she would need an affected allele on the X from her father, and he, with one X, would be affected.
2. **An unaffected child of two affected parents.** Two parents homozygous for a recessive allele have only affected children. The trait is therefore dominant.
3. **An affected father with an affected son.** The son received his father's Y, not his X. If the mother does not have the allele, X-linkage is excluded.

When none of these occurs, one has to compare typical patterns, which are weaker evidence:

| Mode | Usual pattern |
|---|---|
| Autosomal dominant | each affected person has an affected parent; both sexes alike; half of the children of an affected heterozygote |
| Autosomal recessive | affected siblings with unaffected parents; more often in children of relatives |
| X-linked recessive | mostly males, related through unaffected women; no father-to-son transmission |
| X-linked dominant | an affected father has all daughters and no sons affected |
| Y-linked | from a father to all sons |
| Mitochondrial | from an affected mother, never or almost never from a father |

In part (a) of the figure, II-3 is an affected daughter of unaffected parents. The first observation applies, and the trait is autosomal recessive. *Alkaptonuria*, a disorder in the breakdown of the amino acids phenylalanine and tyrosine, is inherited in this way.

## The probability of being a carrier

Call the recessive allele $a$. Since II-3 is $aa$, both of her parents are $Aa$. A child of $Aa\times Aa$ is $AA$, $Aa$ or $aa$ with probabilities $\tfrac14,\tfrac12,\tfrac14$. Her sister II-2 is unaffected, so $aa$ is excluded, and the remaining probabilities must be divided by their sum:

$$P(Aa\mid\text{unaffected})=\frac{1/2}{1/4+1/2}=\frac23 .$$

This is the most often missed step of the subject. The value $\tfrac12$ would be right for a child whose phenotype is unknown, for example one before birth. Knowing that II-2 is unaffected removes one of four equal cases, and two of the three left are heterozygous.

For the next generations, multiply along the line of descent. Suppose the partners who come from outside the family do not carry the allele. Then III-1 has it only if II-2 does and passes it on: $\tfrac23\cdot\tfrac12=\tfrac13$. The same holds for his cousin III-2. The couple III-1 and III-2 are both carriers with probability $\tfrac13\cdot\tfrac13=\tfrac19$. This product is allowed because, given that the grandparents are both $Aa$, what II-2 and II-4 received is independent. A child of theirs is affected with probability

$$\tfrac13\cdot\tfrac13\cdot\tfrac14=\tfrac1{36}\approx0.028 .$$

**Comparison.** What if III-1 has children with an unrelated, unaffected woman? Suppose the frequency of $a$ is $q=0.01$. With random mating the genotypes $AA$ and $Aa$ have frequencies $(1-q)^2$ and $2q(1-q)$. Among unaffected people the fraction of carriers is

$$\frac{2q(1-q)}{(1-q)^2+2q(1-q)}=\frac{2q}{1+q}\approx0.0198 .$$

The probability for a child becomes $\tfrac13\cdot0.0198\cdot\tfrac14\approx0.0017$, or about one in $600$, seventeen times lower than with the cousin. This is why rare recessive conditions appear more often in children of relatives: both parents can have received the same allele from a common ancestor.

## Using children as evidence

In part (b) the trait is X-linked recessive. Woman I-2 has an affected brother and an affected son, so she is taken to be a carrier. Her daughter II-2 received the allele with probability $\tfrac12$. She now has two unaffected sons. Each would have been affected with probability $\tfrac12$ if she were a carrier, so their health is evidence that she is not.

**Bayes' theorem** gives the weight of this evidence. For each hypothesis, multiply the prior probability by the probability of what was observed:

| | carrier | not a carrier |
|---|---|---|
| prior | $\tfrac12$ | $\tfrac12$ |
| two unaffected sons, given the hypothesis | $\tfrac12\cdot\tfrac12=\tfrac14$ | $1$ |
| product | $\tfrac18$ | $\tfrac12$ |

Dividing by the sum of the products,

$$P(\text{carrier}\mid\text{two unaffected sons})=\frac{1/8}{1/8+1/2}=\frac15 .$$

The probability that the next son is affected is $\tfrac15\cdot\tfrac12=\tfrac1{10}$, not $\tfrac14$. With $n$ unaffected sons the same calculation gives $1/(1+2^n)$.

**Check.** For $n=0$ the formula returns the prior $\tfrac12$. As $n$ grows it tends to zero but never reaches it: unaffected sons cannot prove that she is not a carrier. A single affected son, on the other hand, gives the second column a product of zero, and the probability becomes 1 (if new mutations are neglected).

## What can mislead

- **Incomplete penetrance and late onset.** If only $80\%$ of the carriers of a dominant allele show the trait, an unaffected child of an affected heterozygote and a partner without the allele still has it with probability $\frac{0.5\times0.2}{0.5\times0.2+0.5}=\tfrac16$. Such a person can have affected children, and the trait seems to skip a generation.
- **New mutations.** An affected child of unaffected parents may have a new dominant allele. A single case in a family is therefore ambiguous.
- **Carriers from outside.** If a recessive allele is common, partners often carry it, and an affected person can have affected children. The pattern then resembles dominance.
- **Selection of families.** Suppose that families with three children and two carrier parents are studied only if at least one child is affected. The families without affected children, $(3/4)^3\approx42\%$ of them, are never seen. In the others the expected fraction affected is $\frac{1/4}{1-(3/4)^3}=\frac{16}{37}\approx43\%$, not $25\%$. Comparing raw counts with Mendel's ratio would mislead; the correction is called an *ascertainment correction*.
- **Errors in the data**, such as a mistaken parentage, or a similar trait with a different cause.

## Common mistakes

- **"Dominant traits are the common ones."** Dominance concerns the phenotype of heterozygotes, not frequency.
- **"One child in four is affected, so after one affected child the next three are safe."** Each child is an independent event, with probability $\tfrac14$ every time.
- **"It affects more men in this family, so it is X-linked."** In a small family this can happen by chance.

## Connections

The rules come from [dominance](dominance-and-multiple-alleles.md) and from [sex linkage](sex-chromosomes-and-sex-linkage.md), applied to families instead of crosses. *Linkage and recombination* follows a marker together with a trait. *Hardy–Weinberg equilibrium* justifies the carrier frequency used for unrelated partners, and *Inbreeding* generalises the calculation for cousins.
