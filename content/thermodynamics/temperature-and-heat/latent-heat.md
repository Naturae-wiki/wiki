---
id: thermodynamics/temperature-and-heat/latent-heat
title: "Latent heat and phase changes"
summary: "Heat absorbed or released at constant temperature during melting, boiling and sublimation."
prerequisites: [thermodynamics/temperature-and-heat/calorimetry]
tags: [thermodynamics, phase-transitions, heat]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.3 \"Phase Change and Latent Heat\"."
aliases: [calore latente e transizioni di fase, calore latente, cambiamenti di stato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When a substance melts, boils or sublimes, it absorbs heat **without changing its temperature**. This heat, which goes into breaking the bonds between molecules, is the **latent heat** ("hidden" heat).

## Definition

The heat needed to change the phase of a mass $m$ at constant temperature and pressure is

$$
Q = mL
$$

with $L$ the **specific latent heat** of the transition, in $\mathrm{J/kg}$: $L_f$ for fusion (melting), $L_v$ for vaporization, $L_s$ for sublimation. The same heat is released in the reverse transition (freezing, condensation).

| Substance | melting point | $L_f$ (kJ/kg) | boiling point | $L_v$ (kJ/kg) |
|---|---|---|---|---|
| water | $0^\circ\mathrm{C}$ | $334$ | $100^\circ\mathrm{C}$ | $2256$ |
| ethanol | $-114^\circ\mathrm{C}$ | $108$ | $78^\circ\mathrm{C}$ | $855$ |
| lead | $327^\circ\mathrm{C}$ | $24.5$ | $1750^\circ\mathrm{C}$ | $871$ |
| nitrogen | $-210^\circ\mathrm{C}$ | $25.5$ | $-196^\circ\mathrm{C}$ | $201$ |

(at atmospheric pressure)

## Heating curve

Heating ice at a constant rate from $-20^\circ\mathrm{C}$ to steam at $120^\circ\mathrm{C}$, the temperature rises steadily in each phase (with slope inversely proportional to the [heat capacity](heat-capacity.md)), but stays flat during melting and boiling. The boiling plateau is about seven times longer than the melting one, because $L_v/L_f \approx 6.8$.

![Temperature of water as heat is added at a constant rate: rising segments in each phase, flat plateaus during melting and boiling.](../../../figures/thermodynamics/temperature-and-heat/heating-curve.svg)

**Example.** Turning $1.0\unit{kg}$ of ice at $0^\circ\mathrm{C}$ into steam at $100^\circ\mathrm{C}$ needs $334 + 419 + 2256 \approx 3010\unit{kJ}$: three quarters of it for boiling.

## Why vaporization costs more

Melting loosens the bonds between molecules only partially; vaporization separates them completely and also pushes back the atmosphere as the volume increases by a factor of about 1600 for water ($p\Delta V \approx 170\unit{kJ/kg}$ of the $2256$).

## Consequences

- **Evaporative cooling.** Sweat cools the body because each kilogram evaporated removes about $2.4\unit{MJ}$ at skin temperature.
- **Climate.** Latent heat carried by water vapour and released in condensation powers thunderstorms and hurricanes.
- **Cooking at altitude.** The boiling temperature depends on pressure ([Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md)): water boils at about $90^\circ\mathrm{C}$ at $3000\unit{m}$.
- **Thermodynamic meaning.** At a first-order [phase transition](../thermodynamic-phase-transitions/phases-of-matter.md), $L = T\Delta s$: the latent heat measures the jump in entropy between the phases.
