---
id: thermodynamics/first-law/first-law-of-thermodynamics
title: "First law of thermodynamics"
summary: "Energy conservation for thermodynamic systems: dU = delta Q - delta W, and its sign conventions."
prerequisites: [thermodynamics/first-law/internal-energy]
tags: [thermodynamics, energy, conservation-laws]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Summary of the laws of thermodynamics\"."
aliases: [primo principio della termodinamica, prima legge della termodinamica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **first law of thermodynamics** is the law of conservation of energy, extended to include heat. The change in a system's internal energy equals the heat it absorbs minus the work it does:

$$
\Delta U = Q - W
$$

or, for an infinitesimal step, $\dd U = \delta Q - \delta W$.

## Sign conventions

- $Q > 0$: heat flows **into** the system.
- $W > 0$: the system does work **on** the surroundings (e.g. it expands).

With the opposite convention for work (work done **on** the system, common in chemistry and in some countries), the law reads $\Delta U = Q + W$. The physics is the same.

## Content

$U$ is a state function; $Q$ and $W$ are not. Along different paths between the same two states, $Q$ and $W$ can each take very different values, but their difference $Q - W$ is always the same. The notation $\delta Q$, $\delta W$ for small amounts recalls that they are not differentials of functions of the state.

For a [quasi-static](quasi-static-processes.md) process of a fluid, $\delta W = p\,\dd V$ and

$$
\dd U = \delta Q - p\,\dd V
$$

## Special processes

| Process | Condition | First law |
|---|---|---|
| isolated system | $Q = W = 0$ | $\Delta U = 0$ |
| adiabatic | $Q = 0$ | $\Delta U = -W$ |
| isochoric | $W = 0$ | $\Delta U = Q$ |
| cyclic | $\Delta U = 0$ | $Q = W$ |

**Example.** A gas absorbs $500\unit{J}$ of heat while expanding and doing $200\unit{J}$ of work: $\Delta U = +300\unit{J}$. If instead it is compressed adiabatically with $200\unit{J}$ of work done on it ($W = -200\unit{J}$), $\Delta U = +200\unit{J}$ and its temperature rises, which is why a bicycle pump gets warm.

## Perpetual motion of the first kind

A machine that produces work indefinitely without any input of energy (operating in a cycle, $\Delta U = 0$, $W > 0$, $Q = 0$) would violate the first law. The law forbids such **perpetual motion machines of the first kind**. A machine that converts heat entirely into work in a cycle does not violate the first law, but is forbidden by the [second law](../second-law/kelvin-planck-statement.md).

## History

The law was established in the 1840s by Mayer, Joule and Helmholtz, who showed that heat, work, chemical and electrical energy are interconvertible in fixed ratios. It generalizes [conservation of mechanical energy](../../mechanics/work-and-energy/conservation-of-mechanical-energy.md): the "lost" mechanical energy in friction reappears as internal energy.
