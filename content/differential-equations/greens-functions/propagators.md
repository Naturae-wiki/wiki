---
id: differential-equations/greens-functions/propagators
title: "Propagators"
summary: "Green's functions of time-dependent equations, giving evolution of a state from one point to another."
prerequisites: [differential-equations/greens-functions/greens-functions-for-differential-operators, analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [green-functions, propagator, diffusion, quantum-mechanics]
aliases: [propagatori]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A propagator is a [Green's function](greens-functions-for-differential-operators.md) of an evolution equation. It tells how a state concentrated at one point and time spreads to other points at later times, and it turns the initial data of the problem into its full solution.

## Definition

Consider an equation first order in time, $\partial_t u = \mathcal{A}\,u$, where $\mathcal{A}$ is a linear operator in space. The propagator $K(x,t;x',t')$, for $t>t'$, is the solution that starts as a point source at $(x',t')$:

$$
K(x,t';x',t') = \delta(x-x') .
$$

Then the state at any later time is built from the earlier one by superposition:

$$
u(x,t) = \int K(x,t;x',t')\,u(x',t')\,\dd x' .
$$

Because evolving from $t'$ to $t''$ and then to $t$ is the same as evolving directly, $K$ satisfies the composition rule $K(x,t;x',t')=\int K(x,t;x'',t'')\,K(x'',t'';x',t')\,\dd x''$.

## Diffusion

For the one-dimensional diffusion equation $\partial_t u = D\,\partial_x^2 u$, with diffusion coefficient $D$ (dimensions $[L]^2[T]^{-1}$), a spatial [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) turns the equation into $\partial_t\tilde u=-Dk^2\tilde u$. Solving and transforming back gives the Gaussian

$$
K(x,t;x',t') = \frac{1}{\sqrt{4\pi D\,(t-t')}}\;\exp\!\left[-\frac{(x-x')^2}{4D\,(t-t')}\right],\qquad t>t'.
$$

Its integral over $x$ is $1$ (conservation of the diffusing quantity), and as $t\to t'$ it tends to $\delta(x-x')$. The dimensions of $K$ are $1/[L]$, correct for a density per unit length.

**Numerical example.** With $D=2\unit{cm^2/s}$ and a point release at $x'=0$, $t'=0$, after $t=0.5\unit{s}$ the width parameter is $\sqrt{2Dt}=\sqrt{2}\unit{cm}\approx1.41\unit{cm}$ and the peak value is $K(0,0.5;0,0)=1/\sqrt{4\pi\cdot 2\cdot 0.5}\unit{cm^{-1}}=0.282\unit{cm^{-1}}$.

## Quantum mechanics

For the free Schrödinger equation $i\hbar\,\partial_t\psi=-(\hbar^2/2m)\,\partial_x^2\psi$, the same method gives

$$
K(x,t;x',0)=\sqrt{\frac{m}{2\pi i\hbar t}}\;\exp\!\left[\frac{i m (x-x')^2}{2\hbar t}\right],
$$

which is the diffusion propagator with $D\to i\hbar/2m$. Here $K$ is the amplitude to go from $x'$ to $x$ in time $t$, and $|\psi|^2$ gives the probability density. Unlike diffusion, the modulus of $K$ does not decay, and the wave packet spreads without damping.

## Limiting cases and uses

For $t\to\infty$ the diffusion propagator flattens, and its peak decays as $t^{-1/2}$. In more spatial dimensions the Gaussian becomes a product of one-dimensional factors, with prefactor $(4\pi D t)^{-d/2}$. Propagators also appear in the path integral and in perturbative quantum field theory, where they are the building blocks of interaction diagrams. For equations second order in time, such as the wave equation, causality selects the [retarded](retarded-and-advanced-greens-functions.md) propagator.
