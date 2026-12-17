---
id: mechanics/newtonian-dynamics/inelastic-collisions
title: "Inelastic collisions"
summary: "Collisions with loss of kinetic energy, including perfectly inelastic collisions and the ballistic pendulum."
prerequisites: [mechanics/newtonian-dynamics/collisions, mechanics/work-and-energy/kinetic-energy]
tags: [dynamics, momentum, collisions, energy]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 8.3 \"Elastic and Inelastic Collisions\": perfectly inelastic collisions and kinetic energy loss."
aliases: [urti anelastici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In an **inelastic collision** some kinetic energy is converted into other forms: deformation, heat, sound. Momentum is still conserved, but kinetic energy is not.

## Perfectly inelastic collision

The largest possible loss occurs when the bodies stick together and move with a common velocity $V$. Momentum conservation gives

$$
m_1v_1 + m_2v_2 = (m_1 + m_2)V \quad\Rightarrow\quad V = \frac{m_1v_1 + m_2v_2}{m_1 + m_2} = v_\text{cm}
$$

The bodies end up moving with the [center of mass](center-of-mass.md).

## Kinetic energy lost

The kinetic energy lost is exactly the kinetic energy in the [center-of-mass frame](center-of-mass-frame.md):

$$
\Delta K = \tfrac12\mu\,(v_1 - v_2)^2, \qquad \mu = \frac{m_1m_2}{m_1 + m_2}
$$

This is the maximum compatible with momentum conservation, since the energy of the center of mass, $\frac12(m_1 + m_2)v_\text{cm}^2$, can never be lost.

**Example.** A $1000\unit{kg}$ car at $20\unit{m/s}$ hits a parked $1500\unit{kg}$ car and they move together. $V = 20000/2500 = 8.0\unit{m/s}$. Kinetic energy goes from $200\unit{kJ}$ to $80\unit{kJ}$: $60\,\%$ is lost to deformation.

## Ballistic pendulum

A bullet of mass $m$ and speed $v$ embeds itself in a block of mass $M$ hanging from strings, which then swings up to height $h$. Two stages, each with its own conservation law:

1. **Collision** (momentum conserved, energy not): $mv = (m + M)V$.
2. **Swing** (mechanical energy conserved, momentum not, because the strings exert an external force): $\frac12(m + M)V^2 = (m + M)gh$.

Combining,

$$
v = \frac{m + M}{m}\sqrt{2gh}
$$

Applying energy conservation to the first stage would be wrong: almost all the bullet's kinetic energy is dissipated in the block.

![Ballistic pendulum: momentum is conserved in the collision, mechanical energy in the subsequent swing.](../../../figures/mechanics/newtonian-dynamics/ballistic-pendulum.svg)

## Partially inelastic collisions

Between the elastic and perfectly inelastic extremes, the outcome of a head-on collision is fixed by the [coefficient of restitution](coefficient-of-restitution.md). Some collisions can even release energy (an explosion, or a collision triggering a spring): kinetic energy increases while momentum is still conserved.
