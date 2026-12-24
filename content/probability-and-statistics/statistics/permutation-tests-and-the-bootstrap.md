---
id: probability-and-statistics/statistics/permutation-tests-and-the-bootstrap
title: Permutation tests and the bootstrap
summary: Measuring significance and uncertainty by reshuffling or resampling the data itself.
prerequisites: [probability-and-statistics/statistics/sampling-distributions, discrete-mathematics/combinatorics/permutations-and-combinations]
tags: [statistics, resampling, hypothesis-testing]
aliases: [test di permutazione, bootstrap, ricampionamento]
references:
  - title: "OpenIntro Statistics, Case study: malaria vaccine"
    author: Diez, Çetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_summarizing_data/TeX/ch_summarizing_data.tex
    license: CC-BY-SA-3.0
    note: Checked the randomisation test, which shuffles outcomes and deals them into groups again; the bootstrap is not covered there.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To judge an estimate one needs to know how much it would vary, and the classical route is a formula derived from a model of the population. There is another route: let the data play the part of the population and let a computer produce the variation. Two methods do this and answer different questions. A **permutation test** shuffles the labels of the observations to see what differences chance alone produces. The **bootstrap** draws new samples from the observed sample to see how much an estimate fluctuates. The first gives a p-value, the second a standard error or an interval.

## The permutation test

Suppose $n$ units are divided into two groups of sizes $n_1$ and $n_2$, and a statistic $T$, such as the difference of means, is computed. The null hypothesis is that the group labels have nothing to do with the values. In a randomised experiment this means that each unit would have given the same value in either group. For two random samples it means that both come from the same distribution.

Under this hypothesis, every way of assigning the labels to the observed values is equally likely. In the experiment that is true because the labels were assigned at random, with every split having the same chance. For samples it follows from exchangeability: if all $n$ values are independent draws from one distribution, their joint distribution does not change when they are reordered. There are

$$
\binom{n}{n_1} = \frac{n!}{n_1!\,n_2!}
$$

[splits](../../discrete-mathematics/combinatorics/permutations-and-combinations.md). The **p-value** is the fraction of them whose statistic is at least as extreme as the observed one, with the observed split included in the count.

This test needs no normality and no variance formula, and it is valid for every sample size. If $k$ of the $B$ equally likely splits are at least as extreme as the observed one, the p-value is $k/B$. The splits with $k/B \le \alpha$ are the most extreme ones, and at most a fraction $\alpha$ of all splits can qualify. So the probability of a false rejection at level $\alpha$ is at most $\alpha$.

## An example with seventy splits

These numbers are invented for illustration. Eight plants are divided at random into two groups of four. The treated plants grow $12, 15, 17, 20$ centimetres and the controls $9, 10, 13, 14$. The means are $16$ and $11.5$, so the observed difference is $4.5$.

There are $\binom84 = 70$ splits. All eight values add up to $110$, so if the values labelled "treated" add up to $s$, the difference of means is $(s - (110 - s))/4 = (2s - 110)/4$. The observed sum is $64$. A difference of $4.5$ or more needs $s \ge 64$, and only four choices reach that:

- $20 + 17 + 15 + 14 = 66$, difference $5.5$
- $20 + 17 + 15 + 13 = 65$, difference $5.0$
- $20 + 17 + 15 + 12 = 64$, difference $4.5$ (the observed split)
- $20 + 17 + 14 + 13 = 64$, difference $4.5$

The one-sided p-value is $4/70 = 0.057$. Exchanging the two groups changes the sign of the difference, so the distribution is symmetric here, and the two-sided p-value is $8/70 = 0.114$. A difference of $4.5$ looks large, but with eight plants chance alone gives one of this size, in one direction or the other, about once in nine experiments.

![Left: the differences of means for all 70 ways of labelling the eight plants, with the eight splits at least as far from zero as the observed 4.5 marked at the two ends. Right: the means of all 3125 ordered resamples of the values 3, 5, 8, 9, 20, a slightly skewed distribution around the sample mean 9.](../../../figures/probability-and-statistics/statistics/permutation-and-bootstrap-distributions.svg)

## When there are too many splits

Two groups of $20$ give $\binom{40}{20} \approx 1.4 \times 10^{11}$ splits, so one samples them. Shuffle the labels $B$ times and count the $b$ shuffles that are at least as extreme as the data. The estimate to use is

$$
\hat P = \frac{b + 1}{B + 1} ,
$$

which counts the observed arrangement as one of the shuffles. Under the null hypothesis the observed arrangement and the $B$ random ones are exchangeable, so the test remains valid. The version $b/B$ can give zero, although no finite number of shuffles can show that a p-value is zero. The p-value from $B = 999$ shuffles cannot be smaller than $0.001$.

## The bootstrap

Now the question is the precision of an estimate. Let $x_1, \dots, x_n$ be independent draws from an unknown distribution $F$, and let $\hat\theta$ be computed from them. Its [standard error](sampling-distributions.md) depends on $F$. The bootstrap replaces $F$ by the empirical distribution $\hat F$, which gives probability $1/n$ to each observed value. A sample from $\hat F$ is obtained by drawing $n$ of the observed values **with replacement**. Calculate the estimate on each of $B$ such resamples; the standard deviation of the results is the bootstrap standard error.

Two approximations are involved. Replacing $F$ by $\hat F$ is a statistical one, which improves only with more data. Using $B$ random resamples instead of all of them is a numerical one, which improves with more computing.

**Check against a known formula.** The distribution $\hat F$ has mean $\bar x$ and variance $\hat\sigma^2 = \frac1n\sum_i (x_i - \bar x)^2$. The mean of $n$ independent draws from it has variance $\hat\sigma^2/n$. The ideal bootstrap standard error of a mean is thus $\hat\sigma/\sqrt n$, which is the usual $s/\sqrt n$ multiplied by $\sqrt{(n-1)/n}$. For small $n$ it is a little too small, and for large $n$ the two agree.

The sample $3, 5, 8, 9, 20$ is small enough to list all $5^5 = 3125$ ordered resamples. Its mean is $9$ and its squared deviations are $36, 16, 1, 0, 121$, with sum $174$, so the formula predicts $\sqrt{174/5}/\sqrt5 = \sqrt{6.96} = 2.638$.

```python
from itertools import product
from statistics import mean, median, pstdev

data = [3, 5, 8, 9, 20]
resamples = list(product(data, repeat=5))
means = sorted(mean(r) for r in resamples)
medians = [median(r) for r in resamples]
print("standard error of the mean:  ", round(pstdev(means), 3))
print("standard error of the median:", round(pstdev(medians), 3))
print("2.5% and 97.5% points of the means:", means[78], means[3046])
```

```output
standard error of the mean:   2.638
standard error of the median: 3.517
2.5% and 97.5% points of the means: 4.6 14.8
```

The median has no comparably simple formula valid for all populations, yet the same few lines produce a standard error for it. The last line of output gives a **percentile interval** for the mean: cut off 2.5% of the resampled values on each side. It is not symmetric about $9$, because the data are skewed. With five observations its actual coverage may be well below 95%; five values are used here so that everything can be enumerated, and not as a recommendation.

## Choosing between them

A permutation test simulates a world in which the null hypothesis holds: the two groups are pooled and the labels lose their meaning. The bootstrap simulates the world as the sample describes it, with any difference between the groups left in place. For two groups, the bootstrap resamples within each group separately and gives an interval for the difference. The first draws labels without replacement, and the second draws values with replacement. If one resampled $n$ values without replacement, each resample would be the original data in another order, and the mean would not vary at all.

## Common mistakes

**Shuffling what was not exchangeable.** In a paired design, each pair must stay together, and the permitted shuffle swaps the two labels within a pair. In a time series, neighbouring values depend on each other and shuffling single values destroys that dependence.

**Reading the test as a test of means alone.** The null hypothesis for two samples is that the distributions are identical. Groups with equal means but different spreads do not satisfy it, and with unequal group sizes the test may then reject too often as a test of equal means.

**Expecting the bootstrap to add information.** Resampling measures the variation implied by the sample. It repairs neither a small sample nor a biased one.

**Bootstrapping extremes.** The largest resampled value can never exceed the largest observation, and it equals it with probability $1 - (1 - 1/n)^n$, which tends to $1 - 1/e \approx 0.63$. The true sampling distribution of the maximum of a continuous variable has no such lump, so the ordinary bootstrap fails for this statistic.

## Where this leads

The analysis of variance compares several groups, and its F statistic can also be given a permutation p-value by shuffling the labels of all the groups. When many such tests are carried out, their p-values need the corrections discussed under multiple testing. In machine learning, bagging fits a model to many bootstrap samples and averages the predictions.
