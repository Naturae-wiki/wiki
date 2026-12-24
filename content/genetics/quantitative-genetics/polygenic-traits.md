---
id: genetics/quantitative-genetics/polygenic-traits
title: "Polygenic traits"
summary: "How many genes of small effect and the environment add up to a continuous, bell-shaped trait."
prerequisites: [genetics/classical-genetics/mendels-law-of-independent-assortment, probability-and-statistics/probability/central-limit-theorem]
tags: [genetics, quantitative-genetics, polygenic-inheritance, continuous-variation]
aliases: ["caratteri poligenici", "eredità poligenica", "caratteri quantitativi"]
references:
  - title: "Biology 2e, Mendel’s Experiments and the Laws of Probability"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66486/index.cnxml"
    license: "CC-BY-4.0"
    note: "Continuous variation from the action of many genes, human height as example, blending theory, Mendel's choice of discontinuous traits."
  - title: "Polygene"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polygene"
    license: "CC-BY-SA-4.0"
    note: "Additive model of polygenes, link with the central limit theorem, influence of the environment."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Mendel worked with pea characters that fall into separate classes: violet or white, round or wrinkled. Most differences between individuals are not like that. Human height, the yield of a crop or the milk production of a cow vary by small gradations, and offspring often look like a blend of their parents. This seems to contradict inheritance by discrete genes, but it does not. If many genes each add a little to a trait, and the environment adds its own scatter, the discrete steps become too small and too blurred to see. What remains is a smooth, bell-shaped distribution. A **polygenic trait** is one whose variation in a population is influenced by many genes.

## The additive model

Take a diploid organism and $L$ loci that affect a trait. At each locus call the allele that raises the trait "plus" and the other "minus". The simplest model assumes that each plus allele adds the same amount $a$, whatever the other alleles are:

$$
P = G + E, \qquad G = g_0 + aK ,
$$

where $P$ is the measured value (the phenotype), $G$ the genotypic value, $K$ the number of plus alleles carried, from 0 to $2L$, $g_0$ the value of an individual with none, and $E$ the environmental deviation, with mean zero. $P$, $G$, $E$ and $a$ are in the unit of the trait, for example centimetres.

Two assumptions are packed into $G$. There is no dominance, so a heterozygote lies midway between the homozygotes; and there is no epistasis, so the loci do not alter each other's effects.

## From Mendel's laws to a binomial distribution

Cross two true-breeding lines, one with plus alleles at all $L$ loci and one with none. The first generation (F1) is heterozygous everywhere. Now cross F1 individuals with each other and follow the second generation (F2).

1. **One locus.** By the [law of segregation](../classical-genetics/mendels-law-of-segregation.md), each of the two alleles an F2 individual receives is plus with probability $\tfrac12$. The number of plus alleles is 0, 1 or 2 with probabilities $\tfrac14, \tfrac12, \tfrac14$.
2. **Many loci.** If the loci [assort independently](../classical-genetics/mendels-law-of-independent-assortment.md), an F2 individual is the result of $2L$ independent draws, so $K$ is binomial:

$$
\Pr(K = k) = \binom{2L}{k}\left(\frac12\right)^{2L} .
$$

3. **Mean and variance.** A single draw has mean $\tfrac12$ and variance $\tfrac14$. Adding $2L$ of them gives mean $L$ and variance $L/2$, so

$$
\bar G = g_0 + aL, \qquad V_G = \frac{a^2 L}{2} .
$$

4. **Shape.** By the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md), $K$ approaches a normal distribution as $L$ grows. Neither equal effects nor frequencies of one half are needed for this. In a randomly mating population where the plus allele at locus $i$ has frequency $p_i$ and effect $a_i$, independent loci contribute $2p_i(1-p_i)a_i^2$ each to $V_G$. The sum is still nearly normal, provided that many loci contribute and no single one supplies a large part of the variance.

With $L$ loci of equal effect there are $2L + 1$ classes of genotypic value: 3, 7 and 21 for 1, 3 and 10 loci. (The genotypes are more numerous, $3^L$, but many share the same $K$.) For a fixed difference $D = 2La$ between the parental lines, the step between neighbouring classes is $a = D/(2L)$, which shrinks as loci are added.

## What the environment adds

Genetically identical plants grown in one field do not reach the same height: soil, light, water and accidents of development differ. This turns each sharp genotypic class into a small bell of its own. If $G$ and $E$ are independent, their variances add:

$$
V_P = V_G + V_E .
$$

Classes stay visible while the step between them is large compared with the environmental standard deviation, and merge when the two are similar. So a trait can look continuous with few genes, if the environment blurs them enough.

## Worked example: three loci

The numbers are invented for the calculation. Two true-breeding lines of a plant have mean heights of 10 cm and 22 cm, and differ at three unlinked loci of equal, additive effect. Then $D = 12\unit{cm}$, $a = 12/6 = 2\unit{cm}$, and the F2 classes out of 64 are:

| Plus alleles | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Genotypic value (cm) | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
| Share of 64 | 1 | 6 | 15 | 20 | 15 | 6 | 1 |

The mean is 16 cm and $V_G = 2^2 \times 3/2 = 6\unit{cm^2}$. Let the environmental standard deviation be 1.5 cm, so $V_E = 2.25\unit{cm^2}$. Then $V_P = 8.25\unit{cm^2}$, a standard deviation of 2.87 cm.

What fraction of F2 plants is taller than 21 cm? Summing the seven overlapping bells gives 4.08%. The normal curve with mean 16 and standard deviation 2.87 gives $z = 5/2.87 = 1.74$ and 4.09%. Three loci and a modest environmental scatter are already hard to tell from a perfect bell.

![Height distributions in an F2 generation whose parental lines average 10 and 22 cm. Left: one locus gives three classes, 1:2:1. Centre: three loci give seven classes, 1:6:15:20:15:6:1. Right: with three loci and an environmental standard deviation of 1.5 cm the classes merge into a smooth curve (solid), almost on top of the normal curve with the same mean and variance (dashed).](../../../figures/genetics/quantitative-genetics/polygenic-trait-distributions.svg)

## Checks: which observations fit the model

**Limiting case.** With $L = 1$ the binomial formula gives 1:2:1, the ratio of a single gene without dominance.

**F1 against F2.** The parental lines and the F1 are each genetically uniform, so their variation is environmental. The F2 also has $V_G$. The model therefore predicts an F2 with the same mean as the F1 but a larger spread: here 2.87 cm against 1.5 cm. Blending inheritance, in which parental contributions mix like paints, offers no reason for variation to reappear. If offspring were exact averages of randomly paired parents, the variance would halve each generation. Genes are not diluted; they segregate again.

**Recovering the parental types.** An F2 individual has the genotype of a given parental line with probability $(1/4)^L$: 1 in 4 for one locus, 1 in 64 for three, about 1 in a million for ten. This is why extreme forms seem to vanish from a small F2, though their alleles are all still present.

**Counting loci from the spread.** Putting $a = D/(2L)$ into $V_G = a^2L/2$ gives

$$
V_G = \frac{D^2}{8L} \quad\Longrightarrow\quad L = \frac{D^2}{8V_G} .
$$

The example returns $L = 144/(8 \times 6) = 3$. Both sides are dimensionless, as a count must be. With real data $V_G$ is estimated as the F2 variance minus the F1 variance. Unequal effects, linkage, or plus alleles scattered between the two lines generally make the result an underestimate.

## Offspring beyond their parents

Parents can also differ in *which* plus alleles they carry. Cross $AAbbCC$, with four plus alleles, and $aaBBcc$, with two. In the example their genotypic values are 18 and 14 cm. The F1 is $AaBbCc$, and the F2 again ranges from 0 to 6 plus alleles, from 10 to 22 cm: some offspring lie outside the range of both parents. This is called **transgressive segregation**. Resemblance between relatives is a statistical tendency, not an averaging rule for each family.

## Common mistakes and limits

- **"A bell curve proves that a trait is polygenic."** One gene plus a large environmental scatter can give a similar curve. The shape is what many genes predict, but other causes predict it too.
- **"Polygenic genes follow other laws."** Each locus segregates in the ordinary Mendelian way. What is lost is the one-to-one link between genotype and visible class.
- **"Many genes, so the environment matters little."** The number of loci says nothing about the size of $V_E$.
- **Confusing polygenic with pleiotropic.** Polygenic means many genes, one trait; pleiotropic means one gene, many traits.
- **"Polygenic traits are always continuous."** Counts, such as the number of bristles on a fly, take whole values. A disease that is present or absent can be modelled by a continuous underlying liability with a threshold.
- **Limits of additivity.** Dominance and epistasis break the simple count of plus alleles, and linked loci do not assort independently. If genotypes tend to live in different environments, $G$ and $E$ are correlated and $V_P$ gains a covariance term; if they respond differently to the same environment, a single $E$ is not enough.
- **Not every distribution is normal.** A gene of large effect can produce shoulders or separate peaks, and traits whose causes multiply rather than add tend to be skewed.

## Connections

The page combines [independent assortment](../classical-genetics/mendels-law-of-independent-assortment.md) with the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md). The split $V_P = V_G + V_E$ is the starting point of *heritability*, which asks what share of the variation is genetic, and through it of the *breeder's equation* for the response to selection. *Genome-wide association studies* look for the individual loci behind a polygenic trait, whose small effects explain why such studies need very large samples.
