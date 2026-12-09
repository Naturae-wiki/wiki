---
id: mechanics/nonlinear-dynamics-and-chaos/lorenz-system
title: "Lorenz system"
summary: "The three-variable model of convection whose butterfly-shaped attractor started the study of chaos."
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/strange-attractors]
tags: [chaos, strange-attractors, dynamical-systems]
aliases: [sistema di Lorenz, attrattore di Lorenz]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In 1963 the meteorologist Edward Lorenz studied a drastically simplified model of convection in a fluid heated from below. Its three equations have a chaotic solution that wanders forever on a butterfly-shaped **strange attractor**, and made sensitive dependence on initial conditions famous.

## The equations

$$
\dot x = \sigma(y - x), \qquad \dot y = x(\rho - z) - y, \qquad \dot z = xy - \beta z
$$

$x$ is proportional to the intensity of the convective motion, $y$ and $z$ to temperature differences. Lorenz's parameters are $\sigma = 10$, $\beta = 8/3$, $\rho = 28$; $\rho$ is proportional to the heating (the Rayleigh number).

## Fixed points and stability

- The origin (no convection) is stable for $\rho < 1$.
- At $\rho = 1$ a pitchfork [bifurcation](bifurcations.md) creates two fixed points $C_\pm = (\pm\sqrt{\beta(\rho - 1)}, \pm\sqrt{\beta(\rho - 1)}, \rho - 1)$: steady convection rolls turning one way or the other.
- These lose stability at $\rho_\text{H} = \sigma(\sigma + \beta + 3)/(\sigma - \beta - 1) \approx 24.74$. Beyond it, for $\rho = 28$, no fixed point or periodic orbit is stable.

## The attractor

The system is dissipative: phase-space volumes shrink at the constant rate $\nabla\cdot\vec f = -(\sigma + 1 + \beta) \approx -13.7$. Trajectories therefore converge to a set of zero volume, yet they never settle down. The result is the Lorenz attractor: the trajectory spirals around $C_+$, then jumps unpredictably to spiral around $C_-$, and back, with an irregular sequence of loops. Its fractal dimension is about $2.06$.

![The Lorenz attractor for $\sigma = 10$, $\beta = 8/3$, $\rho = 28$: the trajectory alternates irregularly between two lobes.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/lorenz-attractor.svg)

## Sensitive dependence

Two trajectories starting a tiny distance $\delta_0$ apart separate on average as $\delta_0e^{\lambda t}$, with largest [Lyapunov exponent](lyapunov-exponents.md) $\lambda \approx 0.91$. An initial error of $10^{-6}$ grows to the size of the attractor in about $15$ time units. Lorenz discovered this by restarting a computation from numbers rounded to three decimals and finding a completely different result: the origin of the "butterfly effect" and of the practical limit, about two weeks, on weather forecasts.

## Meaning

The Lorenz system showed that deterministic equations with only three variables can produce motion that is effectively unpredictable over long times, and that this is generic, not an artefact. It became, together with the [logistic map](logistic-map.md), the prototype of dissipative chaos.
