---
id: thermodynamics/thermodynamic-potentials/joule-thomson-effect
title: "Joule-Thomson effect"
summary: "Throttling at constant enthalpy, the Joule-Thomson coefficient and the inversion temperature."
prerequisites: [thermodynamics/thermodynamic-potentials/enthalpy, thermodynamics/thermodynamic-potentials/maxwell-relations]
tags: [thermodynamics, enthalpy, real-gases, refrigeration]
aliases: [effetto Joule-Thomson]
references:
  - title: "Joule–Thomson effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Joule%E2%80%93Thomson_effect"
    license: "CC-BY-SA-4.0"
    note: "Discovery in 1852; inversion temperatures of oxygen, nitrogen, hydrogen and helium; nitrogen from 300 K and 200 bar to 270 K at 1 bar."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Let a gas leak steadily from a high-pressure pipe through a plug of cotton wool into a low-pressure one, with the whole apparatus well insulated. Does its temperature change? For an ideal gas it does not. For a real one it does: nitrogen at room temperature comes out colder, hydrogen comes out warmer. This is the **Joule–Thomson effect**, found by James Joule and William Thomson in 1852. The picture to keep in mind is a contest between molecules. Attraction makes it costly to move them apart, which takes energy from their motion and cools the gas. Repulsion does the opposite. Which one wins depends on the temperature. The effect needs no moving parts at the cold end, which is one reason why it became a standard way to liquefy air.

## Throttling conserves enthalpy

Follow a fixed amount of gas through the plug. On the high-pressure side it has pressure $p_1$, volume $V_1$ and internal energy $U_1$. The gas behind it pushes it through and does work $p_1V_1$ on it. On the other side it has $p_2$, $V_2$, $U_2$, and does work $p_2V_2$ on the gas ahead. No heat is exchanged, and the flow is slow enough to neglect its kinetic energy. The first law then reads

$$
U_2 - U_1 = p_1V_1 - p_2V_2 , \qquad\text{so}\qquad U_1 + p_1V_1 = U_2 + p_2V_2 .
$$

The sum $U + pV$ is the [enthalpy](enthalpy.md) $H$, in joules, and

$$
H_1 = H_2 .
$$

![Throttling: gas forced through a porous plug from pressure $p_1$ to $p_2$ leaves with the enthalpy it had on entering, but in general with a different temperature.](../../../figures/thermodynamics/thermodynamic-potentials/throttling.svg)

Throttling is irreversible. For two neighbouring states of equal enthalpy, $0 = \dd H = T\,\dd S + V\,\dd p$, so $\dd S = -V\,\dd p/T$: entropy rises as the pressure falls. Inside the plug the gas passes through states that are not in equilibrium; only the end states are compared.

## The Joule–Thomson coefficient

The effect of a small pressure drop is measured by

$$
\mu_\text{JT} = \left(\frac{\partial T}{\partial p}\right)_H ,
$$

in $\mathrm{K/Pa}$, or more often $\mathrm{K/bar}$. To express it through measurable quantities, take $H$ as a function of $T$ and $p$ and set its change to zero:

$$
0 = \dd H = \left(\frac{\partial H}{\partial T}\right)_p\dd T + \left(\frac{\partial H}{\partial p}\right)_T\dd p .
$$

The first derivative is the heat capacity $C_p$. The second is given by the companion of the [energy equation](energy-equation.md), $(\partial H/\partial p)_T = V - T(\partial V/\partial T)_p$. Solving for $\dd T/\dd p$,

$$
\mu_\text{JT} = \frac{1}{C_p}\left[T\left(\frac{\partial V}{\partial T}\right)_p - V\right] = \frac{V}{C_p}\,(T\beta - 1) ,
$$

where $\beta = \frac1V(\partial V/\partial T)_p$ is the expansion coefficient. In throttling the pressure falls, $\dd p < 0$. The gas therefore **cools if $\mu_\text{JT} > 0$** and warms if $\mu_\text{JT} < 0$.

**Check.** For an ideal gas $\beta = 1/T$, so $\mu_\text{JT} = 0$. The units are $\mathrm{m^3/(J/K)} = \mathrm{K/Pa}$, as required.

## The inversion temperature

The temperature at which $\mu_\text{JT}$ changes sign is the **inversion temperature**. The [van der Waals equation](../thermodynamic-phase-transitions/van-der-waals-equation.md), with $a$ for attraction and $b$ for molecular size, shows where it comes from. At low pressure the molar volume is

$$
V \approx \frac{RT}{p} + b - \frac{a}{RT} ,
$$

from the first terms of the [virial expansion](../thermodynamic-phase-transitions/virial-equation-of-state.md). Then $T(\partial V/\partial T)_p = RT/p + a/(RT)$. Subtracting $V$,

$$
\mu_\text{JT} \approx \frac{1}{C_p}\left(\frac{2a}{RT} - b\right), \qquad T_\text{inv} = \frac{2a}{Rb} ,
$$

with $C_p$ per mole. Attraction, through $a$, cools; size, through $b$, warms; and the attraction term fades as the temperature rises. In this model $T_\text{inv}$ is $\frac{27}{4} = 6.75$ times the critical temperature $T_c = 8a/(27Rb)$.

One of the two terms $a/(RT)$ comes from the internal energy: molecules moving apart gain potential energy. The other, together with $-b$, comes from the change of $pV$, the difference between the work done on the gas and by it. This second part changes sign already at the Boyle temperature $a/(Rb)$, half of $T_\text{inv}$. So cooling by throttling is not just the cooling of a [free expansion](../first-law/free-expansion.md) under another name.

Measured inversion temperatures at low pressure are about $764\unit{K}$ for oxygen, $621\unit{K}$ for nitrogen, $202\unit{K}$ for hydrogen and only about $40\unit{K}$ for helium. Van der Waals gives $852\unit{K}$ for nitrogen: the right idea, but a rough number.

## Worked example: nitrogen from 200 bar

For nitrogen $a = 0.137\unit{Pa\,m^6/mol^2}$, $b = 3.87\times10^{-5}\unit{m^3/mol}$ and $C_p = 29.1\unit{J/(mol\,K)}$. At $300\unit{K}$, $2a/(RT) = 1.10\times10^{-4}\unit{m^3/mol}$, and

$$
\mu_\text{JT} \approx \frac{(11.0 - 3.9)\times10^{-5}}{29.1} = 2.4\times10^{-6}\unit{K/Pa} = 0.24\unit{K/bar} .
$$

Multiplying by a drop of $199\unit{bar}$ would give almost $50\unit{K}$. That is too much, because the coefficient shrinks as pressure rises. Following the curve of constant enthalpy in the full van der Waals equation from $300\unit{K}$ and $200\unit{bar}$ to $1\unit{bar}$ gives a final $264\unit{K}$, a cooling of $36\unit{K}$. Real nitrogen ends near $270\unit{K}$, a cooling of about $30\unit{K}$.

![Temperature against pressure for nitrogen in the van der Waals model. Each solid curve joins states of equal enthalpy; the dashed inversion curve passes through their maxima. In the shaded region inside it throttling, which moves to the left along a solid curve, lowers the temperature. Outside, the temperature first rises. The thick curve is the example: from 300 K at 20 MPa to 264 K at 0.1 MPa.](../../../figures/thermodynamics/thermodynamic-potentials/joule-thomson-inversion-curve.svg)

The figure shows the whole picture. The slope of a solid curve is $\mu_\text{JT}$, so the inversion temperature depends on pressure and there are two of them at each moderate pressure. Beyond a certain pressure, about $30\unit{MPa}$ in this model, a small pressure drop warms nitrogen at any temperature. Starting there and throttling far enough, a gas that is not too hot crosses the dashed curve and then cools.

## Liquefying gases

A single expansion cools nitrogen by tens of kelvins, far from its boiling point of $77\unit{K}$. The *Linde* process accumulates the effect. The cold gas leaving the valve flows back past the incoming compressed gas and precools it, so the next portion starts colder. The temperature at the valve drops until part of the gas leaves it as liquid.

In steady operation the liquid fraction $y$ follows from an energy balance. If the returning gas leaves at the inlet temperature, one mole entering with enthalpy $H(300\unit{K}, 200\unit{bar})$ leaves as $y$ moles of liquid and $1 - y$ moles of gas at $1\unit{bar}$:

$$
y = \frac{H_\text{gas}(1\unit{bar}) - H_\text{gas}(200\unit{bar})}{H_\text{gas}(1\unit{bar}) - H_\text{liquid}} .
$$

The enthalpies come from an accurate equation of state fitted to measurements on nitrogen (the one of Span and co-workers, 2000), not from the van der Waals model. The numerator is about $0.90\unit{kJ/mol}$. The denominator, cooling from $300$ to $77\unit{K}$ plus condensation, is about $6.6 + 5.6 = 12.1\unit{kJ/mol}$, with the condensation at $1\unit{bar}$. So $y \approx 7\,\%$ per pass, even without heat leaks.

Hydrogen and helium at room temperature are above their inversion temperatures and would only warm. They must first be cooled below them by other means, for instance with liquid nitrogen for hydrogen. This is part of the craft of [cryogenics](../../experimental-methods/instrumentation/cryogenics.md).

## Common mistakes

- **Confusing it with free expansion.** There $U$ is constant and no work is done from outside. Here $H$ is constant and gas is pushed in and out.
- **Confusing it with expansion against a piston or turbine.** Then the gas does work and even an ideal gas cools. Reversible adiabatic expansion has $(\partial T/\partial p)_S = TV\beta/C_p$, larger than $\mu_\text{JT}$ by $V/C_p$.
- **"Expanding gases always cool."** Hydrogen at room temperature warms in a valve.
- **Using one value of $\mu_\text{JT}$ for a large pressure drop.** In the example this overestimates the cooling.
- **Explaining a refrigerator this way.** In a household [refrigerator](../second-law/refrigerators-and-heat-pumps.md) the valve is also isenthalpic, but it is fed with liquid. The cooling comes mainly from part of the liquid evaporating.
