---
id: general-chemistry/thermochemistry/reaction-enthalpy
title: "Reaction enthalpy"
summary: "The heat exchanged by a reaction at constant pressure, exothermic and endothermic reactions, standard states and thermochemical equations."
prerequisites: [general-chemistry/chemical-reactions/chemical-equations, thermodynamics/thermodynamic-potentials/enthalpy]
tags: [thermochemistry, enthalpy, exothermic, endothermic, standard-state]
aliases: ["entalpia di reazione", "calore di reazione"]
references:
  - title: "Chemistry 2e, Enthalpy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68727/index.cnxml"
    license: "CC-BY-4.0"
    note: "Heat at constant pressure, sign convention, 1 bar standard state, combustion enthalpies of methane and magnesium, enthalpy of N2 + O2 giving 2 NO."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Values for liquid and gaseous water: enthalpy difference 44.01 kJ/mol and Gibbs energy of formation -237.1 kJ/mol."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Burning gas heats a pan; an instant cold pack chills the hand that holds it. In both cases atoms have changed partners, and the new arrangement holds a different amount of energy from the old one. The difference has to go somewhere or come from somewhere, and most of the time it crosses the boundary of the reacting mixture as heat. The reaction enthalpy is the number that measures it: how much heat a reaction gives or takes when it runs at constant pressure and the products are brought back to the temperature of the reactants.

Constant pressure is the natural choice because most reactions are run in vessels open to the atmosphere. Under that condition the heat equals the change of a state function, the [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) $H = U + pV$. This turns a quantity that would depend on how the process is carried out into a property of the reaction itself, which can be measured once and tabulated.

## Why the heat at constant pressure is a change of enthalpy

Take a mixture of reactants at temperature $T$ and pressure $p$, in contact with surroundings at the same $T$ and $p$. It reacts, and we wait until the products are again at $T$ and $p$. The mixture may become hot on the way; only the two end states matter.

The [first law](../../thermodynamics/first-law/first-law-of-thermodynamics.md) gives the change of internal energy as heat absorbed plus work done on the system, $\Delta U = Q + W$ (the linked page counts the work done by the system, so there it is $Q - W$). If the only work is that of expansion against the constant external pressure $p$, then $W = -p\,(V_2 - V_1)$, where $V_1$ and $V_2$ are the initial and final volumes. So

$$
Q_p = \Delta U + p\,(V_2 - V_1) = (U_2 + pV_2) - (U_1 + pV_1) = H_2 - H_1 = \Delta H
$$

The second equality uses the fact that the pressure is $p$ in both end states. Two conditions entered: the external pressure is constant, and there is no work other than expansion. If either fails, $\Delta H$ is still well defined, but it is no longer the heat.

The sign follows the system. When $\Delta H < 0$ the system loses enthalpy, heat flows out, and the reaction is **exothermic**. When $\Delta H > 0$ heat flows in and the reaction is **endothermic**.

## The reaction enthalpy per mole of reaction

$\Delta H$ grows with the amount that reacts. To get a quantity that belongs to the equation, we divide by how far the reaction has gone. Let $\nu_i$ be the stoichiometric numbers of the [balanced equation](../chemical-reactions/chemical-equations.md), positive for products and negative for reactants, and let $\Delta n_i$ be the change in the amount of substance $i$. If this is the only reaction, the substances change in the proportions of the equation, so all the ratios $\Delta n_i/\nu_i$ are equal, and their common value is the **extent of reaction** $\xi$, in moles:

$$
\xi = \frac{\Delta n_i}{\nu_i}, \qquad \Delta H = \xi\,\Delta_\mathrm{r}H, \qquad \Delta_\mathrm{r}H = \sum_i \nu_i H_{\mathrm{m},i}
$$

Here $H_{\mathrm{m},i}$ is the molar enthalpy of substance $i$ and $\Delta_\mathrm{r}H$ is the **reaction enthalpy**, in $\mathrm{kJ/mol}$. The formula with molar enthalpies treats every substance as separate and pure; mixing usually adds a small correction.

"Per mole" means per mole of reaction *as the equation is written*, not per mole of any one substance. Doubling all coefficients halves $\xi$ for the same physical process and doubles $\Delta_\mathrm{r}H$; the product, the actual heat, is unchanged. Reversing the equation changes the sign of every $\nu_i$ and so of $\Delta_\mathrm{r}H$.

## Standard states and thermochemical equations

Tabulated values need agreed conditions. The **standard state** of a substance at a given temperature is

- for a solid or a liquid, the pure substance at $p^\circ = 1\unit{bar}$;
- for a gas, the pure gas at $1\unit{bar}$, behaving as an ideal gas;
- for a solute, a concentration $c^\circ = 1\unit{mol/L}$, behaving as it does at high dilution.

The **standard reaction enthalpy** $\Delta_\mathrm{r}H^\circ$ is the enthalpy change per mole of reaction when separate reactants in their standard states become separate products in their standard states, all at the same temperature. The temperature is not part of the definition and must be stated; tables usually give $298.15\unit{K}$, which is assumed below.

A **thermochemical equation** is a balanced equation with states of matter and $\Delta_\mathrm{r}H^\circ$ beside it:

$$
\mathrm{CH_4(g) + 2\,O_2(g) \rightarrow CO_2(g) + 2\,H_2O(l)} \qquad \Delta_\mathrm{r}H^\circ = -890.8\unit{kJ/mol}
$$

$$
\mathrm{N_2(g) + O_2(g) \rightarrow 2\,NO(g)} \qquad \Delta_\mathrm{r}H^\circ = +180.5\unit{kJ/mol}
$$

The states are not decoration. If the water leaves as vapour, the $44.01\unit{kJ}$ needed to vaporise each mole at $298.15\unit{K}$ stays with the products, and the reaction releases less heat:

$$
\Delta_\mathrm{r}H^\circ = -890.8 + 2\times 44.01 = -802.8\unit{kJ/mol}
$$

![Enthalpy levels drawn to scale at 298.15 K. Left: methane burns to carbon dioxide and water; the drop is 802.8 kJ/mol if the water is vapour and 890.8 kJ/mol if it is liquid. Right: nitrogen and oxygen form nitrogen monoxide by climbing 180.5 kJ/mol. The zero of each panel is set at its reactants.](../../../figures/general-chemistry/thermochemistry/reaction-enthalpy-levels.svg)

In the figure the levels show enthalpy only at the start and at the end. Nothing in them tells how fast the change happens or what barrier lies between: methane mixed with air stays unburnt at room temperature until something ignites it.

## Worked example: heat from a limiting reactant

A sample of $5.00\unit{g}$ of magnesium burns in a closed supply of $2.40\unit{g}$ of oxygen at constant pressure. How much heat is released once everything is back at $298\unit{K}$? The equation is

$$
\mathrm{2\,Mg(s) + O_2(g) \rightarrow 2\,MgO(s)} \qquad \Delta_\mathrm{r}H^\circ = 2\times(-601.6) = -1203.2\unit{kJ/mol}
$$

The amounts are $5.00/24.305 = 0.2057\unit{mol}$ of magnesium and $2.40/31.998 = 0.0750\unit{mol}$ of oxygen. Used up completely, they would allow extents of $0.2057/2 = 0.1029\unit{mol}$ and $0.0750\unit{mol}$. Oxygen gives the smaller one, so it limits the reaction and $\xi = 0.0750\unit{mol}$:

$$
Q_p = \xi\,\Delta_\mathrm{r}H^\circ = 0.0750\times(-1203.2) = -90.2\unit{kJ}
$$

Now write the equation for one mole of oxide, $\mathrm{Mg + \tfrac12 O_2 \rightarrow MgO}$, with $\Delta_\mathrm{r}H^\circ = -601.6\unit{kJ/mol}$. The extent becomes $0.0750/0.5 = 0.150\unit{mol}$, and $0.150\times(-601.6) = -90.2\unit{kJ}$ again. The heat does not care how we write the equation, provided $\xi$ and $\Delta_\mathrm{r}H^\circ$ refer to the same one.

## Worked example: heating water with methane

Heating $1.50\unit{kg}$ of water from $20$ to $100^\circ\mathrm{C}$ takes $1.50\times4.184\times80 = 502\unit{kJ}$. In a kitchen the water from the flame escapes as vapour, so each mole of methane supplies at most about $802.8\unit{kJ}$. The minimum amount is $502/802.8 = 0.625\unit{mol}$, or $10.0\unit{g}$. A real burner needs more, since hot gases carry heat past the pan.

## Checks and orders of magnitude

**Dimensions.** $\xi$ is in moles and $\Delta_\mathrm{r}H$ in $\mathrm{kJ/mol}$, so $\Delta H$ is in $\mathrm{kJ}$. When $\xi \to 0$ the heat vanishes, as it must.

**Size.** For one molecule of methane, $890.8\unit{kJ/mol}$ is $9.2\unit{eV}$. The thermal energy $RT$ at $298\unit{K}$ is only $2.48\unit{kJ/mol}$. Reaction enthalpies are large because they come from rearranged chemical bonds, not from thermal motion.

**When other work is done.** Hydrogen and oxygen forming one mole of liquid water have $\Delta_\mathrm{r}H^\circ = -285.8\unit{kJ/mol}$ whether they burn or react in a fuel cell. The flame gives all of it as heat. An ideal, reversible fuel cell delivers $237.1\unit{kJ}$ as electrical work and only $48.7\unit{kJ}$ as heat. The change of $H$ is the same; the heat is not, because the second condition of the derivation is broken.

## Common mistakes

- **Taking the heat as positive when it is "produced".** A flame that releases $50\unit{kJ}$ has $Q_p = -50\unit{kJ}$: the sign is seen from the reacting system.
- **Thinking that $\Delta_\mathrm{r}H$ describes the hot mixture.** The products are brought back to the starting temperature. In an insulated vessel at constant pressure the enthalpy does not change at all; the temperature does.
- **Reading exothermic as "spontaneous".** Ammonium nitrate dissolves in water by itself although the process is endothermic. The direction also depends on entropy, as the page on the *Gibbs energy of reaction* explains.
- **Reading exothermic as "fast".** Enthalpy levels say nothing about rates.
- **Leaving out states or the temperature.** A value for liquid water applied to vapour is wrong by $44\unit{kJ}$ for each mole of water.

A further limit is ideality. Standard values refer to pure substances and ideal solutes, so concentrated solutions and gases at high pressure can deviate from them. For gases near $1\unit{bar}$ the deviation is usually small beside $\Delta_\mathrm{r}H^\circ$.

## Connections

This page joins two older ideas: the balanced equation, which fixes the proportions, and enthalpy, which makes the heat at constant pressure a state function. Because it is a state function, reaction enthalpies can be added like equations, the subject of *Hess's law and enthalpies of formation*. How they are measured, and how a measurement at constant volume is corrected, belongs to *reaction calorimetry*; how they change with temperature, to *Kirchhoff's law of thermochemistry*. The same quantity, recorded while a sample is heated, gives the peaks seen in *thermal analysis*.
