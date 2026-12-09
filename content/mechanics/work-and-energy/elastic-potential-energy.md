---
id: mechanics/work-and-energy/elastic-potential-energy
title: "Elastic potential energy"
summary: "The energy stored in a stretched spring, (1/2) k x^2."
prerequisites: [mechanics/work-and-energy/potential-energy, mechanics/newtonian-dynamics/spring-force]
tags: [dynamics, energy, springs]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.5 \"Simple Harmonic Motion\": energy in a spring."
aliases: [energia potenziale elastica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A stretched or compressed spring stores energy, which it gives back as it returns to its natural length. For an ideal spring of constant $k$ deformed by $x$ from its natural length,

$$
U = \tfrac12 k x^2
$$

## Derivation

The [spring force](../newtonian-dynamics/spring-force.md) $F_x = -kx$ depends only on position, so it is conservative. Choosing $U = 0$ at $x = 0$,

$$
U(x) = -\int_0^x(-kx')\,\dd x' = \tfrac12 kx^2
$$

It is the area of the triangle under the graph of the external force $kx$ needed to stretch the spring slowly.

## Properties

- $U \ge 0$ and is the same for stretching and compressing by the same amount.
- Doubling the deformation quadruples the stored energy.
- The graph of $U(x)$ is a parabola, the prototype of a potential well: a body attached to the spring oscillates between the turning points where $U = E$ ([harmonic oscillator](../oscillations/energy-of-the-harmonic-oscillator.md)).

**Example.** A spring gun with $k = 400\unit{N/m}$ compressed by $5.0\unit{cm}$ stores $\frac12\cdot400\cdot0.050^2 = 0.50\unit{J}$. Fired horizontally without friction, it launches a $10\unit{g}$ ball at $v = \sqrt{2U/m} = 10\unit{m/s}$.

## Springs and gravity together

A mass $m$ hanging from a vertical spring is in equilibrium at extension $x_0 = mg/k$. Measuring the displacement $s$ from this equilibrium, the sum of elastic and gravitational energy is

$$
\tfrac12 k(x_0 + s)^2 - mg\,s = \tfrac12 k s^2 + \text{const}
$$

so the hanging mass behaves like a horizontal spring with the same $k$, with gravity only shifting the equilibrium.

## Real springs and materials

Hooke's law, and hence $\frac12 kx^2$, holds only within the elastic limit. In a deformed solid the elastic energy is distributed through the material, with a density proportional to stress times strain. Every potential energy near a minimum is approximately quadratic, which is why $\frac12 kx^2$ appears throughout physics, from molecular bonds to the [small oscillations](../oscillations/small-oscillations.md) of any stable system.
