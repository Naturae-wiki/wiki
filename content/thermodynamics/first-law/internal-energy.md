---
id: thermodynamics/first-law/internal-energy
title: "Internal energy"
summary: "The state function whose change is fixed by adiabatic work: Joule's experiments."
prerequisites: [thermodynamics/first-law/thermodynamic-work, thermodynamics/temperature-and-heat/heat]
tags: [thermodynamics, energy, state-functions]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\": internal energy."
aliases: [energia interna]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **internal energy** $U$ of a system is the total energy of its microscopic constituents: kinetic energy of their random motion and potential energy of their interactions, measured in the frame where the system as a whole is at rest. It is a state function.

## Operational definition

Thermodynamics defines $U$ without reference to molecules, through Joule's experiments. Enclose a system in adiabatic walls, so no heat can enter or leave. Then the work needed to take it from a state A to a state B is found to be the **same** whatever the means: stirring, compressing, passing a current through a resistor. This adiabatic work defines the change of a state function:

$$
U_B - U_A = -W_\text{ad}
$$

(with $W$ the work done **by** the system). Only differences of $U$ are defined.

## Heat as the remainder

If the walls are not adiabatic, the work done between the same two states is in general different. The difference is the energy that crossed the boundary as heat:

$$
Q = \Delta U + W
$$

This is the [first law of thermodynamics](first-law-of-thermodynamics.md), and it is in fact the thermodynamic definition of heat.

## Microscopic content

- For a monatomic ideal gas, $U = \frac32nRT$: only translational kinetic energy.
- For a diatomic ideal gas at room temperature, $U = \frac52nRT$, including rotation ([equipartition of energy](../kinetic-theory-of-gases/equipartition-of-energy.md)).
- For any ideal gas, $U$ depends only on $T$ ([free expansion](free-expansion.md)).
- For real gases, liquids and solids, $U$ also depends on volume, because the potential energy of interaction depends on the distances between molecules.

## State function

Because $U$ depends only on the state, its change around any closed cycle is zero, $\oint\dd U = 0$, and its change between two states is the same along every path. This makes it possible to compute $\Delta U$ along a convenient path even when the real process is complicated.

**Example.** $2.0\unit{mol}$ of helium is heated from $300$ to $400\unit{K}$, by any process whatever. $\Delta U = \frac32\cdot2.0\cdot8.314\cdot100 \approx 2.49\unit{kJ}$.
