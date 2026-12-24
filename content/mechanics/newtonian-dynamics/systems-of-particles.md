---
id: mechanics/newtonian-dynamics/systems-of-particles
title: Systems of particles
summary: For a collection of interacting particles, internal forces cancel in pairs so the total momentum changes only because of external forces.
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, many-body, momentum]
aliases: [sistemi di punti materiali, sistemi di particelle]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Real bodies are made of an enormous number of particles that push and pull on one another. Following each of them is hopeless, and for most purposes unnecessary. The key idea is to draw an imaginary boundary around the particles we care about and sort the forces into two kinds: those that cross the boundary and those that stay inside. **The inside forces come in opposite pairs, so they disappear from the equation for the total momentum.** You cannot lift yourself by pulling on your own hair. This page shows how the cancellation works, checks it on numbers, and says which quantities it does not protect.

## Internal and external forces

Consider $N$ particles with masses $m_i$, in $\mathrm{kg}$, positions $\vec r_i$, in $\mathrm{m}$, and momenta $\vec p_i = m_i\,\dd\vec r_i/\dd t$. The force on particle $i$, in newtons, is split into two parts:

- the **external** force $\vec F_i^\text{ext}$, exerted by everything outside the chosen system;
- the **internal** forces $\vec F_{ij}$, each exerted on $i$ by another particle $j$ of the system.

Newton's second law for particle $i$ is then

$$
\frac{\dd\vec p_i}{\dd t} = \vec F_i^\text{ext} + \sum_{j\neq i}\vec F_{ij} .
$$

The labels depend on the boundary, not on the force. For a horse pulling a cart, the pull is internal if the system is horse plus cart, and external if the system is the cart alone. Both choices are legitimate; one of them usually makes the unknown forces internal, and that is the one to prefer.

## Why the internal forces cancel

Define the total momentum $\vec P = \sum_i\vec p_i$ and add the $N$ equations:

$$
\frac{\dd\vec P}{\dd t} = \sum_i\vec F_i^\text{ext} + \sum_i\sum_{j\neq i}\vec F_{ij} .
$$

In the double sum every pair of particles appears twice, once as $\vec F_{ij}$ and once as $\vec F_{ji}$. Group the two terms of each pair:

$$
\sum_i\sum_{j\neq i}\vec F_{ij} = \sum_{i<j}\left(\vec F_{ij} + \vec F_{ji}\right) = \vec 0 ,
$$

because the [third law](newtons-laws.md) says $\vec F_{ji} = -\vec F_{ij}$. With the net external force $\vec F^\text{ext} = \sum_i\vec F_i^\text{ext}$, this leaves

$$
\frac{\dd\vec P}{\dd t} = \vec F^\text{ext} .
$$

The system as a whole obeys a second law that contains only external forces. This is also why we may treat a car or a planet as a particle in the first place: the billions of internal forces cannot change its total momentum.

## Worked example: three particles

Three particles of masses $1$, $2$ and $3\unit{kg}$ on a smooth horizontal table sit at the corners of a right triangle with sides $3$, $4$ and $5\unit{m}$. At this instant 1 and 2 attract each other with $4\unit{N}$, 1 and 3 repel with $3\unit{N}$, 2 and 3 attract with $5\unit{N}$. From outside, someone pushes particle 1 with $(0, 3)\unit{N}$ and particle 2 with $(6, 0)\unit{N}$. The figure shows the forces and collects them in a table.

![Left: three particles at the corners of a right triangle, with three pairs of opposite internal forces (solid, dashed and dotted thin arrows) and two external forces (thick arrows). Right: the same forces in a table, one row for each particle. Each internal entry has an opposite partner mirrored in the diagonal, so in the sum of all rows only the external column survives: (6, 3) N.](../../../figures/mechanics/newtonian-dynamics/internal-forces-cancel.svg)

The net forces, row by row, are $(4, 0)$, $(-2, 3)$ and $(4, 0)\unit{N}$. Each particle therefore has its own acceleration:

$$
\vec a_1 = (4, 0), \qquad \vec a_2 = (-1, 1.5), \qquad \vec a_3 = (1.33, 0)\unit{m/s^2} .
$$

Particle 2 accelerates to the left although it is being pushed to the right, and particle 3 moves although nobody outside touches it. Internal forces matter a great deal for the individual motions. In the total they do not:

$$
\frac{\dd\vec P}{\dd t} = (4 - 2 + 4,\ 0 + 3 + 0) = (6, 3)\unit{N} ,
$$

exactly the sum of the two external pushes. Changing the strength of any attraction or repulsion would alter the rows of the two particles involved and leave this sum as it is.

## What internal forces can change

**Kinetic energy.** The total kinetic energy is $K = \sum_i\tfrac12m_iv_i^2$. In a short time the internal pair acting between $i$ and $j$ does the work

$$
\vec F_{ij}\cdot\dd\vec r_i + \vec F_{ji}\cdot\dd\vec r_j = \vec F_{ij}\cdot\dd(\vec r_i - \vec r_j) .
$$

This is not zero unless the relative displacement vanishes or is perpendicular to the force. In a rigid body the distances are fixed, so internal forces along the joining lines do no total work; in an exploding, deforming or muscular system they do.

**Example (exploding shell).** A shell of $10\unit{kg}$ moving horizontally at $20\unit{m/s}$ at the top of its flight bursts into pieces of $4\unit{kg}$ and $6\unit{kg}$. The $4\unit{kg}$ piece is left momentarily at rest. During the brief burst gravity has no time to matter, so $10\times20 = 6v$ and $v = 33.3\unit{m/s}$. The momentum is unchanged, but the kinetic energy rises from $2000\unit{J}$ to $\tfrac12\times6\times33.3^2 = 3333\unit{J}$. The explosive supplied the difference.

**Angular momentum.** The total angular momentum about a fixed point, $\vec L = \sum_i\vec r_i\times\vec p_i$, is protected only under a further condition. The two torques of a pair add up to

$$
\vec r_i\times\vec F_{ij} + \vec r_j\times\vec F_{ji} = (\vec r_i - \vec r_j)\times\vec F_{ij} ,
$$

which vanishes if the force acts along the line joining the two particles. Then only external torques change $\vec L$, as developed in [angular momentum of a system](../angular-momentum/angular-momentum-of-a-system.md).

## Checks and limits

- **One particle.** For $N = 1$ there are no internal forces, and the result reduces to Newton's second law.
- **No external force.** Then $\vec P$ is constant: the [conservation of momentum](conservation-of-momentum.md).
- **Third law.** The proof needs $\vec F_{ij} = -\vec F_{ji}$ at each instant. Magnetic forces between moving charges can violate this; the field then carries the missing momentum.
- **Fixed set of particles.** The sum must run over the same particles at all times. When matter crosses the boundary, as in a rocket, choose a system that contains both the body and the matter it gains or loses; see [variable-mass systems](variable-mass-systems.md).

## Common mistakes

- **Cancelling a pair on a single body.** The two forces of a third-law pair act on *different* particles. They cancel in the sum over the system, never in the equation of one particle.
- **"Internal forces do nothing."** They leave $\vec P$ alone but can change every individual velocity and the total kinetic energy.
- **"The engine pushes the car forward."** The engine is internal. The external force that accelerates the car is the friction of the road on the tires.
- **Changing the boundary halfway.** Decide what is in the system before listing the forces, and keep to it.

## Connections

This page rests on [Newton's laws](newtons-laws.md) and extends the two-body argument given for [momentum](momentum.md). The next step is to ask where the total momentum "is": writing $\vec P = M\vec V$ leads to the [center of mass](center-of-mass.md), the point that moves as if it carried the whole mass and all the external forces.
