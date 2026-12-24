---
id: probability-and-statistics/probability/concentration-inequalities
title: Concentration inequalities
summary: Bounds on how far a random variable strays from its mean, by Markov, Chebyshev, Chernoff and Hoeffding.
prerequisites: [probability-and-statistics/probability/expectation-and-variance]
tags: [probability, inequalities, tail-bounds]
aliases: [disuguaglianze di concentrazione, disuguaglianza di Chebyshev, tail bounds]
references:
  - title: "Dive into Deep Learning: Random Variables"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/random-variables.md
    license: CC-BY-SA-4.0
    note: Checked the statement of Chebyshev's inequality.
  - title: "Dive into Deep Learning: Generalization in Classification"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-classification/generalization-classification.md
    license: CC-BY-SA-4.0
    note: Checked Hoeffding's inequality for averages of variables in the unit interval and its use for sample sizes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Toss a fair coin 100 times. You expect about 50 heads, and 75 would be astonishing, but how astonishing exactly? The exact answer is a sum of 26 binomial terms. For many random variables no such formula exists, or we do not know the distribution at all. A concentration inequality gives a guaranteed upper bound on the probability of a large deviation from partial knowledge: the mean, the variance, the range, or the *moment generating function*.

The four classical bounds form a ladder. Markov's inequality needs only a mean; the others use further knowledge and usually give a smaller bound for large deviations in return. All of them grow from one short argument.

## Markov's inequality

Let $X \ge 0$ have a finite mean and let $a > 0$. Then

$$
P(X \ge a) \le \frac{E[X]}{a}.
$$

To prove it, let $I$ be 1 when $X \ge a$ and 0 otherwise. Then $aI \le X$ always: if $I = 1$ the claim is $a \le X$, which is the condition itself, and if $I = 0$ it is $0 \le X$. Take expectations and use $E[I] = P(X \ge a)$ to get $a\,P(X \ge a) \le E[X]$.

In words, a non-negative quantity cannot often be much larger than its average. At most a tenth of a population can earn ten times the mean income or more, if no income is negative. The bound cannot be improved without further information: a variable equal to $a$ with probability $p$ and to 0 otherwise has mean $ap$, and equality holds. Non-negativity is essential, since negative values could cancel large positive ones in the mean.

## Chebyshev's inequality

Let $X$ have mean $\mu$ and finite variance $\sigma^2$. The variable $(X - \mu)^2$ is non-negative with mean $\sigma^2$, and $|X - \mu| \ge c$ is the same event as $(X - \mu)^2 \ge c^2$. Markov's inequality gives, for $c > 0$,

$$
P(|X - \mu| \ge c) \le \frac{\sigma^2}{c^2}.
$$

With $c = k\sigma$ the bound is $1/k^2$: at most a quarter of the probability lies two or more standard deviations from the mean, and at most a ninth three or more. This holds for every distribution with finite variance, which is why it is weak for any particular one. A normal variable is three or more standard deviations away with probability about 0.0027, far below $1/9$.

## The Chernoff method

Squaring helped because a faster growing function punishes large deviations more. The exponential grows faster still. For any $t > 0$, the event $X \ge a$ is the same as $e^{tX} \ge e^{ta}$, so Markov's inequality gives

$$
P(X \ge a) \le e^{-ta}\,M_X(t), \qquad t > 0,
$$

where $M_X(t) = E[e^{tX}]$. The left side does not contain $t$, so we may choose the $t$ that makes the right side smallest. This is the Chernoff bound.

It suits sums. If $S = X_1 + \dots + X_n$ with independent terms, $M_S$ is a product, and the bound typically shrinks exponentially in $n$ when $a$ is a fixed fraction above the mean. Chebyshev's bound for the same event shrinks only like $1/n$.

For $S$ binomial with $n$ tosses and success probability $p$, minimise $-tnq + n\ln(1 - p + pe^t)$ with $a = nq$ and $p < q < 1$. Setting the derivative to zero gives $pe^t/(1 - p + pe^t) = q$, that is $e^t = q(1-p)/\big(p(1-q)\big)$, and substituting back,

$$
P(S \ge nq) \le e^{-nD}, \qquad D = q\ln\frac{q}{p} + (1 - q)\ln\frac{1 - q}{1 - p}.
$$

## Hoeffding's inequality

Chernoff's method needs the MGF. Hoeffding's inequality replaces it by a bound that needs only the range. Let $X_1, \dots, X_n$ be independent with $a_i \le X_i \le b_i$, and let $S$ be their sum. For $c > 0$,

$$
P(S - E[S] \ge c) \le \exp\!\left(-\frac{2c^2}{\sum_i (b_i - a_i)^2}\right).
$$

The key is a lemma: if $Y$ has mean 0 and lies in $[a, b]$, then $M_Y(t) \le e^{t^2(b-a)^2/8}$. Let $\psi(t) = \ln M_Y(t)$. Then $\psi(0) = 0$ and $\psi'(0) = E[Y] = 0$. Differentiating twice,

$$
\psi''(t) = \frac{E[Y^2e^{tY}]}{E[e^{tY}]} - \left(\frac{E[Ye^{tY}]}{E[e^{tY}]}\right)^2 .
$$

This is the variance of $Y$ under a reweighted distribution, where each value $y$ gets a weight proportional to $e^{ty}$. The reweighted variable still lies in $[a, b]$, so its distance from the midpoint is at most $(b-a)/2$. A variance is the smallest mean squared distance from any point, so $\psi''(t) \le (b-a)^2/4$. Integrating twice from 0 gives $\psi(t) \le t^2(b-a)^2/8$, as claimed.

Now apply Chernoff to $S - E[S]$. With $V = \sum_i (b_i - a_i)^2$ the exponent is at most $-tc + t^2V/8$, which is smallest at $t = 4c/V$, where it equals $-2c^2/V$. Applying the result to $-S$ as well doubles the bound for a two-sided deviation. For the average of $n$ variables in $[0, 1]$ this reads

$$
P(|\bar X - \mu| \ge \varepsilon) \le 2e^{-2n\varepsilon^2}.
$$

## The coin, bounded four ways

Let $S$ be the number of heads in 100 fair tosses, so the mean is 50 and the variance $100 \cdot \tfrac14 = 25$. We bound $P(S \ge 75)$.

Markov gives $50/75 \approx 0.667$. Chebyshev gives $P(|S - 50| \ge 25) \le 25/625 = 0.04$; the distribution is symmetric, so each side has at most half of that, $0.02$. Hoeffding with $c = 25$ and $V = 100$ gives $e^{-12.5}$. Chernoff has $D = 0.75\ln 1.5 + 0.25\ln 0.5 \approx 0.1308$. The program also adds the exact terms.

```python
from math import comb, exp, log
D = 0.75 * log(1.5) + 0.25 * log(0.5)
print(f"Hoeffding {exp(-12.5):.2e}")
print(f"Chernoff  {exp(-100 * D):.2e}")
print(f"exact     {sum(comb(100, k) for k in range(75, 101)) / 2**100:.2e}")
```

```output
Hoeffding 3.73e-06
Chernoff  2.08e-06
exact     2.82e-07
```

Even the best bound is about seven times too large, but the exponential ones are within a factor of about 13 of the exact value, while Chebyshev misses by a factor of about 70,000.

![Bounds on the probability of at least k heads in 100 fair tosses, on a logarithmic scale. Markov hardly falls, Chebyshev (halved by symmetry) falls slowly, and Hoeffding and Chernoff follow the steep descent of the exact probability while staying above it.](../../../figures/probability-and-statistics/probability/coin-tail-bounds.svg)

## Choosing a sample size

Suppose we want to estimate an unknown proportion within $\varepsilon = 0.05$, with probability at least 95%. Solving $2e^{-2n\varepsilon^2} \le 0.05$ gives $n \ge \ln 40/(2\varepsilon^2) \approx 737.8$, so 738 independent observations are enough whatever the true proportion. Chebyshev, using the largest possible variance $1/4$, asks for $0.25/(0.05 \cdot 0.0025) = 2000$. Halving $\varepsilon$ multiplies both by four. The confidence costs far less with Hoeffding: the failure probability enters through its logarithm.

## Common mistakes

These are upper bounds, not estimates. A Chebyshev bound of 0.04 does not mean that the event has probability near 0.04. A bound can also exceed 1, as Chebyshev's does for $c < \sigma$, and then it says nothing.

Hoeffding needs independence and bounded terms. If one coin is tossed once and its result copied 100 times, the sum is 0 or 100 and exceeds 75 half the time. Chebyshev needs no independence, but the variance of the sum must then include the covariances.

Nor is a more elaborate bound better in every case. Hoeffding ignores the variance, so for variables that rarely move within a wide range, Chebyshev can win at moderate deviations.

## Where it leads

Applied to averages, Chebyshev's inequality proves the weak law of large numbers, the subject of the next page. The [central limit theorem](central-limit-theorem.md) describes the shape of typical fluctuations in the limit, whereas the bounds here hold for every finite $n$. That is why they are used to analyse randomised algorithms and to say how well a test set measures the error of a classifier.
