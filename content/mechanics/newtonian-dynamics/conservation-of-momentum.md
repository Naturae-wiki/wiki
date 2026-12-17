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
The total [momentum](momentum.md) of a system on which no net external force acts does not change. This is one of the most general laws of physics: it holds in collisions, explosions, and in situations where the internal forces are unknown.

## Derivation from Newton's laws

For a system of particles, split the force on particle $i$ into external forces and internal forces $\vec F_{ij}$ exerted by the other particles $j$:

$$
\frac{\dd\vec p_i}{\dd t} = \vec F_i^\text{ext} + \sum_{j\neq i}\vec F_{ij}
$$

Summing over all particles, the internal forces cancel in pairs because of Newton's third law, $\vec F_{ij} = -\vec F_{ji}$. With $\vec P = \sum_i\vec p_i$,

$$
\frac{\dd\vec P}{\dd t} = \vec F^\text{ext}
$$

If $\vec F^\text{ext} = \vec 0$, then $\vec P$ is constant.

## Partial conservation

The law holds component by component: if the external force has no $x$ component, $P_x$ is conserved even if $P_y$ is not. A projectile that explodes in flight keeps the horizontal momentum of its fragments, while gravity changes the vertical one.

## Short interactions

In a collision or explosion, internal forces are huge and act for a very short time $\Delta t$. External forces such as gravity or friction are finite, so their [impulse](impulse.md) $\vec F^\text{ext}\Delta t$ is negligible, and momentum is conserved to a very good approximation just before and just after the event, even if the system is not isolated.

## Examples

**Recoil.** A $4.0\unit{kg}$ rifle fires a $10\unit{g}$ bullet at $800\unit{m/s}$. Starting from $\vec P = 0$, $0.010\cdot800 + 4.0\,V = 0$, so the rifle recoils at $V = -2.0\unit{m/s}$.

**Skaters pushing apart.** Two skaters of $50\unit{kg}$ and $75\unit{kg}$ at rest push each other; if the lighter one moves off at $3.0\unit{m/s}$, the heavier moves the other way at $2.0\unit{m/s}$.

## Momentum, the centre of mass and symmetry

Since $\vec P = M\vec v_\text{cm}$, conservation of momentum means that the [center of mass](center-of-mass.md) of an isolated system moves uniformly. At a deeper level, momentum conservation follows from the homogeneity of space: the laws of physics are the same everywhere. This is an instance of [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md), and it holds even where Newton's third law in its simple form fails, for example for electromagnetic forces between moving charges, provided the momentum of the field is included.
