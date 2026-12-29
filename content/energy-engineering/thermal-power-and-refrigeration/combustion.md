---
id: energy-engineering/thermal-power-and-refrigeration/combustion
title: "Combustion"
summary: "Air-fuel ratio, heating values, adiabatic flame temperature, flammability limits and pollutant formation."
prerequisites: [thermodynamics/thermodynamic-potentials/enthalpy, general-chemistry/chemical-reactions/stoichiometry]
tags: [combustion, flame-temperature, heating-value, pollutants]
aliases: ["combustione", "temperatura adiabatica di fiamma", "potere calorifico"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Adiabatic flame temperature"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Adiabatic_flame_temperature
    license: CC-BY-SA-4.0
    note: "Checked: definition, constant-volume value above constant-pressure value, dissociation lowers it, table value 1963 °C for stoichiometric methane in air at 1 bar and 20 °C."
---

Burning a fuel turns chemical energy into the thermal energy of hot gas. An engineer who designs a burner asks four questions. How much air does the fuel need? How much heat does it release? How hot does the gas become? Will the mixture burn at all, and what unwanted substances will it leave? The first three have good answers from bookkeeping alone, counting atoms and energy. The last needs chemistry in time, because flames are fast and some reactions do not finish. One quantity runs through all the answers: the proportion of fuel to air.

## Air and fuel

Treat dry air as $1\unit{mol}$ of oxygen with $3.76\unit{mol}$ of nitrogen. By [stoichiometry](../../general-chemistry/chemical-reactions/stoichiometry.md), a hydrocarbon burns completely with just enough air as

$$
\mathrm{C}_x\mathrm{H}_y + a\,(\mathrm{O_2} + 3.76\,\mathrm{N_2}) \rightarrow x\,\mathrm{CO_2} + \frac y2\,\mathrm{H_2O} + 3.76\,a\,\mathrm{N_2}, \qquad a = x + \frac y4 .
$$

The coefficient $a$ comes from the oxygen balance: $2a = 2x + y/2$. The **stoichiometric air-fuel ratio** is the mass of this air divided by the mass of the fuel. With $M_\text{air} = 28.85\unit{g/mol}$ for the simplified air and $M_f$ the molar mass of the fuel,

$$
\mathrm{AFR}_\text{st} = \frac{4.76\,a\,M_\text{air}}{M_f} .
$$

A real mixture is described by the **equivalence ratio**

$$
\phi = \frac{\mathrm{AFR}_\text{st}}{\mathrm{AFR}} .
$$

For $\phi < 1$ the mixture is **lean**, with air left over. For $\phi > 1$ it is **rich**, with too little oxygen for complete burning. Many European texts use $\lambda = 1/\phi$ instead. The excess air is $\lambda - 1$.

## Heating values

The **heating value** of a fuel is the heat released when unit mass burns completely and the products are cooled back to the starting temperature, usually $25\unit{^\circ C}$, at constant pressure. It is minus the [reaction enthalpy](../../general-chemistry/thermochemistry/reaction-enthalpy.md) per unit mass, normally in $\mathrm{MJ/kg}$. There are two versions:

- the **higher heating value** (HHV) counts the water in the products as liquid;
- the **lower heating value** (LHV) counts it as vapour. The difference is the heat of condensation of that water.

The LHV describes devices whose exhaust stays hot enough to keep the water as vapour. A condensing boiler recovers part of the difference. Its efficiency can therefore exceed $100\%$ when it is referred to the LHV, without breaking any law.

## Adiabatic flame temperature

Suppose that the mixture burns at constant pressure, without heat loss and without shaft work. The first law then says that the total [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) of the products equals that of the reactants. Write the enthalpy of each species as its enthalpy of formation at $T_0 = 298\unit{K}$ plus the sensible part $\Delta h_i(T) = h_i(T) - h_i(T_0)$, in $\mathrm{kJ/mol}$. For reactants at $T_0$,

$$
\sum_\text{reactants} n_i\,\Delta_f h_i = \sum_\text{products} n_i\left[\Delta_f h_i + \Delta h_i(T_\text{ad})\right] .
$$

If the fuel burns completely, moving the formation enthalpies to one side gives the lower heating value per mole, because the water is vapour:

$$
\sum_\text{products} n_i\,\Delta h_i(T_\text{ad}) = \mathrm{LHV}_\text{mol} .
$$

In words, all the heat released goes into warming the products. The solution $T_\text{ad}$ is the **adiabatic flame temperature**. It is a function of $\phi$:

- **Lean side.** The extra air must be heated too, so the temperature falls as air is added.
- **Rich side.** Part of the fuel cannot release all its energy, so the temperature falls again.
- **Near the top.** Above roughly $2000\unit{K}$, some $\mathrm{CO_2}$ and $\mathrm{H_2O}$ break up into $\mathrm{CO}$, $\mathrm{H_2}$, $\mathrm{OH}$ and other fragments. This **dissociation** absorbs energy and lowers the peak.

![Top: adiabatic flame temperature of methane in air, starting at 298 K and 1 bar, against equivalence ratio. The dashed line assumes complete burning; the solid line allows for dissociation at equilibrium. Bottom: nitric oxide and carbon monoxide at equilibrium at the solid-line temperature, in parts per million by volume of wet products. Dash-dotted vertical lines mark the flammability limits.](../../../figures/energy-engineering/thermal-power-and-refrigeration/methane-flame-temperature-and-pollutants.svg)

## Worked example: methane in air

1. **Air.** $x = 1$ and $y = 4$ give $a = 2$. Then $\mathrm{AFR}_\text{st} = 9.52\cdot28.85/16.04 = 17.1$. The fuel is $1/10.52 = 9.5\%$ of the mixture by volume.
2. **Heat.** The formation enthalpies are $-74.60$ (methane), $-393.51$ (carbon dioxide) and $-241.83\unit{kJ/mol}$ (water vapour). So $\mathrm{LHV}_\text{mol} = 393.51 + 2\cdot241.83 - 74.60 = 802.6\unit{kJ/mol}$, or $50.0\unit{MJ/kg}$. With liquid water ($-285.83\unit{kJ/mol}$) the HHV is $890.6\unit{kJ/mol}$, or $55.5\unit{MJ/kg}$, which is $11\%$ higher.
3. **Temperature, complete burning.** The products are $1\unit{mol}$ of $\mathrm{CO_2}$, $2$ of $\mathrm{H_2O}$ and $7.52$ of $\mathrm{N_2}$. At $2300\unit{K}$ their sensible enthalpies are $109.7$, $88.9$ and $67.0\unit{kJ/mol}$, with sum $791.2\unit{kJ}$. At $2350\unit{K}$ the sum is $813.4\unit{kJ}$. Interpolating to $802.6\unit{kJ}$ gives $T_\text{ad} = 2326\unit{K}$.
4. **With dissociation.** An equilibrium calculation gives $2225\unit{K}$, about $100\unit{K}$ lower, with $0.9\%$ of $\mathrm{CO}$ in the products. The maximum, $2233\unit{K}$, lies slightly on the rich side, near $\phi = 1.03$.
5. **Twice the air.** For $\phi = 0.5$ the result is $1479\unit{K}$, and dissociation hardly matters.

A real flame is cooler, because it radiates and touches walls. Preheating the air raises the temperature, and pure oxygen raises it much more, since there is no nitrogen to warm.

## Flammability limits

A flame spreads only if each burning layer heats the next one enough to ignite it. With too much air or too much fuel the flame is too cool, its reactions are too slow, and it dies. The **lower** and **upper flammability limits** are the smallest and largest fuel fractions, by volume in air, through which a flame can travel. For methane at room conditions they are about $5\%$ and $15\%$. A volume fraction $y_f$ corresponds to $\phi = 9.52\,y_f/(1 - y_f)$, so the limits are $\phi = 0.50$ and $\phi = 1.68$.

The lean limit is linked to the flame temperature: the example shows about $1480\unit{K}$ there. The limits are measured, not derived. They depend on the apparatus, and usually widen as the mixture gets hotter. They matter for safety, because a leak that stays well below the lower limit cannot carry a flame. Being above the upper limit is not a safe state, since any fresh air brings the mixture back into range.

## Pollutants

- **Carbon monoxide** forms when oxygen is short, when mixing is poor, or when the gas is chilled before $\mathrm{CO}$ has burnt to $\mathrm{CO_2}$. It is highly toxic and has no smell.
- **Soot** and unburnt hydrocarbons come from locally rich or cold regions, even if the average mixture is lean.
- **Thermal nitric oxide** comes from the nitrogen of the air. In very hot gas, oxygen atoms attack $\mathrm{N_2}$: $\mathrm{O + N_2 \rightarrow NO + N}$, followed by $\mathrm{N + O_2 \rightarrow NO + O}$. The first step has a very high activation energy, corresponding to a rate factor $e^{-38\,000/T}$, with $T$ in kelvin. By the [Arrhenius equation](../../physical-chemistry/chemical-kinetics/arrhenius-equation.md) that factor grows $5.6$ times between $2000$ and $2200\unit{K}$.

Because the first step is slow, $\mathrm{NO}$ usually stays below the equilibrium values of the figure in short-lived flames. Once formed, it also fails to disappear when the gas cools quickly. The figure explains a common dilemma. Rich mixtures give $\mathrm{CO}$, and hot, slightly lean ones give $\mathrm{NO}$. One solution is to premix fuel with a large excess of air, which keeps the flame cool and still leaves oxygen for $\mathrm{CO}$. The price is a flame close to its lean limit, which can become unstable.

## Checks, common mistakes and limits

- **Mass check.** One kilogram of methane and $17.1\unit{kg}$ of air must give $18.1\unit{kg}$ of products. Moles need not be conserved, mass must be.
- **Limiting case.** As $\phi \to 0$ the heat is spread over an unlimited amount of air, and $T_\text{ad} \to T_0$.
- **Constant pressure or volume.** In a closed vessel no work is done on the surroundings, so the energy balance uses internal energy, and the final temperature is higher.
- **Mixing HHV and LHV.** Efficiencies can be compared only if they use the same one. For methane the choice changes the figure by $11\%$.
- **Constant specific heat.** Using the room-temperature $c_p$ of the products overestimates $T_\text{ad}$ badly, since specific heats grow with temperature.
- **Heating value is not flame temperature.** A fuel with more energy per kilogram may also need more air, and so heat more gas.

Carbon dioxide is not a product of bad combustion: each mole of carbon burnt completely gives one mole of it. Lean combustion with a large excess of air feeds [gas turbines](gas-turbines-and-combined-cycles.md), while [internal combustion engines](internal-combustion-engines.md) burn their charge in a small and changing volume. Nitrogen oxides from both contribute to [photochemical smog](../../environmental-chemistry/atmosphere-and-climate/photochemical-smog.md).
