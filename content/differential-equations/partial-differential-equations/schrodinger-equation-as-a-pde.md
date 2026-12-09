---
id: differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde
title: Schrodinger equation as a PDE
summary: The Schrodinger equation viewed as a complex diffusion-like equation, with probability conservation, stationary states and wave-packet spreading.
prerequisites: [differential-equations/partial-differential-equations/heat-equation, differential-equations/partial-differential-equations/helmholtz-equation]
tags: [pde, quantum-mechanics, wave-function]
aliases: [equazione di Schrödinger come equazione alle derivate parziali, equazione di Schrödinger]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

For a particle of mass $m$ in a potential $V(\vec x)$, the wave function $\psi(\vec x, t)$ obeys the time-dependent Schrödinger equation. Seen as a PDE it is a first-order-in-time equation closely related to the [heat equation](heat-equation.md), but with an imaginary coefficient that turns decay into oscillation.

## The equation

$$
i\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi + V\psi ,
$$

with $\hbar$ the reduced Planck constant. Rewriting it as $\psi_t = \frac{i\hbar}{2m}\nabla^2\psi - \frac{i}{\hbar}V\psi$, the free case ($V = 0$) is the heat equation with the real diffusivity $D$ replaced by the imaginary number $i\hbar/(2m)$. Dimension check: $[\hbar/m] = [L]^2[T]^{-1}$, as for $D$.

The equation is linear, so solutions superpose. It is neither elliptic, parabolic nor hyperbolic in the strict sense, because of the factor $i$; it is dispersive, meaning waves of different wave number travel at different speeds.

## Probability conservation and stationary states

Multiplying the equation by $\psi^*$ and subtracting the complex conjugate gives the continuity equation

$$
\frac{\partial |\psi|^2}{\partial t} + \nabla\cdot\vec j = 0,\qquad \vec j = \frac{\hbar}{m}\,\mathrm{Im}\!\left(\psi^*\nabla\psi\right),
$$

so $\int|\psi|^2\,\dd^3x$ is constant. Unlike diffusion, nothing is lost: the evolution is unitary and reversible.

If $V$ does not depend on time, we may try $\psi = \phi(\vec x)\,e^{-iEt/\hbar}$, which gives the time-independent equation

$$
-\frac{\hbar^2}{2m}\nabla^2\phi + V\phi = E\phi .
$$

In regions where $V$ is constant this is a [Helmholtz equation](helmholtz-equation.md) with $k^2 = 2m(E - V)/\hbar^2$.

## Free wave-packet spreading

An initial Gaussian $\psi(x,0) \propto e^{-x^2/(4\sigma_0^2)}$ (so $|\psi|^2$ has standard deviation $\sigma_0$) evolves into a Gaussian whose width grows as

$$
\sigma(t) = \sigma_0\sqrt{1 + \left(\frac{\hbar t}{2m\sigma_0^2}\right)^2 } .
$$

For $t \to 0$ this gives $\sigma_0$. For large $t$ it grows linearly, $\sigma \approx \hbar t/(2m\sigma_0)$, unlike the $\sqrt t$ spreading of diffusion.

**Example.** An electron ($m = 9.109\times 10^{-31}\unit{kg}$) starts with $\sigma_0 = 10^{-10}\unit{m}$, about an atomic radius. The rate $\hbar/(2m\sigma_0^2) = 1.0546\times10^{-34}/(2\times 9.109\times 10^{-31}\times 10^{-20}) = 5.79\times 10^{15}\unit{s^{-1}}$. At $t = 10^{-16}\unit{s}$ the argument is $0.579$, so $\sigma = 1.155\,\sigma_0$. At $t = 10^{-15}\unit{s}$ it is $5.79$ and $\sigma = 5.87\,\sigma_0$: the packet spreads substantially in a femtosecond.

**Use in physics.** All of non-relativistic quantum mechanics rests on this equation. Techniques from PDE theory, such as [separation of variables](separation-of-variables.md) and eigenfunction expansions, solve it for the harmonic oscillator and hydrogen atom.
