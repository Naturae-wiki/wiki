---
id: probability-and-statistics/statistics/analysis-of-variance
title: Analysis of variance
summary: Comparing the means of several groups by splitting the variation into between and within, with the F test.
prerequisites: [probability-and-statistics/statistics/sampling-distributions, probability-and-statistics/statistics/chi-squared-and-student-t-distributions]
tags: [statistics, hypothesis-testing, f-test]
aliases: [analisi della varianza, ANOVA, test F]
references:
  - title: "OpenIntro Statistics, Comparing many means with ANOVA"
    author: Diez, Çetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_inference_for_means/TeX/ch_inference_for_means.tex
    license: CC-BY-SA-3.0
    note: Checked the hypotheses, the sums of squares, the degrees of freedom k − 1 and n − k, and the use of the upper tail of F.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Three fertilisers are tried on four plots each, and the three average yields differ. They would differ somewhat even if the fertilisers were identical, because plots differ. The analysis of variance, or ANOVA, decides whether the averages are further apart than such scatter explains. Despite its name it is a test about means. It compares two estimates of the same variance: one from the scatter inside the groups, the other from the distances between the group averages. If all the true means are equal, the two should be similar. If they are not, the second is inflated.

## Model and hypotheses

There are $k \ge 2$ groups. Group $i$ has $n_i$ observations $x_{i1}, \dots, x_{in_i}$, and $n = \sum_i n_i$ is the total number, with $n > k$. The model is

$$
x_{ij} = \mu_i + \varepsilon_{ij}, \qquad \varepsilon_{ij} \sim N(0, \sigma^2) \text{ independent},
$$

with the same $\sigma$ in every group. The null hypothesis is $\mu_1 = \dots = \mu_k$. The alternative is that at least two means differ; it does not say which. Let $\bar x_i$ be the mean of group $i$ and $\bar x = \frac1n\sum_{i,j} x_{ij}$ the grand mean of all the observations.

## Splitting the variation

Write the distance of an observation from the grand mean as $x_{ij} - \bar x = (x_{ij} - \bar x_i) + (\bar x_i - \bar x)$, square it and add over all observations. The cross term vanishes, because within each group the factor $\bar x_i - \bar x$ is constant and the deviations from the group's own mean add up to zero:

$$
2\sum_i (\bar x_i - \bar x)\sum_j (x_{ij} - \bar x_i) = 0 .
$$

What remains is an exact identity:

$$
\underbrace{\sum_{i,j}(x_{ij} - \bar x)^2}_{SS_\text{total}} = \underbrace{\sum_i n_i(\bar x_i - \bar x)^2}_{SS_\text{between}} + \underbrace{\sum_{i,j}(x_{ij} - \bar x_i)^2}_{SS_\text{within}} .
$$

This is algebra, true for any numbers whatever their distribution. The probability model enters in the next step.

## The F statistic

Divide each sum by its degrees of freedom to obtain mean squares:

$$
MS_\text{between} = \frac{SS_\text{between}}{k-1}, \qquad MS_\text{within} = \frac{SS_\text{within}}{n-k}, \qquad F = \frac{MS_\text{between}}{MS_\text{within}} .
$$

In group $i$, $\sum_j (x_{ij}-\bar x_i)^2 = (n_i - 1)s_i^2$, where $s_i^2$ is the sample variance, and its expected value is $(n_i-1)\sigma^2$. Adding the groups gives $(n-k)\sigma^2$, so $MS_\text{within}$ estimates $\sigma^2$ without bias whether or not the means are equal.

For the other mean square, take equal group sizes $n_i = r$. Each $\bar x_i$ has variance $\sigma^2/r$. If the true means are equal, the $k$ group means are a sample from one distribution, and their sample variance $\frac{1}{k-1}\sum_i (\bar x_i - \bar x)^2$ has expected value $\sigma^2/r$. Multiplying by $r$ gives $E[MS_\text{between}] = \sigma^2$. If the means differ, a similar calculation gives

$$
E[MS_\text{between}] = \sigma^2 + \frac{r}{k-1}\sum_i (\mu_i - \bar\mu)^2, \qquad \bar\mu = \frac1k\sum_i\mu_i ,
$$

which is larger. That is why only large values of $F$ count against the null hypothesis, and why the p-value is the upper tail alone.

Under the null hypothesis $SS_\text{between}/\sigma^2$ and $SS_\text{within}/\sigma^2$ follow [chi-squared distributions](chi-squared-and-student-t-distributions.md) with $k-1$ and $n-k$ degrees of freedom. They are independent, because for Gaussian data the group means are independent of the scatter within the groups. The ratio of two independent chi-squared variables, each divided by its degrees of freedom, has by definition the **F distribution** $F_{k-1,\,n-k}$. The unknown $\sigma^2$ cancels, just as it does in the t statistic.

## A worked example

Three groups of four measurements, invented so that the arithmetic is short:

| group | values | mean | squared deviations from the group mean | sum |
|---|---|---|---|---|
| A | 3, 5, 7, 5 | 5 | 4, 0, 4, 0 | 8 |
| B | 6, 9, 5, 8 | 7 | 1, 4, 4, 1 | 10 |
| C | 8, 11, 9, 8 | 9 | 1, 4, 0, 1 | 6 |

The grand mean is $84/12 = 7$. Then $SS_\text{between} = 4\,(2^2 + 0^2 + 2^2) = 32$ and $SS_\text{within} = 8 + 10 + 6 = 24$. The results are usually set out in a table:

| source | sum of squares | degrees of freedom | mean square | $F$ |
|---|---|---|---|---|
| between | 32 | 2 | 16 | 6.0 |
| within | 24 | 9 | 2.667 | |
| total | 56 | 11 | | |

![The twelve measurements with a bar at each group mean: the vertical lines from points to bars give the within-group sum of squares, 24, and the distances of the bars from the dashed grand mean give the between-group sum, 32.](../../../figures/probability-and-statistics/statistics/anova-between-and-within.svg)

With three groups the numerator has two degrees of freedom, and in that case the tail of the F distribution has a closed form, $P(F_{2,\nu} > x) = (1 + 2x/\nu)^{-\nu/2}$. To derive it, note that a $\chi^2_2$ variable exceeds $t$ with probability $e^{-t/2}$. The event $F > x$ is $\chi^2_2 > 2xV/\nu$ with $V \sim \chi^2_\nu$, so its probability is $E[e^{-xV/\nu}]$, and $E[e^{-sV}] = (1+2s)^{-\nu/2}$. Here

$$
p = \left(1 + \frac{12}{9}\right)^{-4.5} = 0.022 .
$$

The critical value at the 5% level, from setting the same expression equal to $0.05$, is $4.26$. Since $6.0$ exceeds it, the hypothesis of equal means is rejected at that level.

```python
from statistics import mean

groups = [[3, 5, 7, 5], [6, 9, 5, 8], [8, 11, 9, 8]]
n, k = sum(map(len, groups)), len(groups)
grand = mean(x for g in groups for x in g)
between = sum(len(g) * (mean(g) - grand) ** 2 for g in groups)
within = sum((x - mean(g)) ** 2 for g in groups for x in g)
F = (between / (k - 1)) / (within / (n - k))
p = (1 + 2 * F / (n - k)) ** (-(n - k) / 2)     # valid for k = 3 only
print(between, within, round(F, 3), round(p, 4))
```

```output
32 24 6.0 0.0221
```

## Check: two groups

With $k = 2$ the test must agree with the t test that assumes equal variances. For two groups of size $r$ the grand mean lies halfway between $\bar x_1$ and $\bar x_2$, so $SS_\text{between} = 2r\left(\frac{\bar x_1 - \bar x_2}{2}\right)^2 = \frac r2(\bar x_1 - \bar x_2)^2$. With $s_p^2 = MS_\text{within}$,

$$
F = \frac{(\bar x_1 - \bar x_2)^2}{2s_p^2/r} = t^2 .
$$

The upper tail of $F$ contains both tails of $t$, so the p-value equals that of the two-sided t test.

## Assumptions and common mistakes

**Independence matters most.** Repeated measurements on the same subject, or plants sharing one pot, are not independent observations, and neither a large sample nor balance between the groups repairs this. Such designs need a model that includes the subject or the pot.

**Unequal variances.** The within-group mean square pools all groups. With equal group sizes the test tolerates moderate differences in spread. If the smaller groups have the larger variance, it rejects too often. Welch's version of the test does not assume equal variances. Moderate departures from normality are usually less serious when the groups are not small, thanks to the central limit theorem.

**Reading too much into a rejection.** A small p-value says that the means are not all equal. It does not say that all of them differ, nor which do. Pairwise comparisons follow, with a correction for their number: three groups give three pairs, and $k$ groups give $k(k-1)/2$.

**Replacing the F test by uncorrected t tests on every pair.** Each test has its own chance of a false alarm, and together they exceed the intended level.

**Confusing significance with importance.** The fraction $SS_\text{between}/SS_\text{total}$, here $32/56 = 0.57$, describes how much of the variation in the sample goes with the grouping. In a large study a tiny fraction can be significant.

## Where this leads

The same splitting of a sum of squares underlies linear regression, where the total variation divides into a part explained by the fitted line and a residual part. Designs with two or more factors split the between part further, into one term for each factor and one for their interaction. If normality is in doubt, the F statistic can be kept and its p-value found by shuffling the group labels, as in a permutation test.
