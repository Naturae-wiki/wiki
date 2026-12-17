---
id: mechanics/newtonian-dynamics/spring-force
title: "Spring force and Hooke's law"
summary: "The restoring force of an ideal spring, F = -k x, and springs in series and in parallel."
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, elasticity, springs]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Objects Under Strain\": Hooke's law."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.5 \"Simple Harmonic Motion\": Hooke's law and spring constant."
aliases: [forza elastica e legge di Hooke, legge di Hooke, forza elastica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A spring stretched or compressed from its natural length pulls or pushes back. For small deformations the force is proportional to the deformation: this is **Hooke's law**.

## Hooke's law

Let $x$ be the extension of the spring from its natural length ($x > 0$ stretched, $x < 0$ compressed). The force the spring exerts on the body attached to its end is

$$
F = -k x
$$

The **spring constant** $k$, in $\mathrm{N/m}$, measures the stiffness. The minus sign says the force is **restoring**: it points back towards the natural length. In vector form, for a spring along $\vers{u}$, $\vec F = -k x\,\vers{u}$.

![Hooke's law: the spring force is proportional to the extension and opposite to it. Beyond the elastic limit the straight line no longer holds.](../../../figures/mechanics/newtonian-dynamics/hookes-law.svg)

## Measuring k

Hang a mass $m$ from the spring. At equilibrium $kx_0 = mg$, so $k = mg/x_0$. **Example.** A $0.50\unit{kg}$ mass stretches a spring by $4.0\unit{cm}$: $k = 0.50\cdot9.81/0.040 \approx 123\unit{N/m}$.

## Springs in series and in parallel

- **Parallel** (side by side, same extension): the forces add, $k = k_1 + k_2$.
- **Series** (end to end, same force): the extensions add, $x = F/k_1 + F/k_2$, so

$$
\frac1k = \frac1{k_1} + \frac1{k_2}
$$

Cutting a spring in half doubles its constant.

## Range of validity

Hooke's law is a linear approximation. Any smooth force that vanishes at an equilibrium point is approximately linear for small displacements, which is why it applies to so many systems: this is the basis of [small oscillations](../oscillations/small-oscillations.md). Beyond the **elastic limit** a real spring deforms permanently. In materials the same law is written in terms of stress and strain, with Young's modulus (linear elasticity).

## Consequences

- A mass on a spring performs [simple harmonic motion](../oscillations/harmonic-oscillator.md) with $\omega = \sqrt{k/m}$.
- The force is conservative, with [elastic potential energy](../work-and-energy/elastic-potential-energy.md) $\frac12 kx^2$.
