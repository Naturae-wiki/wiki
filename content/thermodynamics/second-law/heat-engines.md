---
id: thermodynamics/second-law/heat-engines
title: "Heat engines"
summary: "Engines working between reservoirs, with thermal efficiency eta = W/Q_h."
prerequisites: [thermodynamics/first-law/cyclic-processes]
tags: [thermodynamics, heat-engines, efficiency]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Heat engines\" and \"More about Heat Engines\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.4 \"Applications of Thermodynamics: Heat Engines, Heat Pumps, and Refrigerators\"."
aliases: [macchine termiche]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **heat engine** is a device that, working in a cycle, takes heat from a hot body, converts part of it into work and rejects the rest to a colder body. Steam turbines, car engines and jet engines are heat engines.

## Energy balance

Per cycle the engine absorbs heat $Q_h > 0$ from a hot reservoir at $T_h$, does work $W > 0$ and rejects heat $Q_c > 0$ to a cold reservoir at $T_c$. Since the working substance returns to its initial state, the [first law for a cycle](../first-law/cyclic-processes.md) gives

$$
W = Q_h - Q_c
$$

![Energy flow in a heat engine: heat $Q_h$ from the hot reservoir is split into work $W$ and rejected heat $Q_c$.](../../../figures/thermodynamics/second-law/heat-engine-diagram.svg)

## Thermal efficiency

$$
\eta = \frac{W}{Q_h} = 1 - \frac{Q_c}{Q_h}
$$

the fraction of the input heat converted into work. The first law alone would allow $\eta = 1$; experience shows that every engine rejects some heat. The [Kelvin–Planck statement](kelvin-planck-statement.md) of the second law turns this into a principle, and [Carnot's theorem](carnot-theorem.md) gives the maximum possible efficiency, $1 - T_c/T_h$.

## Typical efficiencies

| Engine | $\eta$ |
|---|---|
| steam engine (19th century) | $5$ – $15\,\%$ |
| petrol car engine | $25$ – $35\,\%$ |
| diesel engine | $35$ – $45\,\%$ |
| coal power plant | about $40\,\%$ |
| combined-cycle gas plant | up to $60\,\%$ |

**Example.** A power plant produces $500\unit{MW}$ of electricity with $\eta = 0.38$. It burns fuel at the rate $500/0.38 \approx 1.32\unit{GW}$ and rejects $\approx 0.82\unit{GW}$ of heat to the river or the atmosphere through its cooling towers.

## Reservoirs

A **heat reservoir** is a body so large that absorbing or giving heat does not change its temperature: the atmosphere, the sea, the combustion gases kept at a steady temperature by burning fuel. Real engines exchange heat with bodies whose temperatures vary, which lowers their efficiency below that of an ideal engine between the extreme temperatures.

## Internal and external combustion

In an external-combustion engine (steam engine, steam turbine) the working fluid is heated through a wall. In an internal-combustion engine (petrol, diesel, gas turbine) the fuel burns inside the working fluid. Their idealized cycles are the [Otto](otto-cycle.md), [Diesel](diesel-cycle.md), and [Stirling and Brayton](stirling-and-brayton-cycles.md) cycles.
