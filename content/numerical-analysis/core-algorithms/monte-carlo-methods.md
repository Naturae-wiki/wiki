---
id: numerical-analysis/core-algorithms/monte-carlo-methods
title: Monte Carlo methods
summary: Estimating integrals and averages with random sampling, including importance sampling.
prerequisites: [probability-and-statistics/probability/central-limit-theorem]
tags: [numerical-methods, monte-carlo, sampling]
aliases: [metodi Monte Carlo, metodo Monte Carlo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Monte Carlo methods estimate an average or integral by drawing random samples and averaging a function of them. The rate at which their error falls with the number of samples does not depend on the dimension of the problem, which makes them the method of choice when grids become impossible.

## Basic estimator

To compute $I = \int_V f(\vec x)\,\dd^d x$ over a region of volume $V$, draw $N$ independent points $\vec x_i$ uniformly in $V$ and form

$$
I \approx \hat I_N = \frac{V}{N}\sum_{i=1}^{N} f(\vec x_i)
$$

This is unbiased. Its variance is $V^2\sigma_f^2/N$, where $\sigma_f^2$ is the variance of $f$ over the region. By the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md), $\hat I_N$ is approximately Gaussian, and the statistical error is

$$
\Delta I \approx \frac{V\sigma_f}{\sqrt N}
$$

estimated from the sample variance. The $N^{-1/2}$ scaling holds in any dimension: ten times more accuracy costs a hundred times more samples. A grid rule such as Simpson's has error $N^{-4/d}$, which is worse than Monte Carlo for $d > 8$.

**Example.** Estimate $\pi$ by throwing points uniformly in the unit square and scoring $4$ when $x^2 + y^2 < 1$ and $0$ otherwise. The mean is $4 \cdot \pi/4 = \pi$, and the variance is $16\,p(1-p)$ with $p = \pi/4$, namely $2.70$, so $\sigma = 1.64$. With $N = 10^6$ the expected error is $1.64/\sqrt{10^6} \approx 0.0016$: the third decimal place is uncertain. With $10^8$ samples the error is $0.00016$, and it is the fourth that is uncertain.

## Importance sampling

Uniform sampling wastes effort where $f$ is small. Instead sample from a density $q(\vec x)$ that is large where $|f|$ is large, and reweight:

$$
I = \int \frac{f(\vec x)}{q(\vec x)}\,q(\vec x)\,\dd^d x \approx \frac1N\sum_{i=1}^{N}\frac{f(\vec x_i)}{q(\vec x_i)}, \qquad \vec x_i \sim q
$$

The variance is that of $f/q$. In the ideal limit $q \propto |f|$ (with $f > 0$, $q = f/I$) the ratio $f/q = I$ is constant and the variance vanishes, though that requires already knowing $I$. In practice $q$ is a cheap approximation to $f$, with two conditions: $q$ must not vanish where $f$ does not, or that region is never sampled and the estimate is biased; and $q$ must not fall off much faster than $|f|$, or heavy-tailed weights can make the variance infinite.

## Averages in statistical physics

In statistical mechanics one needs $\langle A\rangle = \sum_s A(s)\,e^{-E(s)/k_BT}/Z$ over an astronomically large space of configurations $s$, with partition function $Z$. Direct sampling would almost never hit configurations of low energy. The Metropolis algorithm builds a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) whose stationary distribution is the Boltzmann weight: propose a change $s \to s'$, with the reverse proposal equally likely, and accept it with probability $\min\!\left(1, e^{-(E' - E)/k_BT}\right)$. Averaging $A$ over the visited states estimates $\langle A\rangle$. Successive samples are correlated, so the effective number of independent samples is $N/(2\tau)$, where $\tau$ is the autocorrelation time in steps.

**Dimensional check.** In $e^{-\Delta E/k_BT}$ the exponent is dimensionless; in the estimator the factor $V/N$ times $f$ has the dimension of $f\,V$, as the integral does.

## Random numbers

Computers supply pseudo-random numbers, deterministic sequences that pass statistical tests. Their quality limits results, and reproducibility requires fixing the seed. Samples from other distributions follow from uniform ones, for example by inverting the cumulative distribution function.

## Use in physics

Monte Carlo is used for lattice gauge theory, Ising and spin models, radiation transport and detector simulation in particle physics, and many-body quantum systems.
