---
id: probability-and-statistics/stochastic-processes/stochastic-processes
title: Stochastic processes
summary: Families of random variables indexed by time, such as random walks and Brownian motion.
prerequisites: [probability-and-statistics/probability/central-limit-theorem]
tags: [probability, random-walk, brownian-motion]
aliases: [processi stocastici]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A stochastic process is a family of random variables $X(t)$ labelled by a parameter, usually time. Instead of a single random number, one has a random trajectory. Specifying the process means giving the joint probabilities of $X$ at any collection of times.

## The random walk

In the one-dimensional random walk a particle starts at $x = 0$ and takes $N$ independent steps $\xi_j = \pm \ell$, each sign with probability $1/2$, so $x_N = \sum_{j=1}^{N} \xi_j$. Each step has $\mathbb{E}[\xi] = 0$ and $\operatorname{Var}(\xi) = \ell^2$. Because the steps are independent,

$$
\mathbb{E}[x_N] = 0, \qquad \mathbb{E}[x_N^2] = N\ell^2
$$

The root-mean-square displacement grows as $\sqrt{N}\,\ell$, not as $N\ell$. By the [central limit theorem](../probability/central-limit-theorem.md), for large $N$ the position is approximately Gaussian with variance $N\ell^2$.

**Example.** Steps of $\ell = 1\unit{\mu m}$ and $N = 10^4$ steps give an rms displacement of $\sqrt{10^4}\times 1\unit{\mu m} = 100\unit{\mu m}$, a hundred times a single step but a hundred times less than the $10^4\unit{\mu m}$ of a straight path.

## Brownian motion and diffusion

If steps occur every $\tau$ seconds, then $N = t/\tau$ and $\mathbb{E}[x^2] = (\ell^2/\tau)\,t$. Taking $\ell, \tau \to 0$ with $\ell^2/(2\tau) = D$ fixed gives the continuum limit, Brownian motion, with

$$
\mathbb{E}[x(t)^2] = 2Dt
$$

in one dimension, where $D$ is the diffusion coefficient with dimensions $[L]^2[T]^{-1}$ and SI unit $\mathrm{m^2/s}$ (the formula is dimensionally consistent). The probability density of the position obeys the diffusion equation and is the Gaussian

$$
p(x, t) = \frac{1}{\sqrt{4\pi D t}}\, \exp\!\left(-\frac{x^2}{4Dt}\right)
$$

In three dimensions $\mathbb{E}[\vec r^{\,2}] = 6Dt$. Brownian paths are continuous but nowhere differentiable, so a velocity cannot be defined in the usual sense.

**Example.** A small molecule in water has $D \approx 10^{-9}\unit{m^2/s}$. After $t = 10\unit{s}$ the one-dimensional rms displacement is $\sqrt{2 \cdot 10^{-9} \cdot 10}\unit{m} = \sqrt{2\times 10^{-8}}\unit{m} \approx 1.4\times 10^{-4}\unit{m}$, about $0.14\unit{mm}$. Waiting four times as long only doubles the spread.

## General properties

A process has independent increments if $X(t_2) - X(t_1)$ is independent of the past before $t_1$; the random walk and Brownian motion do. A process is stationary if its statistics are unchanged by a shift in time. The autocorrelation function $\mathbb{E}[X(t)X(t')]$ summarises how strongly values at two times are related. A [Markov chain](markov-chains.md) is a process where the future depends on the present state only.

## Use in physics

Stochastic processes model diffusion, thermal noise in circuits, polymer conformations, the Langevin equation for a particle in a fluid, and stock-like fluctuations. Einstein's 1905 analysis of $\mathbb{E}[x^2] = 2Dt$ provided evidence for the reality of atoms.
