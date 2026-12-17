---
id: thermodynamics/first-law/isothermal-process
title: "Isothermal process"
summary: "Expansion at constant temperature: pV = const and work n R T ln(V2/V1)."
prerequisites: [thermodynamics/first-law/ideal-gas-processes]
tags: [thermodynamics, ideal-gas, processes]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\"."
aliases: [trasformazione isoterma, processo isotermo]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In an **isothermal process** the temperature of the system stays constant. For a gas this requires good thermal contact with a reservoir and a slow process, so that heat can flow in or out as needed.

## Ideal gas

With $T$ constant, the ideal gas law gives $pV = nRT = \text{const}$ (Boyle's law): the path on the $p$–$V$ diagram is a hyperbola, an **isotherm**.

## Work

$$
W = \int_{V_1}^{V_2}\frac{nRT}{V}\,\dd V = nRT\ln\frac{V_2}{V_1} = nRT\ln\frac{p_1}{p_2}
$$

## Heat and energy

The internal energy of an ideal gas depends only on $T$, so $\Delta U = 0$ and, by the first law,

$$
Q = W = nRT\ln\frac{V_2}{V_1}
$$

In an isothermal expansion all the heat absorbed from the reservoir is converted into work; in a compression the work done on the gas is all given off as heat.

**Example.** $0.50\unit{mol}$ of gas at $300\unit{K}$ is compressed isothermally to one third of its volume: $W = 0.50\cdot8.314\cdot300\cdot\ln(1/3) \approx -1.37\unit{kJ}$ (work done on the gas), and the gas gives $1.37\unit{kJ}$ of heat to the reservoir.

## Entropy

The entropy change is $\Delta S = Q/T = nR\ln(V_2/V_1)$, positive for expansion ([entropy of an ideal gas](../second-law/entropy-of-an-ideal-gas.md)).

## Isothermal compressibility

The slope of an isotherm gives the isothermal compressibility $\kappa_T = -\frac1V(\partial V/\partial p)_T$; for an ideal gas $\kappa_T = 1/p$. Isotherms are less steep than [adiabats](adiabatic-process.md) through the same point, by the factor $\gamma$.

## In practice

Slow processes in contact with large bodies are nearly isothermal: the breathing of a closed room through cracks, the slow compression of air in a bicycle tyre left in the sun. Fast processes, such as sound waves, are closer to adiabatic. The two isothermal steps of the [Carnot cycle](../second-law/carnot-cycle.md) are where it exchanges heat with its reservoirs.
