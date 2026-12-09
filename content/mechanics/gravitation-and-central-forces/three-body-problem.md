---
id: mechanics/gravitation-and-central-forces/three-body-problem
title: Three-body problem and Lagrange points
summary: "The motion of three gravitating bodies is generally not solvable in closed form, but in the circular restricted problem five equilibrium points, the Lagrange points, exist."
prerequisites: [mechanics/gravitation-and-central-forces/two-body-problem]
tags: [gravitation, three-body, lagrange-points]
aliases: [problema dei tre corpi]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The [two-body problem](two-body-problem.md) is exactly solvable; adding a third body changes everything. The equations of three bodies $m_i$ with positions $\vec r_i$, $m_i\ddot{\vec r}_i = \sum_{j\neq i} G m_i m_j(\vec r_j - \vec r_i)/|\vec r_j - \vec r_i|^3$, have an 18-dimensional phase space but only ten classical integrals of motion (energy, total momentum, center of mass motion, angular momentum). Poincaré showed around 1890 that there is no further analytic integral, and the general motion can be chaotic.

## Special exact solutions

Particular solutions do exist. Euler (1767) found three bodies on a rotating straight line, and Lagrange (1772) found three bodies at the vertices of an equilateral triangle that rotates rigidly about the center of mass, for any masses. In the Lagrange solution each side has the same length $d$ and the angular velocity is $\omega = \sqrt{G(m_1 + m_2 + m_3)/d^3}$. These are the first examples of **periodic** three-body orbits.

## The circular restricted problem

Take two massive bodies $M_1$ and $M_2$ ($M_1 > M_2$) on circular orbits about their center of mass at angular velocity $\omega$, with separation $d$, so that $\omega^2 = G(M_1 + M_2)/d^3$. A third body of negligible mass moves in their field without influencing them. In the **rotating frame** that follows the two masses (a [non-inertial frame](../kinematics/non-inertial-frames.md)), both masses are at rest and the third body feels gravity plus the centrifugal and Coriolis forces. The Coriolis force does no work, so the Jacobi constant, built from the effective potential

$$
U_\text{eff}(\vec r) = -\frac{G M_1}{r_1} - \frac{G M_2}{r_2} - \tfrac12\omega^2 \rho^2
$$

(per unit mass of the test body), together with the kinetic energy in the rotating frame, is conserved. Here $r_1, r_2$ are the distances from $M_1, M_2$ and $\rho$ is the distance from the rotation axis through the center of mass.

## Lagrange points

The test body is in equilibrium in the rotating frame at the five points where $\nabla U_\text{eff} = 0$:

- **L1, L2, L3** lie on the line through the two masses (between them, beyond the smaller, beyond the larger). They are saddle points of $U_\text{eff}$, hence unstable, though orbits around them (halo orbits) are used for spacecraft with small corrections.
- **L4, L5** form equilateral triangles with $M_1$ and $M_2$, $60^\circ$ ahead of and behind $M_2$. They are maxima of $U_\text{eff}$, yet the Coriolis force stabilises them when $M_1/M_2 > (25 + \sqrt{621})/2 \approx 24.96$ (Routh's criterion). Trojan asteroids occupy L4 and L5 of the Sun-Jupiter system.

**Example (Sun-Earth L1).** For $M_2 \ll M_1$, the L1 and L2 points lie at a distance $d\,(M_2/3M_1)^{1/3}$ from the smaller body. With $M_2/M_1 = 3.003\times10^{-6}$ and $d = 1.496\times10^{8}\unit{km}$, the distance is $1.496\times10^8\cdot(1.001\times10^{-6})^{1/3} \approx 1.5\times10^6\unit{km}$, about 1% of the Earth-Sun distance. Solar observatories sit near the Sun-Earth L1 and telescopes near L2.

As $M_2 \to 0$ the distance tends to zero: L1 and L2 sit ever closer to the small body.
