---
id: thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation
title: "Van der Waals equation"
summary: "The van der Waals equation of state, its constants and its critical point."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/real-gases]
tags: [thermodynamics, real-gases, equation-of-state, critical-point]
aliases: [equazione di van der Waals]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In 1873 Johannes van der Waals proposed a simple modification of the ideal gas law that accounts for molecular size and attraction. It describes, at least qualitatively, the condensation of a gas into a liquid and the critical point.

## The equation

$$
\left(p + \frac{an^2}{V^2}\right)(V - nb) = nRT
$$

- **$b$** is the volume excluded per mole by the finite size of the molecules: the free volume is $V - nb$.
- **$a$** measures the attraction: molecules near the wall are pulled back by the others, reducing the pressure by an amount proportional to the square of the density.

| Gas | $a$ ($\mathrm{Pa\,m^6/mol^2}$) | $b$ ($10^{-5}\,\mathrm{m^3/mol}$) |
|---|---|---|
| helium | $0.0035$ | $2.4$ |
| nitrogen | $0.137$ | $3.9$ |
| carbon dioxide | $0.364$ | $4.3$ |
| water | $0.554$ | $3.0$ |

## Isotherms

Written as $p = \frac{nRT}{V - nb} - \frac{an^2}{V^2}$, the isotherms are cubic in $V$:

- **above** $T_c$, $p$ decreases monotonically with $V$;
- **below** $T_c$, they have a maximum and a minimum, with a region where $(\partial p/\partial V)_T > 0$, which violates [stability](../thermodynamic-potentials/stability-conditions.md). There the uniform fluid splits into liquid and vapour, and the real isotherm is a horizontal line fixed by the [Maxwell construction](maxwell-construction.md).

![Van der Waals isotherms: above $T_c$ monotonic, below $T_c$ with an unstable loop; the critical isotherm has an inflection point with zero slope.](../../../figures/thermodynamics/thermodynamic-phase-transitions/van-der-waals-isotherms.svg)

## Critical point

At $T_c$ the maximum and minimum merge into an inflection point with horizontal tangent: $\partial p/\partial V = 0$ and $\partial^2p/\partial V^2 = 0$. Solving,

$$
V_c = 3nb, \qquad p_c = \frac{a}{27b^2}, \qquad T_c = \frac{8a}{27Rb}
$$

The model predicts a universal critical compressibility factor $Z_c = p_cV_c/(nRT_c) = 3/8 = 0.375$; real gases have $Z_c \approx 0.23$ – $0.31$, showing the model's quantitative limits.

**Example.** From the critical constants of CO₂ ($T_c = 304\unit{K}$, $p_c = 7.38\unit{MPa}$): $a = 27R^2T_c^2/(64p_c) \approx 0.366\unit{Pa\,m^6/mol^2}$ and $b = RT_c/(8p_c) \approx 4.3\times10^{-5}\unit{m^3/mol}$, consistent with the table.

## Significance

Van der Waals showed that liquid and gas are two states of the same fluid, continuously connected above $T_c$, and that a simple molecular picture explains condensation. His equation leads to the [law of corresponding states](law-of-corresponding-states.md) and was the prototype of mean-field theories of phase transitions; he received the 1910 Nobel Prize.
