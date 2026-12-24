---
id: probability-and-statistics/statistics/sampling-distributions
title: Sampling distributions
summary: How an estimate computed from a sample varies from sample to sample, and the standard error.
prerequisites: [probability-and-statistics/probability/central-limit-theorem, probability-and-statistics/probability/expectation-and-variance, probability-and-statistics/statistics/descriptive-statistics]
tags: [statistics, standard-error, sampling]
aliases: [distribuzioni campionarie, distribuzione campionaria, errore standard]
references:
  - title: "OpenIntro Statistics, Foundations for inference"
    author: Diez, Çetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_foundations_for_inf/TeX/ch_foundations_for_inf.tex
    license: CC-BY-SA-3.0
    note: Checked the definition of a sampling distribution, the standard error of a proportion, the rule np ≥ 10 and the finite population factor.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A poll of 1,000 people gives one percentage. Had the pollster happened to call a different 1,000 people, the percentage would have been slightly different. The number in the newspaper is therefore one draw from a whole distribution of numbers that the same procedure could have produced. That distribution is the sampling distribution of the estimate, and nearly everything in statistical inference consists of working out its shape from the single sample that was actually taken.

The idea needs three distributions to be kept apart. The population distribution describes individual values. The distribution of the data describes the values in the one sample at hand. The sampling distribution describes a summary, such as the mean, over all the samples that might have been drawn.

## Statistic, sampling distribution, standard error

Let $X_1, \dots, X_n$ be random variables that model the sample. A **statistic** is a function $T = g(X_1, \dots, X_n)$ of the sample that involves no unknown parameter: the mean, the median, the largest value. Because the $X_i$ are random, $T$ is a random variable too, and its probability distribution is its **sampling distribution**. The distribution depends on the population, on the sample size $n$ and on how the sample is drawn.

The **standard error** of $T$ is the standard deviation of that distribution, $\operatorname{SE}(T) = \sqrt{\operatorname{Var}(T)}$. It measures how far the statistic typically lies from its own expected value. It does not say whether that expected value is the quantity one wanted; that is the separate question of bias. In practice the standard error usually contains unknown parameters, so they are replaced by estimates, and the result is called an estimated standard error, or loosely just the standard error.

## The mean of a random sample

Suppose the $X_i$ are independent, each with mean $\mu$ and finite variance $\sigma^2$, and let $\bar X = \frac1n\sum_i X_i$. Linearity of [expectation](../probability/expectation-and-variance.md) gives

$$
E[\bar X] = \frac1n \sum_{i=1}^n E[X_i] = \mu .
$$

For the variance, a constant factor comes out squared, and the variances of independent variables add:

$$
\operatorname{Var}(\bar X) = \frac{1}{n^2}\sum_{i=1}^n \operatorname{Var}(X_i) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n},
\qquad
\operatorname{SE}(\bar X) = \frac{\sigma}{\sqrt n} .
$$

These two results hold for any population shape with finite variance and for every $n$. The shape of the sampling distribution is another matter. If the population is Gaussian, $\bar X$ is exactly Gaussian. Otherwise the [central limit theorem](../probability/central-limit-theorem.md) says that $(\bar X - \mu)/(\sigma/\sqrt n)$ approaches a standard normal variable as $n$ grows, usually faster for symmetric populations than for strongly skewed ones.

The square root sets the price of precision. Halving the standard error takes four times as many observations, and one more decimal digit takes a hundred times as many.

## A sampling distribution worked out completely

Take a population of four values, $2, 4, 6, 12$, each equally likely. Its mean is $\mu = 24/4 = 6$ and its variance is $\sigma^2 = (16 + 4 + 0 + 36)/4 = 14$, so $\sigma = 3.74$.

Draw $n = 2$ values with replacement. There are $4 \times 4 = 16$ equally likely ordered samples, with these means:

| first \ second | 2 | 4 | 6 | 12 |
|---|---|---|---|---|
| **2** | 2 | 3 | 4 | 7 |
| **4** | 3 | 4 | 5 | 8 |
| **6** | 4 | 5 | 6 | 9 |
| **12** | 7 | 8 | 9 | 12 |

The table is the sampling distribution. For instance, $\bar X = 4$ has probability $3/16$ and $\bar X = 12$ has probability $1/16$. The sixteen means add up to $96$, so their average is $6 = \mu$. Their squared distances from $6$ add up to $112$, so the variance is $112/16 = 7 = \sigma^2/2$, as the formula says, and the standard error is $\sqrt 7 = 2.65$. Ten of the sixteen means lie within one standard error of $6$.

![Exact sampling distributions of the mean of n draws with replacement from the values 2, 4, 6, 12, with probability on the vertical axis: the centre (dashed) stays at 6, the spread shrinks like one over the square root of n, and by n = 8 the shape is close to a bell with a slightly longer right tail.](../../../figures/probability-and-statistics/statistics/exact-distribution-of-the-mean.svg)

## Proportions

A proportion is a mean in disguise. Code each observation as $1$ (success, probability $p$) or $0$. Then $\sigma^2 = p(1-p)$, the sample proportion $\hat p$ is the sample mean, and

$$
E[\hat p] = p, \qquad \operatorname{SE}(\hat p) = \sqrt{\frac{p(1-p)}{n}} .
$$

With $p = 0.3$ and $n = 100$ the standard error is $\sqrt{0.21/100} = 0.046$; with $n = 400$ it is half of that, $0.023$. A common rule of thumb accepts the normal approximation when $np$ and $n(1-p)$ are both at least $10$. The rule is a convention, not a theorem, and the approximation in the far tails can still be poor.

## Sampling without replacement

Real surveys do not question the same person twice, so the draws are dependent. For a population of $N$ values with variance $\sigma^2$ (divisor $N$), any two draws have the same covariance $c$. If the whole population were drawn, the sum would be a constant, so its variance $N\sigma^2 + N(N-1)c$ is zero and $c = -\sigma^2/(N-1)$. A sample of $n$ therefore has

$$
\operatorname{Var}(\bar X) = \frac{n\sigma^2 + n(n-1)c}{n^2} = \frac{\sigma^2}{n}\cdot\frac{N-n}{N-1} .
$$

In the example, the six possible pairs have means $3, 4, 7, 5, 8, 9$, with variance $28/6 = 4.67 = 7 \times \frac23$. Two limits check the formula: $n = N$ gives zero, because a census has no sampling error, and $N \to \infty$ with $n$ fixed gives back $\sigma^2/n$. When $n$ is a small fraction of $N$ the factor is close to $1$, which is why the precision of a poll depends on the number of people asked and hardly at all on the size of the country.

## Other statistics

Every statistic has a sampling distribution, though few have such simple formulas. The sample variance $S^2 = \frac{1}{n-1}\sum_i (X_i - \bar X)^2$ has expected value $\sigma^2$, and the script confirms this on the same sixteen samples. The sample standard deviation $S$ does not average to $\sigma$.

```python
from itertools import product
from statistics import mean, variance, stdev

samples = list(product([2, 4, 6, 12], repeat=2))
print("average of S^2:", mean(variance(s) for s in samples))
print("average of S:  ", round(mean(stdev(s) for s in samples), 3))
print("sigma:         ", round(14 ** 0.5, 3))
```

```output
average of S^2: 14
average of S:   2.828
sigma:          3.742
```

For Gaussian populations, the distributions of $S^2$ and of $(\bar X - \mu)/(S/\sqrt n)$ are the [chi-squared and Student t distributions](chi-squared-and-student-t-distributions.md). When no formula is available, one can simulate: draw many samples from an assumed population and look at the histogram of the statistic.

## Common mistakes

**Confusing standard deviation with standard error.** The standard deviation $s$ of the data estimates $\sigma$ and settles near a fixed value as $n$ grows. The standard error of the mean goes to zero. Error bars should say which of the two they show.

**Thinking that large samples make the data normal.** The central limit theorem concerns the distribution of the mean. A large sample of incomes is as skewed as the incomes are.

**Expecting $n$ to cure a bad sample.** The standard error describes random variation under the assumed sampling scheme. If some people are systematically missed, a larger sample gives a more precise estimate of the wrong quantity.

**Counting dependent observations as independent.** Ten measurements on each of five patients are not fifty independent observations. If measurements on the same patient are positively correlated, $\sigma/\sqrt{50}$ is too small for their mean.

## Where this leads

Point estimation uses the centre and spread of the sampling distribution to compare competing estimators. Tests and confidence intervals ask whether an observed statistic is unusual relative to its standard error. Permutation tests and the bootstrap construct a reference distribution from the data themselves when no formula is at hand.
