---
id: probability-and-statistics/probability/law-of-large-numbers
title: Law of large numbers
summary: Averages of many independent observations settle on the expected value, in the weak and strong sense.
prerequisites: [probability-and-statistics/probability/concentration-inequalities]
tags: [probability, convergence, averages]
aliases: [legge dei grandi numeri, legge forte dei grandi numeri, LLN]
references:
  - title: "Dive into Deep Learning: Probability and Statistics"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_preliminaries/probability.md
    license: CC-BY-SA-4.0
    note: Checked the convergence of averages of repeated events, the rate of order one over root n and Chebyshev's inequality.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

One roll of a die tells you almost nothing about the die. The average of ten thousand rolls tells you a lot: if the die is fair, that average is very likely to be close to 3.5, the expected value. The law of large numbers is the theorem behind this. It says that the average of many independent observations of the same quantity approaches the expected value of that quantity.

The theorem connects two ideas that are defined separately. The expected value is a sum over possible outcomes weighted by probabilities, a property of the model. The average is computed from data. The law explains why the second can be used to measure the first, and so why polls, simulations and repeated measurements work.

## Two statements

Let $X_1, X_2, \dots$ be independent random variables with the same distribution and a finite mean $\mu$. Write the average of the first $n$ as

$$
\bar X_n = \frac{X_1 + X_2 + \dots + X_n}{n}.
$$

This is itself a random variable: repeat the whole experiment and you get another value. So "approaches $\mu$" needs a definition, and there are two natural ones.

The **weak law** says that for every tolerance $\varepsilon > 0$,

$$
P\big(|\bar X_n - \mu| \ge \varepsilon\big) \to 0 \quad \text{as } n \to \infty.
$$

This is called convergence in probability. It looks at one large $n$ at a time and says that a bad average at that $n$ is unlikely.

The **strong law** says that

$$
P\Big(\lim_{n\to\infty} \bar X_n = \mu\Big) = 1.
$$

This is almost sure convergence. It looks at one endless run of the experiment and says that, with probability 1, the sequence of averages from that run converges to $\mu$ in the ordinary sense: for each tolerance there is a time after which the average never leaves the band again.

Both hold under the assumptions above, a fact we state without proof in this generality. The proofs below add an assumption about higher moments, which makes them short.

## Proof of the weak law

Suppose the $X_i$ also have a finite variance $\sigma^2$. The mean of $\bar X_n$ is $\mu$ by linearity. For independent variables variances add, and a factor $1/n$ comes out squared, so

$$
\operatorname{Var}(\bar X_n) = \frac{1}{n^2}\cdot n\sigma^2 = \frac{\sigma^2}{n}.
$$

[Chebyshev's inequality](concentration-inequalities.md) applied to $\bar X_n$ gives

$$
P\big(|\bar X_n - \mu| \ge \varepsilon\big) \le \frac{\sigma^2}{n\varepsilon^2},
$$

which tends to 0. The mechanism is visible: high and low observations partly cancel, so the spread of the sum grows like $\sqrt n$ while the divisor grows like $n$. The proof used independence only to add the variances, so uncorrelated variables with a common mean and a common variance are enough.

## Proof of the strong law with a fourth moment

Suppose now that $E[X_i^4]$ is finite. Replace $X_i$ by $Y_i = X_i - \mu$, which has mean 0, and let $S_n = Y_1 + \dots + Y_n$. Expand $S_n^4$ into products of four factors. A product in which some index appears exactly once has mean zero, because by independence that factor contributes $E[Y_i] = 0$. What survives are the $n$ terms $Y_i^4$ and the products $Y_i^2Y_j^2$ with $i \ne j$. For each of the $n(n-1)/2$ pairs there are $\binom42 = 6$ ways to place the factors, so

$$
E[S_n^4] = n\,E[Y^4] + 3n(n-1)\,\sigma^4 \le Kn^2
$$

with $K = E[Y^4] + 3\sigma^4$. Dividing by $n^4$ gives $E[(S_n/n)^4] \le K/n^2$, and these bounds have a finite sum over $n$. For non-negative variables the expectation of an infinite sum equals the sum of the expectations, so

$$
E\!\left[\sum_{n=1}^\infty \left(\frac{S_n}{n}\right)^4\right] \le K\sum_{n=1}^\infty \frac{1}{n^2} < \infty .
$$

A non-negative variable with a finite mean is finite with probability 1. So, with probability 1, the series $\sum (S_n/n)^4$ converges. The terms of a convergent series tend to 0, hence $S_n/n \to 0$, which is $\bar X_n \to \mu$. Removing the fourth moment assumption takes a longer argument that cuts off large values.

## A worked example: rolling a die

A fair die has $\mu = 3.5$ and $E[X^2] = 91/6$, so $\sigma^2 = 91/6 - 49/4 = 35/12 \approx 2.917$. How many rolls make the average fall within $0.1$ of 3.5 with probability at least 95%?

Chebyshev requires $\sigma^2/(n \cdot 0.01) \le 0.05$, that is $n \ge 2.91667/0.0005 = 5833.3$, so 5834 rolls suffice. Hoeffding's inequality uses the range $6 - 1 = 5$ and requires $2e^{-2n(0.01)/25} \le 0.05$, so $n \ge 1250\ln 40 \approx 4611.1$, or 4612 rolls. Both are guarantees and hence cautious. The normal approximation from the [central limit theorem](central-limit-theorem.md) suggests about $1.96^2 \cdot 2.9167/0.01 \approx 1120$.

The figure follows three simulated sequences of rolls. The dashed curves are $3.5 \pm 2\sigma/\sqrt n$. At $n = 100$ the half-width is $0.34$ and at $n = 10\,000$ it is $0.034$: a hundred times more data buys one more decimal digit.

![Running averages of three simulated sequences of die rolls, with the number of rolls on a logarithmic scale. The averages wander widely at first and then settle on 3.5, staying mostly inside the dashed band of two standard deviations, whose width shrinks like one over the square root of n.](../../../figures/probability-and-statistics/probability/lln-die-averages.svg)

## Frequencies are averages

Let $A$ be an event and let $X_i$ be 1 if $A$ occurs in the $i$-th independent trial and 0 otherwise. Then $E[X_i] = P(A)$ and $\bar X_n$ is the fraction of trials in which $A$ occurred. The law says that this relative frequency converges to the probability. In an axiomatic treatment, the frequency interpretation of probability is thus a theorem and not a definition.

The same step justifies Monte Carlo integration. If $U_i$ are independent and uniform on $[0, 1]$, the average of $g(U_i)$ converges to $E[g(U)] = \int_0^1 g(u)\,\dd u$, provided that $\int_0^1 |g(u)|\,\dd u$ is finite.

## Why weak and strong differ

For averages of independent, identically distributed variables with finite mean both laws hold, but the two kinds of convergence are different. Take independent variables $Z_n$ with $Z_n = 1$ with probability $1/n$ and $Z_n = 0$ otherwise. Since $P(Z_n = 1) \to 0$, they converge to 0 in probability. Yet the probability that no 1 occurs from position $m$ to position $N$ is

$$
\prod_{n=m}^{N}\left(1 - \frac1n\right) = \frac{m-1}{m}\cdot\frac{m}{m+1}\cdots\frac{N-1}{N} = \frac{m-1}{N},
$$

which tends to 0 as $N$ grows. Whatever the starting point, another 1 comes later with probability 1, so the sequence almost surely does not converge. Failures become rare without ever stopping. The strong law rules this out for averages.

## Common mistakes

The law does not say that luck evens out. After five heads in a row a fair coin still shows heads with probability $1/2$. The early excess is not repaid; it is diluted, because it is divided by an ever larger $n$. In fact the gap between the numbers of heads and tails has standard deviation $\sqrt n$, which grows, while the gap divided by $n$ shrinks.

The mean must exist. For the Cauchy distribution, with density $1/\big(\pi(1 + x^2)\big)$, the integral of $|x|f(x)$ diverges, and the average of $n$ independent copies has the same distribution as a single one. Averaging gains nothing.

More data does not cure bias either. The average converges to the mean of what is actually sampled. A poll that reaches only people with a landline settles, very precisely, on the opinion of people with a landline.

## Where it leads

The law gives the limit but not the shape of the fluctuations around it. Magnified by $\sqrt n$, the difference $\bar X_n - \mu$ follows an approximately normal distribution when the variance is finite, which is the central limit theorem. For dependent observations there are analogous results: in an irreducible [Markov chain](../stochastic-processes/markov-chains.md) with finitely many states, the fraction of time spent in each state converges to its stationary probability.
