---
id: mechanics/work-and-energy/potential-energy
title: "Potential energy"
summary: "The energy of configuration associated with a conservative force, defined up to a constant."
prerequisites: [mechanics/work-and-energy/conservative-forces]
tags: [dynamics, energy, potential-energy]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Potential Energy: Energy of Distance or Closeness\", \"All Energy is Potential or Kinetic\" and \"Work and Potential Energy\"."
aliases: [energia potenziale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Potential energy** is the energy associated with the configuration of a system: the positions of its parts relative to each other. It exists only for [conservative forces](conservative-forces.md).

## Definition

For a conservative force $\vec F$, the change in potential energy between two positions is minus the work done by the force:

$$
\Delta U = U_B - U_A = -W_{A\to B} = -\int_A^B\vec F\cdot\dd\vec r
$$

When the force does positive work (a stone falling), the potential energy decreases; when an external agent does work against the force (lifting the stone slowly), the potential energy increases by that amount.

## Only differences matter

The definition fixes $U$ only up to an additive constant. The choice of the reference point where $U = 0$ is a convention and has no physical consequences: forces and energy differences are unchanged. Common choices:

- uniform gravity: $U = 0$ at the floor or at the ground;
- springs: $U = 0$ at the natural length;
- universal gravitation and Coulomb forces: $U = 0$ at infinite separation.

## Potential energy belongs to the system

The gravitational potential energy $mgh$ is not a property of the stone alone but of the stone–Earth system: it depends on their separation. Likewise the energy of a spring belongs to the spring. Saying "the stone has potential energy" is a convenient shorthand when the Earth's motion can be neglected.

## Main examples

| Force | $U$ |
|---|---|
| uniform gravity | [$mgy$](gravitational-potential-energy-near-the-earth.md) |
| spring | [$\tfrac12 kx^2$](elastic-potential-energy.md) |
| universal gravitation | $-GMm/r$ ([gravitational potential](../gravitation-and-central-forces/gravitational-potential.md)) |
| Coulomb force | $q_1q_2/(4\pi\varepsilon_0 r)$ |

## Microscopic meaning

At the atomic level, chemical energy, the energy stored in a stretched rubber band or a compressed gas, and nuclear energy are all potential energies of interacting particles: electrical in the first cases, nuclear in the last. Together with kinetic energy, they account for all forms of energy in mechanics.

The force is recovered from the potential energy by differentiation: see [force from potential energy](force-and-potential-energy.md).
