---
id: mechanics/gravitation-and-central-forces/gravitational-potential
title: "Gravitational potential"
summary: "The potential energy per unit mass of the gravitational field, -GM/r for a point mass."
prerequisites: [mechanics/gravitation-and-central-forces/gravitational-field, mechanics/work-and-energy/potential-energy]
tags: [gravity, energy, potential]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Gravitational energy in general\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Work and Potential Energy\"."
aliases: [potenziale gravitazionale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **gravitational potential** $\phi(\vec r)$ is the gravitational potential energy per unit mass at a point. It is a scalar field from which the [gravitational field](gravitational-field.md) follows by differentiation.

## Point mass

The work done by the gravity of a mass $M$ on a test mass $m$ moving radially from $r_1$ to $r_2$ is $GMm(1/r_2 - 1/r_1)$. Choosing zero potential energy at infinite separation,

$$
U(r) = -\frac{GMm}{r}, \qquad \phi(r) = -\frac{GM}{r}
$$

The potential energy is negative everywhere and rises towards zero as the masses separate: the masses are **bound**, and work must be done to pull them apart.

## Field from potential

$$
\vec g = -\nabla\phi
$$

For $\phi = -GM/r$ this gives $\vec g = -GM\,\vers{r}/r^2$. The potential of several masses is the sum of their potentials, a simpler (scalar) superposition than adding fields.

![Gravitational potential energy $-GMm/r$ outside a planet of radius $R$, and its linear approximation $mgh$ near the surface.](../../../figures/mechanics/gravitation-and-central-forces/gravitational-potential.svg)

## Near the surface

Expanding $-GMm/(R + h)$ for $h \ll R$ recovers $U \approx \text{const} + mgh$ with $g = GM/R^2$: the uniform-field result [mgh](../work-and-energy/gravitational-potential-energy-near-the-earth.md) is a local approximation of the $1/r$ potential.

## Uses

- **Escape velocity**: a body escapes if its kinetic energy exceeds $|U|$ ([escape velocity](escape-velocity.md)).
- **Orbital energy**: the total energy of an orbit fixes its size ([orbital energy](orbital-energy.md)).
- **Equipotential surfaces**: the ocean surface is, to a good approximation, an equipotential of gravity plus the centrifugal potential (the geoid).

**Example.** Moving a $1000\unit{kg}$ satellite from the Earth's surface ($R = 6.37\times10^6\unit{m}$) to an altitude of $400\unit{km}$ raises its potential energy by $GM_\oplus m\,(1/R - 1/(R + h)) \approx 3.7\times10^9\unit{J}$, about $6\,\%$ less than $mgh = 3.9\times10^9\unit{J}$.

## Poisson's equation

For a continuous mass density $\rho$, the potential obeys

$$
\nabla^2\phi = 4\pi G\rho
$$

the differential form of [Gauss's law for gravity](gausss-law-for-gravity.md), the same equation as in electrostatics with the opposite sign.
