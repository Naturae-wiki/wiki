---
id: genetics/mutation-and-repair/mutation-rate
title: "Mutation rate"
summary: "How often new mutations arise, per base and per generation, and how the rate is measured with sequenced families."
prerequisites: [genetics/genes-and-genomes/dna-as-the-genetic-material, probability-and-statistics/probability/binomial-and-poisson-distributions]
tags: [genetics, mutation, de-novo-mutation, genome-sequencing, poisson-distribution]
aliases: [tasso di mutazione, frequenza di mutazione, mutazioni de novo]
references:
  - title: "New insights into the generation and role of de novo mutations in health and disease"
    author: "Rocio Acuna-Hidalgo, Joris A. Veltman, Alexander Hoischen"
    url: "https://doi.org/10.1186/s13059-016-1110-1"
    license: "CC-BY-4.0"
    note: "Human rate 1.0 to 1.8e-8, 44 to 82 per child, 80% paternal, 0.24 per year of maternal age, CpG factor, 23 divisions a year, 7% postzygotic."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

DNA is copied with great accuracy, but not perfectly, and it is damaged between one copying and the next. A few changes escape correction and are passed on. The mutation rate says how many. It is a tiny probability multiplied by an enormous number of opportunities: a given base hardly ever changes between parent and child, yet practically every child carries dozens of new changes.

## A rate needs a denominator

A **mutation rate** is the expected number of new mutations per opportunity to mutate. The opportunity must be stated, because three choices are in common use:

- **Per base pair per generation**, written $\mu$ here. It counts changes at one site along one line of descent, from a gamete that formed the parent to a gamete that the parent makes.
- **Per locus per generation**, written $u$: the probability that a whole gene copy acquires a mutation of some specified kind, for example one that destroys its function.
- **Per cell division**, the natural choice for bacteria and for cells in culture, where each division is one generation of cells.

If the $L$ relevant sites of a gene mutate independently with the same small rate, the gene escapes with probability $(1-\mu)^L$, so

$$u = 1-(1-\mu)^L \approx \mu L \qquad (\mu L \ll 1).$$

With $\mu = 1.2\times10^{-8}$ and a coding sequence of $L = 1500$ bases, $u \approx 1.8\times10^{-5}$: about one gamete in 56,000 carries a new substitution somewhere in that sequence. The rate of *loss of function* is a different number. Many substitutions leave the protein working, which lowers it, while small insertions, deletions and larger rearrangements add to it.

A **mutation frequency** is something else again: the proportion of cells or individuals that carry a mutant allele now. It depends on the rate, but also on how long mutants have been accumulating and on whether they multiply faster or slower than the rest.

## Why the count per child is nearly Poisson

A child receives two haploid genomes, each of $G$ base pairs, so there are $2G$ sites at which a new mutation could have entered. Each has a small probability $\mu$. If sites are independent, the number $K$ of new mutations is binomial with $2G$ trials. For many trials and a small probability, the [binomial distribution becomes a Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md):

$$P(K=k) = \frac{m^k e^{-m}}{k!}, \qquad m = 2G\mu .$$

For the human genome take $G = 3.1\times10^{9}$ and $\mu = 1.2\times10^{-8}$. Then

$$m = 2 \times 3.1\times10^{9} \times 1.2\times10^{-8} = 74.4 .$$

The standard deviation of a Poisson variable is the square root of its mean, here $8.6$. Two siblings can therefore differ by ten or more new mutations through chance alone.

![Left: a trio at one site. Both parents are C/C and the child is C/T, so the T is new. Right: Poisson probabilities for a mean of 74.4 new substitutions per child, marked by the dashed line. Most children fall between about 57 and 92, even though the rate is the same for all of them.](../../../figures/genetics/mutation-and-repair/trio-and-poisson-counts.svg)

The rate is not the same at every site, but that hardly matters for this result. A sum of many independent rare events with different probabilities is still close to Poisson, with $m$ equal to the sum of the probabilities. What does break the Poisson form is variation of $m$ between families, for instance through the parents' ages: the variance of the counts then exceeds the mean.

## Counting mutations in sequenced families

Before genomes could be sequenced, human rates were inferred from the incidence of dominant or X-linked diseases, which gives $u$ for a few genes. Now the mutations can be counted directly. The unit of study is the **trio**: father, mother and child.

1. Sequence the three genomes, reading each site many times.
2. Keep the sites where all three genotypes can be determined reliably. Their number, $C$, is the **callable genome**. Repetitive regions are largely lost at this step.
3. Look for sites where the child is heterozygous and both parents are homozygous for the other allele. These are candidate new mutations.
4. Filter them. Sequencing errors vastly outnumber true mutations before filtering, and a parental allele that was missed looks exactly like a new one. In a true germline mutation about half of the child's reads carry the new base.
5. Correct for the errors that remain. Let $n$ be the number of candidates kept, $\phi$ the fraction of them that are false (estimated by resequencing a sample) and $\beta$ the fraction of true mutations that the filters discard (estimated by planting artificial mutations in the data).

The true number at callable sites is then $n(1-\phi)/(1-\beta)$. Each child offers $2C$ opportunities, so for $N$ children

$$\hat\mu = \frac{n\,(1-\phi)}{2CN\,(1-\beta)} .$$

Forgetting the factor 2 doubles the estimate; using the whole genome in place of $C$ lowers it.

### Worked example

An invented study has $N = 20$ trios, $C = 2.6\times10^{9}$ callable sites, $n = 1310$ candidates kept, $\phi = 0.05$ and $\beta = 0.08$. The corrected number is $1310\times0.95/0.92 = 1353$. The opportunities are $2\times2.6\times10^{9}\times20 = 1.04\times10^{11}$. Hence

$$\hat\mu = \frac{1353}{1.04\times10^{11}} = 1.30\times10^{-8}\ \text{per base pair per generation}.$$

The relative counting error is $1/\sqrt{1310} = 2.8\%$, or $0.04\times10^{-8}$. Twenty families already fix the average well. The uncertainty in $\phi$, $\beta$ and $C$ is then likely to matter more than the counting.

## Comparison with measured values

Published studies of human families give $1.0$ to $1.8\times10^{-8}$ single-base substitutions per base pair per generation, or 44 to 82 per child, of which one or two fall in coding sequence. Our 74.4 lies inside this range. Small insertions and deletions are roughly ten times rarer.

The average hides strong variation:

- **Between sites.** The sequence CG is a hot spot. Its cytosine is often methylated, and methylcytosine that loses its amino group becomes thymine, a normal base that is harder to recognise as damage. In humans such sites mutate about ten to eighteen times as often as others.
- **Between parents.** About 80% of new human point mutations come from the father, and their number rises with his age.
- **With the mother's age.** The number also rises here, more slowly: one large cohort gave 0.24 extra mutations per year.
- **In time.** Around 7% of apparently new mutations seem to have arisen after fertilisation, in the early embryo. They are present in only part of the child's cells.

## Copying errors are not the whole story

The stem cells that give rise to sperm divide throughout adult life, about 23 times a year, whereas a woman's egg precursors finish their mitoses before her birth. It is tempting to conclude that mutations simply count divisions. The numbers argue against that.

The early divisions of the human germ line are estimated to add 0.5 to 0.7 mutations per haploid genome each. By the age of 40 the lineage of a sperm has passed through more than 600 divisions. At a constant 0.5 per division it would carry over 300 new mutations. The father's share actually observed is about 80% of 44 to 82, or 35 to 66 averaged over ages. The later stem-cell divisions must therefore be much more accurate per division than the early ones. The maternal age effect points the same way from the other side: egg cells that no longer divide still accumulate changes, presumably from damage that is not repaired. The rate per generation combines copying errors, damage, repair and time.

## Common mistakes and limits

- **"A low rate means mutation is negligible."** With roughly $1.3\times10^{8}$ births a year, a given site is expected to mutate in $2\times1.2\times10^{-8}\times1.3\times10^{8} \approx 3$ newborns every year somewhere in the world.
- **Comparing rates with different denominators.** A bacterial rate per division and a human rate per generation, which spans many divisions, can't be set side by side without conversion.
- **Treating the rate as a universal constant.** It differs between species, sites, sexes and individuals, and mutagens or defective repair raise it.
- **Confusing mutation with substitution between species.** A trio shows mutations almost as they arise. Differences between species have also passed through selection and *genetic drift*.
- **Missing mutations.** Changes incompatible with development are not seen in living children, and short reads miss many changes in repeats, so family studies measure the rate for the observable part.

## Connections

The rate rests on the chemistry of [DNA as the genetic material](../genes-and-genomes/dna-as-the-genetic-material.md), which can be copied and miscopied. The *Luria–Delbrück experiment* measures a rate per cell division from the spread between bacterial cultures, where the counts are far from Poisson because early mutants leave many descendants. *DNA repair* explains why the rate is so low. In population genetics, $u$ balances the removal of harmful alleles by selection, and $\mu$ sets the pace of neutral change.
