---
id: general-chemistry/thermochemistry/reaction-calorimetry
title: "Reaction calorimetry"
summary: "Measuring the heat of a reaction with constant-pressure and bomb calorimeters, and the correction from internal energy to enthalpy."
prerequisites: [general-chemistry/thermochemistry/reaction-enthalpy, thermodynamics/temperature-and-heat/calorimetry]
tags: [thermochemistry, calorimetry, bomb-calorimeter, heat-capacity, internal-energy]
aliases: ["calorimetria di reazione", "bomba calorimetrica", "calorimetro a pressione costante"]
references:
  - title: "Chemistry 2e, Calorimetry"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68726/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solution and bomb calorimeters, how a bomb is built, filled, ignited and calibrated, heat balance between reaction and calorimeter, specific heat of water."
  - title: "Chemistry 2e, Enthalpy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68727/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpy of combustion of isooctane, -5465.5 kJ/mol, used to check the second example; heat in a bomb is not the enthalpy change."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
No instrument reads enthalpy. What a chemist can read is a thermometer. Reaction calorimetry turns one into the other: let the reaction run inside a well-insulated vessel, see how much the temperature changes, and find out separately how much heat produces the same change. The vessel works like a balance for heat, and like a balance it has to be calibrated.

Two designs cover most of general chemistry. Reactions in solution run in an open, insulated cup at atmospheric pressure, and the heat gives $\Delta H$ directly. Combustions, which involve gases and high temperatures, run in a sealed steel vessel of fixed volume, and the heat gives $\Delta U$. A small correction, which depends only on the gases, leads from the second to the first.

## The principle: replacing one path by another

The reaction enthalpy is defined for reactants and products at the *same* temperature, but in a calorimeter the temperature changes. The two are reconciled by the fact that $H$ is a state function.

Consider a perfectly insulated vessel at constant pressure, starting at $T_1$ and ending at $T_2$. No heat is exchanged with the outside, so the total enthalpy of the contents and vessel does not change (neglecting the small work of the stirrer). Split the change into two imagined steps:

1. the reaction takes place entirely at $T_1$, with enthalpy change $\xi\,\Delta_\mathrm{r}H(T_1)$, where $\xi$ is the [extent of reaction](reaction-enthalpy.md) in moles;
2. products and vessel, of total heat capacity $C$ in $\mathrm{J/K}$, are warmed from $T_1$ to $T_2$, with enthalpy change $C\,(T_2 - T_1)$.

The sum of the steps is zero, so

$$
\xi\,\Delta_\mathrm{r}H(T_1) = -C\,\Delta T, \qquad \Delta T = T_2 - T_1
$$

An exothermic reaction gives $\Delta T > 0$ and therefore $\Delta_\mathrm{r}H < 0$. The heat capacity is that of the *final* contents, taken as constant over the small rise, and the result belongs to the *initial* temperature.

## Solutions at constant pressure

In a cup calorimeter, two nested plastic cups with a lid, a stirrer and a thermometer are enough for a rough value. The total heat capacity is

$$
C = m\,c + C_\text{cal}
$$

with $m$ the mass of the whole solution, $c$ its specific heat (often taken equal to that of water, $4.184\unit{J/(g\,K)}$, if it is dilute) and $C_\text{cal}$ the heat capacity of cup, stirrer and thermometer. The last is found with a known heat, for example from an electric heater, as in ordinary [calorimetry](../../thermodynamics/temperature-and-heat/calorimetry.md).

**Example (illustrative data).** Mix $75.0\unit{mL}$ of hydrochloric acid and $75.0\unit{mL}$ of sodium hydroxide solution, both $0.800\unit{mol/L}$ and at the same temperature, in a calorimeter with $C_\text{cal} = 35\unit{J/K}$. The temperature rises by $5.02\unit{K}$. Taking the density as $1.00\unit{g/mL}$, the mass is $150\unit{g}$ and

$$
C = 150\times4.184 + 35 = 662.6\unit{J/K}, \qquad Q = -662.6\times5.02 = -3326\unit{J}
$$

The amount of water formed is $\xi = 0.0750\times0.800 = 0.0600\unit{mol}$, so

$$
\Delta_\mathrm{r}H = \frac{-3.326\unit{kJ}}{0.0600\unit{mol}} = -55.4\unit{kJ/mol}
$$

Tables of formation enthalpies give $-55.8\unit{kJ/mol}$ at $298\unit{K}$ and high dilution. Had we neglected the calorimeter, the result would have been $-52.5\unit{kJ/mol}$, an error of about $5\,\%$ from ignoring a plastic cup.

## Combustion in a bomb calorimeter

![Left: cross-section of a bomb calorimeter, with the sample in a crucible inside a sealed steel vessel filled with oxygen and immersed in stirred water. Right: computed temperature record; lines fitted before ignition and after the reaction are extrapolated to a common time chosen so that the two shaded areas are equal, which gives a rise of 2.37 K, more than the highest reading minus the one at ignition.](../../../figures/general-chemistry/thermochemistry/bomb-calorimeter-and-thermogram.svg)

A weighed sample sits in a crucible inside a thick-walled steel vessel, the *bomb*, filled with oxygen at high pressure. The bomb stands in a known mass of stirred water inside an insulating jacket. An electric spark or a hot wire ignites the sample, which burns completely thanks to the excess of oxygen.

The volume is fixed, so no expansion work is done. By the first law $\Delta U = Q_V$, and repeating the two-step argument with $U$ in place of $H$ gives

$$
\xi\,\Delta_\mathrm{r}U(T_1) = -C\,\Delta T
$$

Here $C$ is the heat capacity of the water, the bomb and its fittings. It is measured by burning a standard substance, commonly benzoic acid, or by supplying a known electrical energy, under conditions as close as possible to the real run. Then systematic errors common to the two runs largely cancel.

## From internal energy to enthalpy

From $H = U + pV$, the two reaction quantities differ by the change of $pV$ between reactants and products at the same temperature:

$$
\Delta_\mathrm{r}H = \Delta_\mathrm{r}U + \Delta_\mathrm{r}(pV)
$$

For solids and liquids $pV$ is tiny: a mole of water at $1\unit{bar}$ has $pV = 10^5\unit{Pa}\times1.8\times10^{-5}\unit{m^3} = 1.8\unit{J}$. For an ideal gas $pV_\mathrm{m} = RT$, over a thousand times more at room temperature. Keeping the gases alone,

$$
\Delta_\mathrm{r}H = \Delta_\mathrm{r}U + \Delta\nu_\text{gas}\,RT, \qquad \Delta\nu_\text{gas} = \sum_\text{gases}\nu_i
$$

where $R = 8.314\unit{J/(mol\,K)}$ and $\Delta\nu_\text{gas}$ is the number of moles of gas formed minus those used up in the balanced equation. The relation needs no constant volume or pressure during the reaction, only the same $T$ at both ends, because the internal energy and enthalpy of an ideal gas depend on temperature alone. At $298.15\unit{K}$ the correction is $2.48\unit{kJ/mol}$ for each unit of $\Delta\nu_\text{gas}$.

## Worked example: isooctane

**Calibration (illustrative data).** A heater at $12.0\unit{V}$ and $1.50\unit{A}$ runs for $1200\unit{s}$, supplying $12.0\times1.50\times1200 = 21.6\unit{kJ}$. The corrected rise is $2.149\unit{K}$, so $C = 21.6/2.149 = 10.05\unit{kJ/K}$.

**Run.** Burning $0.500\unit{g}$ of liquid isooctane ($M = 114.23\unit{g/mol}$, so $4.377\times10^{-3}\unit{mol}$) raises the temperature by $2.374\unit{K}$. The heat is $Q_V = -10.05\times2.374 = -23.86\unit{kJ}$ and

$$
\Delta_\mathrm{r}U = \frac{-23.86\unit{kJ}}{4.377\times10^{-3}\unit{mol}} = -5451\unit{kJ/mol}
$$

**Correction.** The equation is

$$
\mathrm{C_8H_{18}(l) + \tfrac{25}{2}\,O_2(g) \rightarrow 8\,CO_2(g) + 9\,H_2O(l)}
$$

with $\Delta\nu_\text{gas} = 8 - 12.5 = -4.5$. Hence $\Delta\nu_\text{gas}RT = -4.5\times2.479 = -11.2\unit{kJ/mol}$ and

$$
\Delta_\mathrm{r}H = -5451 - 11.2 = -5462\unit{kJ/mol}
$$

The tabulated value is $-5465.5\unit{kJ/mol}$. The correction is only $0.2\,\%$, but larger than the error of a careful measurement. Its sign makes sense: at constant pressure the gas would shrink, the atmosphere would do work on the system, and that energy would come out as additional heat.

## Finding the true temperature rise

Real calorimeters leak heat, stirring adds a little, and the reaction takes time. The highest reading is therefore not the right one: while the temperature climbs, part of the heat has already gone. The remedy is to record $T$ against time for several minutes before and after the reaction, fit a line to each stretch, and extrapolate both to one common time. Choosing the time that makes the two shaded areas in the figure equal compensates the heat exchanged during the rise. In the computed record, the rise built into the model was $2.374\unit{K}$; extrapolation recovers it to within $0.01\unit{K}$, while the highest reading minus the one at ignition is too small by about $0.07\unit{K}$, or $3\,\%$.

## Checks and limits

- **No gas, no correction.** If $\Delta\nu_\text{gas} = 0$, as when graphite burns to carbon dioxide, $\Delta_\mathrm{r}H = \Delta_\mathrm{r}U$ within the ideal-gas approximation.
- **Large calorimeter.** As $C \to \infty$ the temperature rise tends to zero and the final state approaches $T_1$; the measurement becomes truly isothermal but the thermometer has less and less to read.
- **Standard values need more care.** Inside a bomb the gases are far above $1\unit{bar}$, and some carbon dioxide dissolves in the water formed. Precise work corrects for this, and for any side products such as nitric acid from residual nitrogen.
- **Slow or incomplete reactions.** If the reaction takes hours, the leak dominates; if it stops halfway, $\xi$ must be measured and not assumed.

## Common mistakes

- **Losing the minus sign.** The calorimeter gains what the reaction loses. A rise in temperature means a negative $\Delta_\mathrm{r}H$.
- **Using the mass of the solute alone.** The whole solution is heated.
- **Counting liquid water as a gas** in $\Delta\nu_\text{gas}$. After a combustion at room temperature, most of the water is liquid.
- **Mixing units.** $RT$ is in $\mathrm{J/mol}$ if $R = 8.314\unit{J/(mol\,K)}$; the combustion energy is in $\mathrm{kJ/mol}$.
- **Reporting $Q_V$ as $\Delta H$.** For reactions with gases they differ.

## Connections

Calorimetry supplies the raw numbers behind the tables used in *Hess's law and enthalpies of formation*. The same two-step argument, with the temperature step made large, gives *Kirchhoff's law of thermochemistry*. Heating a sample and a reference at a controlled rate, and recording the difference in heat flow, leads to the scanning calorimetry described in *thermal analysis*.
