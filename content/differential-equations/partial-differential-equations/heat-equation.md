---
id: differential-equations/partial-differential-equations/heat-equation
title: Heat equation
summary: The parabolic equation for diffusion of temperature or concentration over time, with its Gaussian fundamental solution.
prerequisites: [differential-equations/partial-differential-equations/classification-of-pdes]
tags: [pde, parabolic, diffusion]
aliases: [equazione del calore]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The heat equation, also called the diffusion equation, describes how a quantity that is conserved and moves down its own gradient spreads out in time. It is the standard [parabolic equation](classification-of-pdes.md).

## The equation

For a temperature field $u(\vec x, t)$ in a homogeneous medium,

$$
\frac{\partial u}{\partial t} = D\,\nabla^2 u ,
$$

where $D = k/(\rho c_p)$ is the thermal diffusivity (thermal conductivity $k$, density $\rho$, specific heat $c_p$). The same form describes diffusion of particle concentration, with $D$ the diffusion coefficient. Dimensions: $[D] = [L]^2[T]^{-1}$, as the check $[D\,\partial_x^2] = [L]^2[T]^{-1}[L]^{-2} = [T]^{-1}$ confirms. It follows from Fourier's law $\vec q = -k\nabla u$ (heat flux) together with energy conservation.

## Fundamental solution

In one dimension, a unit amount of heat released at $x = 0$ at $t = 0$ spreads as a Gaussian,

$$
G(x,t) = \frac{1}{\sqrt{4\pi D t}}\exp\!\left(-\frac{x^2}{4Dt}\right), \qquad t > 0 .
$$

The total $\int G\,\dd x = 1$ is conserved, while the width, with standard deviation $\sigma = \sqrt{2Dt}$, grows as $\sqrt t$. A general initial profile $u_0(x)$ evolves as $u(x,t) = \int G(x - x', t)\,u_0(x')\,\dd x'$. For $t \to 0$, $G$ tends to a spike at the origin.

## Properties

- **Irreversibility**: replacing $t$ by $-t$ changes the equation, so the heat equation singles out a direction of time. Backward evolution is ill posed.
- **Smoothing**: even a rough initial profile becomes infinitely smooth for $t > 0$.
- **Maximum principle**: the maximum of $u$ on a bounded region over a time interval occurs at $t = 0$ or on the boundary.
- **Infinite signal speed**: $G > 0$ everywhere for any $t > 0$, an idealisation of the model.
- **Diffusion time**: over a length $\ell$ the time scale is $\ell^2/D$.
- **Steady state**: when $u_t = 0$ the equation reduces to the [Laplace equation](laplace-and-poisson-equations.md).

**Example.** For a material with $D = 1.0\times 10^{-4}\unit{m^2/s}$ (roughly that of a metal like copper), a localised heat pulse has $\sigma = \sqrt{2Dt}$. At $t = 100\unit{s}$, $\sigma = \sqrt{2\times 10^{-4}\times 100}\unit{m} = 0.141\unit{m}$. The diffusion time over $\ell = 1\unit{cm}$ is $\ell^2/D = 10^{-4}/10^{-4} = 1\unit{s}$, while over $1\unit{m}$ it is $10^4\unit{s}$, nearly three hours: time grows with the square of the distance.

**Use in physics.** Heat conduction, Brownian motion (the probability density of a random walker obeys it), and viscous momentum diffusion. Replacing $D$ by an imaginary number turns it into the free [Schrödinger equation](schrodinger-equation-as-a-pde.md).
