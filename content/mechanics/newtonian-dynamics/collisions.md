---
id: mechanics/newtonian-dynamics/collisions
title: Collisions
summary: Interactions between bodies that are brief compared with the observation time; momentum is conserved, and kinetic energy is conserved only in elastic collisions.
prerequisites: [mechanics/newtonian-dynamics/conservation-of-momentum]
tags: [dynamics, momentum, collisions]
aliases: [urti, collisioni]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Two cars crash, two billiard balls click, a proton is deflected by a nucleus. In each case two bodies approach, interact strongly for a moment, and separate or stay together. What happens during that moment is complicated and often unknown. A **collision** is treated instead as a black box: we compare the state just before with the state just after, and ask what the conservation laws allow. The picture to keep in mind is that **momentum draws a line of possible outcomes, and energy decides where on that line the bodies end up**. This page develops that picture and classifies collisions with it.

## What is conserved

Let two bodies have masses $m_1$, $m_2$, in $\mathrm{kg}$, velocities $\vec v_1$, $\vec v_2$ before and $\vec v_1'$, $\vec v_2'$ after, in $\mathrm{m/s}$, all measured in the same inertial frame. The forces they exert on each other are internal and cancel in the total. The external forces act for so short a time that their [impulse](impulse.md) can usually be neglected. So the total [momentum](momentum.md) just before equals the total just after:

$$
m_1\vec v_1 + m_2\vec v_2 = m_1\vec v_1' + m_2\vec v_2' .
$$

The kinetic energy $K = \tfrac12m_1v_1^2 + \tfrac12m_2v_2^2$, in joules, has no such protection, and its change is what distinguishes the types:

| Type | Kinetic energy | Example |
|---|---|---|
| [elastic](elastic-collisions.md) | unchanged | gas atoms at ordinary temperatures; steel balls, nearly |
| [inelastic](inelastic-collisions.md) | decreases, into heat, sound, deformation | a bouncing football |
| perfectly inelastic | largest possible decrease; no relative motion afterwards | a bullet stopping in a block of wood |
| superelastic | increases, from stored energy | two carts releasing a compressed spring |

## How much energy can be lost

Not all the kinetic energy is available, because the bodies must keep their total momentum. To see how much is, consider motion along a line. Let $M = m_1 + m_2$, let $V = (m_1v_1 + m_2v_2)/M$ be the velocity of the [center of mass](center-of-mass.md), and let $u = v_1 - v_2$ be the relative velocity. Solving these two definitions for the velocities gives

$$
v_1 = V + \frac{m_2}{M}u, \qquad v_2 = V - \frac{m_1}{M}u .
$$

Insert them in $K$. The terms containing $Vu$ are $m_1m_2Vu/M - m_1m_2Vu/M = 0$, and the terms in $u^2$ add up to $\tfrac12\,(m_1m_2^2 + m_2m_1^2)\,u^2/M^2$. Hence

$$
K = \tfrac12MV^2 + \tfrac12\mu u^2, \qquad \mu = \frac{m_1m_2}{m_1 + m_2} ,
$$

where $\mu$ is the [reduced mass](../gravitation-and-central-forces/reduced-mass.md). Momentum conservation fixes $V$, so the first term cannot change. Only the second, the energy of the relative motion, can be converted. If $u'$ is the relative velocity after the collision, the energy lost is

$$
K - K' = \tfrac12\mu\left(u^2 - u'^2\right) .
$$

It is zero when $|u'| = |u|$, the elastic case, and largest when $u' = 0$, the perfectly inelastic case. In between, the ratio $|u'|/|u|$ is the [coefficient of restitution](coefficient-of-restitution.md). The same result holds in two and three dimensions, with $u$ the magnitude of the relative velocity vector.

## All outcomes in one picture

Take $m_1 = 2\unit{kg}$ at $v_1 = 3\unit{m/s}$ hitting $m_2 = 1\unit{kg}$ at rest, on a line. Every conceivable outcome is a point in the plane with axes $v_1'$ and $v_2'$. Momentum conservation, $2v_1' + v_2' = 6$, is a straight line. All points with a given kinetic energy, $v_1'^2 + \tfrac12v_2'^2 = K'$, form an ellipse.

![The plane of the final velocities for a 2 kg body at 3 m/s hitting a 1 kg body at rest. The straight line contains all outcomes that conserve momentum; the solid ellipse has the initial kinetic energy, 9 J, and the dashed one the least possible, 6 J. The line cuts the 9 J ellipse at the initial state (square) and at the elastic outcome (disc), and touches the 6 J ellipse where the bodies move together (triangle). Inelastic outcomes lie on the thick segment.](../../../figures/mechanics/newtonian-dynamics/collision-velocity-plane.svg)

- The line cuts the $9\unit{J}$ ellipse at two points. One is $(3, 0)$, the state before the collision. The other is $(1, 4)$: the **elastic** outcome. Check: $2\times1 + 1\times4 = 6$ and $1 + \tfrac12\times16 = 9\unit{J}$.
- The line only touches the $6\unit{J}$ ellipse, at $(2, 2)$: the **perfectly inelastic** outcome, with common velocity $V = 6/3 = 2\unit{m/s}$. The loss is $3\unit{J}$, in agreement with $\tfrac12\mu u^2 = \tfrac12\times\tfrac23\times3^2 = 3\unit{J}$.
- Inelastic outcomes lie between these two points. Points beyond $(1, 4)$ need an energy source.
- Points between $(2, 2)$ and $(3, 0)$ have $v_1' > v_2'$. Body 1 would have to pass through body 2, so solid bodies cannot reach them; a bullet that goes through a thin board can.

## Worked example: a crash at a crossing

A $1200\unit{kg}$ car driving east at $15\unit{m/s}$ and an $1800\unit{kg}$ car driving north at $10\unit{m/s}$ collide and lock together. Momentum is conserved along each axis:

$$
P_x = 1200\times15 = 1.8\times10^4, \qquad P_y = 1800\times10 = 1.8\times10^4\unit{kg\,m/s} .
$$

Dividing by the total mass, $3000\unit{kg}$, gives $V_x = V_y = 6.0\unit{m/s}$. The wreck moves north-east at $8.5\unit{m/s}$.

The kinetic energy falls from $135 + 90 = 225\unit{kJ}$ to $\tfrac12\times3000\times72 = 108\unit{kJ}$, a loss of $117\unit{kJ}$. As a check, $\mu = 1200\times1800/3000 = 720\unit{kg}$ and $u^2 = 15^2 + 10^2 = 325\unit{m^2/s^2}$, so $\tfrac12\mu u^2 = 117\unit{kJ}$.

**Was it right to ignore friction with the road?** Suppose the contact lasts $0.10\unit{s}$ and all wheels are locked, with a friction coefficient of $0.8$. The friction force is $0.8\times3000\times9.81 = 23.5\unit{kN}$ and its impulse at most $2.4\times10^3\unit{N\,s}$, about $9\,\%$ of the total momentum, $2.5\times10^4\unit{kg\,m/s}$. The approximation is reasonable here but not perfect, and the estimate shows how large the error can be.

## How many facts are needed

Conservation laws alone do not always settle the outcome; it helps to count. For a perfectly inelastic collision they do, because the only unknown is the common velocity. For an elastic collision on a line there are two unknowns and two equations. In a plane there are four unknown components, against two equations from momentum and one from energy: one more fact is needed, such as the direction of one body. In space there are six unknowns and four equations, so two are needed. These facts depend on how the bodies meet, in particular on how far off-center the encounter is, and on the force between them. Working them out is the subject of scattering, as in [Rutherford scattering](../gravitation-and-central-forces/rutherford-scattering.md).

## Common mistakes

- **Using energy conservation by habit.** Unless the collision is stated to be elastic, only momentum is safe. In the crash above, more than half the kinetic energy disappeared.
- **"Perfectly inelastic means the bodies stop."** They stop relative to each other. They stop altogether only if the total momentum is zero.
- **"The heavier body feels the smaller force."** The forces are equal and opposite. The velocity changes differ, in inverse ratio to the masses.
- **Taking velocities too early or too late.** The balance links the instants just before and just after contact. Braking beforehand and sliding afterwards must be treated separately.

## Connections

This page applies [conservation of momentum](conservation-of-momentum.md). Its special cases have their own pages: [elastic collisions](elastic-collisions.md) and [inelastic collisions](inelastic-collisions.md), joined by the [coefficient of restitution](coefficient-of-restitution.md). The split of the kinetic energy used here becomes even simpler in the [center-of-mass frame](center-of-mass-frame.md).
