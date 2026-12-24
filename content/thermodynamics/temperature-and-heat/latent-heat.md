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
  - title: "Latent heat"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Latent_heat"
    license: "CC-BY-SA-4.0"
    note: "Definition, Black, and the table of latent heats of fusion and vaporization."
aliases: [calore latente e transizioni di fase, calore latente, cambiamenti di stato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Put a pan of ice on a steady flame with a thermometer in it. The ice warms to $0^\circ\mathrm{C}$, and there the reading stops. The flame keeps burning and the ice keeps melting, but the temperature does not move until the last piece has gone. The same happens, for much longer, when the water boils. The energy that enters during these pauses is the **latent heat**, from the Latin for "hidden": hidden from the thermometer, not lost. The picture to keep in mind is that heating can do two different jobs. It can make molecules move faster, which a thermometer notices, or it can pull them apart into a looser arrangement, which it does not.

## Definition and values

The heat needed to change the phase of a mass $m$ at constant temperature and pressure is

$$
Q = mL ,
$$

where $L$ is the **specific latent heat** of the transition, in $\mathrm{J/kg}$. It is written $L_f$ for fusion (melting), $L_v$ for vaporization and $L_s$ for sublimation, the direct passage from solid to vapour. The reverse change, freezing or condensation, releases exactly the same amount.

| Substance | melting point | $L_f$ (kJ/kg) | boiling point | $L_v$ (kJ/kg) |
|---|---|---|---|---|
| water | $0^\circ\mathrm{C}$ | $334$ | $100^\circ\mathrm{C}$ | $2256$ |
| ethanol | $-114^\circ\mathrm{C}$ | $108$ | $78^\circ\mathrm{C}$ | $855$ |
| lead | $327^\circ\mathrm{C}$ | $23.0$ | $1750^\circ\mathrm{C}$ | $871$ |
| nitrogen | $-210^\circ\mathrm{C}$ | $25.7$ | $-196^\circ\mathrm{C}$ | $200$ |

These are values at atmospheric pressure; sources differ by a per cent or so. Joseph Black, who measured the heats of melting and boiling around 1760, was the first to separate clearly the *quantity* of heat from its *intensity*, the temperature.

## The heating curve

Supply heat to $1.0\unit{kg}$ of ice at $-20^\circ\mathrm{C}$ and plot its temperature against the heat received. Within a single phase the line rises with slope $\dd T/\dd Q = 1/(mc)$, steep where the [specific heat](heat-capacity.md) $c$ is small. At each phase change it is flat.

![Temperature of 1 kg of water, from ice at −20 °C to steam at 120 °C, against the heat added at atmospheric pressure. The temperature rises within each phase and stays constant during melting at 0 °C and boiling at 100 °C; the boiling plateau is nearly seven times as long as the melting one.](../../../figures/thermodynamics/temperature-and-heat/heating-curve.svg)

**Worked example.** The part of the curve from ice at $0^\circ\mathrm{C}$ to steam at $100^\circ\mathrm{C}$ has three stages:

- melting: $1.0\times334 = 334\unit{kJ}$;
- warming the liquid: $1.0\times4.186\times100 = 419\unit{kJ}$;
- boiling: $1.0\times2256 = 2256\unit{kJ}$.

The total is $3009\unit{kJ}$, three quarters of it for boiling. A $2.0\unit{kW}$ kettle would need about $25$ minutes, of which nearly $19$ are spent at $100^\circ\mathrm{C}$. That is why a forgotten pan takes so long to boil dry. The plateau lengths are in the ratio $L_v/L_f = 2256/334 \approx 6.8$, as the figure shows.

The flat parts assume slow heating, so that the two phases stay in equilibrium with each other. Then the temperature is held by the coexistence itself: any extra heat melts more ice rather than warming the mixture.

## Where the energy goes

Let the change take place at constant pressure $p$, and let $u$ and $v$ be the internal energy and the volume per unit mass, with $\Delta$ meaning the new phase minus the old. The work done by the substance in expanding is $p\,\Delta v$ per unit mass. The [first law](../first-law/first-law-of-thermodynamics.md), $q = \Delta u + w$, then gives

$$
L = \Delta u + p\,\Delta v = \Delta h ,
$$

where $h = u + pv$ is the specific [enthalpy](../thermodynamic-potentials/enthalpy.md). Latent heat is a difference of enthalpy between two phases, so it has two parts: separating the molecules, and pushing back the surroundings.

For water boiling at $1\unit{atm} = 1.013\times10^5\unit{Pa}$, steam occupies about $1.67\unit{m^3/kg}$, some $1600$ times the volume of the liquid. Therefore

$$
p\,\Delta v \approx 1.013\times10^5\times1.67 \approx 1.69\times10^5\unit{J/kg} = 169\unit{kJ/kg},
$$

only about $8\%$ of $L_v$. The other $2087\unit{kJ/kg}$ go into internal energy, that is, into overcoming the attraction between molecules. Per molecule, $L_v$ amounts to $0.42\unit{eV}$, about $13$ times $k_\text{B}T$ at the boiling point: an escape that costs this much is made only by the fastest molecules.

This also explains why boiling costs more than melting. In a liquid each molecule still touches almost as many neighbours as in the solid, though in a disordered and changing arrangement; in the vapour it has practically none. Melting loosens the structure, and boiling takes it apart.

## Latent heat and entropy

A phase change at constant temperature and pressure can be carried out reversibly, so the heat absorbed is $T$ times the change in [entropy](../second-law/entropy.md). Per unit mass, with $s$ the specific entropy and $T$ the absolute temperature,

$$
L = T\,\Delta s .
$$

For water, melting gives $\Delta s = 334/273.15 = 1.22\unit{kJ/(kg\,K)}$ and boiling gives $2256/373.15 = 6.05\unit{kJ/(kg\,K)}$. Both are positive, since the phase stable at higher temperature is the one with more entropy. **Dimensional check:** $\mathrm{K}\times\mathrm{J/(kg\,K)} = \mathrm{J/kg}$, as required. A jump in entropy, and hence a latent heat, is the mark of a *first-order* transition in the [Ehrenfest classification](../thermodynamic-phase-transitions/ehrenfest-classification.md); transitions without one also exist, such as the loss of magnetism of iron on heating.

## Latent heat depends on temperature

Water evaporates below its boiling point too, and then $L_v$ is larger. Compare two routes from liquid at temperature $T_1$ to vapour at a higher $T_2$: evaporate first and warm the vapour, or warm the liquid first and evaporate after. Enthalpy is a state function, so, treating the vapour as an ideal gas,

$$
L_v(T_1) + c_{p,\text{vap}}(T_2 - T_1) = c_\text{liq}(T_2 - T_1) + L_v(T_2) .
$$

With $c_\text{liq} \approx 4.19$ and $c_{p,\text{vap}} \approx 1.9\unit{kJ/(kg\,K)}$, going from $100^\circ\mathrm{C}$ down to skin temperature, $34^\circ\mathrm{C}$, raises $L_v$ from $2256$ to $2256 + 2.29\times66 \approx 2407\unit{kJ/kg}$. In the other direction $L_v$ decreases, and at the critical point, where liquid and vapour become identical, it must vanish.

**Limiting case.** The formula assumes constant specific heats and an ideal vapour, so it cannot be used all the way to the critical point.

## What it does in the world

- **Sweating.** Evaporating $0.50\unit{kg}$ of sweat in an hour removes $0.50\times2.4\times10^6\unit{J}$ in $3600\unit{s}$, about $330\unit{W}$, several times the body's resting heat output. Sweat that drips off without evaporating removes almost nothing.
- **Steam burns.** Ten grams of steam condensing on the skin at $100^\circ\mathrm{C}$ release $22.6\unit{kJ}$ before the water even starts to cool. The same mass of boiling water cooling to $37^\circ\mathrm{C}$ gives only $2.6\unit{kJ}$.
- **Weather.** Vapour raised from warm seas releases its latent heat when it condenses into cloud. This supply of energy drives thunderstorms and hurricanes; see [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md).

## Common mistakes

- **"Boiling water gets hotter if the flame is turned up."** It boils faster, at the same temperature. To change the boiling point, change the pressure: at $3000\unit{m}$ water boils near $90^\circ\mathrm{C}$.
- **"No temperature change, so no heat."** During a phase change heat flows and the temperature stands still.
- **"Freezing absorbs energy because it is cold."** Freezing *releases* $L_f$, which must be carried away for ice to form.
- **Expecting a plateau for every material.** Glass softens gradually, and most alloys and mixtures melt over a range of temperatures. Very pure water can also be cooled below $0^\circ\mathrm{C}$ without freezing, since the two phases are not both present.

## Connections

This page uses the energy balances of [calorimetry](calorimetry.md), which is also how latent heats are measured. The phases themselves, and the conditions for them to coexist, are described in [phases of matter](../thermodynamic-phase-transitions/phases-of-matter.md) and [phase diagrams](../thermodynamic-phase-transitions/phase-diagrams.md). The [Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md) takes $L = T\,\Delta s$ and turns it into the slope of the boiling curve.
