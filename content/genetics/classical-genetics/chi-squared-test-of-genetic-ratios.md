---
id: genetics/classical-genetics/chi-squared-test-of-genetic-ratios
title: "Chi-squared test of genetic ratios"
summary: "How to decide whether counts of offspring agree with an expected ratio, with degrees of freedom, p-values and their common misreadings."
prerequisites: [genetics/classical-genetics/mendels-law-of-independent-assortment, probability-and-statistics/statistics/chi-squared-and-student-t-distributions]
tags: [genetics, mendelian-ratios, hypothesis-testing, goodness-of-fit]
aliases: ["test del chi quadro sui rapporti mendeliani", "test chi quadrato in genetica"]
references:
  - title: "Biology 2e, Mendel’s Experiments and the Laws of Probability"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66486/index.cnxml"
    license: "CC-BY-4.0"
    note: "Mendel's F2 counts for the seven pea characteristics, all close to 3:1."
  - title: "Pearson's chi-squared test"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pearson%27s_chi-squared_test"
    license: "CC-BY-SA-4.0"
    note: "Degrees of freedom with fitted parameters, small expected counts, Yates's correction."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A genetic hypothesis predicts probabilities, but a cross delivers counts. If two heterozygotes produce 100 offspring, the [law of segregation](mendels-law-of-segregation.md) does not promise exactly 75 dominant and 25 recessive ones, because each offspring is a separate random draw. So a count of 70 to 30 needs a judgement: is this the scatter that chance normally produces, or is the predicted ratio wrong? The chi-squared test condenses all the deviations into one number, then asks how often a cross that truly follows the ratio would deviate at least that much.

## The statistic and its degrees of freedom

Let $n$ offspring fall into $k$ phenotypic classes. The **null hypothesis** says that each offspring belongs to class $i$ with probability $p_i$, independently of the others. The expected counts are $E_i = np_i$ and the observed ones are $O_i$. The test statistic is

$$
\chi^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i} .
$$

It is a pure number, zero when every class matches its expectation exactly. Dividing by $E_i$ sets the scale: a deviation of 10 is large where 20 were expected and small where 2000 were.

If the null hypothesis is true and the expected counts are not too small, this statistic approximately follows the [chi-squared distribution](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md) with

$$
\nu = k - 1 - m
$$

degrees of freedom, where $m$ is the number of probabilities or parameters estimated from the same data. A ratio fixed in advance by theory, such as 3:1 or 9:3:3:1, has $m = 0$, so $\nu$ is 1 or 3. The subtraction of 1 reflects the fixed total: once $k - 1$ counts are known, the last one follows.

The **p-value** is the probability, computed under the null hypothesis, of a statistic at least as large as the one observed. By convention the ratio is rejected at the 5% level when $p < 0.05$, that is, when $\chi^2$ exceeds the critical value: 3.841 for $\nu = 1$, 5.991 for $\nu = 2$, 7.815 for $\nu = 3$.

## Why the formula works: two classes

With two classes of probabilities $p$ and $q = 1 - p$, the first count $O_1$ is binomial, with mean $np$ and variance $npq$. The second deviation is the opposite of the first, because $O_2 = n - O_1$ and $E_2 = n - np$ give $O_2 - E_2 = -(O_1 - np)$. Therefore

$$
\chi^2 = (O_1 - np)^2\left(\frac{1}{np} + \frac{1}{nq}\right)
= (O_1 - np)^2\,\frac{q + p}{npq}
= \left(\frac{O_1 - np}{\sqrt{npq}}\right)^2 .
$$

The two terms collapse into the square of a single standardised binomial variable. By the central limit theorem that variable is nearly standard normal for large $n$, and the square of a standard normal is chi-squared with one degree of freedom. Two terms, but one independent deviation. The critical value agrees: $3.841 = 1.960^2$.

For $k$ classes, put $Z_i = (O_i - E_i)/\sqrt{E_i}$. Since the deviations add to zero, $\sum_i \sqrt{p_i}\,Z_i = 0$: the vector of the $Z_i$ is confined to a space of $k - 1$ dimensions. For large $n$ it behaves there as $k - 1$ independent standard normals, and $\chi^2$ is its squared length.

## Worked example: two dihybrid crosses

The numbers here are invented for the calculation. Two double heterozygotes are crossed, with complete dominance at both genes, and 320 offspring are scored. [Independent assortment](mendels-law-of-independent-assortment.md) predicts 9:3:3:1, so the expected counts are 180, 60, 60 and 20.

| Class | Expected | Cross 1 | Term | Cross 2 | Term |
|---|---|---|---|---|---|
| $A\_B\_$ | 180 | 171 | 0.450 | 194 | 1.089 |
| $A\_bb$ | 60 | 68 | 1.067 | 47 | 2.817 |
| $aaB\_$ | 60 | 63 | 0.150 | 49 | 2.017 |
| $aabb$ | 20 | 18 | 0.200 | 30 | 5.000 |
| Sum | 320 | 320 | **1.87** | 320 | **10.92** |

With $\nu = 3$, cross 1 has $p = 0.60$: about 60% of crosses that obey the ratio would deviate this much or more. There is no reason to doubt 9:3:3:1. Cross 2 has $p = 0.012$, beyond the critical value, and the ratio is rejected at the 5% level.

![Density of the chi-squared distribution with 3 degrees of freedom (curve) over the results of 20,000 simulated crosses of 320 offspring that truly follow 9:3:3:1 (bars). The shaded tail beyond the critical value 7.815 holds 5% of the area. Cross 1, at 1.87, lies in the bulk of the distribution; cross 2, at 10.92, lies far out in the tail.](../../../figures/genetics/classical-genetics/chi-squared-null-distribution-dihybrid.svg)

A rejection does not say *what* is wrong, since 9:3:3:1 combines three claims: 3:1 at the first gene, 3:1 at the second, and independence between them. For cross 2 these can be tested separately.

- **First gene:** $194 + 47 = 241$ dominant against 79 recessive, with 240 and 80 expected: $\chi^2 = 0.017$.
- **Second gene:** $194 + 49 = 243$ against 77: $\chi^2 = 0.150$.
- **Association:** the remainder, $10.922 - 0.017 - 0.150 = 10.755$, with one degree of freedom and $p = 0.001$.

The subtraction is exact here because, for 9:3:3:1 expectations, the statistic splits into three such pieces of one degree of freedom each. Each gene segregates normally; the genes are not independent. The excess of $A\_B\_$ and $aabb$ is what linkage would produce if each heterozygous parent carried $AB$ on one chromosome and $ab$ on the other.

## Check against Mendel's counts

*Biology 2e* lists Mendel's second-generation counts for seven characteristics of the pea, *Pisum sativum*. For height, 787 tall and 277 dwarf plants make 1064, so 798 and 266 are expected, and

$$
\chi^2 = \frac{(787-798)^2}{798} + \frac{(277-266)^2}{266} = 0.152 + 0.455 = 0.61, \qquad p = 0.44 .
$$

The seed-colour counts, 6022 yellow and 2001 green, give $\chi^2 = 0.015$ and $p = 0.90$. All seven characteristics fit 3:1. If the seven are treated as independent, their statistics add to 2.14 with 7 degrees of freedom, and a sum at least this large has probability 0.95. The data therefore agree with 3:1 rather more closely than chance typically allows, though a sum this small still turns up about once in twenty times. The statistic has a lower tail as well as an upper one.

## Sample size limits what the test can see

Suppose 20 offspring split 13 to 7. Against 3:1 the statistic is 1.07 ($p = 0.30$); against 1:1 it is 1.80 ($p = 0.18$); against 9:7, a ratio that some two-gene interactions produce, it is 0.62 ($p = 0.43$). None is rejected, and they cannot all be true.

The chance of rejecting a false hypothesis is the **power** of the test. If the true ratio is 9:7 and 3:1 is tested at the 5% level, the exact binomial calculation gives a power of 0.54 with 20 offspring and 0.98 with 100. For a fixed discrepancy in proportions, $\chi^2$ grows on average in proportion to $n$: the same 65% to 35% split among 400 offspring gives 21.3 against 3:1, and rejects it decisively.

## Common mistakes and limits

- **"The p-value is the probability that the ratio is right."** It is computed by assuming that the ratio is right, so it cannot measure how probable that assumption is.
- **"A high p-value proves the hypothesis."** It says only that the data are compatible with it, as they may be with others.
- **Using percentages or ratios.** The formula needs raw counts. Converting 320 offspring to percentages divides $\chi^2$ by 3.2 and throws away the sample size.
- **Treating 5% as a law of nature.** It is a convention. True ratios are rejected about one time in twenty at this level, so with 20 independent tests of true hypotheses the chance of at least one false alarm is $1 - 0.95^{20} = 0.64$.
- **Small expected counts.** The chi-squared curve is an approximation to a discrete distribution. A common rule asks for expected counts of at least 5; otherwise classes are merged or an exact test is used.
- **Dependent observations.** Offspring must be independent draws. Counting several flowers of one plant as separate offspring inflates $n$ and makes $p$ misleadingly small.
- **Assuming a rejection refutes Mendel.** Unequal survival of genotypes, misclassified phenotypes or linkage can all distort a ratio.

## Connections

The expected ratios come from the laws of [segregation](mendels-law-of-segregation.md) and [independent assortment](mendels-law-of-independent-assortment.md), and the reference curve from the [chi-squared distribution](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md). The page on *gene interaction and epistasis* supplies modified ratios such as 9:7 that can be tested in the same way, and linkage is a frequent reason for the failure of 9:3:3:1. *Genome-wide association studies* apply a related test to tables of allele counts in people with and without a trait, where making a very large number of tests forces a far stricter threshold than 5%.
