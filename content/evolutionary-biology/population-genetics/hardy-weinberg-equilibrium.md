---
id: evolutionary-biology/population-genetics/hardy-weinberg-equilibrium
title: "Hardy–Weinberg equilibrium"
summary: "The genotype frequencies reached after one generation of random mating, the assumptions behind them, and tests of departure."
prerequisites: [genetics/classical-genetics/mendels-law-of-segregation]
tags: [population-genetics, allele-frequency, random-mating, inbreeding]
aliases: ["equilibrio di Hardy-Weinberg", "legge di Hardy-Weinberg"]
references:
  - title: "Biology 2e, Population Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66523/index.cnxml"
    license: "CC-BY-4.0"
    note: "Allele frequencies, genotype frequencies p², 2pq and q², the usual assumptions, use as a baseline."
  - title: "Hardy–Weinberg principle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hardy%E2%80%93Weinberg_principle"
    license: "CC-BY-SA-4.0"
    note: "List of assumptions, sex-linked loci, chi-squared test with 1 degree of freedom, exact test, definition of F, papers of 1908."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Segregation](../../genetics/classical-genetics/mendels-law-of-segregation.md) says what one pair of parents produces. Population genetics asks what a whole population produces when many different pairs breed at once. The picture to keep in mind is an urn: every parent puts its gametes into a common pool, and each offspring is made by drawing two of them at random. If nothing else happens, the composition of the pool does not change, and the genotypes follow from it by simple probability. This is the **Hardy–Weinberg equilibrium**, published independently in 1908 by the mathematician G. H. Hardy and the physician Wilhelm Weinberg. It is the null model of population genetics: it shows what inheritance does by itself, so that everything else can be recognised by its effect.

## Allele frequencies and genotype frequencies

Consider a diploid population and one autosomal locus with two alleles, $A$ and $a$. Let $D$, $H$ and $R$ be the fractions of individuals with genotypes $AA$, $Aa$ and $aa$, so that $D + H + R = 1$. Each individual carries two copies of the gene. All the copies in $AA$ individuals are $A$, and half of those in $Aa$ individuals are, so the **allele frequencies** are

$$
p = D + \tfrac12 H, \qquad q = R + \tfrac12 H, \qquad p + q = 1 .
$$

These are pure numbers between $0$ and $1$. Genotype frequencies fix the allele frequencies, but the converse fails: $(D,H,R) = (0.5, 0, 0.5)$ and $(0.25, 0.5, 0.25)$ both have $p = 0.5$. The principle supplies the missing link.

**Statement.** Suppose that mating is random with respect to the locus, that allele frequencies are equal in the two sexes, that generations do not overlap, that the population is very large, and that there is no selection, mutation or migration. Then the allele frequencies stay constant, and after one generation the genotype frequencies are

$$
f(AA) = p^2, \qquad f(Aa) = 2pq, \qquad f(aa) = q^2 ,
$$

whatever the genotype frequencies were at the start.

## Why one generation is enough

Random mating means that a pair of genotypes forms with a probability equal to the product of their frequencies. An $AA$ child can come from three kinds of couple:

- $AA \times AA$, with frequency $D^2$; all the children are $AA$.
- $AA \times Aa$, with frequency $2DH$ (either parent may be the heterozygote); by segregation half of the children are $AA$.
- $Aa \times Aa$, with frequency $H^2$; a quarter of the children are $AA$.

Adding the contributions,

$$
D' = D^2 + DH + \tfrac14 H^2 = \left(D + \tfrac12 H\right)^2 = p^2 .
$$

Exchanging the roles of the alleles gives $R' = q^2$, and what remains is $H' = 1 - p^2 - q^2 = (p+q)^2 - p^2 - q^2 = 2pq$. The new allele frequency is

$$
p' = D' + \tfrac12 H' = p^2 + pq = p(p + q) = p .
$$

So $p$ has not changed, and the next generation again gives $p^2$, $2pq$, $q^2$. The perfect square is the urn at work: choosing couples at random and then letting them segregate is the same as drawing two gametes independently from the pool. The factor $2$ appears because a heterozygote can receive $A$ from the mother and $a$ from the father, or the reverse. With several alleles of frequencies $p_i$ the same argument gives $p_i^2$ for each homozygote and $2p_ip_j$ for each heterozygote.

The equilibrium is of an unusual kind. The genotype proportions are restored in one generation after a disturbance, but $p$ is not pulled back towards any special value. If something shifts $p$, the population settles at once at the proportions for the new $p$.

![Genotype frequencies expected at each frequency p of allele A: AA (solid) rises as p squared, aa (dotted) falls as q squared, Aa (dashed) peaks at 0.5 when p = 0.5. Open symbols show the sample of the worked example at p = 0.64: both homozygotes (circle and triangle) lie above their curves and the heterozygotes (square) lie below theirs.](../../../figures/evolutionary-biology/population-genetics/hardy-weinberg-genotype-frequencies.svg)

## Rare alleles hide in heterozygotes

The ratio of heterozygotes to $aa$ homozygotes is $2pq/q^2 = 2p/q$, which grows without limit as $a$ becomes rare. Take a recessive condition shown by 1 newborn in 10 000. If the proportions hold, $q = \sqrt{0.0001} = 0.01$ and carriers have frequency $2 \times 0.99 \times 0.01 = 0.0198$, about 1 person in 50. There are 198 carriers for each affected person, so 99% of the copies of the allele are in people without the condition. This is why selection against a rare recessive allele is so slow.

## Worked example: testing a sample

Suppose that $n = 500$ individuals are genotyped, with invented counts of 230 $AA$, 180 $Aa$ and 90 $aa$. First count alleles:

$$
p = \frac{2 \times 230 + 180}{2 \times 500} = 0.64, \qquad q = 0.36 .
$$

The expected counts are $np^2 = 204.8$, $2npq = 230.4$ and $nq^2 = 64.8$. The [chi-squared](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md) statistic adds up the squared deviations, each divided by its expected count:

$$
\chi^2 = \frac{(230-204.8)^2}{204.8} + \frac{(180-230.4)^2}{230.4} + \frac{(90-64.8)^2}{64.8} = 3.10 + 11.03 + 9.80 = 23.9 .
$$

There are three classes; one degree of freedom is lost because the total is fixed and another because $p$ was estimated from the same data, which leaves one. The 5% threshold for one degree of freedom is $3.84$, so the sample departs clearly from the expected proportions (the probability of a value this large by chance is about $10^{-6}$).

The size and direction of the departure are measured by

$$
F = 1 - \frac{H_\text{obs}}{2pq} = 1 - \frac{180}{230.4} = 0.219 ,
$$

a shortage of heterozygotes of about 22%. For two alleles the two quantities are tied by $\chi^2 = nF^2$, and indeed $500 \times 0.21875^2 = 23.9$. The relation also shows how weak the test is: a departure with $F = 0.05$ needs a sample of more than $3.84/0.05^2 = 1536$ individuals to cross the threshold. When some expected counts are small, an exact test is used instead.

## What each broken assumption does

- **Mating between relatives** raises both homozygotes and lowers heterozygotes, but by itself leaves $p$ unchanged. Choice of partners similar for the trait raises homozygosity too.
- **Hidden subdivision.** Mix two equal groups, each in equilibrium, with $p = 0.9$ and $p = 0.3$. The average heterozygosity is $(0.18 + 0.42)/2 = 0.30$, while the pooled $p = 0.6$ predicts $0.48$. The mixture lacks heterozygotes although mating within each group is random; this is the *Wahlund effect*.
- **Different frequencies in the sexes.** With $p_m$ in males and $p_f$ in females, the first generation has $f(AA) = p_mp_f$, not yet a square of the mean. At an autosomal locus the sexes are then equal, and the second generation reaches the equilibrium. At an X-linked locus the difference between the sexes changes sign and halves each generation, so the approach is gradual.
- **Selection, mutation and migration** change $p$, usually slowly for mutation. **Finite size** makes $p$ wander at random: this is *genetic drift*.
- **Laboratory errors.** If one allele sometimes fails to be detected, heterozygotes are read as homozygotes. For this reason the test is also a routine quality control of genotype data.

## Common mistakes and limits

- **"Dominant alleles spread."** Dominance describes the phenotype of the heterozygote. It does not appear in the derivation, and $p' = p$ whichever allele is dominant.
- **"The proportions fit, so the population is not evolving."** Fitting proportions do not show that $p$ is constant. If survival to adulthood is $1$, $v$ and $v^2$ for the three genotypes, the adults have proportions $p^2 : 2pqv : q^2v^2$, the terms of $(p + qv)^2$. They fit perfectly while $p$ changes.
- **"The proportions do not fit, so the population is evolving."** Inbreeding and subdivision give misfits with constant allele frequencies, if evolution is taken as change in those frequencies.
- **Using $q = \sqrt{R}$ and then testing.** When only the recessive phenotype can be recognised, this estimate assumes the equilibrium. No degree of freedom is left to test it.
- **Taking the assumptions literally.** No real population is infinite, yet many loci in large populations fit closely, because a single round of nearly random mating is enough to produce the proportions.

## Connections

The principle joins [Mendel's law of segregation](../../genetics/classical-genetics/mendels-law-of-segregation.md) to populations: particulate inheritance preserves variation, instead of blending it away. The pages that follow relax one assumption at a time. *Selection at one locus* gives the genotypes different fitness, *genetic drift* makes the population finite, and *inbreeding* computes $F$ from pedigrees. *Gene flow and population structure* turns the lack of heterozygotes in a mixture into a measure of differentiation, and *linkage disequilibrium* asks the same question of independence for alleles at two loci.
