---
id: mechanics/work-and-energy/work-energy-theorem
title: "Work-energy theorem"
summary: "The total work on a particle equals the change in its kinetic energy."
prerequisites: [mechanics/work-and-energy/kinetic-energy, mechanics/work-and-energy/work-of-a-variable-force]
tags: [dynamics, energy, work]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.1 \"Work, Power, and the Work–Energy Theorem\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Energy transferred to a particle\"."
aliases: ["teorema dell'energia cinetica", teorema delle forze vive]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **work-energy theorem** states that the work done by the net force on a particle equals the change of its [kinetic energy](kinetic-energy.md):

$$
W_\text{net} = K_B - K_A = \tfrac12 m v_B^2 - \tfrac12 m v_A^2
$$

## Proof

Along any path from $A$ to $B$, using Newton's second law $\vec F_\text{net} = m\,\dd\vec v/\dd t$ and $\dd\vec r = \vec v\,\dd t$:

$$
W_\text{net} = \int_A^B\vec F_\text{net}\cdot\dd\vec r = \int m\frac{\dd\vec v}{\dd t}\cdot\vec v\,\dd t = \int \frac{\dd}{\dd t}\left(\tfrac12 m\,\vec v\cdot\vec v\right)\dd t = \tfrac12 m v_B^2 - \tfrac12 m v_A^2
$$

The key step uses $\frac{\dd}{\dd t}(\vec v\cdot\vec v) = 2\vec v\cdot\dot{\vec v}$. Only the speed enters: forces perpendicular to the velocity change the direction but not the kinetic energy.

## Using the theorem

The theorem replaces the vector equation of motion with a scalar equation, which is often enough when the question is "how fast" rather than "when".

**Example.** A sled slides down a $12\unit{m}$ long slope inclined at $25^\circ$, starting at $2.0\unit{m/s}$, with $\mu_k = 0.10$. The work per unit mass of gravity is $g\,L\sin25^\circ = 9.81\cdot12\cdot0.423 \approx 49.8\unit{J/kg}$, of friction $-\mu_k g L\cos25^\circ \approx -10.7\unit{J/kg}$, of the normal force zero. So $\frac12 v_B^2 = \frac12\cdot4.0 + 49.8 - 10.7 = 41.1$, and $v_B \approx 9.1\unit{m/s}$. The mass cancels.

## Systems of particles

For a system, the theorem holds with **all** forces, internal and external:

$$
\sum_i W_i^\text{ext} + \sum_i W_i^\text{int} = \Delta K
$$

Internal forces cancel in the momentum balance but not, in general, in the energy balance: when two skaters push each other apart, the internal forces do positive work on both and create kinetic energy, while total momentum stays zero.

## Extended bodies

For a body that deforms or rotates, the work of a force is computed with the displacement of the point where it is applied. A useful companion is the "center-of-mass equation" $\vec F^\text{ext}\cdot\dd\vec r_\text{cm} = \dd(\frac12 Mv_\text{cm}^2)$, which follows from $\vec F^\text{ext} = M\vec a_\text{cm}$ but is not the energy balance: when you jump, the floor does no work on you (its contact point does not move), yet your center-of-mass kinetic energy increases at the expense of chemical energy.
