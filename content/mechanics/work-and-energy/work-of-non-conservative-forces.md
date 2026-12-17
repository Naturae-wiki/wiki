---
id: mechanics/work-and-energy/work-of-non-conservative-forces
title: "Work of non-conservative forces"
summary: "The change in mechanical energy equals the work of non-conservative forces such as friction."
prerequisites: [mechanics/work-and-energy/conservation-of-mechanical-energy, mechanics/newtonian-dynamics/kinetic-friction]
tags: [dynamics, energy, friction]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.2 \"Mechanical Energy and Conservation of Energy\": non-conservative forces and friction."
aliases: [lavoro delle forze non conservative]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When non-conservative forces such as friction, drag or a pushing hand do work, mechanical energy is not conserved. The change in mechanical energy equals exactly the work they do.

## The energy balance

Split the forces on a body into conservative ones, whose work is $-\Delta U$, and non-conservative ones, with total work $W_\text{nc}$. The [work-energy theorem](work-energy-theorem.md) gives $\Delta K = -\Delta U + W_\text{nc}$, i.e.

$$
\Delta E = \Delta(K + U) = W_\text{nc}
$$

- $W_\text{nc} < 0$ for friction and drag: mechanical energy is dissipated, mostly into internal energy (heating) of the surfaces and of the fluid.
- $W_\text{nc} > 0$ when an engine, a muscle or a motor pushes: chemical or electrical energy becomes mechanical.

## Friction along a path

For [kinetic friction](../newtonian-dynamics/kinetic-friction.md) of constant magnitude $f_k$ along a path of length $s$, $W_\text{nc} = -f_k s$. Unlike the work of conservative forces, it depends on the length of the path, not only on its end points.

**Example.** A $2.0\unit{kg}$ block slides down a ramp from a height of $1.5\unit{m}$, starting from rest, and reaches the bottom at $4.0\unit{m/s}$. Mechanical energy has gone from $mgh = 29.4\unit{J}$ to $\frac12mv^2 = 16.0\unit{J}$: friction did $-13.4\unit{J}$ of work. If the ramp is $3.0\unit{m}$ long, the average friction force was $13.4/3.0 \approx 4.5\unit{N}$.

## Where the energy goes

Total energy is always conserved. The energy "lost" to friction is found as a temperature rise of the sliding surfaces; drag warms the air; an inelastic collision heats and deforms the bodies. Accounting for this internal energy as well leads to the [first law of thermodynamics](../../thermodynamics/first-law/first-law-of-thermodynamics.md). The conversion is one-way in practice: heat cannot be fully turned back into work, a consequence of the [second law](../../thermodynamics/second-law/kelvin-planck-statement.md).

## Friction between two moving bodies

For friction between two surfaces that both move, the total work of the pair of friction forces is $-f_k\,s_\text{rel}$, where $s_\text{rel}$ is the sliding distance between the surfaces. It is always negative, even if friction does positive work on one of the bodies (as on a box carried by an accelerating truck bed while it slips).
