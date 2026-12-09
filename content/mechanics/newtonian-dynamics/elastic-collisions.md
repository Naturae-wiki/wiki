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
A collision is **elastic** if the total kinetic energy of the bodies is the same before and after. Together with [conservation of momentum](conservation-of-momentum.md) this fixes the outcome of a head-on collision completely.

## One dimension

Two bodies with masses $m_1$, $m_2$ and velocities $v_1$, $v_2$ before, $v_1'$, $v_2'$ after:

$$
m_1v_1 + m_2v_2 = m_1v_1' + m_2v_2', \qquad \tfrac12m_1v_1^2 + \tfrac12m_2v_2^2 = \tfrac12m_1v_1'^2 + \tfrac12m_2v_2'^2
$$

Grouping each body's terms and dividing the second equation by the first (for $v_1' \neq v_1$) gives

$$
v_1 - v_2 = -(v_1' - v_2')
$$

**The relative velocity reverses.** Solving,

$$
v_1' = \frac{(m_1 - m_2)v_1 + 2m_2v_2}{m_1 + m_2}, \qquad v_2' = \frac{(m_2 - m_1)v_2 + 2m_1v_1}{m_1 + m_2}
$$

The same result follows in a few lines in the [center-of-mass frame](center-of-mass-frame.md), where each velocity simply reverses.

## Target at rest

With $v_2 = 0$:

$$
v_1' = \frac{m_1 - m_2}{m_1 + m_2}\,v_1, \qquad v_2' = \frac{2m_1}{m_1 + m_2}\,v_1
$$

- **Equal masses:** the bodies exchange velocities, as in a Newton's cradle or a billiard shot with no spin.
- **Light on heavy** ($m_1 \ll m_2$): the light body bounces back with almost its speed; the heavy one barely moves.
- **Heavy on light** ($m_1 \gg m_2$): the heavy body continues almost undisturbed; the light one flies off at nearly $2v_1$.

The fraction of kinetic energy transferred, $4m_1m_2/(m_1 + m_2)^2$, is largest for equal masses. This is why neutrons in a nuclear reactor are slowed down with light nuclei (water, graphite) rather than heavy ones.

![Velocities after a one-dimensional elastic collision with a target at rest, as functions of the mass ratio $m_2/m_1$.](../../../figures/mechanics/newtonian-dynamics/elastic-collision-velocities.svg)

## Two dimensions

In a plane, momentum gives two equations and energy one, for four unknowns: one quantity, such as a scattering angle, must be given. A notable result: for **equal masses with one at rest**, the two bodies move off at **right angles**. Squaring $\vec v_1 = \vec v_1' + \vec v_2'$ and comparing with energy conservation $v_1^2 = v_1'^2 + v_2'^2$ gives $\vec v_1'\cdot\vec v_2' = 0$.

## Where collisions are elastic

Macroscopic collisions are never perfectly elastic: some energy goes into sound, heat and deformation. Steel balls, billiard balls and gliders with magnetic bumpers come close. Collisions between atoms in a gas at ordinary temperatures, and between elementary particles when no new particles are produced, are elastic.
