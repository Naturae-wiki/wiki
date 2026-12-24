---
id: probability-and-statistics/statistics/statistical-power-and-sample-size
title: Statistical power and sample size
summary: The chance of detecting a real effect, and how large a study must be.
prerequisites: [probability-and-statistics/statistics/sampling-distributions, probability-and-statistics/statistics/chi-squared-and-student-t-distributions]
tags: [statistics, hypothesis-testing, experimental-design]
aliases: [potenza statistica, potenza di un test, numerosità campionaria]
references:
  - title: "OpenIntro Statistics, Power calculations for a difference of means"
    author: Diez, Çetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_inference_for_means/TeX/ch_inference_for_means.tex
    license: CC-BY-SA-3.0
    note: Checked the 2.8 standard errors for 80% power at the 5% level and the sample size of 251 per group for σ = 12 and a difference of 3.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A test that finds nothing may mean that there is nothing to find, or that the study was too small to see it. The result alone does not tell which. Power, which can be calculated before any data are collected, tells how seriously to take the second possibility. It is the probability that a study of a given size will detect an effect of a given size, if the effect is real. A telescope makes a fair comparison: a blank image says little until one knows how faint a star the instrument could have recorded.

## Two kinds of error

A test compares a null hypothesis $H_0$, usually "no effect", with an alternative. It rejects $H_0$ when a statistic falls in a rejection region chosen so that this happens with probability at most $\alpha$ when $H_0$ is true. Two mistakes are possible.

| | $H_0$ rejected | $H_0$ not rejected |
|---|---|---|
| **$H_0$ true** | type I error, probability $\alpha$ | correct |
| **effect of size $\delta$** | correct, probability $1 - \beta$ | type II error, probability $\beta$ |

The **power** is $1 - \beta$. Whereas $\alpha$ is one number fixed in advance, power is a function: it depends on the true effect $\delta$, the scatter $\sigma$, the sample size and $\alpha$. A statement such as "this study has 80% power" is incomplete until it says for which effect.

## Power for a difference of two means

Compare two independent groups of $n$ observations each, with means $\mu_1$, $\mu_2$ and a common standard deviation $\sigma$. The difference $D = \bar X_1 - \bar X_2$ has mean $\delta = \mu_1 - \mu_2$. Variances of independent quantities add, so its [standard error](sampling-distributions.md) is

$$
\operatorname{SE} = \sqrt{\frac{\sigma^2}{n} + \frac{\sigma^2}{n}} = \sigma\sqrt{\frac 2n} .
$$

Suppose for now that $\sigma$ is known and that $D$ is Gaussian. A two-sided test at level $\alpha$ rejects $\delta = 0$ when $|D| > z_{1-\alpha/2}\operatorname{SE}$. Here $z_q$ is the point with a fraction $q$ of the standard normal distribution below it; for $\alpha = 0.05$ it is $z_{0.975} = 1.960$.

If the true difference is $\delta$, then $(D - \delta)/\operatorname{SE}$ is standard normal. Writing $\Phi$ for the standard normal distribution function, the probabilities of landing beyond the right and the left threshold add up to

$$
\text{power} = \Phi\!\left(\frac{\delta}{\operatorname{SE}} - z_{1-\alpha/2}\right) + \Phi\!\left(-\frac{\delta}{\operatorname{SE}} - z_{1-\alpha/2}\right) .
$$

For $\delta > 0$ the second term is the probability of a significant result in the wrong direction. It is tiny unless the study is very weak.

## Solving for the sample size

Ask for power $1 - \beta$ against a positive $\delta$ and drop the second term. The argument of the first $\Phi$ must equal $z_{1-\beta}$, so $\delta = (z_{1-\alpha/2} + z_{1-\beta})\operatorname{SE}$. Inserting the standard error and solving for $n$,

$$
n = 2\,(z_{1-\alpha/2} + z_{1-\beta})^2\,\frac{\sigma^2}{\delta^2} \quad\text{per group, rounded up.}
$$

For $\alpha = 0.05$ and power $0.80$ the bracket is $1.960 + 0.842 = 2.80$: the true effect has to be $2.8$ standard errors from zero. An effect of exactly $1.96$ standard errors would be missed about half of the time, because then the sampling distribution is centred on the threshold.

The factor $2 \times 2.80^2$ is $15.7$, which leads to a rule easy to remember: about $16\,\sigma^2/\delta^2$ per group. Only the ratio $\delta/\sigma$ matters, so the units of measurement drop out, as they must. The square is the painful part. An effect half as large needs four times as many observations.

## A worked example

A new teaching method is hoped to raise a test score by $\delta = 5$ points, and scores have $\sigma = 10$. (These numbers are chosen for illustration.) At the 5% level with 80% power,

$$
n = 2 \times (2.8016)^2 \times \frac{100}{25} = 62.8 ,
$$

so $63$ students per group are needed, $126$ in all. Suppose that only $20$ per group are available. Then $\operatorname{SE} = 10\sqrt{2/20} = 3.16$, the threshold is $1.96 \times 3.16 = 6.20$ points, and the power is $\Phi(5/3.16 - 1.96) = \Phi(-0.38) = 0.35$. The true effect is smaller than the smallest difference that would be declared significant, and the study would miss it about two times out of three.

![Sampling distributions of the difference of means with no effect (dashed) and with a true effect of 5 points (solid), for 20 and 63 students per group; the vertical lines are the rejection thresholds, and the shaded area to the right of the upper one is the power.](../../../figures/probability-and-statistics/statistics/power-and-sample-size.svg)

The figure shows what a larger sample does. The centres stay at $0$ and $5$. Both curves become narrower, and the thresholds move inwards with them, from $6.20$ to $3.49$.

```python
from math import ceil, sqrt
from statistics import NormalDist

Z = NormalDist()

def power(delta, sigma, n, alpha=0.05):
    shift, z = delta / (sigma * sqrt(2 / n)), Z.inv_cdf(1 - alpha / 2)
    return Z.cdf(shift - z) + Z.cdf(-shift - z)

def size(delta, sigma, target, alpha=0.05):
    total = Z.inv_cdf(1 - alpha / 2) + Z.inv_cdf(target)
    return ceil(2 * (total * sigma / delta) ** 2)

print([(n, round(power(5, 10, n), 2)) for n in (10, 20, 63, 126)])
print(size(5, 10, 0.80), size(5, 10, 0.90), size(2.5, 10, 0.80))
print(round(power(0, 10, 63), 3))
```

```output
[(10, 0.2), (20, 0.35), (63, 0.8), (126, 0.98)]
63 85 252
0.05
```

The last line is a check on the formula: with no effect, the "power" is the type I error rate $\alpha$. In the opposite limit, $n \to \infty$ with $\delta \ne 0$ fixed, the power tends to $1$.

## When the standard deviation is estimated

In practice $\sigma$ is replaced by the pooled sample standard deviation, and the statistic follows a [Student t distribution](chi-squared-and-student-t-distributions.md) with $2n - 2$ degrees of freedom when $\delta = 0$, for Gaussian data. Its critical value is larger than $1.96$, so slightly more observations are needed than the normal formula says. When $\delta \ne 0$ the statistic follows a noncentral t distribution, which statistical software handles. With dozens of observations per group the correction is of the order of one observation; with fewer than ten it matters.

The greater uncertainty usually lies in the inputs. The value of $\sigma$ comes from a pilot study or from earlier work and may be off by a good deal, and $n$ is proportional to its square. The value of $\delta$ should be the smallest effect that would matter in practice, not the effect one hopes for.

## Common mistakes

**Reading "not significant" as "no effect".** With power $0.35$, a non-significant result is the likely outcome even when the effect is real. A confidence interval shows which effects the data have left open.

**Computing power afterwards from the observed effect.** For a given test and design, inserting the observed difference in the power formula merely re-expresses the p-value. A result exactly at the 5% threshold always yields an "observed power" of about one half. Power is informative for effects chosen without looking at the result.

**Trusting the size of an effect found by a weak study.** With $20$ per group, any significant difference exceeds $6.20$ points in size, although the truth is $5$. Results selected for significance therefore overestimate the effect on average, and more so when power is low.

**Counting the total as the group size.** The formula gives $n$ per group. If the total is fixed and the variances are equal, equal groups give the greatest power, since $1/n_1 + 1/n_2$ is then smallest.

**Checking repeatedly and stopping at the first significant result.** Each look is another chance of a false positive, so the overall type I error exceeds $\alpha$ unless the design allows for the interim looks.

## Where this leads

Power also controls how far a positive result can be believed. If real effects are rare among the hypotheses tested, low power means that a larger share of the significant results are false. That argument, and the corrections it calls for, belong to multiple testing. The analysis of variance extends the comparison to more than two groups.
