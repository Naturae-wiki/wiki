---
id: genetics/quantitative-genetics/genome-wide-association-studies
title: "Genome-wide association studies"
summary: "Searching the whole genome for variants associated with a trait: the test, the threshold for many tests, and the traps of population structure."
prerequisites: [genetics/quantitative-genetics/polygenic-traits, evolutionary-biology/population-genetics/linkage-disequilibrium, genetics/classical-genetics/chi-squared-test-of-genetic-ratios]
tags: [genetics, gwas, multiple-testing, population-structure, snp]
aliases: ["studi di associazione genome-wide", "studi di associazione sull'intero genoma", "GWAS"]
references:
  - title: "Chapter 11: Genome-Wide Association Studies"
    author: "William S. Bush, Jason H. Moore"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3531285/"
    license: "CC-BY-4.0"
    note: "Indirect association, tag variants, additive model, Bonferroni and effective number of tests, ancestry covariates, replication, winner's curse."
  - title: "Genome-wide association study"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Genome-wide_association_study"
    license: "CC-BY-SA-4.0"
    note: "2005 macular degeneration study, threshold 5 × 10⁻⁸, odds ratio, Manhattan plot, median odds ratio 1.33 (from a 2010 review), samples above one million, imputation, European bias."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A [polygenic trait](polygenic-traits.md) depends on many loci, each with a small effect. Crosses and pedigrees are poor tools for finding them, because no single locus produces a visible pattern of inheritance in a family. A **genome-wide association study** (GWAS) takes another route. It measures hundreds of thousands or millions of variants in many people, without choosing candidate genes beforehand, and asks at each one the same simple question: is this allele more frequent in people who have the trait? The picture to keep in mind is a long row of identical small experiments, one for every position. The difficulty lies less in any single experiment than in reading a million results at once.

## The test at one variant

Most variants used are **single-nucleotide polymorphisms** (SNPs), positions where two bases are both reasonably common. For a condition that is present or absent, researchers collect *cases* and *controls* and count alleles, two per person:

| | Allele $T$ | Allele $C$ |
|---|---|---|
| Cases | $a$ | $b$ |
| Controls | $c$ | $d$ |

If the variant has nothing to do with the condition, the allele frequency should be the same in both rows. The [chi-squared test](../classical-genetics/chi-squared-test-of-genetic-ratios.md) applies, with expected counts taken from the row and column totals. (Counting a person's two alleles as independent draws assumes genotypes close to Hardy–Weinberg proportions.) For a two-by-two table with $n = a+b+c+d$ alleles it reduces to

$$
\chi^2 = \frac{n\,(ad - bc)^2}{(a+b)(c+d)(a+c)(b+d)} ,
$$

with one degree of freedom. The size of the effect is given by the **odds ratio**, $\mathrm{OR} = \dfrac{a/b}{c/d}$, which is 1 when there is no association.

For a measured trait such as height, the test is a regression,

$$
y = \mu + \beta x + e ,
$$

where $x = 0, 1, 2$ is the number of copies of one allele, $\beta$ the mean change of the trait per copy, and $e$ everything else. This is the additive model of polygenic traits, applied to one locus at a time. In practice regression, linear or logistic, is used for both kinds of trait, because age, sex and other variables can be added.

## The threshold for a million tests

A p-value below 0.05 occurs once in twenty tests when nothing is going on. With $m = 10^6$ independent tests, that means 50 000 false alarms. To keep the probability of even *one* false alarm near $\alpha = 0.05$, each test must be judged at a level $\alpha'$ for which

$$
1 - (1 - \alpha')^m \le \alpha .
$$

For small $\alpha'$ the left side is at most $m\alpha'$, because the probability that at least one of several events happens never exceeds the sum of their probabilities. It is enough to take

$$
\alpha' = \frac{\alpha}{m} = \frac{0.05}{10^6} = 5\times10^{-8} .
$$

This is the **Bonferroni correction**, and $5\times10^{-8}$ is the conventional threshold of *genome-wide significance*. With that level the probability of at least one false alarm in a million independent tests is 0.049. The corresponding critical value is $\chi^2 = 29.7$, against 3.84 for a single test at 5%.

Neighbouring variants are correlated, so the number of tests is not the number of independent questions. The one million stands for a rough effective number of independent common variants in the genome. Estimates of it differ, and populations with shorter blocks of association need a stricter threshold.

## Worked example

Suppose (invented counts) that 2000 cases and 2000 controls are genotyped, and allele $T$ has frequency 0.34 in cases and 0.30 in controls. Of the 4000 alleles in each group, 1360 and 1200 are $T$.

$$
\mathrm{OR} = \frac{1360/2640}{1200/2800} = 1.20, \qquad
\chi^2 = \frac{8000\,(1360\times2800 - 2640\times1200)^2}{4000 \times 4000 \times 2560 \times 5440} = 14.7 .
$$

The p-value is $1.3\times10^{-4}$. In a study of one variant chosen in advance this would be strong evidence. In a scan of a million variants, about 126 with no effect would do at least as well, so the result is not reported as a discovery.

With the same frequencies, $\chi^2$ is proportional to the number of people. To reach 29.7 the study needs $29.7/14.7 = 2.02$ times as many, a little over 4000 cases and 4000 controls. This is why such studies grew so large: in a survey of the results published up to about 2010 the median odds ratio per variant was 1.33, and larger samples have since revealed many smaller effects.

For a measured trait the same reasoning gives a rule. A variant with allele frequency $p$ explains a fraction $q^2 = 2p(1-p)\beta^2$ of the variance, if $\beta$ is in standard deviations of the trait, and for small effects $\chi^2$ is on average close to $Nq^2$ (plus 1 from chance). With $p = 0.3$ and $\beta = 0.02$, $q^2 = 1.68\times10^{-4}$, and $N = 29.7/q^2$ is about 177 000 people. Even then the variant would pass the threshold only about half of the time.

## Why a marker can stand in for the cause

A genotyping array reads only part of the variants in the genome. The scan still works, thanks to [linkage disequilibrium](../../evolutionary-biology/population-genetics/linkage-disequilibrium.md). Let a marker have squared correlation $r^2$ with a causal variant, and let it affect the trait in no other way. The correlation between marker and trait is then the product of the two correlations, marker with cause and cause with trait. Since $\chi^2$ grows as the square of a correlation,

$$
\chi^2_\text{marker} \approx r^2\,\chi^2_\text{causal} .
$$

If $r^2 = 0.8$, the marker needs $1/0.8 = 1.25$ times as many people to give the same signal; if $r^2 = 0$, it shows nothing. Untyped variants can also be filled in statistically from reference collections of haplotypes, a step called *imputation*.

The price is ambiguity. Results are displayed in a **Manhattan plot**, with position on the horizontal axis and $-\log_{10} p$ on the vertical one. A real signal typically appears as a tower of correlated variants. The highest point marks a region, not necessarily the cause.

![Two simulations. Left: scan of 600 variants on 5 chromosomes, 2000 cases and 2000 controls. One causal variant (circled) rises to about 10.6, and a correlated neighbour also passes the dashed threshold 0.05/600. Right: observed against expected values when no variant has an effect. Groups with the same ancestry follow the diagonal; groups that mix two populations 60:40 and 40:60 leave it from the start.](../../../figures/genetics/quantitative-genetics/manhattan-and-quantile-plots.svg)

## The trap of population structure

Suppose that allele $T$ has frequency 0.5 in population 1 and 0.3 in population 2, for reasons unrelated to the trait, and that the condition is more common in population 1 because of diet. A study collects 2000 cases, 70% of them from population 1, and 2000 controls, 30% from population 1. The frequency of $T$ is

$$
0.7\times0.5 + 0.3\times0.3 = 0.44 \text{ in cases}, \qquad 0.3\times0.5 + 0.7\times0.3 = 0.36 \text{ in controls} .
$$

The test gives $\chi^2 = 53$ and $p = 3\times10^{-13}$, far beyond the threshold. Yet within each population cases and controls have the same frequency. The arithmetic is correct and the association real, but it is due to ancestry. A larger sample makes it more significant, not less.

This is **population stratification**, and several defences exist.

- **Look at all the tests together.** Most variants should have no detectable effect, so the observed p-values, sorted, should follow the expected ones. Structure lifts the whole curve, as in the right panel. The *genomic inflation factor* $\lambda$ divides the median observed $\chi^2$ by 0.455, the median for one degree of freedom. A value near 1 is reassuring, but in very large studies a truly polygenic trait also raises $\lambda$.
- **Adjust for ancestry.** Principal components of the genotype table summarise ancestry in a few numbers per person, which enter the regression as covariates. Other models include the relatedness between all pairs of people.
- **Compare within families.** Siblings share the same ancestry, and which allele each receives from a parent is settled by segregation.

## Check and first success

A limiting case tests the logic: if cases and controls are drawn from one randomly mating population and the variant has no effect, both rows have the same expected frequency, and $\chi^2$ averages 1 whatever the sample size.

An early success came in 2005, with 96 people with age-related macular degeneration and 50 controls. Two variants in the gene for complement factor H differed in frequency. So small a study worked because the effect was unusually large; samples since then have passed a million people for some traits.

## Common mistakes and limits

- **"The study found the gene for the trait."** It found a region in which some variant is associated. Many associated variants lie outside protein-coding sequence, and the gene concerned must be identified by other means.
- **"Highly significant means important."** A tiny effect gives a tiny p-value if the sample is large enough.
- **"Not significant means no effect."** It may mean too few people, or a rare variant that the markers do not capture.
- **Trusting the first estimate.** Variants that just cross the threshold tend to be those whose effect was overestimated by chance, the *winner's curse*. Replication in an independent sample is the standard check.
- **Carrying results across populations.** Frequencies and correlations between variants differ, so a marker may not work elsewhere. Most participants have so far been of European descent.
- **Reading differences between groups.** Associations measured within one population do not show that a mean difference between populations is genetic.

## Connections

The study design joins three ideas: the additive model of [polygenic traits](polygenic-traits.md), the [chi-squared test](../classical-genetics/chi-squared-test-of-genetic-ratios.md), and the correlations left by history in [linkage disequilibrium](../../evolutionary-biology/population-genetics/linkage-disequilibrium.md). The share of variance that all the detected variants explain can be compared with the *heritability* estimated from relatives; the detected part is usually smaller, partly because many effects remain below the threshold.
