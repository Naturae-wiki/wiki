---
id: thermodynamics/thermodynamic-potentials/joule-thomson-effect
title: "Joule-Thomson effect"
summary: "Throttling at constant enthalpy, the Joule-Thomson coefficient and the inversion temperature."
prerequisites: [thermodynamics/thermodynamic-potentials/enthalpy, thermodynamics/thermodynamic-potentials/maxwell-relations]
tags: [thermodynamics, enthalpy, real-gases, refrigeration]
aliases: [effetto Joule-Thomson]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When a gas flows steadily through a porous plug or a valve from high to low pressure, with no heat exchange, its temperature changes. This is the **Joule–Thomson effect** (Joule and William Thomson, 1852), the basis of gas liquefaction.

## Throttling conserves enthalpy

Consider a fixed amount of gas pushed through the plug: on the high-pressure side the piston does work $p_1V_1$ on it, on the low-pressure side it does work $p_2V_2$. With no heat exchange, $U_2 - U_1 = p_1V_1 - p_2V_2$, so

$$
H_1 = H_2
$$

Throttling is an **isenthalpic**, irreversible process.

![Throttling: gas forced through a porous plug from pressure $p_1$ to $p_2$ keeps the same enthalpy, but its temperature changes.](../../../figures/thermodynamics/thermodynamic-potentials/throttling.svg)

## Joule–Thomson coefficient

$$
\mu_\text{JT} = \left(\frac{\partial T}{\partial p}\right)_H = \frac{V}{C_p}\,(T\beta - 1)
$$

using the [enthalpy equation](energy-equation.md). Since $\dd p < 0$ in throttling, the gas **cools** if $\mu_\text{JT} > 0$ and warms if $\mu_\text{JT} < 0$.

- **Ideal gas:** $\beta = 1/T$, $\mu_\text{JT} = 0$; no temperature change.
- **Real gases:** at low temperature attraction dominates and $\mu_\text{JT} > 0$; at high temperature repulsion dominates and $\mu_\text{JT} < 0$.

## Inversion temperature

The temperature at which $\mu_\text{JT}$ changes sign is the **inversion temperature**. For a van der Waals gas at low pressure,

$$
\mu_\text{JT} \approx \frac{1}{C_p}\left(\frac{2a}{RT} - b\right), \qquad T_\text{inv} = \frac{2a}{Rb}
$$

which is $6.75$ times the critical temperature. Measured maximum inversion temperatures: nitrogen about $620\unit{K}$, hydrogen about $200\unit{K}$, helium about $45\unit{K}$. Hydrogen and helium warm when throttled at room temperature and must be precooled (hydrogen with liquid nitrogen, helium with liquid hydrogen) before the effect can liquefy them.

**Example.** Nitrogen at room temperature has $\mu_\text{JT} \approx 0.2\unit{K/bar}$: throttling from $200\unit{bar}$ to $1\unit{bar}$ cools it by about $40\unit{K}$.

## Liquefaction

In the Linde–Hampson process, compressed gas is cooled, throttled, and the cold expanded gas is used to precool the incoming high-pressure gas in a counter-flow heat exchanger. The temperature falls cycle after cycle until part of the gas liquefies. The same principle, with a refrigerant that partly evaporates in the valve, operates in every household [refrigerator](../second-law/refrigerators-and-heat-pumps.md).
