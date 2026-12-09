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
**Work** is the amount of energy a force transfers to or from a body as the body moves. It is the bridge between forces and energy.

## Constant force, straight displacement

If a constant force $\vec F$ acts on a body whose point of application moves by a straight displacement $\vec d$, the work done by the force is

$$
W = \vec F\cdot\vec d = Fd\cos\theta
$$

where $\theta$ is the angle between force and displacement and $\cdot$ is the [dot product](../../geometry/vector-algebra/dot-product.md). Work is a scalar. Its SI unit is the **joule**: $1\unit{J} = 1\unit{N\,m} = 1\unit{kg\,m^2/s^2}$, dimensions $[M][L]^2[T]^{-2}$.

## Sign of the work

- $0 \le \theta < 90^\circ$: $W > 0$, the force gives energy to the body (a horse pulling a cart).
- $\theta = 90^\circ$: $W = 0$. A force perpendicular to the motion does no work: the [normal force](../newtonian-dynamics/normal-force.md) on a body sliding on a fixed surface, the centripetal force in uniform circular motion, the magnetic force on a charge.
- $90^\circ < \theta \le 180^\circ$: $W < 0$, the force takes energy from the body ([kinetic friction](../newtonian-dynamics/kinetic-friction.md), brakes).

![The work of a constant force is $Fd\cos\theta$: only the component of the force along the displacement does work.](../../../figures/mechanics/work-and-energy/work-component.svg)

## No displacement, no work

Holding a heavy suitcase still does no work on the suitcase, even though it is tiring: the muscles convert chemical energy into heat, but no energy is transferred to the suitcase. Carrying it horizontally at constant velocity does no work on it either, since the force is vertical and the displacement horizontal.

## Work of several forces

The work of the net force equals the sum of the works of the individual forces:

$$
W_\text{net} = \vec F_\text{net}\cdot\vec d = \sum_i \vec F_i\cdot\vec d
$$

**Example.** A $20\unit{kg}$ crate is pulled $5.0\unit{m}$ along a level floor by a rope at $30^\circ$ with tension $100\unit{N}$; kinetic friction is $60\unit{N}$. The rope does $100\cdot5.0\cdot\cos30^\circ \approx 433\unit{J}$, friction $-300\unit{J}$, weight and normal force zero. The net work is $133\unit{J}$, which by the [work-energy theorem](work-energy-theorem.md) becomes kinetic energy of the crate.

## Beyond constant forces

If the force varies or the path is curved, the work is an integral along the path: see [work of a variable force](work-of-a-variable-force.md). For extended bodies, what matters is the displacement of the point where the force is applied, which can differ from that of the center of mass.
