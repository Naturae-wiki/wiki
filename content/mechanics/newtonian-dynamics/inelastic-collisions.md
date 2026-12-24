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
  - title: "Ballistic pendulum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ballistic_pendulum"
    license: "CC-BY-SA-4.0"
    note: "Invention by Benjamin Robins (1742), two-stage derivation, corrections for off-center impact and rotation."
aliases: [urti anelastici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Drop a lump of clay and it stays where it lands. Two railway wagons couple and roll on together, more slowly than the first one came in. In both cases motion has been turned into something else: dents, warmth, noise. A collision is **inelastic** if the total kinetic energy of the bodies is smaller after it than before. The picture to keep in mind is a budget with two parts: the energy of the overall motion, which momentum conservation protects, and the energy of the relative motion, which can be spent. **An inelastic collision spends some of the relative motion; a perfectly inelastic one spends it all.** This page finds how much that is, and shows how to treat collisions followed by other motion.

## Perfectly inelastic collisions

Let two bodies of masses $m_1$, $m_2$, in $\mathrm{kg}$, move along a line with velocities $v_1$, $v_2$, in $\mathrm{m/s}$, taken with signs. In a **perfectly inelastic** collision they end with a common velocity $V$, stuck or locked together. [Momentum is conserved](conservation-of-momentum.md), because the forces of the impact are internal and external ones have no time to act:

$$
m_1v_1 + m_2v_2 = (m_1 + m_2)V \quad\Rightarrow\quad V = \frac{m_1v_1 + m_2v_2}{m_1 + m_2} .
$$

This is the velocity of the [center of mass](center-of-mass.md), which was the same before the impact. One equation settles the one unknown, so no knowledge of the forces is needed. In two or three dimensions the same formula holds with vectors, one component at a time; [collisions](collisions.md) works out a crash at a crossing.

## How much kinetic energy is lost

Write $M = m_1 + m_2$ and subtract the final kinetic energy $\frac12MV^2$ from the initial one:

$$
\Delta K = \tfrac12m_1v_1^2 + \tfrac12m_2v_2^2 - \frac{(m_1v_1 + m_2v_2)^2}{2M} .
$$

Bring everything over the denominator $2M$. The numerator is

$$
(m_1 + m_2)(m_1v_1^2 + m_2v_2^2) - (m_1v_1 + m_2v_2)^2 = m_1m_2v_1^2 + m_1m_2v_2^2 - 2m_1m_2v_1v_2 ,
$$

since the terms $m_1^2v_1^2$ and $m_2^2v_2^2$ cancel. What is left is $m_1m_2(v_1 - v_2)^2$, so

$$
\Delta K = \tfrac12\mu\,(v_1 - v_2)^2, \qquad \mu = \frac{m_1m_2}{m_1 + m_2} ,
$$

with $\mu$ the [reduced mass](../gravitation-and-central-forces/reduced-mass.md). $\Delta K$ is counted as positive when energy is lost. It is exactly the kinetic energy measured in the [center-of-mass frame](center-of-mass-frame.md), and it is the largest loss that momentum conservation allows: the remainder, $\frac12MV^2$, is fixed by the total momentum.

**Checks.** $\mu$ is a mass, so $\Delta K$ is a mass times a squared speed, an energy. If $v_1 = v_2$ the bodies never collide and nothing is lost.

**Worked example.** A $1000\unit{kg}$ car at $20\unit{m/s}$ hits a parked $1500\unit{kg}$ car, and they move off together at $V = 20\,000/2500 = 8.0\unit{m/s}$. The kinetic energy falls from $200\unit{kJ}$ to $80\unit{kJ}$. The formula agrees: $\mu = 600\unit{kg}$ and $\frac12\times600\times20^2 = 120\unit{kJ}$, which went into bending metal, heat and sound.

## Hammers and anvils

If the target is at rest, dividing $\Delta K$ by the initial energy $\frac12m_1v_1^2$ gives the fraction lost:

$$
\frac{\Delta K}{K} = \frac{\mu}{m_1} = \frac{m_2}{m_1 + m_2} .
$$

![Percentage of the kinetic energy lost when a body hits another at rest, against the mass ratio on a logarithmic scale. Solid line: the bodies stick together; the loss rises from almost nothing for a light target to almost everything for a heavy one. Dashed line: a partly elastic bounce with e = 0.7 loses about half as much at every ratio.](../../../figures/mechanics/newtonian-dynamics/inelastic-energy-loss.svg)

It depends only on the mass ratio, as the figure shows, and it explains the choice of tools. To *drive a nail*, the energy should survive as motion, so the hammer must be much heavier than the nail. To *forge* hot metal, the energy should go into deformation, so the work rests on an anvil much heavier than the hammer. The two cars, with ratio $1.5$, lose $60\,\%$.

## Ballistic pendulum

How fast is a bullet? In 1742 Benjamin Robins measured it by firing into a heavy hanging body. A bullet of mass $m$ and unknown speed $v$ embeds itself in a block of mass $M$ hung from light strings, and the block swings up by a height $h$.

![Ballistic pendulum: momentum is conserved in the collision, mechanical energy in the subsequent swing.](../../../figures/mechanics/newtonian-dynamics/ballistic-pendulum.svg)

The motion has two stages, with a different conservation law in each.

1. **Impact.** It is over before the block has moved appreciably. The strings are still vertical and cannot push sideways, so horizontal momentum is conserved: $mv = (m + M)V$. Kinetic energy is not.
2. **Swing.** The strings now change the momentum, but they pull at right angles to the motion and do no work. [Mechanical energy](../work-and-energy/conservation-of-mechanical-energy.md) is conserved: $\frac12(m + M)V^2 = (m + M)gh$, so $V = \sqrt{2gh}$.

Combining the two,

$$
v = \frac{m + M}{m}\sqrt{2gh} .
$$

**Example.** A $10\unit{g}$ bullet lifts a $1.99\unit{kg}$ block by $h = 12\unit{cm}$. With $m + M = 2.00\unit{kg}$, $V = \sqrt{2\times9.81\times0.12} = 1.53\unit{m/s}$ and $v = 200\times1.534 = 307\unit{m/s}$. The bullet's kinetic energy was $471\unit{J}$, and the pendulum receives $2.35\unit{J}$, a fraction $m/(m + M) = 0.5\,\%$. The other $99.5\,\%$ became heat and damage in the block. Anyone who applied energy conservation to the whole process would find $v = \sqrt{(m + M)2gh/m} = 21.7\unit{m/s}$, too small by a factor of $14$.

Real pendulums need a correction if the bullet strikes away from the center of mass, or if the arm is heavy, because rotation then has to be included.

## Between the extremes, and beyond

Most collisions are partly inelastic: the bodies separate, but more slowly than they approached. The [coefficient of restitution](coefficient-of-restitution.md) $e$ is the ratio of these two speeds, and the loss is $1 - e^2$ times the maximum found above.

Some collisions *release* energy, when a spring, an explosive or an excited atom gives up what it had stored. They are called *superelastic*, and an explosion is the extreme case. Suppose a spring holding $12\unit{J}$ pushes apart two carts of $1$ and $2\unit{kg}$, initially at rest. Their momenta stay opposite, of size $p$, with $p^2/2\mu = 12\unit{J}$ and $\mu = \frac23\unit{kg}$. So $p = 4\unit{kg\,m/s}$ and the speeds are $4$ and $2\unit{m/s}$. The energies are $8$ and $4\unit{J}$: the lighter cart takes the larger share.

## Common mistakes

- **"Momentum is lost too."** It is conserved in every collision of an isolated system, however much energy disappears.
- **"The energy is destroyed."** It becomes [internal energy](../../thermodynamics/first-law/internal-energy.md), sound and deformation. Total energy is conserved.
- **"Perfectly inelastic means that all the kinetic energy is lost."** That happens only if the total momentum is zero. The cars keep $40\,\%$.
- **Using one conservation law from start to finish.** In the ballistic pendulum each law holds in one stage and fails in the other.
- **Ignoring external forces in a long impact.** If the contact is slow, friction or gravity can change the momentum appreciably during it.

## Connections

This page builds on [collisions](collisions.md) and [kinetic energy](../work-and-energy/kinetic-energy.md). Its opposite is the [elastic collision](elastic-collisions.md). A continuous stream of small perfectly inelastic collisions, such as sand landing on a moving belt, leads to [variable-mass systems](variable-mass-systems.md).
