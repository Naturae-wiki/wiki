---
id: mechanics/work-and-energy/work
title: "Work"
summary: "The work of a constant force, W = F . d, as energy transferred by a force."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws, geometry/vector-algebra/dot-product]
tags: [dynamics, energy, work]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Work: The Transfer of Mechanical Energy\", \"When Does Work Equal Force Times Distance?\" and \"The Dot Product\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.1 \"Work, Power, and the Work–Energy Theorem\"."
aliases: [lavoro]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Push a stalled car and it starts to roll; lean on a wall just as hard and nothing happens, except that you get tired. The two efforts may use the same force, but only the first one gives energy to something else. **Work** measures exactly that: the energy a force transfers to or from a body while the body moves. The picture to keep in mind is a payment. Each force acting on a moving body pays energy in (positive work), takes energy out (negative work), or does neither (zero work), and which of the three happens depends on the angle between the force and the motion. This page treats the simplest case, a constant force and a straight displacement.

## Definition

Let a constant force $\vec F$, in newtons, act on a body while the point where the force is applied moves by a straight displacement $\vec d$, in metres. The **work** done by the force is the [dot product](../../geometry/vector-algebra/dot-product.md)

$$
W = \vec F\cdot\vec d = Fd\cos\theta ,
$$

where $F$ and $d$ are the magnitudes and $\theta$, between $0$ and $180^\circ$, is the angle between the two vectors. Work is a scalar: it has a sign but no direction. Its SI unit is the **joule**, $1\unit{J} = 1\unit{N\,m} = 1\unit{kg\,m^2/s^2}$, with dimensions $[M][L]^2[T]^{-2}$.

The product can be read in two equivalent ways. $W = (F\cos\theta)\,d$ says that only the component of the force along the displacement counts. $W = F\,(d\cos\theta)$ says that only the part of the displacement along the force counts, which is the handy form for the weight: whatever the route, only the change of height matters.

![The work of a constant force is $Fd\cos\theta$: only the component of the force along the displacement does work.](../../../figures/mechanics/work-and-energy/work-component.svg)

## Why force times distance

Why is this product, and not force times time, the one linked to energy? Take a particle of mass $m$ moving under a constant net force $\vec F$. By [Newton's second law](../newtonian-dynamics/newtons-laws.md) its acceleration $\vec a = \vec F/m$ is constant, so after a time $t$ its velocity and displacement are

$$
\vec v = \vec v_0 + \vec a\,t, \qquad \vec d = \vec v_0 t + \tfrac12\vec a\,t^2 .
$$

Square the velocity by taking its dot product with itself, and collect the terms in $t$:

$$
v^2 = v_0^2 + 2\,\vec v_0\cdot\vec a\,t + a^2t^2 = v_0^2 + 2\,\vec a\cdot\left(\vec v_0 t + \tfrac12\vec a\,t^2\right) = v_0^2 + 2\,\vec a\cdot\vec d .
$$

Multiplying by $m/2$ and using $m\vec a = \vec F$,

$$
\vec F\cdot\vec d = \tfrac12mv^2 - \tfrac12mv_0^2 .
$$

The time has dropped out. What $\vec F\cdot\vec d$ delivers is a change in the quantity $\tfrac12mv^2$, the [kinetic energy](kinetic-energy.md), and the dot product appears by itself. Force times time gives something different, the change of momentum, called [impulse](../newtonian-dynamics/impulse.md).

## The sign of the work

- **$0 \le \theta < 90^\circ$: $W > 0$.** The force has a component along the motion and gives energy to the body, as a horse does to a cart.
- **$\theta = 90^\circ$: $W = 0$.** A force perpendicular to the motion can turn the body but transfers no energy. Examples are the [normal force](../newtonian-dynamics/normal-force.md) on a body sliding over a fixed surface, the centripetal force in uniform circular motion, and the magnetic force on a charge.
- **$90^\circ < \theta \le 180^\circ$: $W < 0$.** The force has a component against the motion and takes energy from the body, as brakes and [kinetic friction](../newtonian-dynamics/kinetic-friction.md) on a fixed floor do.

Negative work done *on* a body is positive work done *by* it on something else. When you lower a suitcase, your hand does negative work on it: the suitcase is giving up energy, and your arm absorbs it.

## Several forces at once

When several constant forces act on a particle, the dot product distributes over their sum, so the works add:

$$
W_\text{net} = \vec F_\text{net}\cdot\vec d = \left(\sum_i\vec F_i\right)\cdot\vec d = \sum_i\vec F_i\cdot\vec d = \sum_i W_i .
$$

There are two routes to the same number: find the net force first, or add up the separate works. The second is usually easier, because works are plain numbers and many of them are zero.

## Worked example: a crate on a rope

A crate of mass $20\unit{kg}$ is pulled $5.0\unit{m}$ along a level floor by a rope inclined at $30^\circ$ above the horizontal, with tension $100\unit{N}$. Kinetic friction is $60\unit{N}$. The work of each force is

- rope: $100\cdot5.0\cdot\cos30^\circ = 433\unit{J}$;
- friction, opposite to the motion: $60\cdot5.0\cdot\cos180^\circ = -300\unit{J}$;
- weight ($20\cdot9.81 = 196\unit{N}$) and normal force ($196 - 100\sin30^\circ = 146\unit{N}$): both vertical, so zero.

![Left: the four forces on the crate, drawn to scale, and its displacement. Right: the work each one does over 5.0 m. The weight is the largest force and does no work at all, because it is perpendicular to the motion; the net work, +133 J, is what the crate gains.](../../../figures/mechanics/work-and-energy/work-of-each-force.svg)

The figure shows how little the size of a force says about its work. The net work is $433 - 300 = 133\unit{J}$. **Check** by the other route: the net force is horizontal, $100\cos30^\circ - 60 = 26.6\unit{N}$, and $26.6\cdot5.0 = 133\unit{J}$. If the crate starts from rest, $\tfrac12mv^2 = 133\unit{J}$ gives a final speed $v = \sqrt{2\cdot133/20} = 3.6\unit{m/s}$.

**A second example: climbing.** You carry a $15\unit{kg}$ suitcase up a flight of stairs $4.0\unit{m}$ high. The weight, $147\unit{N}$, points down, and the part of the displacement along it is $-4.0\unit{m}$, so gravity does $-589\unit{J}$ of work, whatever the slope of the stairs. If the suitcase starts and ends at rest, the net work is zero, so your hand has done $+589\unit{J}$.

## Common mistakes and limits

- **"I am tired, so I did work."** Holding a suitcase still does no work on it: its displacement is zero. Muscle fibres keep contracting and relaxing, which uses up chemical energy, but that energy ends up as heat in your body and not in the suitcase. Carrying it along a level corridor at constant velocity does no work on it either, since the supporting force is vertical.
- **Not saying which force.** "The work on the crate" is ambiguous. Always name the force, or say "net".
- **"Friction always does negative work."** Kinetic friction on a fixed floor does. But a box standing on a truck that speeds up is pushed forward by friction, which does positive work on it, seen from the road.
- **Forgetting the frame.** Displacement depends on the reference frame, so work does too. The [page on kinetic energy](kinetic-energy.md) shows how the energy balance still closes in every inertial frame.
- **Using the wrong displacement.** For extended bodies, what counts is the displacement of the point where the force is applied, which can differ from that of the centre of mass.

The formula itself holds only for a constant force and a straight displacement. When the force varies or the path bends, cut the path into short pieces, apply $\vec F\cdot\dd\vec r$ to each one, and add: that is the [work of a variable force](work-of-a-variable-force.md).

## Connections

Work rests on Newton's laws and the dot product. The link found above for a constant force becomes, for any force, the [work-energy theorem](work-energy-theorem.md). The rate at which work is done is [power](power.md), and [simple machines](simple-machines.md) trade force for distance while keeping their product fixed. Forces whose work does not depend on the route are [conservative](conservative-forces.md), and they lead to potential energy.
