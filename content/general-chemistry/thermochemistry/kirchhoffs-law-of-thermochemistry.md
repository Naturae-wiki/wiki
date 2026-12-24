---
id: general-chemistry/thermochemistry/kirchhoffs-law-of-thermochemistry
title: "Kirchhoff's law of thermochemistry"
summary: "How a reaction enthalpy changes with temperature through the difference in heat capacity between products and reactants."
prerequisites: [general-chemistry/thermochemistry/hess-law-and-enthalpies-of-formation, thermodynamics/temperature-and-heat/heat-capacity]
tags: [thermochemistry, reaction-enthalpy, heat-capacity, temperature-dependence]
aliases: ["legge di Kirchhoff (termochimica)", "equazione di Kirchhoff"]
references:
  - title: "Chemistry 2e, Energy Basics"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68724/index.cnxml"
    license: "CC-BY-4.0"
    note: "Specific heats at 25 degrees C and 1 bar of liquid water, water vapour, oxygen, carbon dioxide and ethanol, converted here to molar values."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation enthalpies of liquid and gaseous water at 298.15 K."
  - title: "Chemistry 2e, Phase Transitions"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68768/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpy of vaporisation of water: 44.01 kJ/mol at standard temperature, 40.67 kJ/mol at the boiling point."
  - title: "Vibrational temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Vibrational_temperature"
    license: "CC-BY-SA-4.0"
    note: "Vibrational wavenumber of O2, 1568 per cm, used for its heat capacity in the figure."
  - title: "Electromagnetic absorption by water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electromagnetic_absorption_by_water"
    license: "CC-BY-SA-4.0"
    note: "Fundamental vibrations of gaseous water, 3657, 1595 and 3756 per cm, used for its heat capacity in the figure."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Tables give reaction enthalpies at one temperature, usually $298.15\unit{K}$. Flames, furnaces and industrial reactors run at quite different ones. Must everything be measured again at each temperature? No: it is enough to know how much heat the reactants and the products need in order to be warmed.

The picture is that of two staircases. Heating the reactants raises their enthalpy; heating the products raises theirs. If both climb at the same rate, the gap between them, which is the reaction enthalpy, stays the same. If the products climb faster because their heat capacity is larger, the gap shifts upward, toward positive values. If they climb more slowly, it shifts downward. Kirchhoff's law of thermochemistry puts this into numbers. (The laws of electric circuits that bear the same name are unrelated to it.)

## Statement of the law

Let $\nu_i$ be the stoichiometric numbers of a reaction, positive for products and negative for reactants, and $C_{p,i}$ the molar heat capacity at constant pressure of substance $i$, in $\mathrm{J/(mol\,K)}$. Define the **reaction heat capacity**

$$
\Delta_\mathrm{r}C_p = \sum_i \nu_i\,C_{p,i}
$$

also in $\mathrm{J/(mol\,K)}$. Then, at constant pressure and as long as no substance changes phase between $T_1$ and $T_2$,

$$
\Delta_\mathrm{r}H(T_2) = \Delta_\mathrm{r}H(T_1) + \int_{T_1}^{T_2}\Delta_\mathrm{r}C_p(T)\,\dd T
$$

In differential form, $\left(\partial\Delta_\mathrm{r}H/\partial T\right)_p = \Delta_\mathrm{r}C_p$. Temperatures are absolute, and $\Delta_\mathrm{r}H$ is per mole of reaction as written. If $\Delta_\mathrm{r}C_p$ hardly varies over the interval, the integral becomes a product:

$$
\Delta_\mathrm{r}H(T_2) \approx \Delta_\mathrm{r}H(T_1) + \Delta_\mathrm{r}C_p\,(T_2 - T_1)
$$

## Where it comes from

**With derivatives.** The reaction enthalpy is $\Delta_\mathrm{r}H = \sum_i\nu_iH_{\mathrm{m},i}$, where $H_{\mathrm{m},i}$ is the molar enthalpy of substance $i$. The $\nu_i$ are constants, and by definition $C_{p,i} = (\partial H_{\mathrm{m},i}/\partial T)_p$. Differentiating the sum term by term,

$$
\left(\frac{\partial\Delta_\mathrm{r}H}{\partial T}\right)_p = \sum_i\nu_i\left(\frac{\partial H_{\mathrm{m},i}}{\partial T}\right)_p = \sum_i\nu_i\,C_{p,i} = \Delta_\mathrm{r}C_p
$$

and integration from $T_1$ to $T_2$ gives the law.

**With a cycle.** The same result follows from [Hess's law](hess-law-and-enthalpies-of-formation.md), as the left panel of the figure shows. To go from reactants at $T_2$ to products at $T_2$, one may react directly, or take a detour:

1. cool the reactants from $T_2$ to $T_1$: $\displaystyle\int_{T_2}^{T_1} C_p(\text{reactants})\,\dd T = -\int_{T_1}^{T_2} C_p(\text{reactants})\,\dd T$;
2. react at $T_1$: $\Delta_\mathrm{r}H(T_1)$;
3. warm the products from $T_1$ to $T_2$: $\displaystyle\int_{T_1}^{T_2} C_p(\text{products})\,\dd T$.

Here $C_p(\text{reactants})$ and $C_p(\text{products})$ are the total heat capacities for one mole of reaction. Enthalpy is a state function, so the detour gives the same $\Delta_\mathrm{r}H(T_2)$, and adding the steps leaves the integral of products minus reactants.

![Left: the cycle behind Kirchhoff's law; the reaction at the higher temperature equals cooling the reactants, reacting at the lower temperature and warming the products. Right: computed enthalpy of formation of water vapour from 298 to 2000 K; the full calculation (solid) bends and levels off near minus 251 kJ/mol, while the approximation of constant heat capacities (dashed) keeps falling to minus 259 kJ/mol.](../../../figures/general-chemistry/thermochemistry/kirchhoff-cycle-and-water-formation.svg)

## Worked example: vaporising water

The law holds for physical changes as well. For $\mathrm{H_2O(l) \rightarrow H_2O(g)}$ the formation enthalpies give

$$
\Delta H(298.15\unit{K}) = -241.82 - (-285.83) = 44.01\unit{kJ/mol}
$$

The specific heats, $4.184$ for the liquid and $1.864\unit{J/(g\,K)}$ for the vapour, multiplied by $18.015\unit{g/mol}$, give molar values of $75.38$ and $33.58\unit{J/(mol\,K)}$. So $\Delta C_p = 33.58 - 75.38 = -41.80\unit{J/(mol\,K)}$. At the normal boiling point, $373.15\unit{K}$,

$$
\Delta H \approx 44.01 + (-0.04180)\times75.0 = 40.88\unit{kJ/mol}
$$

The measured value is $40.67\unit{kJ/mol}$. The simple formula accounts for almost all of the drop, and is off by $0.5\,\%$. Note the conversion of $\Delta C_p$ from joules to kilojoules.

## Worked example: a combustion near room temperature

How much does the enthalpy of combustion of ethanol change between $25$ and $70^\circ\mathrm{C}$?

$$
\mathrm{C_2H_5OH(l) + 3\,O_2(g) \rightarrow 2\,CO_2(g) + 3\,H_2O(l)} \qquad \Delta_\mathrm{r}H^\circ(298.15\unit{K}) = -1366.8\unit{kJ/mol}
$$

With molar heat capacities $109.5$ (ethanol), $29.37$ (oxygen), $37.54$ (carbon dioxide) and $75.38\unit{J/(mol\,K)}$ (liquid water),

$$
\Delta_\mathrm{r}C_p = 2(37.54) + 3(75.38) - 109.5 - 3(29.37) = +103.6\unit{J/(mol\,K)}
$$

$$
\Delta_\mathrm{r}H^\circ(343.15\unit{K}) \approx -1366.8 + 0.1036\times45 = -1362.1\unit{kJ/mol}
$$

The change is $4.7\unit{kJ/mol}$, about $0.3\,\%$. This is typical: over a few tens of kelvins a large reaction enthalpy barely moves, which is why table values at $298\unit{K}$ are so often used elsewhere without a correction. The reaction becomes slightly *less* exothermic here because the products, rich in liquid water, have the larger heat capacity.

## Large temperature intervals: water vapour up to 2000 K

For $\mathrm{H_2(g) + \tfrac12 O_2(g) \rightarrow H_2O(g)}$, $\Delta_\mathrm{r}H^\circ(298.15\unit{K}) = -241.82\unit{kJ/mol}$. One and a half moles of gas turn into one, so the products have the smaller heat capacity: $\Delta_\mathrm{r}C_p = -10.3\unit{J/(mol\,K)}$ at $298\unit{K}$. The reaction becomes *more* exothermic on heating.

Over hundreds of kelvins, however, heat capacities are not constant. Molecular vibrations, frozen at room temperature, begin to absorb energy. The right panel includes this effect. Each gas is treated as ideal and rigidly rotating, with $C_p = \tfrac72R$ for a linear molecule and $4R$ for bent water, plus for each vibration of wavenumber $\tilde\nu$ the harmonic term

$$
C_\text{vib} = R\,x^2\,\frac{e^x}{(e^x - 1)^2}, \qquad x = \frac{hc\tilde\nu}{k_\text{B}T}
$$

Here $h$ is the Planck constant, $c$ the speed of light and $k_\text{B}$ the Boltzmann constant; $x$ compares one quantum of vibration with the thermal energy. When $x$ is large the term is nearly zero, and when $x \to 0$ it tends to $R$, the classical value. The wavenumbers used are $4401\unit{cm^{-1}}$ for hydrogen, $1568$ for oxygen, and $3657$, $1595$ and $3756$ for water.

Water has three vibrations and each diatomic molecule only one, so the heat capacity of the product catches up. $\Delta_\mathrm{r}C_p$ shrinks to $-6.0$ at $1000\unit{K}$ and to about $-1.0\unit{J/(mol\,K)}$ at $2000\unit{K}$, and the curve flattens.

| $T$ ($\mathrm{K}$) | constant $\Delta_\mathrm{r}C_p$ ($\mathrm{kJ/mol}$) | varying $\Delta_\mathrm{r}C_p$ ($\mathrm{kJ/mol}$) |
|---|---|---|
| $298.15$ | $-241.8$ | $-241.8$ |
| $1000$ | $-249.0$ | $-247.7$ |
| $2000$ | $-259.3$ | $-250.8$ |

At $1000\unit{K}$ the constant value errs by little more than $1\unit{kJ/mol}$; at $2000\unit{K}$ by more than $8$. The model leaves out the anharmonicity of real vibrations and the dissociation of hot water vapour, so its last digits at high temperature should not be trusted. For serious work, $C_p(T)$ is tabulated as a polynomial in $T$ for each substance and integrated term by term.

## Crossing a phase change

If a substance melts or boils between $T_1$ and $T_2$, its enthalpy jumps and the integral alone is wrong. The interval is split at the transition temperature $T_\text{tr}$, and the transition enthalpy is added for a product or subtracted for a reactant, multiplied by its coefficient. In general, for one substance with stoichiometric number $\nu$,

$$
\Delta_\mathrm{r}H(T_2) = \Delta_\mathrm{r}H(T_1) + \int_{T_1}^{T_\text{tr}}\Delta_\mathrm{r}C_p\,\dd T + \nu\,\Delta_\text{tr}H + \int_{T_\text{tr}}^{T_2}\Delta_\mathrm{r}C_p'\,\dd T
$$

where $\Delta_\mathrm{r}C_p'$ uses the heat capacity of the new phase.

**Check.** Start from liquid water, $-285.83\unit{kJ/mol}$, with $\Delta_\mathrm{r}C_p = 75.38 - 29.10 - \tfrac12(29.37) = 31.6\unit{J/(mol\,K)}$. At $373.15\unit{K}$ it becomes $-285.83 + 2.37 = -283.46$, and adding $40.67$ gives $-242.8\unit{kJ/mol}$ for the vapour. Following the vapour all the way gives $-241.82 - 0.77 = -242.6\unit{kJ/mol}$. The two routes agree to $0.2\unit{kJ/mol}$.

## Checks and common mistakes

- **Dimensions.** $\mathrm{J/(mol\,K)}$ times $\mathrm{K}$ gives $\mathrm{J/mol}$. Forgetting the factor $1000$ between $\mathrm{J}$ and $\mathrm{kJ}$ is the most frequent error.
- **Limiting case.** If $\Delta_\mathrm{r}C_p = 0$, the reaction enthalpy does not depend on temperature.
- **Sign.** It is products minus reactants, and the sign of $\Delta_\mathrm{r}C_p$ is independent of that of $\Delta_\mathrm{r}H$. An exothermic reaction may become more or less exothermic on heating.
- **Specific or molar.** Values per gram must be multiplied by the molar mass, and each molar value by its coefficient.
- **Confusing two temperatures.** Both reactants and products are at $T_2$. The law does not describe a mixture that starts cold and ends hot; that temperature is found by setting the total enthalpy change to zero.

## Connections

The law extends every table of formation enthalpies to other temperatures and corrects results of *reaction calorimetry*. The *Gibbs energy of reaction* and the [equilibrium constant](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md) depend on temperature through $\Delta_\mathrm{r}H$, so an accurate treatment over a wide range needs $\Delta_\mathrm{r}C_p$ too. The heat capacities themselves come from the motions of the molecules, described in [heat capacity](../../thermodynamics/temperature-and-heat/heat-capacity.md) and [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md).
