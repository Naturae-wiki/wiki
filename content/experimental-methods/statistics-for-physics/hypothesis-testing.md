---
id: experimental-methods/statistics-for-physics/hypothesis-testing
title: Hypothesis testing
summary: "Deciding between hypotheses using test statistics, p-values and significance levels."
prerequisites: [experimental-methods/statistics-for-physics/chi-squared-test]
tags: [statistics, data-analysis, p-value, significance, statistical-power, likelihood-ratio]
aliases: [test di ipotesi, verifica delle ipotesi]
references:
  - title: "p-value"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/P-value"
    license: "CC-BY-SA-4.0"
    note: "Definition of the p-value, its uniform distribution under a continuous null, rejection when p is at most alpha, and that p is not the probability of the null hypothesis."
  - title: "Type I and type II errors"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Type_I_and_type_II_errors"
    license: "CC-BY-SA-4.0"
    note: "Definitions of the two errors, table of decisions with probabilities alpha, beta and their complements, power 1-beta, trade-off between the two error rates."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A detector that should record about three background events in a day records eleven. Is there a new source, or was it an unusual day? The number of events alone cannot settle the matter, because background can fluctuate up to eleven. What we can do is fix a rule for deciding, before seeing the data, and calculate how often the rule will mislead us.

That is hypothesis testing. It does not say which hypothesis is true. It gives a decision procedure whose error rates are known. The [chi-squared test](chi-squared-test.md) is one example, in which the hypothesis is "this curve describes the data". Here we look at the general scheme, at the two ways of being wrong, and at how to choose the best test.

## The ingredients

- The **null hypothesis** $H_0$ is the statement to be tested, precise enough to predict probabilities: "only background, with an expected count of $3.2$".
- The **alternative hypothesis** $H_1$ is what we would accept instead: "background plus a signal with expected count $s$".
- The **test statistic** $t$ is a single number computed from the data, chosen so that large values speak against $H_0$: here the number of events $n$.
- The **critical region** is the set of outcomes $t\ge t_c$ for which we reject $H_0$.

Because the data fluctuate, the decision can fail in two ways.

| | $H_0$ is true | $H_1$ is true |
|---|---|---|
| reject $H_0$ | type I error, probability $\alpha$ | correct, probability $1-\beta$ |
| do not reject $H_0$ | correct, probability $1-\alpha$ | type II error, probability $\beta$ |

The probability of a false alarm,

$$
\alpha = P(t\ge t_c\mid H_0),
$$

is the **significance level** of the test. The probability of detecting the effect when it exists, $1-\beta = P(t\ge t_c\mid H_1)$, is the **power**. The bar reads "computed assuming". Raising $t_c$ lowers $\alpha$ but raises $\beta$. For a given amount of data one is paid for with the other.

## The p-value

Instead of only announcing "rejected" or "not rejected", one reports the **p-value** of the observed statistic,

$$
p = P(t\ge t_\text{obs}\mid H_0),
$$

the probability, if $H_0$ is true, of a result at least as extreme as the one obtained. $H_0$ is rejected at level $\alpha$ exactly when $p\le\alpha$.

For a continuous statistic whose distribution under $H_0$ is known, $p$ has a simple property: under $H_0$ it is uniformly distributed between 0 and 1. To see it, let $F(t)=P(t'\ge t\mid H_0)$, a decreasing function, so that $p = F(t_\text{obs})$. For any $a$ between 0 and 1 let $t_a$ be the point where $F(t_a)=a$. Then $p\le a$ happens when $t_\text{obs}\ge t_a$, and the probability of that is $F(t_a) = a$. So a true null hypothesis yields $p\le0.05$ in $5\%$ of experiments, simply by chance. For discrete statistics such as counts, the probability of $p\le a$ is at most $a$.

**Significance in sigmas.** Physicists often translate $p$ into the number $Z$ of standard deviations beyond which a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) has the same upper-tail area. The one-sided values are $p = 0.023$ for $Z=2$, $1.35\times10^{-3}$ for $Z=3$ and $2.9\times10^{-7}$ for $Z=5$. The last is the customary threshold for claiming a discovery in particle physics. If deviations in both directions count as evidence, the two-sided $p$ is twice as large.

## The best test: the Neyman–Pearson lemma

Many statistics could be used. Suppose that both hypotheses are fully specified, giving the data $x$ the probability densities $f_0(x)$ and $f_1(x)$. Among all tests with the same $\alpha$, which has the greatest power? The answer is to reject $H_0$ where the **likelihood ratio** is large,

$$
\lambda(x) = \frac{f_1(x)}{f_0(x)} \ge c,
$$

with $c$ chosen to give the desired $\alpha$.

*Proof.* Let $R$ be the region where $f_1\ge c f_0$, and $R'$ any other region with the same $\alpha$, so that $\int_R f_0\,\dd x = \int_{R'}f_0\,\dd x$. Their common part contributes equally to all integrals; remove it, leaving $A$ (in $R$ but not in $R'$) and $B$ (in $R'$ but not in $R$). Then $\int_Af_0\,\dd x = \int_Bf_0\,\dd x$. In $A$ we have $f_1\ge cf_0$, and in $B$, which lies outside $R$, $f_1<cf_0$. Therefore

$$
\int_A f_1\,\dd x \ge c\int_Af_0\,\dd x = c\int_Bf_0\,\dd x \ge \int_Bf_1\,\dd x .
$$

Adding back the common part, the power of $R$ is at least that of $R'$. $\square$

**Counting events.** For a [Poisson](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) count with mean $b$ or $b+s$ the ratio is

$$
\lambda(n) = \frac{e^{-(b+s)}(b+s)^n/n!}{e^{-b}b^n/n!} = e^{-s}\left(1+\frac sb\right)^n .
$$

It grows with $n$ for every $s>0$. A cut $\lambda\ge c$ is a cut $n\ge n_c$, so the raw count is the best statistic, whatever the strength of the signal.

If the hypotheses contain unknown parameters the lemma no longer applies directly. In practice one takes the ratio of the likelihoods maximized under each hypothesis. When $H_0$ is obtained from $H_1$ by fixing $q$ parameters, twice the logarithm of this ratio follows, for large samples and under regularity conditions, a chi-squared distribution with $q$ degrees of freedom (Wilks' theorem). For Gaussian errors it is the $\Delta\chi^2$ of the chi-squared test. The conditions fail, for example, if the fixed value lies on the edge of the allowed range.

## Worked example: a counting experiment

The expected background is $b = 3.2$, taken as exactly known. We decide in advance on $\alpha\le0.01$. The upper tails of the Poisson distribution are

$$
P(n\ge8) = 0.0168,\qquad P(n\ge9) = 0.0057,
$$

so we reject for $n\ge9$. The actual false-alarm rate is $0.57\%$, because a count moves in steps.

**Power.** If a signal with $s=8$ exists, the mean is $11.2$ and $P(n\ge9) = 0.79$. The experiment would miss such a signal in one case out of five. For $s=6$ the power falls to $0.57$.

**Result.** We observe $n = 11$. Then $p = P(n\ge11\mid b) = 5.0\times10^{-4}$, or $Z = 3.3$. The background hypothesis is rejected at the chosen level, although this is far from a $5\sigma$ discovery.

![Left: Poisson probabilities of the count for background only, mean 3.2 (filled bars), and for background plus signal, mean 11.2 (open bars). The dashed line is the critical value: background counts to its right are false alarms, signal counts to its left are missed. Right: power against false-alarm rate for signals of 4, 6 and 8 expected events, one point for each possible critical value. The circled point is the test of the example. The diagonal is a test that decides at random](../../../figures/experimental-methods/statistics-for-physics/error-rates-and-power.svg)

## Worked example: how many measurements?

Two groups of $n$ measurements each are compared, with means $\bar x_1$ and $\bar x_2$ and a known standard deviation $\sigma$ for a single measurement. $H_0$ says that the true means are equal. The difference of the averages has standard deviation $\sigma\sqrt{2/n}$, so the statistic is

$$
z = \frac{\bar x_1-\bar x_2}{\sigma\sqrt{2/n}} .
$$

For a two-sided test with $\alpha=0.05$ we reject when $|z|\ge1.96$. If the true difference is $\delta>0$, $z$ is Gaussian with mean $\delta/(\sigma\sqrt{2/n})$ and unit width. A power of $0.80$ requires this mean to lie $0.84$ above the critical value, since a Gaussian has $80\%$ of its area above the point $0.84$ below its mean (rejections in the wrong direction are negligible). Hence

$$
\frac{\delta}{\sigma}\sqrt{\frac n2} = 1.96+0.84
\quad\Longrightarrow\quad
n = 2\,(1.96+0.84)^2\,\frac{\sigma^2}{\delta^2} .
$$

To detect a difference of half a standard deviation, $n = 2\times7.85\times4 = 63$ per group. A difference half as large needs four times as many. This calculation should precede an experiment, and is required for the same reason in the planning of clinical trials.

## What a small p-value does not say

The p-value is a probability of data given $H_0$, not of $H_0$ given the data. The difference can be large. Imagine $1000$ proposed effects, of which $100$ are real, all tested at $\alpha=0.05$ with power $0.80$. The tests flag $80$ real effects and $0.05\times900=45$ false ones. Of the $125$ positive results, $36\%$ are wrong, not $5\%$. How plausible the hypothesis was beforehand matters, and including it needs *Bayesian methods*.

**Looking in many places.** If $M$ independent tests of true null hypotheses are made, the chance that at least one gives a p-value below $p$ is

$$
p_\text{global} = 1-(1-p)^M \approx Mp\quad\text{for } Mp\ll1 .
$$

A $3\sigma$ bump ($p=1.35\times10^{-3}$) somewhere among $100$ independent bins has $p_\text{global}=0.13$: not remarkable at all. Physicists call this the **look-elsewhere effect**. It is one reason why the discovery threshold is set so high.

## Checks

- **Limits of the critical value.** For $t_c\to-\infty$ everything is rejected: $\alpha = 1$ and the power is $1$. For $t_c\to\infty$ both vanish. These are the corners of the right-hand graph.
- **No signal.** For $s\to0$, $\lambda\to1$ for every $n$, and the power equals $\alpha$: indistinguishable hypotheses cannot be separated.
- **Dimensions.** $\alpha$, $\beta$, $p$, $Z$ and $\lambda$ are pure numbers. In the sample-size formula $\sigma/\delta$ is a ratio of like quantities.

## Common mistakes and limits

- **"Not rejected" read as "proved".** A test with little power will rarely reject anything. Quote the power, or better a *confidence interval* for the size of the effect.
- **Confusing significant with important.** With enough data a negligible difference has a tiny $p$. Report the size of the effect too.
- **Choosing the test after seeing the data.** Selecting the cut, the variable or the stopping time to make $p$ small destroys the meaning of $\alpha$. Repeatedly testing while data accumulate, and stopping at the first $p<0.05$, gives far more than $5\%$ false alarms.
- **Forgetting the systematic uncertainty of the background.** The example took $b$ as exact. If $b$ is uncertain, the distribution under $H_0$ is wider and $p$ is generally larger.

## Connections

This page generalizes the [chi-squared test](chi-squared-test.md), using likelihoods as in [maximum likelihood estimation](maximum-likelihood-estimation.md). The parameter values that a test at level $\alpha$ would not reject form a *confidence interval*. The online selection of events by a *trigger* is a decision of the same kind, with $\alpha$ as the background accepted and $1-\beta$ as the signal efficiency.
