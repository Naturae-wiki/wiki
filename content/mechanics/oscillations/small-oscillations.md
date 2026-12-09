---
id: mechanics/oscillations/small-oscillations
title: Small oscillations
summary: Motion near a stable equilibrium, approximated by a harmonic oscillator through expansion of the potential.
prerequisites: [mechanics/work-and-energy/stability-of-equilibrium, mechanics/lagrangian-mechanics/lagranges-equations]
tags: [oscillations, equilibrium, potential]
aliases: [piccole oscillazioni]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Almost any system near a stable equilibrium oscillates harmonically for small enough displacements. The reason is that, close to an equilibrium point, a smooth potential energy looks like a parabola.

## Expansion of the potential

Consider a particle of mass $m$ moving along $x$ in a potential $V(x)$. An equilibrium point $x_0$ is where the force vanishes, $V'(x_0) = 0$. Expanding in a Taylor series about it, with displacement $q = x - x_0$,

$$
V(x_0 + q) = V(x_0) + \tfrac12 V''(x_0)\,q^2 + \tfrac16 V'''(x_0)\,q^3 + \cdots
$$

The constant $V(x_0)$ does not affect the force and the linear term vanishes by the equilibrium condition. Keeping only the quadratic term, the equation of motion $m\ddot q = -\dd V/\dd q$ becomes

$$
m\ddot q = -V''(x_0)\,q \quad\Longrightarrow\quad \omega = \sqrt{\frac{V''(x_0)}{m}} ,
$$

which is the [harmonic oscillator](harmonic-oscillator.md) with effective stiffness $k_\text{eff} = V''(x_0)$. If $V''(x_0)>0$ the equilibrium is stable and the motion is oscillatory; if $V''(x_0)<0$ the solutions grow exponentially (unstable equilibrium); if $V''(x_0)=0$ the quadratic approximation is not enough and the next terms decide.

## Validity

The approximation is good when the cubic term is small compared with the quadratic one over the range of motion, roughly $|V'''|\,A\ll |V''|$ where $A$ is the amplitude. Corrections then shift the frequency by an amount proportional to $A^2$ (see [anharmonic oscillations](anharmonic-oscillations.md)). For the simple pendulum, $V = -mgL\cos\theta$ gives $V''=mgL$ at $\theta=0$ and the effective inertia is $mL^2$, so $\omega=\sqrt{g/L}$; at $\theta=\pi$ the second derivative is $-mgL$, so the inverted position is unstable.

## Example: molecular vibration

Two atoms interact through the Lennard-Jones potential $V(r) = \varepsilon\left[(r_0/r)^{12} - 2(r_0/r)^6\right]$. The minimum is at $r=r_0$, where $V=-\varepsilon$ and

$$
V''(r_0) = \varepsilon\left(\frac{156}{r_0^2} - \frac{84}{r_0^2}\right) = \frac{72\,\varepsilon}{r_0^2} .
$$

For relative motion the mass is the reduced mass $\mu = m_1m_2/(m_1+m_2)$, so the vibrational frequency is $\omega = \sqrt{72\varepsilon/(\mu r_0^2)}$. Taking argon-like values $\varepsilon = 1.65\times10^{-21}\unit{J}$, $r_0 = 3.82\times10^{-10}\unit{m}$ and $\mu = 3.32\times10^{-26}\unit{kg}$ (half the mass of an argon atom),

$$
\omega = \sqrt{\frac{72(1.65\times10^{-21})}{(3.32\times10^{-26})(3.82\times10^{-10})^2}} \approx 4.95\times10^{12}\unit{rad/s},
$$

so $f\approx 0.79\unit{THz}$ and $T\approx1.3\unit{ps}$, a typical vibrational timescale of weakly bound pairs. Dimensional check: $V''$ has dimension of energy per length squared, i.e. force per length, and $V''/m$ has dimension $[T]^{-2}$.

## Several coordinates

For a system with coordinates $q_1,\dots,q_n$ near equilibrium the same expansion gives a potential $\tfrac12\sum K_{ij}q_iq_j$ and a kinetic energy $\tfrac12\sum M_{ij}\dot q_i\dot q_j$ with constant matrices. This leads to [coupled oscillators](coupled-oscillators.md) and their [normal modes](normal-modes.md).
