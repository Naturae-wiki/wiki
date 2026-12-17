---
id: mechanics/angular-momentum/angular-momentum-of-a-system
title: "Angular momentum of a system"
summary: "Total angular momentum of a system of particles and the role of internal forces."
prerequisites: [mechanics/angular-momentum/conservation-of-angular-momentum, mechanics/newtonian-dynamics/systems-of-particles]
tags: [dynamics, rotation, angular-momentum, systems]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"Two Theorems About Angular Momentum\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Conservation of Angular Momentum\"."
aliases: [momento angolare di un sistema]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For a system of particles, the total angular momentum changes only because of external torques: the internal forces, whatever they are, cancel out in pairs.

## Total angular momentum

$$
\vec L_O = \sum_i \vec r_i\times m_i\vec v_i
$$

## The theorem for systems

Differentiating and splitting forces into external and internal ($\vec F_{ij}$ exerted on $i$ by $j$):

$$
\frac{\dd\vec L_O}{\dd t} = \sum_i\vec r_i\times\vec F_i^\text{ext} + \sum_{i\neq j}\vec r_i\times\vec F_{ij}
$$

Group the internal terms in pairs: $\vec r_i\times\vec F_{ij} + \vec r_j\times\vec F_{ji} = (\vec r_i - \vec r_j)\times\vec F_{ij}$, using the third law $\vec F_{ji} = -\vec F_{ij}$. If internal forces are **central**, i.e. directed along the line joining the two particles (the strong form of the third law), this is zero. Hence

$$
\frac{\dd\vec L_O}{\dd t} = \vec\tau_O^\text{ext}
$$

for $O$ fixed in an inertial frame.

## About the center of mass

The same equation holds about the **center of mass**, even when it accelerates:

$$
\frac{\dd\vec L_\text{cm}}{\dd t} = \vec\tau_\text{cm}^\text{ext}
$$

where $\vec L_\text{cm}$ is computed with positions and velocities relative to the center of mass. This is what allows a thrown object to be analysed as a translation of the center of mass plus a rotation about it.

**Proof sketch.** Write $\vec r_i = \vec r_\text{cm} + \vec r_i^{\,*}$. The fictitious force $-m_i\vec a_\text{cm}$ in the center-of-mass frame has total torque $-\left(\sum m_i\vec r_i^{\,*}\right)\times\vec a_\text{cm} = \vec 0$ about the center of mass, since $\sum m_i\vec r_i^{\,*} = \vec 0$.

## Spin and orbital angular momentum

The total angular momentum about $O$ splits into the angular momentum of the center of mass and that about the center of mass (second of [Koenig's theorems](koenigs-theorems.md)):

$$
\vec L_O = \vec r_\text{cm}\times M\vec v_\text{cm} + \vec L_\text{cm}
$$

For the Earth, the first term is its **orbital** angular momentum around the Sun, the second its **spin** about its own axis.

## Consequences

- An isolated system cannot change its total angular momentum by internal means. A cat dropped upside down still lands on its feet, but it does so by changing its shape, rotating front and back halves in opposite directions so that the total angular momentum stays zero.
- A helicopter's main rotor would make the body spin the other way; the tail rotor provides an external torque (from the air) to prevent it.
