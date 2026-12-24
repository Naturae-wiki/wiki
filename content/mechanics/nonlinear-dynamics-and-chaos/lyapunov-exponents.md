---
id: mechanics/nonlinear-dynamics-and-chaos/lyapunov-exponents
title: Lyapunov exponents
summary: Average exponential rates at which nearby trajectories separate or approach, whose largest value measures sensitivity to initial conditions and sets the horizon of predictability.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/phase-space]
tags: [chaos, dynamical-systems, stability]
aliases: [esponenti di Lyapunov]
references:
  - title: "Lyapunov exponent"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lyapunov_exponent"
    license: "CC-BY-SA-4.0"
    note: "Largest exponent and spectrum, sum rule, zero exponent along the flow, Lyapunov time, Gram-Schmidt computation (Benettin et al.)."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Release two leaves side by side on a smooth stream and they drift along together. Release them above a rapid and they soon part company. Lyapunov exponents put a number on this difference: they are **the average exponential rates at which neighbouring trajectories separate or approach**. If the largest rate is positive, a tiny error in the initial state is multiplied, on average, by a fixed factor in every unit of time, and prediction fails after a while however good the equations are. Eigenvalues describe this growth near a single [fixed point](fixed-points.md); Lyapunov exponents extend the idea to a trajectory that wanders over its whole [phase space](phase-space.md), stretching here and shrinking there.

## Definition

Let $\vec x(t)$ solve $\dot{\vec x} = \vec f(\vec x)$ in $N$ dimensions, and let $\vec x + \delta\vec x$ be a neighbour. Subtracting the two equations and keeping first-order terms,

$$
\frac{\dd}{\dd t}\delta\vec x = A\big(\vec x(t)\big)\,\delta\vec x, \qquad A_{ij} = \frac{\partial f_i}{\partial x_j} ,
$$

where the Jacobian matrix $A$ is evaluated along the moving trajectory. The **largest Lyapunov exponent** is

$$
\lambda_1 = \lim_{t\to\infty}\frac1t\ln\frac{|\delta\vec x(t)|}{|\delta\vec x(0)|}
$$

for a typical initial displacement. Its unit is an inverse time, $\unit{s^{-1}}$ if $t$ is in seconds, and $1/\lambda_1$ is called the **Lyapunov time**. The displacement here is infinitesimal: it obeys the linear equation for ever. Two real trajectories a finite distance apart cannot separate by more than the size of the attractor, and for them the exponential law holds only while they are close.

A small ball of initial states is deformed into an ellipsoid. The average growth rates of its $N$ axes form the **spectrum** $\lambda_1\ge\lambda_2\ge\dots\ge\lambda_N$. Oseledets' theorem, quoted without proof, guarantees that the limits exist and are the same for almost all starting points of an ergodic system.

## The formula for maps

For a one-dimensional map $x_{n+1} = g(x_n)$ the average can be written explicitly. A small deviation obeys $\delta x_{n+1} = g'(x_n)\,\delta x_n$. Applying this $n$ times,

$$
|\delta x_n| = |\delta x_0|\prod_{j=0}^{n-1}|g'(x_j)| .
$$

Taking the logarithm turns the product into a sum, and dividing by $n$ gives

$$
\lambda = \lim_{n\to\infty}\frac1n\sum_{j=0}^{n-1}\ln|g'(x_j)| .
$$

The exponent is the orbit average of the logarithm of the local stretching factor, and its unit is "per iteration". It is the *logarithm* that is averaged: stretching by $4$ and then by $\tfrac14$ changes nothing overall, and the average of $\ln4$ and $-\ln4$ is indeed zero, while the average of $4$ and $\tfrac14$ is not $1$.

## What the signs mean

- **Fixed point.** The exponents are the real parts of the eigenvalues of $A$; all are negative if it attracts.
- **Limit cycle.** One exponent is zero and, for a stable cycle, the others are negative. The zero belongs to displacements along the orbit, which are shifts in time and neither grow nor decay on average. The same holds for any bounded trajectory of a flow that does not end at a fixed point.
- **Chaos.** The motion is bounded and $\lambda_1 > 0$.

Two rules serve as checks. The sum of all the exponents is the long-time average of $\nabla\cdot\vec f$, since both measure the growth rate of phase-space volume: it is zero for a Hamiltonian system and negative for a dissipative one with an attractor. In a Hamiltonian system the exponents also come in pairs $\pm\lambda$.

A chaotic flow therefore needs three dimensions at least: one positive exponent to stretch, one zero along the flow, and one negative to keep the motion bounded.

## The horizon of prediction

Suppose the initial state is known to within $\delta_0$, and a forecast is useless once the error reaches a tolerance $\Delta$. Setting $\delta_0e^{\lambda_1t_\text{p}} = \Delta$ and solving for the time,

$$
t_\text{p}\approx\frac{1}{\lambda_1}\ln\frac{\Delta}{\delta_0} .
$$

The logarithm is the bad news. A measurement a thousand times better does not extend the forecast a thousandfold; it adds only $\ln1000/\lambda_1 = 6.9/\lambda_1$.

![Left: distance between two trajectories of the Lorenz system started $10^{-6}$ apart, on a logarithmic scale. It grows unevenly, on average parallel to the dashed line, which grows as $e^{0.906t}$, passes the tolerance $\Delta = 1$ and levels off at the size of the attractor. Right: the exponent of the logistic map against $r$. It is zero at each period doubling, negative on stable cycles and positive in chaos, with the sharp drop of the period-3 window; the deep dip near 3.24 really goes to minus infinity.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/lyapunov-separation-and-spectrum.svg)

## Worked example: the Lorenz system

The [Lorenz system](lorenz-system.md) $\dot x = \sigma(y - x)$, $\dot y = x(\rho - z) - y$, $\dot z = xy - \beta z$ with $\sigma = 10$, $\rho = 28$, $\beta = 8/3$ has, from numerical computation, the spectrum $(0.906,\ 0,\ -14.572)$ in its dimensionless time.

**Check with the volume rule.** The divergence is $-\sigma - 1 - \beta = -13.667$ at every point. The exponents add up to $0.906 + 0 - 14.572 = -13.666$, in agreement to rounding.

**Horizon.** With $\delta_0 = 10^{-6}$ and $\Delta = 1$, $t_\text{p}\approx13.8/0.906 = 15.2$. The Lyapunov time is $1/0.906 = 1.10$. Halving $\delta_0$ adds just $0.69/0.906 = 0.77$. Improving it to $10^{-9}$ adds $7.6$.

**Test.** Integrating pairs of trajectories from $60$ different points of the attractor, the distance first reached $1$ after $14.4$ time units on average, but anywhere between $9.4$ and $18.6$. Starting them $10^{-9}$ apart raised the average to $22.0$, an increase of $7.6$, as predicted. The formula describes the average well; single forecasts last longer or shorter, because the stretching varies along the orbit.

## Worked example: the logistic map

For $x_{n+1} = rx_n(1 - x_n)$ the stretching factor is $r(1 - 2x)$. At $r = 2.5$ the orbit settles at $x^* = 0.6$, where the factor is $-0.5$, so $\lambda = \ln0.5 = -0.693$: errors halve at each step. At $r = 3.2$ there is a stable 2-cycle whose slopes multiply to $0.16$, so $\lambda = \tfrac12\ln0.16 = -0.916$. At $r = 4$ a change of variable turns the [logistic map](logistic-map.md) into one that stretches every distance by $2$, so $\lambda = \ln2 = 0.693$. Averaging $\ln|4 - 8x_n|$ over $10^6$ iterations gives $0.6931$. One bit of information about the initial state is lost per step.

**Limiting case.** If the orbit passes through $x = \tfrac12$, where the slope is zero, the logarithm diverges and $\lambda = -\infty$. This happens on the 2-cycle at $r = 1 + \sqrt5 = 3.236$, the deep dip in the figure.

## Computing exponents in practice

Following two nearby trajectories fails after a while, since their distance saturates. Instead one integrates the linear equation for $\delta\vec x$ along with the trajectory, rescales $\delta\vec x$ to unit length at regular intervals, and adds up the logarithms of the scale factors. For the full spectrum one carries $N$ displacement vectors and re-orthonormalises them by the Gram–Schmidt procedure. Without this step they would all turn towards the direction of fastest growth. This is the method of Benettin and co-workers.

## Common mistakes and connections

- **Taking exponential separation for chaos.** Near a saddle, or for $\dot x = x$, trajectories separate exponentially but run away. Chaos also requires that the motion stay bounded.
- **Taking a finite run for the limit.** Convergence is slow, and a small positive value from a short run proves little.
- **Reading $\lambda_1$ as a constant rate.** It is a long-time average; the local rate is often much larger, or negative.
- **Mixing units.** Exponents of maps are per iteration, those of flows per unit time.

Lyapunov exponents build on the idea of [phase space](phase-space.md) and generalise the eigenvalues at [fixed points](fixed-points.md). They distinguish [strange attractors](strange-attractors.md) from regular ones and give an estimate of their dimension, and they measure the strength of [Hamiltonian chaos](hamiltonian-chaos.md).
