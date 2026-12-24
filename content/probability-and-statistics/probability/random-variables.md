---
id: probability-and-statistics/probability/random-variables
title: Random variables
summary: Quantities with probabilistic outcomes, described by distribution functions, expectation and variance.
prerequisites: [probability-and-statistics/probability/probability-axioms]
tags: [probability, expectation, variance]
aliases: [variabili aleatorie, variabili casuali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A random variable $X$ is a numerical quantity whose value is fixed by the outcome of a random experiment: the number shown by a die, the energy of a particle drawn from a thermal ensemble, the reading of a noisy instrument. Using the [probability axioms](probability-axioms.md), one describes $X$ by how likely its values are.

## Distribution functions

The cumulative distribution function (CDF) is

$$
F(x) = P(X \le x)
$$

It is non-decreasing, tends to $0$ as $x \to -\infty$ and to $1$ as $x \to +\infty$. A discrete variable takes values $x_i$ with probabilities $p_i = P(X = x_i)$, where $\sum_i p_i = 1$. A continuous variable has a probability density $f(x) = \dd F/\dd x$, so that

$$
P(a \le X \le b) = \int_a^b f(x)\,\dd x, \qquad \int_{-\infty}^{\infty} f(x)\,\dd x = 1
$$

The density is not a probability: $f(x)\,\dd x$ is. If $X$ carries a unit, $f$ carries its inverse.

## Expectation

The expectation (mean) of $X$ is the probability-weighted average of its values:

$$
\mathbb{E}[X] = \sum_i x_i\,p_i \quad\text{(discrete)}, \qquad \mathbb{E}[X] = \int_{-\infty}^{\infty} x\,f(x)\,\dd x \quad\text{(continuous)}
$$

For any function $g$, $\mathbb{E}[g(X)]$ is the same sum or integral with $x$ replaced by $g(x)$. Expectation is linear: $\mathbb{E}[aX + bY] = a\,\mathbb{E}[X] + b\,\mathbb{E}[Y]$ for constants $a, b$, even when $X$ and $Y$ are dependent.

## Variance and standard deviation

The variance measures the spread around the mean:

$$
\operatorname{Var}(X) = \mathbb{E}\big[(X - \mu)^2\big] = \mathbb{E}[X^2] - \mu^2, \qquad \mu = \mathbb{E}[X]
$$

The standard deviation is $\sigma = \sqrt{\operatorname{Var}(X)}$ and has the same dimensions as $X$. Two scaling rules follow from linearity: $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, and for independent $X$ and $Y$, $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.

**Example (fair die).** The faces $1,\dots,6$ each have $p_i = 1/6$. The mean is $\mu = 21/6 = 3.5$. Also $\mathbb{E}[X^2] = 91/6 \approx 15.167$, hence

$$
\operatorname{Var}(X) = \frac{91}{6} - 3.5^2 = \frac{35}{12} \approx 2.917, \qquad \sigma \approx 1.708
$$

The figure shows this distribution. On the left are the six equal probabilities, with the mean $\mu = 3.5$ (which is not a value the die can show) and the interval from $\mu - \sigma$ to $\mu + \sigma$. On the right is the CDF $F(x)$ of the first section: for a discrete variable it is a staircase that jumps by $p_i = 1/6$ at each value $x_i$ and is flat in between, and the filled dot marks the value of $F$ at the jump.

![Distribution of a fair die. Left: the probabilities of the six faces, with the mean $\mu = 3.5$ and the interval $\mu \pm \sigma$. Right: the cumulative distribution function, a staircase with jumps of $1/6$.](../../../figures/probability-and-statistics/probability/fair-die-distribution.svg)

**Dimensional check.** If $X$ is a length in metres, $\mu$ and $\sigma$ are in metres and $\operatorname{Var}(X)$ in $\mathrm{m^2}$, consistent with the definition. If $X$ is constant, $\operatorname{Var}(X) = 0$, the limiting case of no randomness.

## Use in physics

Observables in quantum mechanics are random variables whose expectation values are computed exactly as above, and thermodynamic quantities are expectations over a Boltzmann distribution. The variance quantifies fluctuations, for example the uncertainty of a measurement or the spread of energy in a canonical ensemble.
