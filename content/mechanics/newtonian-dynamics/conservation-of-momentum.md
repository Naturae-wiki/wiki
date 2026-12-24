---
id: mechanics/newtonian-dynamics/conservation-of-momentum
title: "Conservation of momentum"
summary: "Total momentum of an isolated system is constant, as a consequence of Newton's third law."
prerequisites: [mechanics/newtonian-dynamics/momentum, mechanics/newtonian-dynamics/systems-of-particles]
tags: [dynamics, momentum, conservation-laws]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 8.2 \"Conservation of Momentum\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, sections \"Mechanical momentum\" and \"Newton's laws\"."
aliases: [conservazione della quantità di moto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two skaters at rest push each other apart. Neither can say exactly how hard they pushed, or for how long, yet their speeds afterwards are tied together: the lighter one always leaves faster, in a fixed ratio. The reason is a balance sheet. Forces inside a system only move [momentum](momentum.md) from one part to another, and whatever one part gains another loses. **If nothing outside pushes on the system, the total does not change.** This makes the law useful precisely where the forces are unknown, as in collisions, explosions and recoil. This page states when it holds, and shows how to use it when it holds only partly or only approximately.

## Statement and derivation

Take a system of particles with momenta $\vec p_i = m_i\vec v_i$, in $\mathrm{kg\,m/s}$, and total momentum $\vec P = \sum_i\vec p_i$. The force on particle $i$ has a part $\vec F_i^\text{ext}$ from bodies outside the system and parts $\vec F_{ij}$ exerted by the other particles $j$, all in newtons:

$$
\frac{\dd\vec p_i}{\dd t} = \vec F_i^\text{ext} + \sum_{j\neq i}\vec F_{ij} .
$$

Add these equations over all particles. Every internal force $\vec F_{ij}$ appears together with its partner $\vec F_{ji}$, and by Newton's third law $\vec F_{ij} = -\vec F_{ji}$, so the internal forces cancel in pairs. With $\vec F^\text{ext} = \sum_i\vec F_i^\text{ext}$, what is left is

$$
\frac{\dd\vec P}{\dd t} = \vec F^\text{ext} .
$$

**Conservation of momentum.** If the net external force on a system is zero, its total momentum $\vec P$ is constant.

The page on [systems of particles](systems-of-particles.md) works through the cancellation in detail. Note what is not assumed: the internal forces may be of any kind and may waste any amount of mechanical energy.

## Three ways the law applies

**Exactly.** The external forces vanish or balance. For pucks on an air table, gravity is balanced by the air cushion.

**For one component.** The equation is a vector equation, so it holds separately along each fixed axis. If $F_x^\text{ext} = 0$, then $P_x$ is constant even though $P_y$ is not. A firework shell that bursts in flight keeps its total horizontal momentum, air resistance apart, while gravity goes on changing the vertical one.

**Approximately, across a short event.** Over a duration $\Delta t$ the total changes by the external [impulse](impulse.md), about $\vec F^\text{ext}\Delta t$. In a collision or explosion the internal forces are huge and brief, while gravity and friction stay ordinary. Then $\vec P$ just after the event is almost equal to $\vec P$ just before. The test is a comparison: the approximation is good when $|\vec F^\text{ext}|\,\Delta t$ is small compared with the momenta being exchanged.

## How to use it

1. **Choose the system** so that the unknown forces are internal. To find the recoil of a rifle, take the rifle and the bullet together.
2. **Check the external forces**, axis by axis, and decide which of the three cases applies.
3. **Fix a frame and an axis.** Measure every velocity in the same [inertial frame](../kinematics/reference-frames.md), with signs.
4. **Equate the total before and after**, one equation for each conserved component.
5. **Count.** In a plane the law gives two equations. If there are more unknowns, further information is needed, such as an energy or an angle.

## Worked examples

**Recoil.** A $4.0\unit{kg}$ rifle, free to move, fires a $10\unit{g}$ bullet at $800\unit{m/s}$ relative to the ground. The total starts at zero, so

$$
0 = 0.010\times800 + 4.0\,V \quad\Rightarrow\quad V = -2.0\unit{m/s} .
$$

The momenta are $+8.0$ and $-8.0\unit{kg\,m/s}$. The kinetic energies are very unequal: $3200\unit{J}$ for the bullet and $8.0\unit{J}$ for the rifle. Is it safe to ignore gravity? The bullet needs about $1.5\unit{ms}$ to cross a barrel of $0.60\unit{m}$, and in that time the rifle's weight gives an impulse of $39\times0.0015 = 0.06\unit{N\,s}$, less than $1\,\%$ of $8.0$. What the example does neglect is the powder gas, which also leaves forwards and makes the real recoil stronger.

**Skaters.** Skaters of $50\unit{kg}$ and $75\unit{kg}$ push apart from rest. If the lighter moves off at $3.0\unit{m/s}$, the heavier moves the other way at $50\times3.0/75 = 2.0\unit{m/s}$. The ratio of the speeds is the inverse ratio of the masses, whatever the push.

**Three fragments.** An object of $5.5\unit{kg}$ at rest on a smooth table bursts into three pieces that slide away. Piece 1 ($2.0\unit{kg}$) moves along $+x$ at $3.0\unit{m/s}$ and piece 2 ($1.0\unit{kg}$) along $+y$ at $8.0\unit{m/s}$. The third has mass $5.5 - 3.0 = 2.5\unit{kg}$. Its momentum must cancel the other two:

$$
\vec p_3 = -(\vec p_1 + \vec p_2) = (-6.0,\ -8.0)\unit{kg\,m/s}, \qquad |\vec p_3| = \sqrt{6.0^2 + 8.0^2} = 10\unit{kg\,m/s} .
$$

So $v_3 = 10/2.5 = 4.0\unit{m/s}$, directed $\arctan(8.0/6.0) = 53^\circ$ below the negative $x$-axis. Drawn tip to tail, the three momenta form a closed triangle, as in the figure. The kinetic energy went from zero to $9 + 32 + 20 = 61\unit{J}$, supplied by the burst.

![Left: a body at rest breaks into three fragments that fly apart in a plane, 2.0 kg at 3.0 m/s to the right (solid), 1.0 kg at 8.0 m/s upwards (dashed) and 2.5 kg at 4.0 m/s down to the left (dotted). Right: their momenta, 6, 8 and 10 kg m/s, placed tip to tail return to the starting point, so the total is still zero.](../../../figures/mechanics/newtonian-dynamics/momentum-three-fragments.svg)

## Checks and the deeper reason

- **Dimensions.** $\dd\vec P/\dd t$ has dimensions $[M][L][T]^{-2}$, those of a force.
- **Heavy partner.** In the recoil, $V = -mv/M$ tends to zero as $M \to \infty$. A gun bolted to the ground seems not to recoil because its partner is the Earth.
- **Motion of the center of mass.** Since $\vec P = M\vec v_\text{cm}$, a constant $\vec P$ means that the [center of mass](center-of-mass.md) moves uniformly. In the skater and fragment examples it never moves at all.

The law also outlives the derivation given here. The magnetic forces between two moving charges are in general not equal and opposite, so the charges alone do not conserve momentum; the total is conserved once the momentum carried by the electromagnetic field is counted. The more general reason is a symmetry: if shifting a whole isolated system to another place changes nothing in its laws of motion, its total momentum is conserved. This is an instance of [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md).

## Common mistakes

- **Leaving out a body.** A ball bouncing off a wall does not conserve its own momentum. The wall, and the Earth attached to it, takes the difference.
- **Assuming kinetic energy is conserved too.** It increases in all three examples above. Energy needs its own balance, and only [elastic collisions](elastic-collisions.md) keep the kinetic part.
- **Applying the law across a long interval.** It links the instants just before and just after a brief event. During the flight or slide that follows, external forces have time to act.
- **Adding speeds instead of vectors.** In the three-fragment example the magnitudes $6$, $8$ and $10$ do not add to zero; the vectors do.

## Connections

This page builds on [momentum](momentum.md) and [systems of particles](systems-of-particles.md). It is the main tool for [collisions](collisions.md), for [variable-mass systems](variable-mass-systems.md) and for the [rocket equation](rocket-equation.md). Its rotational counterpart is the [conservation of angular momentum](../angular-momentum/conservation-of-angular-momentum.md).
