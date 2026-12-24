---
id: probability-and-statistics/stochastic-processes/stochastic-processes
title: Stochastic processes
summary: Families of random variables indexed by time, such as random walks and Brownian motion.
prerequisites: [probability-and-statistics/probability/central-limit-theorem]
tags: [probability, random-walk, brownian-motion]
aliases: [processi stocastici]
references:
  - title: "Brownian motion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Brownian_motion"
    license: "CC-BY-SA-4.0"
    note: "Einstein's 1905 model, the 1908-1909 experiments of Perrin and others, defining properties of the Wiener process."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Drop a speck of dust in water and look through a microscope: it jitters, never still, never repeating itself. No formula gives its position at noon tomorrow, yet the *statistics* of its motion are simple and reproducible. A **stochastic process** is the mathematical object for such things: a quantity that evolves in time under the influence of chance. The picture to keep in mind is a bundle of possible trajectories. One run of the experiment picks one trajectory from the bundle; probability theory describes the bundle. This page sets out the general language and then works through the two basic examples, the random walk and its continuous limit, Brownian motion.

## What a stochastic process is

A stochastic process is a family of [random variables](../probability/random-variables.md) $X(t)$, one for each value of a parameter $t$, usually time, all defined on the same probability space. It can be read in two ways:

- **Fix the time** $t$ and $X(t)$ is an ordinary random variable, with a mean and a variance.
- **Fix the outcome** of the experiment and $X(t)$ is an ordinary function of time, called a *realisation* or *sample path*.

Knowing the distribution of $X(t)$ at every single time is not enough, because it does not say how values at different times are linked. The process is described by the joint distributions of $X(t_1), \dots, X(t_k)$ for every finite choice of times. Two functions summarise much of this information: the mean $\mu(t) = \mathbb{E}[X(t)]$ and the **autocovariance**

$$
C(t, t') = \mathbb{E}\big[(X(t) - \mu(t))(X(t') - \mu(t'))\big],
$$

which measures how a fluctuation at one time is remembered at another. Three properties are worth naming. A process is *stationary* if all its joint distributions are unchanged by a shift in time. It has *independent increments* if its changes over non-overlapping time intervals are independent. It is *Markov* if, given the present, the future does not depend on the past; when time and states are discrete it is a [Markov chain](markov-chains.md).

## The random walk

A walker starts at $x = 0$ on a line and takes $N$ steps $\xi_1, \dots, \xi_N$. Each step is $+\ell$ or $-\ell$ with probability $1/2$, where $\ell$ is the step length in metres, and the steps are independent. The position is $x_N = \sum_{j=1}^N \xi_j$.

For one step, $\mathbb{E}[\xi_j] = \tfrac12\ell - \tfrac12\ell = 0$ and $\mathbb{E}[\xi_j^2] = \tfrac12\ell^2 + \tfrac12\ell^2 = \ell^2$. The mean position is therefore zero. For the mean square, expand the square of the sum:

$$
\mathbb{E}[x_N^2] = \sum_{j=1}^N \mathbb{E}[\xi_j^2] + \sum_{j \ne k}\mathbb{E}[\xi_j\xi_k] = N\ell^2 + 0 .
$$

The cross terms vanish because independence gives $\mathbb{E}[\xi_j\xi_k] = \mathbb{E}[\xi_j]\,\mathbb{E}[\xi_k] = 0$. So the root-mean-square (rms) displacement is

$$
x_\text{rms} = \sqrt{N}\,\ell .
$$

The walk spreads, but only as the square root of the number of steps, because most steps undo earlier ones. With $\ell = 1\unit{\mu m}$ and $N = 10^4$ the rms displacement is $100\unit{\mu m}$, while a straight march would cover $10^4\unit{\mu m}$.

The [central limit theorem](../probability/central-limit-theorem.md) adds the shape: for large $N$ the distribution of $x_N$ approaches a [Gaussian](../probability/gaussian-distribution.md) of variance $N\ell^2$. The figure shows both facts.

![Left: seven simulated random walks of 100 steps; most of the time they stay near or inside the dashed curves, which mark plus and minus the rms displacement $\sqrt{N}\,\ell$. Right: exact probabilities of each reachable position after 16 steps (circles) and 64 steps (squares), with the Gaussians of the same variance; four times as many steps make the distribution twice as wide.](../../../figures/probability-and-statistics/stochastic-processes/random-walk-spreading.svg)

**A check on the Gaussian.** After $N = 100$ steps, the exact binomial probability of being within one rms displacement, $|x| \le 10\ell$, is $0.729$. Only even positions are reachable, so the smooth curve should be integrated out to the midpoint between $10\ell$ and $12\ell$, that is over $|x| \le 11\ell$; this gives $0.729$ too.

## The continuum limit: diffusion

Suppose a step is taken every $\tau$ seconds, and let $p(x, t)$ be the probability density of finding the walker near $x$ at time $t$. To be at $x$ now, the walker was at $x - \ell$ or $x + \ell$ one step ago, each with probability $1/2$ of stepping the right way:

$$
p(x, t + \tau) = \tfrac12\,p(x - \ell, t) + \tfrac12\,p(x + \ell, t).
$$

Expand the left side to first order in $\tau$ and the right side to second order in $\ell$. The terms $\pm\ell\,\partial_x p$ cancel, and

$$
p + \tau\,\frac{\partial p}{\partial t} + \dots = p + \frac{\ell^2}{2}\frac{\partial^2 p}{\partial x^2} + \dots
$$

Divide by $\tau$ and let $\ell$ and $\tau$ go to zero with the **diffusion coefficient** $D = \ell^2/(2\tau)$, in $\mathrm{m^2/s}$, held fixed. The neglected terms vanish and leave the diffusion equation, the same as the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md):

$$
\frac{\partial p}{\partial t} = D\,\frac{\partial^2 p}{\partial x^2}, \qquad
p(x, t) = \frac{1}{\sqrt{4\pi Dt}}\exp\!\left(-\frac{x^2}{4Dt}\right),
$$

where the second formula is the solution that starts concentrated at $x = 0$. It is a Gaussian of variance $2Dt$, which agrees with the walk: $N\ell^2 = (t/\tau)\ell^2 = 2Dt$.

## Brownian motion

The limiting process is **Brownian motion**, or, when scaled so that its variance is exactly $t$, the *Wiener process*. It is defined by four properties: it starts at $0$; its increments over separate intervals are independent; the increment over a time $s$ is Gaussian with mean $0$ and variance $2Ds$; and its paths are continuous.

Its autocovariance follows from independent increments. For $t' > t$ write $x(t') = x(t) + [x(t') - x(t)]$; the bracket is independent of $x(t)$ and has mean zero, so $\mathbb{E}[x(t)\,x(t')] = \mathbb{E}[x(t)^2] = 2Dt$. In general it is $2D\min(t, t')$. This depends on both times and not just on their difference, so Brownian motion is not stationary, although its increments are.

The paths are continuous but, with probability one, nowhere differentiable. The scaling shows why: over a time $s$ the typical displacement is $\sqrt{2Ds}$, so the average speed $\sqrt{2D/s}$ grows without bound as $s \to 0$.

In three dimensions each coordinate diffuses independently, and the mean square distance is $\mathbb{E}[r^2] = 2Dt + 2Dt + 2Dt = 6Dt$.

## Worked example: a bead in water

For a sphere of radius $a$ in a fluid of viscosity $\eta$ at temperature $T$, the *Stokes–Einstein relation*, quoted here without proof, gives $D = k_BT/(6\pi\eta a)$, with $k_B = 1.381\times10^{-23}\unit{J/K}$. Take a bead with $a = 0.50\unit{\mu m}$ in water at $T = 298\unit{K}$, where $\eta = 0.89\times10^{-3}\unit{Pa\,s}$:

$$
D = \frac{1.381\times10^{-23}\times 298}{6\pi\times 0.89\times10^{-3}\times 0.50\times10^{-6}}\unit{m^2/s} = 4.9\times10^{-13}\unit{m^2/s}.
$$

The rms displacement along one axis, $\sqrt{2Dt}$, is then

- $0.99\unit{\mu m}$ after $1\unit{s}$, about one bead diameter;
- $7.7\unit{\mu m}$ after $1\unit{min}$;
- $59\unit{\mu m}$ after $1\unit{h}$.

Sixty times the waiting time buys only $\sqrt{60} \approx 7.7$ times the distance. Einstein analysed this motion in 1905, and experiments by Perrin and others in 1908 and 1909 confirmed his predictions. Since $k_B$ appears in $D$, watching beads through a microscope measures the scale of atoms.

**Dimensional check.** $k_BT$ is in joules and $\eta a$ in $\mathrm{Pa\,s\,m} = \mathrm{J\,s/m^2}$, so their ratio is in $\mathrm{m^2/s}$, as a diffusion coefficient must be.

## Common mistakes and limits

- **Reading "mean displacement zero" as "it does not move".** The mean of $x$ is zero by symmetry; the typical distance is the rms value.
- **Quoting a diffusion speed.** Displacement grows as $\sqrt{t}$, so distance over time depends on how long one waits.
- **Mixing up dimensions.** The factor is $2Dt$ for one coordinate, $4Dt$ in a plane and $6Dt$ in space.
- **Expecting a walk to "correct itself".** After a run to the right, the next step is still equally likely to go either way.
- **Pushing the model to very short times.** A real bead has mass and, below a momentum relaxation time, moves with a definite velocity. The infinite speed belongs to the idealised limit, not to nature.
- **Correlated or very long steps.** The result $x_\text{rms} \propto \sqrt{N}$ needs steps that are uncorrelated, or that lose their correlation quickly, and have finite variance. Otherwise the spreading can be faster or slower.

## Connections

The page builds on the [central limit theorem](../probability/central-limit-theorem.md). The next step is [Markov chains](markov-chains.md), where the chance of each move depends on the current state. The random walk is also the idea behind sampling by the [Metropolis algorithm](../../computational-physics/computational-methods/metropolis-algorithm.md), and the update rule used above to derive diffusion reappears as an algorithm in [finite difference methods](../../numerical-analysis/differential-equations/finite-difference-methods.md).
