---
id: thermodynamics/temperature-and-heat/heat-capacity
title: "Heat capacity"
summary: "Heat capacity, specific heat and molar heat, and how they depend on the process."
prerequisites: [thermodynamics/temperature-and-heat/heat]
tags: [thermodynamics, heat-capacity, specific-heat]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": heat capacity, specific heat, table of values."
aliases: [capacità termica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **heat capacity** of a body tells how much heat is needed to raise its temperature by one kelvin.

## Definitions

$$
C = \frac{\delta Q}{\dd T}
$$

in $\mathrm{J/K}$. It is extensive. Per unit mass it is the **specific heat** $c = C/m$, in $\mathrm{J/(kg\,K)}$; per mole, the **molar heat capacity** $C_m = C/n$, in $\mathrm{J/(mol\,K)}$. For a temperature change $\Delta T$ without phase change,

$$
Q = mc\,\Delta T
$$

(if $c$ is approximately constant over the range).

## It depends on the process

Because heat depends on the path, so does $C$. The two most important are

$$
C_V = \left(\frac{\delta Q}{\dd T}\right)_V, \qquad C_p = \left(\frac{\delta Q}{\dd T}\right)_p
$$

At constant pressure part of the heat goes into work of expansion, so $C_p > C_V$. For solids and liquids the difference is small (a few per cent); for gases it is large: $C_p - C_V = R$ per mole for an ideal gas ([specific heats of gases](../first-law/specific-heats-of-gases.md)). In an isothermal process the heat capacity is infinite, in an adiabatic one zero.

## Typical values

| Substance | $c$ ($\mathrm{J/(kg\,K)}$) |
|---|---|
| water | $4186$ |
| ice | $2090$ |
| air ($c_p$) | $1005$ |
| aluminium | $900$ |
| iron | $450$ |
| copper | $385$ |
| lead | $129$ |

Water's large specific heat makes seas and lakes moderate the climate and makes water an effective coolant.

**Example.** Heating $1.5\unit{kg}$ of water from $20$ to $100^\circ\mathrm{C}$ needs $1.5\cdot4186\cdot80 \approx 0.50\unit{MJ}$; a $2\unit{kW}$ kettle does it in about $4\unit{min}$, neglecting losses.

## Dulong–Petit law

Many solid elements at room temperature have a molar heat capacity close to

$$
C_m \approx 3R \approx 25\unit{J/(mol\,K)}
$$

the **Dulong–Petit law**. It follows from [equipartition](../kinetic-theory-of-gases/equipartition-of-energy.md): each atom vibrates in three dimensions, with $\frac12k_\text{B}T$ of kinetic and $\frac12k_\text{B}T$ of potential energy per direction. Lead, with large atoms, fits well: $129\unit{J/(kg\,K)}\times0.207\unit{kg/mol} \approx 26.7\unit{J/(mol\,K)}$.

## Low temperatures

At low temperatures heat capacities fall towards zero, contradicting equipartition. Einstein (1907) and Debye (1912) explained this with the quantization of vibrational energy: modes with $\hbar\omega \gg k_\text{B}T$ are "frozen out". This was one of the first successes of quantum theory and is required by the [third law](../thermodynamic-potentials/third-law.md).
