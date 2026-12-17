---
id: mechanics/gravitation-and-central-forces/two-body-problem
title: Two-body problem
summary: "Two particles interacting through a central force reduce to a free center of mass plus one effective particle of reduced mass moving in the same force field."
prerequisites: [mechanics/gravitation-and-central-forces/central-forces, mechanics/newtonian-dynamics/center-of-mass-frame]
tags: [central-force, reduced-mass, two-body]
aliases: [problema dei due corpi]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A planet does not orbit a fixed Sun: both bodies move around their common center of mass. The two-body problem with a force that depends only on the separation can nonetheless be solved exactly, by reducing it to a one-body problem.

## Separating the motion

Let two particles of masses $m_1$ and $m_2$ at positions $\vec r_1$ and $\vec r_2$ exert on each other forces $\pm\vec F(\vec r)$, depending only on the relative position $\vec r = \vec r_2 - \vec r_1$. Define the [center of mass](../newtonian-dynamics/center-of-mass.md) $\vec R = (m_1\vec r_1 + m_2\vec r_2)/M$, with $M = m_1 + m_2$. There is no external force, so

$$
M\ddot{\vec R} = 0
$$

and $\vec R$ moves uniformly: in the frame of the center of mass it stays at the origin. For the relative coordinate, $m_1\ddot{\vec r}_1 = -\vec F$ and $m_2\ddot{\vec r}_2 = \vec F$, where $\vec F$ is the force on particle 2. Dividing and subtracting gives $\ddot{\vec r} = \vec F\,(1/m_1 + 1/m_2)$, that is

$$
\mu\,\ddot{\vec r} = \vec F(\vec r), \qquad \mu = \frac{m_1 m_2}{m_1 + m_2}
$$

where $\mu$ is the **reduced mass**. The relative motion is that of a single particle of mass $\mu$ in the force field of a fixed center. The individual positions are recovered with

$$
\vec r_1 = \vec R - \frac{m_2}{M}\,\vec r, \qquad \vec r_2 = \vec R + \frac{m_1}{M}\,\vec r
$$

so the lighter body moves on the larger orbit.

## Limits and examples

If $m_2 \ll m_1$, then $\mu \to m_2$ and $\vec R \to \vec r_1$: the heavy body is practically fixed. For equal masses, $\mu = m/2$. In general $\mu < \min(m_1, m_2)$.

**Example (hydrogen atom).** With $m_e$ the electron mass and $m_p = 1836.15\,m_e$ the proton mass, $\mu = m_e/(1 + m_e/m_p) \approx 0.99946\,m_e$. The correction of $0.054\%$ shifts the spectral lines of hydrogen compared with those of an infinitely heavy nucleus, and is large enough to allow the identification of deuterium by its slightly displaced lines.

## Conservation laws

Because $\vec F$ is central, $\vec F = F(r)\,\vers r$, the angular momentum of the relative motion $\vec L = \mu\,\vec r\times\dot{\vec r}$ is constant: $\dot{\vec L} = \mu\,\vec r\times\ddot{\vec r} = \vec r\times\vec F = 0$. The motion therefore takes place in the plane perpendicular to $\vec L$, which brings the problem to two coordinates $(r, \varphi)$ in polar form. If $U(r)$ is the potential energy, the energy of the relative motion

$$
E = \tfrac12\mu\,\dot r^2 + \tfrac12\mu\,r^2\dot\varphi^2 + U(r)
$$

is constant too. With two conserved quantities, $E$ and $L$, the problem is reduced to the one-dimensional radial equation of the [effective potential](effective-potential.md). For gravity, $\vec F = -G m_1 m_2\,\vers r/r^2$ and the constant $k = G m_1 m_2$ appears in $\mu\ddot{\vec r} = -k\,\vers r/r^2$. The Kepler period law then reads $T^2 = 4\pi^2 a^3/[G(m_1 + m_2)]$.
