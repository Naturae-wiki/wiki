---
id: differential-equations/greens-functions/retarded-and-advanced-greens-functions
title: "Retarded and advanced Green's functions"
summary: "The causal and anticausal solutions to the wave equation with a point source."
prerequisites: [differential-equations/greens-functions/propagators, differential-equations/partial-differential-equations/wave-equation]
tags: [green-functions, wave-equation, causality, electrodynamics]
aliases: [funzioni di Green ritardate e avanzate]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The wave equation with a source has more than one Green's function, because the homogeneous equation has non-trivial solutions that can always be added. Two choices are singled out by their time structure: the retarded one, where effects follow causes, and the advanced one, where they precede them.

## Definition in three dimensions

Let $c$ be the wave speed. We look for functions $G(\vec r,t)$ that solve

$$
\left(\frac{1}{c^2}\frac{\partial^2}{\partial t^2}-\nabla^2\right)G(\vec r,t)=\delta^3(\vec r)\,\delta(t).
$$

The retarded Green's function is the solution that vanishes for $t<0$; the advanced one vanishes for $t>0$. In three dimensions they are

$$
G_\text{ret}(\vec r,t)=\frac{\delta(t-r/c)}{4\pi r},\qquad
G_\text{adv}(\vec r,t)=\frac{\delta(t+r/c)}{4\pi r},
$$

with $r=|\vec r|$. A flash at the origin at $t=0$ is therefore felt at distance $r$ only at $t=r/c$, as a shell expanding at speed $c$, with amplitude falling as $1/r$. Dimensional check: $\delta(t)$ has dimensions $[T]^{-1}$, so $G$ has $[T]^{-1}[L]^{-1}$, which matches $\delta^3(\vec r)\delta(t)$ divided by $[L]^{-2}$ from the operator.

## Solving the inhomogeneous wave equation

For a source $s(\vec r,t)$ in $\big(c^{-2}\partial_t^2-\nabla^2\big)\phi=s$, the retarded solution is

$$
\phi(\vec r,t)=\int \frac{s(\vec r',\,t-|\vec r-\vec r'|/c)}{4\pi\,|\vec r-\vec r'|}\,\dd^3r' .
$$

The source is evaluated at the retarded time $t_r=t-|\vec r-\vec r'|/c$. This is the formula for the Lorenz-gauge scalar potential of a time-dependent charge density, with $s=\rho/\varepsilon_0$, and similarly for each component of the vector potential. The advanced solution uses $t+|\vec r-\vec r'|/c$ and is normally discarded as unphysical, though it is useful in time-reversed formulations such as the Wheeler-Feynman theory.

**Numerical example.** For a source $3\unit{km}$ from the observer, the delay is $r/c=3000\unit{m}/(3\times10^{8}\unit{m/s})=10^{-5}\unit{s}=10\unit{\mu s}$. A point source of unit strength produces an amplitude factor $1/(4\pi r)=2.65\times10^{-5}\unit{m^{-1}}$ at that distance.

## Frequency domain and relation to propagators

For a source with time dependence $e^{-i\omega t}$ the equation becomes the Helmholtz equation, and the retarded Green's function is $e^{ikr}/(4\pi r)$ with $k=\omega/c$ (outgoing waves). The advanced one is $e^{-ikr}/(4\pi r)$. Equivalently, the retarded function is obtained by giving $\omega$ a small positive imaginary part, $\omega\to\omega+i0^+$, so that the Fourier integral over $\omega$ vanishes for $t<0$. The difference $G_\text{ret}-G_\text{adv}$ solves the homogeneous equation. In one and two spatial dimensions the retarded function has a tail inside the light cone (it does not vanish for $r<ct$), unlike the sharp shell in three dimensions.
