---
id: mechanics/newtonian-dynamics/elastic-collisions
title: "Elastic collisions"
summary: "Collisions that conserve kinetic energy, solved in one and two dimensions."
prerequisites: [mechanics/newtonian-dynamics/collisions, mechanics/work-and-energy/kinetic-energy]
tags: [dynamics, momentum, collisions, energy]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 8.3 \"Elastic and Inelastic Collisions\": one- and two-dimensional elastic collisions."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The center of mass frame of reference\"."
aliases: [urti elastici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A billiard ball strikes another head-on and stops dead, while the second rolls away with the first one's speed. A tennis ball hits a wall and comes back as fast as it arrived. In both cases, ideally, no kinetic energy is lost: a collision is **elastic** if the total kinetic energy of the bodies is the same after as before. The picture to keep in mind is a perfect spring between the bodies, which stores energy while they approach and gives all of it back as they separate. The result is a simple rule: **the bodies move apart exactly as fast as they came together**. This page derives that rule, uses it to find the final velocities, and extends it to a plane.

## Head-on collisions

Two bodies of masses $m_1$, $m_2$, in $\mathrm{kg}$, move along a line with velocities $v_1$, $v_2$ before and $v_1'$, $v_2'$ after, in $\mathrm{m/s}$, with signs. [Momentum](conservation-of-momentum.md) and kinetic energy are both conserved:

$$
m_1v_1 + m_2v_2 = m_1v_1' + m_2v_2', \qquad \tfrac12m_1v_1^2 + \tfrac12m_2v_2^2 = \tfrac12m_1v_1'^2 + \tfrac12m_2v_2'^2 .
$$

Put the terms of each body on its own side and factor the squares in the second equation:

$$
m_1(v_1 - v_1') = m_2(v_2' - v_2), \qquad m_1(v_1 - v_1')(v_1 + v_1') = m_2(v_2' - v_2)(v_2' + v_2) .
$$

One solution is $v_1' = v_1$, $v_2' = v_2$: the bodies missed each other. For a real collision $v_1' \neq v_1$, and the second equation can be divided by the first, which leaves $v_1 + v_1' = v_2 + v_2'$, or

$$
v_1 - v_2 = -(v_1' - v_2') .
$$

**The relative velocity reverses.** To find the velocities, write $v_2' = v_1 - v_2 + v_1'$, insert it in the momentum equation and collect the terms in $v_1'$; the same steps with the labels exchanged give $v_2'$:

$$
v_1' = \frac{(m_1 - m_2)\,v_1 + 2m_2v_2}{m_1 + m_2}, \qquad v_2' = \frac{(m_2 - m_1)\,v_2 + 2m_1v_1}{m_1 + m_2} .
$$

**Example.** A $2\unit{kg}$ cart at $+3\unit{m/s}$ meets a $1\unit{kg}$ cart at $-3\unit{m/s}$. Then $v_1' = (1\times3 - 2\times1\times3)/3 = -1\unit{m/s}$ and $v_2' = (1\times3 + 2\times2\times3)/3 = +5\unit{m/s}$. Momentum: $6 - 3 = 3$ before and $-2 + 5 = 3\unit{kg\,m/s}$ after. Kinetic energy: $9 + 4.5 = 13.5\unit{J}$ before and $1 + 12.5 = 13.5\unit{J}$ after. The relative velocity goes from $+6$ to $-6\unit{m/s}$.

## Target at rest

With $v_2 = 0$ the formulas become

$$
v_1' = \frac{m_1 - m_2}{m_1 + m_2}\,v_1, \qquad v_2' = \frac{2m_1}{m_1 + m_2}\,v_1 .
$$

The figure shows both as functions of the mass ratio. Three cases are worth remembering:

- **Equal masses.** $v_1' = 0$ and $v_2' = v_1$: the projectile stops and the target takes over its velocity.
- **Light on heavy** ($m_1 \ll m_2$). $v_1' \to -v_1$ and $v_2' \to 0$: a ball bouncing off a wall.
- **Heavy on light** ($m_1 \gg m_2$). $v_1' \to v_1$ and $v_2' \to 2v_1$: the target flies off at twice the projectile's speed, but no faster.

![Velocities after a one-dimensional elastic collision with a target at rest, as functions of the mass ratio $m_2/m_1$: the projectile stops when the masses are equal and bounces back from a heavier target.](../../../figures/mechanics/newtonian-dynamics/elastic-collision-velocities.svg)

## Energy passed to the target

The fraction of the projectile's kinetic energy handed to a target at rest is

$$
\frac{\tfrac12m_2v_2'^2}{\tfrac12m_1v_1^2} = \frac{m_2}{m_1}\left(\frac{2m_1}{m_1 + m_2}\right)^2 = \frac{4m_1m_2}{(m_1 + m_2)^2} .
$$

It is a pure number, unchanged if the two masses are exchanged, and it reaches its maximum of $1$ when $m_1 = m_2$. Very unequal masses exchange energy poorly, whichever is the heavier.

This decides how fast neutrons are slowed down in a nuclear reactor. A neutron has a mass of about $1$ atomic mass unit. In a head-on elastic collision it gives up

| Target nucleus | Mass (atomic mass units) | Largest fraction transferred |
|---|---|---|
| hydrogen-1 | $1$ | $1.00$ |
| deuterium | $2$ | $0.89$ |
| carbon-12 | $12$ | $0.28$ |
| uranium-238 | $238$ | $0.017$ |

Light nuclei, in water or graphite, therefore make good moderators, and heavy ones do not. Most real encounters are not head-on and transfer less than these values.

## Two dimensions: a circle of outcomes

If the target is at rest and the hit is off-center, the bodies leave in different directions. The outcome is easiest to find by following the [center of mass](center-of-mass-frame.md), which moves at the constant velocity $\vec V = m_1\vec v_1/(m_1 + m_2)$. Relative to it, the projectile approaches with speed

$$
|\vec v_1 - \vec V| = \frac{m_2}{m_1 + m_2}\,v_1 .
$$

In that frame the two momenta are always opposite, so the target's speed is $m_1/m_2$ times the projectile's, and the kinetic energy depends on the projectile's speed alone. Since the energy is the same after the collision, so is that speed; only its direction changes. In the laboratory, therefore, $\vec v_1'$ is $\vec V$ plus a vector of fixed length in any direction: **its tip lies on a circle with center $\vec V$ and radius $m_2v_1/(m_1 + m_2)$**.

![Final velocity of the projectile in a plane elastic collision with a target at rest. Its tip lies on the dashed circle centered on the velocity V of the center of mass. Left, equal masses: the circle passes through the origin and has the initial velocity as diameter, so the two final velocities are perpendicular. Right, projectile twice as heavy: the origin is outside the circle, and the tangent gives the largest deflection, 30 degrees.](../../../figures/mechanics/newtonian-dynamics/elastic-collision-circles.svg)

**Equal masses: a right angle.** Center and radius are both $v_1/2$, so the initial velocity is a diameter of the circle, and the angle inscribed in it is a right angle. The algebra agrees: momentum gives $\vec v_1 = \vec v_1' + \vec v_2'$, whose square is $v_1^2 = v_1'^2 + v_2'^2 + 2\,\vec v_1'\cdot\vec v_2'$, and energy gives $v_1^2 = v_1'^2 + v_2'^2$. Hence $\vec v_1'\cdot\vec v_2' = 0$: the bodies leave at $90^\circ$, unless one of them is at rest.

*Example.* A ball at $2.0\unit{m/s}$ hits an identical one at rest and is deflected by $30^\circ$. Then $v_1' = 2.0\cos30^\circ = 1.73\unit{m/s}$, and the target leaves at $60^\circ$ on the other side with $v_2' = 2.0\cos60^\circ = 1.0\unit{m/s}$. Check: $1.73^2 + 1.0^2 = 4.0 = 2.0^2$.

**Heavy projectile: a largest angle.** If $m_1 > m_2$ the origin lies outside the circle. The deflection $\theta$ is greatest when $\vec v_1'$ is tangent to it, which gives

$$
\sin\theta_\text{max} = \frac{m_2v_1/(m_1 + m_2)}{m_1v_1/(m_1 + m_2)} = \frac{m_2}{m_1} .
$$

For $m_1 = 2m_2$ this is $30^\circ$. An alpha particle, about $7300$ times heavier than an electron, cannot be turned by more than $0.008^\circ$ by one electron at rest. The large deflections seen in [Rutherford scattering](../gravitation-and-central-forces/rutherford-scattering.md) must come from something much heavier.

## Where collisions are elastic

Collisions between everyday bodies are never perfectly elastic: some energy goes into sound, heat and lasting deformation. Hardened steel balls and gliders with magnetic bumpers come close. Collisions between atoms can be exactly elastic, because an atom cannot absorb an arbitrarily small energy: if the impact is too weak to reach its first excited state, all the kinetic energy must come back. The formulas here also assume speeds far below that of light, and bodies whose spin does not change. A rolling billiard ball has rotational energy and friction with the cloth, so the right angle is only approximate on a real table.

## Common mistakes

- **"Kinetic energy is constant throughout."** It is equal before and after. During contact part of it is stored in the deformed bodies.
- **"Each body keeps its own kinetic energy."** Only the total is conserved; the point of the collision is to share it out differently.
- **Using the target-at-rest formulas for a moving target.** Use the general ones, or change to a frame in which the target is at rest.
- **Applying the right-angle rule too widely.** It needs equal masses, a target at rest and an elastic collision.

## Connections

This page builds on [collisions](collisions.md) and [kinetic energy](../work-and-energy/kinetic-energy.md). When some energy is lost, see [inelastic collisions](inelastic-collisions.md); the [coefficient of restitution](coefficient-of-restitution.md) covers everything in between. Elastic impacts of molecules on a wall are the starting point for the [pressure of a gas](../../thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md).
