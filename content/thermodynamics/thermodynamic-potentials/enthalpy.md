---
id: thermodynamics/thermodynamic-potentials/enthalpy
title: "Enthalpy"
summary: "H = U + pV, heat at constant pressure and enthalpy of transformation."
prerequisites: [thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation]
tags: [thermodynamics, potentials, enthalpy]
aliases: [entalpia]
references:
  - title: "Enthalpy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Enthalpy"
    license: "CC-BY-SA-4.0"
    note: "Definition, differential, heat at constant pressure, and enthalpy in steady flow and throttling."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Boil water in an open pan and the heat does two jobs. Most of it pulls the molecules apart. The rest pays for something easy to overlook: the steam takes up far more room than the water did, and has to push the atmosphere aside to get it. When the pressure is constant, this second cost can be booked once and for all by adding $pV$ to the internal energy. The sum is the **enthalpy**. One picture is that of building the system from nothing in a world at pressure $p$: you need its internal energy $U$, plus the work $pV$ to clear a space of volume $V$ for it. Since most chemistry, cooking and biology happens under the constant pressure of the air, enthalpy is the quantity that the heat of everyday processes measures.

## Definition and differential

For a system of internal energy $U$, pressure $p$ and volume $V$,

$$
H = U + pV .
$$

$H$ is measured in joules, because $\mathrm{Pa}\times\mathrm{m^3} = \mathrm{J}$. All three quantities on the right are fixed by the state, so $H$ is a state function; it is also extensive. Like $U$, it is known only up to an additive constant, and only its changes matter.

To see which variables suit it, differentiate the product: $\dd H = \dd U + p\,\dd V + V\,\dd p$. The [fundamental relation](fundamental-thermodynamic-relation.md), $\dd U = T\,\dd S - p\,\dd V$, cancels the terms in $\dd V$ and leaves

$$
\dd H = T\,\dd S + V\,\dd p .
$$

The natural variables of $H$ are therefore the entropy $S$ and the pressure, with

$$
T = \left(\frac{\partial H}{\partial S}\right)_p, \qquad V = \left(\frac{\partial H}{\partial p}\right)_S .
$$

Adding $pV$ has replaced the volume by the pressure as independent variable. This is a *Legendre transform*, the same step that leads from $U$ to the [Helmholtz free energy](helmholtz-free-energy.md), applied to the other pair of variables.

## Heat at constant pressure

Let a closed system go from state 1 to state 2 while the pressure stays at $p$, and let expansion be its only work, $W = p(V_2 - V_1)$. The first law gives

$$
Q_p = \Delta U + W = (U_2 - U_1) + p(V_2 - V_1) = (U_2 + pV_2) - (U_1 + pV_1),
$$

that is

$$
Q_p = \Delta H .
$$

**The heat absorbed at constant pressure is the increase in enthalpy.** The heat, which in general depends on the route, has become the change of a state function, because fixing the pressure fixes the route's work. For a small rise in temperature the same result gives the [heat capacity](../temperature-and-heat/heat-capacity.md) at constant pressure,

$$
C_p = \left(\frac{\partial H}{\partial T}\right)_p, \qquad\text{as}\qquad C_V = \left(\frac{\partial U}{\partial T}\right)_V .
$$

**Ideal gas.** For $n$ moles, $H = U + nRT$. Since $U$ depends only on $T$, so does $H$. Differentiating with respect to $T$ gives $C_p = C_V + nR$, Mayer's relation, with $C_p$ and $C_V$ the capacities of the whole sample.

## Worked example: boiling water

At $p = 101.3\unit{kPa}$ and $100^\circ\mathrm{C}$, the [latent heat](../temperature-and-heat/latent-heat.md) of vaporization of water is $2256\unit{kJ/kg}$. The boiling takes place at constant pressure, so this heat *is* the enthalpy of vaporization, $\Delta H$. One kilogram occupies $0.00104\unit{m^3}$ as liquid and $1.673\unit{m^3}$ as vapour. The work done against the atmosphere is

$$
p\,\Delta V = 101.3\times10^3\times(1.673 - 0.001) = 1.69\times10^5\unit{J} = 169\unit{kJ},
$$

and the internal energy rises by the remainder, $\Delta U = 2256 - 169 = 2087\unit{kJ}$.

![Left: 1 kg of water under a piston loaded by the atmosphere, before and after boiling (volumes not to scale); 2256 kJ of heat enter at constant pressure. Right: the same heat as a budget: 2087 kJ become internal energy and 169 kJ are work done pushing the piston up. The two together are the change in enthalpy.](../../../figures/thermodynamics/thermodynamic-potentials/boiling-energy-ledger.svg)

As the figure shows, about $7.5\,\%$ of the heat goes into pushing back the air. **Check:** treating the vapour as an ideal gas and neglecting the liquid, the work should be $RT/M = 8.314\times373.15/0.01802 = 1.72\times10^5\unit{J/kg}$, within $2\,\%$ of the value found. For melting ice, by contrast, the volume hardly changes, and $\Delta H$ and $\Delta U$ are almost the same.

## Reaction enthalpies

A reaction at constant pressure that gives out heat has $\Delta H < 0$ (**exothermic**); one that absorbs heat has $\Delta H > 0$ (**endothermic**). Because $H$ is a state function, the change is the same whether the reaction runs in one step or in several. This is **Hess's law**. It allows any reaction to be computed from a table of enthalpies of formation, the $\Delta H$ for making one mole of each compound from its elements in their standard states: add those of the products and subtract those of the reactants.

**Example.** Burning methane, $\mathrm{CH_4 + 2\,O_2 \to CO_2 + 2\,H_2O}$ (liquid water, $25^\circ\mathrm{C}$). The enthalpies of formation, in $\mathrm{kJ/mol}$, are $-74.6$ for methane, $-393.5$ for carbon dioxide, $-285.8$ for water and $0$ for oxygen, an element. So

$$
\Delta H = -393.5 + 2\times(-285.8) - (-74.6) = -890.5\unit{kJ/mol} .
$$

In a closed rigid vessel the heat would differ a little. Three moles of gas become one, so $\Delta(pV) \approx -2RT = -5.0\unit{kJ/mol}$, and $\Delta U = \Delta H - \Delta(pV) = -885.5\unit{kJ/mol}$. In the open, the atmosphere closes in on the shrinking gas and does that extra work.

## Flowing fluids

Enthalpy also appears, for a different reason, when a fluid passes steadily through a turbine, compressor, nozzle or valve. To enter the device at pressure $p_1$, a mass that occupies volume $V_1$ is pushed in by the fluid behind it, which does work $p_1V_1$. On leaving, it does work $p_2V_2$ on the fluid ahead. The net work of the flowing mass is thus the shaft work $w_s$ plus $p_2v_2 - p_1v_1$, all per unit mass, with $v$ the volume per unit mass. Writing the first law with kinetic and potential energy and moving the $pv$ terms to the left,

$$
\Delta h + \Delta\left(\tfrac12c^2\right) + g\,\Delta z = q - w_s ,
$$

where $h = u + pv$ is the specific enthalpy in $\mathrm{J/kg}$, $c$ the speed of the flow, $z$ the height and $q$ the heat received per unit mass. No constant pressure is assumed.

**Example.** Steam enters a well-insulated turbine at $3\unit{MPa}$ and $400^\circ\mathrm{C}$, where steam tables give $h_1 = 3232\unit{kJ/kg}$, and leaves at $10\unit{kPa}$ with $10\,\%$ of its mass condensed, $h_2 = 2345\unit{kJ/kg}$. Neglecting changes of speed and height, $w_s = h_1 - h_2 = 887\unit{kJ/kg}$. A flow of $10\unit{kg/s}$ delivers $8.9\unit{MW}$.

For a throttling valve, $q = w_s = 0$, and $h$ is unchanged: the [Joule–Thomson process](joule-thomson-effect.md).

## Common mistakes

- **Calling enthalpy "heat content".** A body does not contain heat. $\Delta H$ equals the heat only at constant pressure and with no work other than expansion. In a battery, which also does electrical work, $Q \ne \Delta H$.
- **Using $\Delta H = Q$ at constant volume.** There the heat is $\Delta U$.
- **Writing $\Delta H = \Delta U + p\,\Delta V$ when the pressure changes.** In general $\Delta H = \Delta U + \Delta(pV)$.
- **Taking $\Delta H < 0$ as the test of whether a process happens.** Ice melts in a warm room although it absorbs heat. At fixed temperature and pressure the test is the sign of the change in [Gibbs free energy](gibbs-free-energy.md), which combines enthalpy with entropy.
