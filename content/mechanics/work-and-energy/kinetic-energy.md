---
id: mechanics/work-and-energy/kinetic-energy
title: "Kinetic energy"
summary: "The energy of motion, (1/2) m v^2, and its dependence on the reference frame."
prerequisites: [mechanics/work-and-energy/work]
tags: [dynamics, energy]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Kinetic energy\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.1 \"Work, Power, and the Work–Energy Theorem\": kinetic energy."
aliases: [energia cinetica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Kinetic energy** is the energy a body has because it moves. For a particle of mass $m$ and speed $v$,

$$
K = \tfrac12 m v^2
$$

It is a scalar, never negative, measured in joules. It depends on the square of the speed, not on the direction of motion.

## Where the formula comes from

Kinetic energy is defined so that the work done by the net force equals its change. Accelerating a particle from rest with a constant force $F$ over a distance $d$ takes work $Fd = mad$, and from [uniformly accelerated motion](../kinematics/uniformly-accelerated-motion.md), $v^2 = 2ad$. Hence $Fd = \frac12 mv^2$. The general proof, for any force and path, is the [work-energy theorem](work-energy-theorem.md).

## Scaling

- Doubling the mass doubles $K$; doubling the speed quadruples it. A car at $100\unit{km/h}$ has about twice the kinetic energy of the same car at $70\unit{km/h}$, and needs about twice the braking distance.
- **Example.** A $0.145\unit{kg}$ baseball at $40\unit{m/s}$: $K = 116\unit{J}$. A $1500\unit{kg}$ car at $25\unit{m/s}$: $K \approx 469\unit{kJ}$.

## Kinetic energy and momentum

With $\vec p = m\vec v$,

$$
K = \frac{p^2}{2m}
$$

For the same momentum, a lighter body has more kinetic energy: in a recoil, the bullet takes almost all the energy and the gun almost none.

## Dependence on the frame

Since velocity depends on the frame of reference, so does kinetic energy. A cup of coffee on a train has zero kinetic energy in the train's frame and a large one in the ground's frame. Energy conservation holds in every inertial frame, but the values of the energies differ. For a system of particles, the kinetic energy is smallest in the [center-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md).

## Relativistic limit

At speeds close to the speed of light $c$, the kinetic energy is $(\gamma - 1)mc^2$ with $\gamma = 1/\sqrt{1 - v^2/c^2}$. Expanding for $v \ll c$, $(\gamma - 1)mc^2 \approx \frac12 mv^2 + \frac38 mv^4/c^2 + \dots$: the Newtonian formula is the first term.
