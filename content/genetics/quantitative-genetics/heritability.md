---
id: genetics/quantitative-genetics/heritability
title: "Heritability"
summary: "The share of the variation of a trait in a population that is due to genetic variation, how it is estimated, and what it does not mean."
prerequisites: [genetics/quantitative-genetics/polygenic-traits]
tags: [genetics, quantitative-genetics, heritability, variance-components]
aliases: ["ereditabilità", "ereditabilità in senso stretto", "ereditabilità in senso lato"]
references:
  - title: "Biology 2e, Population Genetics"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66524/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of heritability as a fraction of phenotypic variation in a population. The variance formulas are derived on the page, not taken from the source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Individuals of a population differ in height, yield or blood pressure. Some of these differences trace back to different genotypes, some to different conditions of life. Heritability measures the first part as a fraction of the whole. It is a statement about *differences* within a *population*, not about how a trait is built in one individual. A plant is not 60% genes and 40% soil: without either there is no plant. But in a given field one can ask how much of the variation in height would remain if all the plants shared one environment.

## Two definitions

For a [polygenic trait](polygenic-traits.md), write the phenotype as $P = G + E$. If genotypic value and environmental deviation are uncorrelated and do not interact, the variances add: $V_P = V_G + V_E$. **Broad-sense heritability** is

$$
H^2 = \frac{V_G}{V_P} .
$$

This counts every genetic difference. Yet a sexual parent does not hand on its genotype, only one allele from each locus. Effects that depend on a combination of alleles are broken up when gametes form. So the genotypic value is split further:

$$
G = \mu + A + D + I , \qquad V_G = V_A + V_D + V_I .
$$

Here $\mu$ is the population mean, $A$ the **additive value** or breeding value (the sum of the average effects of the alleles carried), $D$ the dominance deviation within loci and $I$ the interaction between loci (epistasis). The variances add under random mating with independent loci. **Narrow-sense heritability** is

$$
h^2 = \frac{V_A}{V_P} \le H^2 .
$$

The square is part of the symbol. Variances carry the squared unit of the trait, for example $\mathrm{cm^2}$, so both ratios are dimensionless and lie between 0 and 1.

## Additive variance at one locus

Let alleles $A_1$ and $A_2$ have frequencies $p$ and $q = 1 - p$, in the random-mating proportions $p^2, 2pq, q^2$. Measured from the midpoint of the homozygotes, let the genotypic values be $a$ for $A_1A_1$, $d$ for the heterozygote and $-a$ for $A_2A_2$.

1. **Effect of a substitution.** Replace a random $A_2$ by $A_1$ in an individual whose other allele is random. With probability $p$ the other allele is $A_1$, and the value changes from $d$ to $a$. With probability $q$ it is $A_2$, and the value changes from $-a$ to $d$. The average change is

$$
\alpha = p(a - d) + q(d + a) = a + d(q - p) .
$$

2. **Additive variance.** The additive value rises by $\alpha$ for each copy of $A_1$. The number of copies comes from two independent draws, with variance $2pq$. Hence $V_A = 2pq\,\alpha^2$.
3. **The rest.** What the straight line misses is dominance, with variance $V_D = (2pqd)^2$.

Take $p = 0.3$, $a = 4\unit{cm}$ and $d = 2\unit{cm}$. Then $\alpha = 4 + 2(0.7 - 0.3) = 4.8\unit{cm}$, $V_A = 0.42 \times 4.8^2 = 9.68\unit{cm^2}$ and $V_D = 0.84^2 = 0.71\unit{cm^2}$. The sum, 10.38, equals the variance computed directly from the three genotypes. Dominance in the gene action has gone mostly into $V_A$. Note also that $V_A$ contains $p$ and $q$: change the allele frequencies and the heritability changes, though the gene works as before.

## Why offspring reveal the additive part

Each parent passes on half of its alleles, so the expected additive value of a child is the average of its parents' values:

$$
A_o = \tfrac12 A_f + \tfrac12 A_m + M ,
$$

where $M$, with mean zero, is the chance of which alleles are drawn at segregation. Assume that parents mate at random, that parents and offspring do not share environmental deviations, and that epistasis is negligible.

1. The covariance of one parent with its child is $\operatorname{Cov}(P_f, P_o) = \tfrac12 V_A$. Dominance drops out, because a parent gives only one allele per locus and the deviation needs two.
2. Let $\bar P = \tfrac12(P_f + P_m)$ be the midparent. Its covariance with the child is $\tfrac12\left(\tfrac12 V_A + \tfrac12 V_A\right) = \tfrac12 V_A$.
3. The variance of the midparent, a mean of two independent values, is $\tfrac12 V_P$.
4. The slope of the regression of offspring on midparent is covariance over variance:

$$
b = \frac{\tfrac12 V_A}{\tfrac12 V_P} = h^2 .
$$

On a single parent the slope is $\tfrac12 h^2$. If $h^2 = 1$, children lie on average at the midparent value; if $h^2 = 0$, their expected value is the population mean whatever the parents are like. In between, children of extreme parents are on average less extreme: this is regression towards the mean.

![Simulated families, each dot one midparent and one child, with the same mean of 100 cm and the same phenotypic standard deviation of 10 cm. Left: heritability 0.2, a wide cloud around a shallow line. Right: heritability 0.8, a narrower cloud around a steep line. The slope of the line is the narrow-sense heritability; individual children still scatter widely on both sides.](../../../figures/genetics/quantitative-genetics/midparent-offspring-regression.svg)

## Worked example: six families

The data are invented, and far too few for a real study.

| Family | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Midparent (cm) | 88 | 94 | 98 | 102 | 106 | 112 |
| Offspring mean (cm) | 95 | 96 | 101 | 99 | 105 | 104 |

Both means are 100 cm. The midparent deviations are $-12, -6, -2, 2, 6, 12$, and their squares sum to 368. The products with the offspring deviations $-5, -4, 1, -1, 5, 4$ sum to $60 + 24 - 2 - 2 + 30 + 48 = 158$. So

$$
h^2 \approx \frac{158}{368} = 0.43 .
$$

A midparent 10 cm above the mean predicts offspring about 4.3 cm above it.

## Other estimates

**Uniform genotypes.** Within an inbred line, or within the F1 of two such lines, plants vary only through the environment. In the example of the [polygenic traits](polygenic-traits.md) page the F1 variance is $2.25\unit{cm^2}$ and the F2 variance $8.25\unit{cm^2}$, so $H^2 = (8.25 - 2.25)/8.25 = 0.73$.

**Twins.** Monozygotic twins share essentially all their DNA sequence; dizygotic twins, like other full siblings, inherit on average half of their alleles in common. If shared surroundings add the same variance to both kinds of pair, it cancels in the difference of the correlations:

$$
2(r_\text{MZ} - r_\text{DZ}) = \frac{V_A + \tfrac32 V_D}{V_P} .
$$

This equals $h^2$ only without dominance and epistasis. If monozygotic twins are treated more alike in ways that matter for the trait, the estimate is too high.

**Half-siblings.** Offspring of one sire and different dams have covariance $\tfrac14 V_A$, so four times their correlation estimates $h^2$. This design avoids most of the environment that full siblings share through their mother.

## Check: the same genes in another field

Keep the F2 plants of that example, with $V_G = 6\unit{cm^2}$, but let a patchier soil raise $V_E$ from 2.25 to $9\unit{cm^2}$. Then $H^2 = 6/15 = 0.40$ instead of 0.73. No gene has changed. In the opposite limit, $V_E \to 0$, $H^2$ tends to 1; and in a pure line, where $V_G = 0$, it is 0 however strongly genes shape the trait.

## What heritability does not mean

- **"A share of the individual."** A heritability of 0.8 does not say that 80% of a person's height comes from genes. It divides variance among individuals.
- **"High heritability means the trait cannot be changed."** Better nutrition can raise the height of everyone while the ranking stays the same. The mean moves; $h^2$ may not.
- **"Differences between groups must then be genetic."** Sow the same mixed seed in rich and in poor soil. Within each plot the differences may be wholly genetic, while the difference between the plot means is wholly environmental. Heritability within groups does not reveal the cause of a difference between them.
- **"Low heritability means that genes do not matter."** Having two eyes is under tight genetic control, but most of its rare variation in humans comes from accident or illness, so its heritability is low.
- **"One number per trait."** An estimate belongs to a population, its environments and its time.
- **Broken assumptions.** If genotypes occur preferentially in certain environments, a covariance term enters $V_P$. If they respond differently to environments, $G$ and $E$ do not simply add. Relatives who share a home look alike for non-genetic reasons too.

## Connections

The page builds on the variance split of [polygenic traits](polygenic-traits.md). The slope $h^2$ is what the *breeder's equation* needs to predict the response to selection. *Genome-wide association studies* look for the variants behind the genetic variance; the variants they detect often account for less of it than family studies suggest.
