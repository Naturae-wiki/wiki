---
id: experimental-methods/statistics-for-physics/confidence-intervals
title: Confidence intervals
summary: Ranges constructed from data that cover the true parameter value with a stated frequency.
prerequisites: [experimental-methods/statistics-for-physics/maximum-likelihood-estimation]
tags: [statistics, data-analysis, uncertainty, coverage, upper-limits]
aliases: [intervalli di confidenza, intervallo di confidenza]
references:
  - title: Confidence interval
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Confidence_interval
    license: CC-BY-SA-4.0
    note: Checked the definition by long-run coverage, Neyman's 1937 theory, the Student t construction with n - 1 degrees of freedom, the list of misreadings and the link with tests.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

"The mean lifetime is $1.8\unit{\mu s}$" is only half a result. The other half says how far from $1.8$ the truth might reasonably be. A confidence interval supplies it: a recipe that turns the data into a range, designed so that if the whole experiment were repeated many times, the ranges would contain the true value in a stated fraction of the repetitions, for example $95\,\%$.

The picture to keep in mind is a game of ring toss. The peg, the true value, stands still. Each experiment throws a ring, the interval, which lands in a slightly different place every time. The confidence level is the fraction of throws that ring the peg. It describes the skill of the thrower and not the fate of any one throw.

## Definition and coverage

Let $\theta$ be a parameter with a fixed but unknown true value, and let $X$ stand for the data. A **confidence interval** at **confidence level** $1-\alpha$ is a pair of functions of the data, $\theta_1(X)$ and $\theta_2(X)$, such that

$$
P\left(\theta_1(X)\le\theta\le\theta_2(X)\,\middle|\,\theta\right) = 1-\alpha\qquad\text{for every value of }\theta .
$$

The limits have the units of $\theta$; $\alpha$ is a pure number, the allowed rate of misses. The probability refers to the random limits, with $\theta$ held fixed. The probability on the left is called the **coverage**. An interval that shares the misses equally, $\alpha/2$ on each side, is **central**. One that puts them all on one side gives an **upper limit** or a **lower limit**. Physicists often quote $68.3\,\%$ intervals, the content of a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) within one standard deviation; $90\,\%$ and $95\,\%$ are usual for limits.

## Neyman's construction

How can one guarantee coverage for a parameter that nobody knows? Jerzy Neyman's theory, published in 1937, does it by working out in advance what would happen for each possible value.

1. For every value of $\theta$, choose a range of outcomes of the estimate $\hat\theta$, the *acceptance region* $A(\theta)$, that has probability $1-\alpha$ if that value is the true one.
2. Do the experiment and obtain $\hat\theta_\text{obs}$.
3. The confidence set consists of all values $\theta$ whose region $A(\theta)$ contains $\hat\theta_\text{obs}$.

The proof takes one line. Suppose the true value is $\theta_0$. The set contains $\theta_0$ exactly when $\hat\theta_\text{obs}$ falls in $A(\theta_0)$, and that happens with probability $1-\alpha$ by step 1. This is true whatever $\theta_0$ is, so we do not need to know it.

The construction also shows the link with *hypothesis testing*: the interval contains just those values that a test at significance level $\alpha$ would not reject.

## Interval for a Gaussian mean

**Known error.** The mean $\bar x$ of $n$ independent Gaussian measurements with standard deviation $\sigma$ is Gaussian about the true mean $\mu$ with standard deviation $\sigma/\sqrt n$. Hence $z = (\bar x-\mu)/(\sigma/\sqrt n)$ is a standard Gaussian variable, and

$$
P\left(-z_* \le \frac{\bar x-\mu}{\sigma/\sqrt n}\le z_*\right) = 1-\alpha .
$$

Multiply by $\sigma/\sqrt n$, subtract $\bar x$, and change all the signs, which reverses the inequalities. The same event now reads

$$
\bar x - z_*\frac{\sigma}{\sqrt n}\ \le\ \mu\ \le\ \bar x + z_*\frac{\sigma}{\sqrt n} .
$$

The factor is $z_* = 1.00$ for $68.3\,\%$, $1.645$ for $90\,\%$, $1.960$ for $95\,\%$ and $2.576$ for $99\,\%$. The trick was to find a combination of data and parameter whose distribution does not depend on the parameter, called a **pivot**.

**Unknown error.** Usually $\sigma$ must be estimated from the same data by the sample standard deviation $s$, computed with $n-1$ in the denominator. The quantity $(\bar x-\mu)/(s/\sqrt n)$ is again a pivot, but it follows [Student's t distribution](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md) with $n-1$ degrees of freedom, which has wider tails because $s$ itself fluctuates. The interval is $\bar x\pm t_*s/\sqrt n$, with $t_*>z_*$.

![Forty simulated experiments, each with five Gaussian measurements, and the 95 % Student interval computed from each. The horizontal line is the true value. Solid intervals cover it; the dashed one with an open marker misses it. On average two in forty would miss. Both the centres and the lengths change from one experiment to the next, while the true value stays put](../../../figures/experimental-methods/statistics-for-physics/confidence-interval-coverage.svg)

**Example.** Five measurements of $g$ (illustrative) give $9.78$, $9.83$, $9.81$, $9.86$ and $9.79\unit{m/s^2}$. Then $\bar x = 9.814\unit{m/s^2}$, $s = 0.032\unit{m/s^2}$ and $s/\sqrt5 = 0.0144\unit{m/s^2}$. For $95\,\%$ and four degrees of freedom $t_* = 2.776$, so

$$
g = 9.814\pm0.040\unit{m/s^2}\quad(95\,\%).
$$

Using $1.960$ by mistake would give $\pm0.028\unit{m/s^2}$. That recipe covers the truth in only $87.8\,\%$ of experiments with five measurements.

## Intervals from the likelihood

For large samples the log-likelihood is a parabola near its maximum, and the values where it has dropped by $\tfrac12$ mark a one-standard-deviation interval, as shown in [maximum likelihood estimation](maximum-likelihood-estimation.md). In general, for one parameter and a Gaussian estimate, $\ln L(\hat\theta)-\ln L(\theta) = z^2/2$, so an interval with factor $z_*$ is

$$
\left\{\theta : \ln L(\theta)\ge\ln L(\hat\theta)-\tfrac12z_*^2\right\} .
$$

The drop is $0.5$ for $68.3\,\%$ and $1.92$ for $95\,\%$. For small samples the coverage is only approximate, and the lifetime example allows us to test it.

**Exact interval for a lifetime.** Ten decays have a total time $S_\text{obs} = 18.0\unit{\mu s}$, so $\hat\tau = 1.80\unit{\mu s}$. Each ratio $2t_i/\tau$ has density $\tfrac12e^{-u/2}$, which is the chi-squared density with two degrees of freedom. The sum $2S/\tau$ of $N$ of them is therefore chi-squared with $2N = 20$ degrees of freedom: a pivot. The central $95\,\%$ range of that distribution runs from $9.59$ to $34.17$, and solving for $\tau$,

$$
\frac{2S_\text{obs}}{34.17}\le\tau\le\frac{2S_\text{obs}}{9.59}\quad\Rightarrow\quad 1.05\unit{\mu s}\le\tau\le3.75\unit{\mu s}.
$$

The rule of a $1.92$ drop gives $1.03$ to $3.59\unit{\mu s}$ and has a true coverage of $94.8\,\%$, already very good for ten events. The symmetric interval $\hat\tau(1\pm1.96/\sqrt{10})$, from $0.68$ to $2.92\unit{\mu s}$, covers only $90.4\,\%$: the log-likelihood is lopsided and the interval should be too.

## Counting experiments and upper limits

A search expects no background and sees zero events. What can be said about the mean number $\mu$ of signal events? The [Poisson probability](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) of seeing none is $e^{-\mu}$. The $95\,\%$ upper limit is the value for which so low a count would have probability $5\,\%$:

$$
e^{-\mu_\text{up}} = 0.05\quad\Rightarrow\quad\mu_\text{up} = -\ln0.05 = 3.00 .
$$

Seeing nothing excludes, at $95\,\%$ confidence, any signal with a mean above three events. The error estimate $\sqrt n = 0$ would have been nonsense. For $n\ge1$ observed events the limits $\mu_1$ and $\mu_2$ of the central interval solve

$$
\sum_{k=n}^{\infty}\frac{\mu_1^k e^{-\mu_1}}{k!} = \frac\alpha2,\qquad \sum_{k=0}^{n}\frac{\mu_2^k e^{-\mu_2}}{k!} = \frac\alpha2 .
$$

(For $n=0$ the lower limit is zero.) For $n=3$ at $95\,\%$ this gives $0.62\le\mu\le8.77$. Counts are integers, so exact coverage cannot be reached for every $\mu$. This choice covers *at least* $95\,\%$ of the time; for $\mu = 3$ the coverage is $98.8\,\%$.

## Checks

- **Dimensions.** $\sigma/\sqrt n$ has the units of the measured quantity; $z_*$, $t_*$ and $\alpha$ are pure numbers.
- **More data.** The width falls as $1/\sqrt n$: halving it takes four times the data.
- **Large samples.** As $n\to\infty$, $t_*\to z_*$, because $s$ becomes a precise estimate of $\sigma$.
- **More confidence.** As $\alpha\to0$ the interval for a Gaussian mean grows without limit. Certainty is available only for the statement that $\mu$ lies somewhere.

## Common mistakes and limits

- **"There is a $95\,\%$ probability that $\tau$ lies between $1.05$ and $3.75\unit{\mu s}$."** Once computed, this interval either contains $\tau$ or does not. The $95\,\%$ belongs to the method. A probability for $\tau$ itself requires a prior and leads to the credible intervals of *Bayesian methods*.
- **"$95\,\%$ of the measurements lie in the interval."** The interval concerns the parameter. In a long series the interval for the mean becomes far narrower than the spread of the data.
- **"A repetition will land in my interval $95\,\%$ of the time."** The next estimate has its own fluctuation, on top of the one already present in the first.
- **Quoting $\pm$ without the level.** Write $68\,\%$ or $95\,\%$; the two differ by a factor of two in width.
- **Choosing the recipe after seeing the data.** Reporting an upper limit if the signal looks weak and a two-sided interval if it looks strong changes the acceptance regions, and the stated coverage is lost.
- **Trusting coverage with a wrong model.** The guarantee assumes that the probability model is right. An unnoticed systematic error shifts every interval in the same direction.

## Connections

The page builds on [maximum likelihood estimation](maximum-likelihood-estimation.md), whose "drop by one half" it makes precise, and on the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md), which explains why the Gaussian factors work so widely. In *least squares fitting* the same rule becomes a rise of $\chi^2$ by $z_*^2$. *Hypothesis testing* is the same construction read in the other direction, and *Bayesian methods* answer the different question of how probable the parameter values are.
