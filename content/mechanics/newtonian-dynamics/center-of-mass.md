---
id: mechanics/newtonian-dynamics/center-of-mass
title: Center of mass
summary: The mass-weighted average position of a system, which moves as if all the mass and all external forces were concentrated there.
prerequisites: [mechanics/newtonian-dynamics/systems-of-particles]
tags: [dynamics, many-body, center-of-mass]
aliases: [centro di massa, baricentro]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Throw a spanner across a room. It tumbles, and every point of it seems to follow a complicated path, except one, which traces the same smooth parabola as a small stone. That point is the **center of mass**: the average position of the matter in the body, with each part counted in proportion to its mass. It is where the whole mass can be imagined to sit when we care about the overall motion and not about the tumbling. This page defines it, shows how to compute it, and proves that it moves as a single particle.

## Definition

For particles of masses $m_i$, in $\mathrm{kg}$, at positions $\vec r_i$, in $\mathrm{m}$, with total mass $M = \sum_im_i$, the center of mass is at

$$
\vec R = \frac1M\sum_im_i\,\vec r_i .
$$

It is a mass-weighted mean, so it has the dimensions of a length. For a continuous body of density $\rho(\vec r)$, in $\mathrm{kg/m^3}$, the sum becomes an integral over the volume:

$$
\vec R = \frac1M\int\vec r\,\rho\,\dd V, \qquad M = \int\rho\,\dd V .
$$

The point does not depend on the origin. If the origin is moved by $\vec a$, every position becomes $\vec r_i - \vec a$, and the formula gives $\frac1M\sum_im_i(\vec r_i - \vec a) = \vec R - \vec a$, which is the same physical point described from the new origin.

For two bodies a distance $d$ apart, put the origin on the first: the center of mass lies at $m_2d/(m_1 + m_2)$ from it, on the line joining them. For equal masses that is the midpoint; for $m_2 \to 0$ it tends to the position of $m_1$.

## How to find it

**By symmetry.** If a uniform body has a plane of symmetry, the center of mass lies in it, since each element on one side is balanced by its mirror image. A uniform sphere, box or ring has it at the geometric center, which for the ring is empty space.

**By parts.** Split a system into parts $A$ and $B$ with masses $M_A$, $M_B$ and centers of mass $\vec R_A$, $\vec R_B$. The sum over all particles is the sum over $A$, which equals $M_A\vec R_A$, plus the sum over $B$, so

$$
\vec R = \frac{M_A\vec R_A + M_B\vec R_B}{M_A + M_B} .
$$

Each part can be replaced by a particle at its own center of mass. A hole counts as a part with negative mass.

*Example.* A uniform square plate of side $20\unit{cm}$ has a $10\unit{cm}$ square cut from its upper right corner. In units of the removed mass, the full plate has mass $4$ with center at $x = 10\unit{cm}$, and the hole has mass $-1$ with center at $x = 15\unit{cm}$. So $X = (4\times10 - 15)/3 = 8.33\unit{cm}$, and $Y$ is the same by symmetry. As a check, the three remaining squares have centers at $x = 5$, $15$ and $5\unit{cm}$, with mean $25/3 = 8.33\unit{cm}$.

**By integration.** A thin rod of length $L$ along $x$ has mass per unit length $\lambda(x) = \lambda_0x/L$, growing from zero at one end. Then

$$
M = \int_0^L\frac{\lambda_0x}{L}\,\dd x = \frac{\lambda_0L}{2}, \qquad X = \frac1M\int_0^Lx\,\frac{\lambda_0x}{L}\,\dd x = \frac{2}{\lambda_0L}\cdot\frac{\lambda_0L^2}{3} = \frac{2L}{3} ,
$$

nearer the denser end, as it should be.

## How it moves

Let the masses be constant and differentiate $M\vec R = \sum_im_i\vec r_i$ with respect to time:

$$
M\vec V = \sum_im_i\vec v_i = \vec P .
$$

The total [momentum](momentum.md) is the total mass times the velocity $\vec V = \dd\vec R/\dd t$ of the center of mass. Differentiate again. For a [system of particles](systems-of-particles.md) the internal forces cancel in pairs, so $\dd\vec P/\dd t$ equals the net external force $\vec F^\text{ext}$, and

$$
M\,\frac{\dd^2\vec R}{\dd t^2} = \vec F^\text{ext} .
$$

**The center of mass moves like a particle of mass $M$ on which all the external forces act**, wherever on the body they are really applied and whatever the internal forces do.

For a body in uniform gravity the external force is $\sum_im_i\vec g = M\vec g$. Therefore $\dd^2\vec R/\dd t^2 = \vec g$: the center of mass follows the parabola of a [projectile](../kinematics/projectile-motion.md), provided air resistance is negligible. The figure shows this for a tumbling dumbbell.

![A dumbbell with a 2 kg end (large discs, dashed path) and a 1 kg end (small discs, dotted path), thrown spinning from left to right and drawn at equal time steps. Both ends follow wavy paths, while the center of mass (open circles, solid line), one third of the way along the rod from the heavy end, follows a parabola.](../../../figures/mechanics/newtonian-dynamics/tumbling-dumbbell.svg)

If a projectile bursts in flight, the burst is internal, and the center of mass of the fragments continues along the original parabola until the first piece hits something.

## Worked example: walking in a boat

A $70\unit{kg}$ person stands at one end of a $130\unit{kg}$ boat at rest on still water and walks $3.0\unit{m}$ along it, towards the shore. How far does the person advance relative to the shore?

Neglect the resistance of the water. Then there is no horizontal external force, the center of mass started at rest, and so it stays where it is. Let the boat move back by $d$. The person advances $3.0 - d$ relative to the shore, and the mass-weighted displacements must cancel:

$$
70\,(3.0 - d) - 130\,d = 0 \quad\Rightarrow\quad d = \frac{70\times3.0}{200} = 1.05\unit{m} .
$$

The person gains only $1.95\unit{m}$. The answer does not depend on how fast they walk. Two limits confirm it: for a very heavy boat $d \to 0$, as on solid ground; for a very light one $d \to 3.0\unit{m}$, and the person walks without getting anywhere.

**Earth and Moon.** The Moon has $0.01215$ of the total mass of the pair, and the mean separation is $3.844\times10^5\unit{km}$. The center of mass is $0.01215\times3.844\times10^5 = 4670\unit{km}$ from the Earth's center, inside the Earth, whose radius is $6371\unit{km}$. Both bodies circle that point once a month, while the point itself orbits the Sun.

## Common mistakes and limits

- **"It must be inside the body."** For a ring, a boomerang or a high jumper arched over the bar, it can lie outside.
- **"Half the mass is on each side."** The rod above is a counterexample: only $(2/3)^2 = 44\,\%$ of its mass is on the light side of $2L/3$. Distance counts as well as mass.
- **"Forces act at the center of mass."** The *motion of* $\vec R$ is as if they did. Where a force is applied still decides the rotation, through its [torque](../angular-momentum/torque.md).
- **Confusing it with the center of gravity.** The two points coincide in a uniform field, but not in general; see [center of gravity](../angular-momentum/center-of-gravity.md).
- **Expecting it to describe everything.** The kinetic energy is $\tfrac12MV^2$ *plus* the energy of the motion relative to the center of mass, as [Koenig's theorems](../angular-momentum/koenigs-theorems.md) show.

## Connections

This page builds on [systems of particles](systems-of-particles.md). Observing from the center of mass itself gives the [center-of-mass frame](center-of-mass-frame.md), where the total momentum is zero and [collisions](collisions.md) become simple. The same separation of overall and relative motion solves the [two-body problem](../gravitation-and-central-forces/two-body-problem.md) and, with rotation added, describes [rigid bodies](../rigid-body/rigid-body-kinematics.md).
