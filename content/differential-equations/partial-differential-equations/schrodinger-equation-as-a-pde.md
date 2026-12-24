---
id: differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde
title: Schrodinger equation as a PDE
summary: The Schrodinger equation viewed as a complex diffusion-like equation, with probability conservation, stationary states and wave-packet spreading.
prerequisites: [differential-equations/partial-differential-equations/heat-equation, differential-equations/partial-differential-equations/helmholtz-equation]
tags: [pde, quantum-mechanics, wave-function]
aliases: [equazione di Schrödinger come equazione alle derivate parziali, equazione di Schrödinger]
references:
  - title: "Wave packet"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Wave_packet"
    license: "CC-BY-SA-4.0"
    note: "Linear growth of the width of a free Gaussian packet at late times; order of magnitude for an electron of atomic size."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Put a drop of ink in water and it spreads until nothing is left but a uniform tint. Release an electron from a tiny trap and its wave function spreads too, but in a completely different way: it ripples as it goes, no information is lost, and the whole motion could be run backwards. Yet the two equations look almost the same. The **Schrödinger equation** is the [heat equation](heat-equation.md) with an imaginary diffusion coefficient, and that one factor $i$ turns decay into oscillation. This page looks at the equation as a partial differential equation: what the $i$ does, what is conserved, and how a free packet spreads.

## The equation

A particle of mass $m$, in $\mathrm{kg}$, moves in a real potential energy $V(\vec x)$, in $\mathrm J$. Its state is a complex function $\psi(\vec x,t)$, the **wave function**, and $|\psi|^2$ is the probability density of finding the particle at $\vec x$. It obeys

$$
i\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi + V\psi ,
$$

with $\hbar = 1.055\times10^{-34}\unit{J\,s}$. Dividing by $i\hbar$,

$$
\frac{\partial\psi}{\partial t} = \frac{i\hbar}{2m}\nabla^2\psi - \frac i\hbar V\psi .
$$

With $V = 0$ this is $\partial_t\psi = D\,\nabla^2\psi$ with $D = i\hbar/(2m)$. **Dimensional check:** $\hbar/m$ has units $\mathrm{J\,s/kg = m^2/s}$, as a diffusivity must.

The equation is linear, so solutions can be added. It is first order in time, so the initial $\psi(\vec x,0)$ alone determines the future. Counting highest derivatives as in the [classification of PDEs](classification-of-pdes.md) would put it with the parabolic equations, but that scheme is meant for real coefficients, and the behaviour here is not parabolic: no wavelength is damped. It is called a **dispersive** equation, for the reason that follows.

## Waves instead of decay

Try a plane wave $\psi = e^{i(kx - \omega t)}$ in one dimension, with $V = 0$; $k$ is the wave number, in $\mathrm{m^{-1}}$, and $\omega$ the angular frequency. The left side of the equation gives $\hbar\omega\,\psi$ and the right side $\hbar^2k^2\psi/(2m)$, so

$$
\omega = \frac{\hbar k^2}{2m}.
$$

The same mode in the heat equation evolves by the factor $e^{-Dk^2t}$, which shrinks. Here the factor is $e^{-i\hbar k^2t/(2m)}$, a pure phase of modulus $1$. Every mode keeps its size forever and only turns in the complex plane.

Since $\omega$ is not proportional to $k$, different wavelengths travel at different speeds. A packet built around $k_0$ moves at the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md)

$$
v_g = \frac{\dd\omega}{\dd k} = \frac{\hbar k_0}{m} = \frac{p}{m},
$$

with $p = \hbar k_0$ the momentum. This is the classical velocity, while the individual crests move at $\omega/k_0$, half as fast.

## Conservation of probability

Multiply the equation for $\partial_t\psi$ by $\psi^*$ and add the complex conjugate of the result:

$$
\psi^*\partial_t\psi + \psi\,\partial_t\psi^* = \frac{i\hbar}{2m}\left(\psi^*\nabla^2\psi - \psi\,\nabla^2\psi^*\right).
$$

The terms with $V$ cancel because $V$ is real. The left side is $\partial_t|\psi|^2$. On the right, the bracket equals $\nabla\cdot(\psi^*\nabla\psi - \psi\nabla\psi^*)$, because the products of two gradients cancel, and $\psi^*\nabla\psi - \psi\nabla\psi^* = 2i\,\mathrm{Im}(\psi^*\nabla\psi)$. So

$$
\frac{\partial|\psi|^2}{\partial t} + \nabla\cdot\vec j = 0, \qquad \vec j = \frac\hbar m\,\mathrm{Im}\!\left(\psi^*\nabla\psi\right).
$$

This is a continuity equation: probability moves with the current $\vec j$ and is never created or destroyed. Integrating over all space, with $\psi$ vanishing at infinity, $\int|\psi|^2\,\dd^3x$ is constant. For the plane wave, $\vec j$ is $|\psi|^2$ times $\hbar k/m$, density times velocity, as expected.

**Time reversal.** Take the complex conjugate of the equation and replace $t$ by $-t$: $\psi^*(\vec x,-t)$ satisfies the original equation. The film run backwards is also a solution, whereas the backward heat equation is ill posed.

## Stationary states

Since $V$ does not depend on time, [separation of variables](separation-of-variables.md) applies. Inserting $\psi = \phi(\vec x)\,f(t)$ and dividing by $\phi f$ gives $i\hbar f'/f$ equal to a function of $\vec x$ alone, so both are a constant $E$, an energy. Then $f = e^{-iEt/\hbar}$ and

$$
-\frac{\hbar^2}{2m}\nabla^2\phi + V\phi = E\phi .
$$

In such a state $|\psi|^2 = |\phi|^2$ does not change in time, hence the name. Where $V$ is constant the equation is the [Helmholtz equation](helmholtz-equation.md) with $k^2 = 2m(E - V)/\hbar^2$. If $E > V$ the solutions oscillate; if $E < V$, $k^2$ is negative and they are exponentials, the origin of tunnelling. When the particle is confined, only certain values of $E$ are allowed, and a general solution is a sum of stationary states, each turning at its own rate.

## Spreading of a free packet

Start from a Gaussian at rest, $\psi(x,0) \propto e^{-x^2/(4\sigma_0^2)}$, so that $|\psi|^2$ has standard deviation $\sigma_0$. As a Gaussian in its own right, $\psi$ has variance $2\sigma_0^2$. The heat equation keeps a Gaussian Gaussian and adds $2Dt$ to its variance. Setting $D = i\hbar/(2m)$, the variance of $\psi$ becomes

$$
2\sigma_0^2 + \frac{i\hbar t}{m} = 2\sigma_0^2\,(1 + i\tau), \qquad \tau = \frac{\hbar t}{2m\sigma_0^2},
$$

and therefore

$$
\psi(x,t) \propto \frac{1}{\sqrt{1 + i\tau}}\,\exp\!\left[-\frac{x^2}{4\sigma_0^2(1 + i\tau)}\right].
$$

(The algebra of the substitution is the same for complex $D$, and the result can be verified by differentiation.) Now take the squared modulus. Since the real part of $1/(1 + i\tau)$ is $1/(1 + \tau^2)$,

$$
|\psi|^2 \propto \exp\!\left[-\frac{x^2}{2\sigma_0^2(1 + \tau^2)}\right],
\qquad
\sigma(t) = \sigma_0\sqrt{1 + \left(\frac{\hbar t}{2m\sigma_0^2}\right)^2}.
$$

![Left: a free Gaussian packet at rest at the start and at the scaled time τ = 3. The real part of the wave function (solid) develops ripples inside a widening envelope (dashed), with the shortest wavelengths at the edges. Right: width against time. The Schrödinger packet (solid) ends up growing in proportion to time, along the dotted line; ordinary diffusion with D = ħ/2m (dashed) grows only as the square root of time.](../../../figures/differential-equations/partial-differential-equations/wave-packet-spreading.svg)

**Limits.** At $t = 0$, $\sigma = \sigma_0$. At late times $\sigma \approx \hbar t/(2m\sigma_0)$, linear in $t$, whereas diffusion goes as $\sqrt t$. The reason is simple. A packet of width $\sigma_0$ contains wave numbers with a spread $1/(2\sigma_0)$, hence velocities with a spread $\hbar/(2m\sigma_0)$, and each component runs freely at its own velocity. In the figure the fast, short waves are indeed at the edges. A tighter start means a faster spread, as the uncertainty principle requires.

**Worked example.** An electron ($m = 9.109\times10^{-31}\unit{kg}$) starts with $\sigma_0 = 10^{-10}\unit{m}$, the size of an atom. The rate is $\hbar/(2m\sigma_0^2) = 5.79\times10^{15}\unit{s^{-1}}$.

- At $t = 10^{-16}\unit{s}$, $\tau = 0.579$ and $\sigma = 1.16\,\sigma_0$.
- At $t = 10^{-15}\unit{s}$, $\tau = 5.79$ and $\sigma = 5.87\,\sigma_0$.
- The velocity spread is $5.79\times10^5\unit{m/s}$, so after one millisecond the width would be about $580\unit{m}$.

For a dust grain of $10^{-15}\unit{kg}$ localised within $10^{-7}\unit{m}$, $\tau$ reaches $1$ only after $1.9\times10^5\unit{s}$, about two days. Everyday objects, far heavier still, do not visibly spread.

## Common mistakes and limits

- **"The particle diffuses."** Diffusion loses information; this evolution can be undone. Spreading here is the free flight of many velocities at once.
- **"Spreading means decaying."** The peak drops because the width grows; the total probability stays $1$.
- **Taking $\psi$ to be real.** A real function has $\vec j = 0$ everywhere. The phase carries the motion.
- **Borrowing numerical schemes from the heat equation.** The simplest explicit [finite-difference](../../numerical-analysis/differential-equations/finite-difference-methods.md) step multiplies a mode by $1 - i\varepsilon$, with $\varepsilon$ real, whose modulus always exceeds $1$: it blows up for any time step. Schemes that preserve the total probability are used instead.
- **Range of validity.** The equation is non-relativistic, and in this form it describes one particle without spin.

## Connections

The page builds on the [heat equation](heat-equation.md) and the [Helmholtz equation](helmholtz-equation.md). The solution for a point source is the free [propagator](../greens-functions/propagators.md). For the harmonic oscillator the stationary equation leads to [Hermite polynomials](../special-functions/hermite-polynomials.md), and for the hydrogen atom to [spherical harmonics](../special-functions/spherical-harmonics.md) and [Laguerre polynomials](../special-functions/laguerre-polynomials.md). [Dirac notation](../../quantum-mechanics/postulates-and-formalism/dirac-notation.md) writes the same equation without choosing the position as the variable.
