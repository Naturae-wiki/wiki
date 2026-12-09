---
id: probability-and-statistics/probability/binomial-and-poisson-distributions
title: Binomial and Poisson distributions
summary: Discrete distributions for counting successes in repeated trials and for rare independent events.
prerequisites: [probability-and-statistics/probability/random-variables]
tags: [probability, discrete-distributions, counting]
aliases: [distribuzione binomiale e di Poisson, distribuzione binomiale, distribuzione di Poisson]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many physical measurements are counts: photons arriving at a detector, spins pointing up, decays in a second. Two discrete distributions cover most of these cases, and the second is a limit of the first. Both are random variables in the sense of the page on [random variables](random-variables.md).

## Binomial distribution

Perform $n$ independent trials, each succeeding with probability $p$ and failing with probability $q = 1-p$. The number of successes $K$ has the binomial distribution

$$
P(K = k) = \binom{n}{k} p^k q^{\,n-k}, \qquad k = 0, 1, \dots, n
$$

The binomial coefficient $\binom{n}{k} = n!/(k!\,(n-k)!)$ counts the orderings of the successes. Since $K$ is a sum of $n$ independent indicator variables, each with mean $p$ and variance $pq$, its mean and variance are

$$
\mathbb{E}[K] = np, \qquad \operatorname{Var}(K) = npq
$$

**Example.** For $n = 10$ fair coin tosses ($p = 1/2$) the probability of exactly three heads is $\binom{10}{3}/2^{10} = 120/1024 \approx 0.117$. The mean is $5$ and the variance $2.5$.

## Poisson distribution

Now let $n \to \infty$ and $p \to 0$ with the product $\lambda = np$ held fixed: many opportunities, each very unlikely. The binomial law tends to the Poisson distribution

$$
P(K = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad k = 0, 1, 2, \dots
$$

Here $\lambda > 0$ is the expected number of events. Because $\operatorname{Var}(K) = npq \to \lambda$ when $q \to 1$, the Poisson distribution has

$$
\mathbb{E}[K] = \lambda, \qquad \operatorname{Var}(K) = \lambda
$$

so the typical relative fluctuation of a count is $\sqrt{\lambda}/\lambda = 1/\sqrt{\lambda}$. A count of $10^4$ events is therefore known to about $1\%$.

## Worked example: decay counting

A source produces on average $\lambda = 2$ counts in a one-second window, with events independent. The probability of seeing no count is $P(0) = e^{-2} \approx 0.135$, and the probability of at least one is $1 - e^{-2} \approx 0.865$.

Check against the binomial law: divide the second into $n = 1000$ slots with $p = 0.002$ each, so $np = 2$. Then $P(0) = 0.998^{1000} \approx 0.1351$, matching $e^{-2} = 0.1353$ to three digits. The agreement improves as $n$ grows.

**Limiting case.** When $\lambda$ is large, the Poisson probabilities form a bell shape centred on $\lambda$ with width $\sqrt{\lambda}$, which approaches the [Gaussian distribution](gaussian-distribution.md). The Poisson parameter $\lambda$ is dimensionless; if events occur at a rate $r$ per unit time, then $\lambda = r\,t$ for a window of duration $t$.

## Use in physics

Photon counting, radioactive decay and shot noise are Poisson processes. The binomial law describes the number of spins up in a paramagnet of $n$ independent spins, a starting point for deriving the entropy in statistical mechanics.
