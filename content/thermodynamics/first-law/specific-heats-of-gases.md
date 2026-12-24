---
id: thermodynamics/first-law/specific-heats-of-gases
title: "Specific heats of gases"
summary: "C_V and C_p of an ideal gas, Mayer's relation and the ratio gamma."
prerequisites: [thermodynamics/first-law/first-law-of-thermodynamics, thermodynamics/first-law/free-expansion, thermodynamics/temperature-and-heat/heat-capacity]
tags: [thermodynamics, ideal-gas, heat-capacity]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Equipartition\"."
  - title: "Heat capacity ratio"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Heat_capacity_ratio"
    license: "CC-BY-SA-4.0"
    note: "Measured ratios for He, Ar, O2, dry air, CO2 and H2O, their fall with temperature, Mayer's relation and the equipartition values."
aliases: [calori specifici dei gas]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Warm a mole of air by one degree in a sealed rigid flask, and then do it again in a cylinder with a freely sliding piston. The second time you need $40\%$ more heat. Nothing is wrong with the thermometer: in the cylinder the gas expands as it warms, lifts the piston and pushes back the atmosphere, and the heat must pay for that work as well. A gas therefore has not one specific heat but a different one for every process. Two are enough for most purposes, $C_V$ at constant volume and $C_p$ at constant pressure. For an ideal gas they differ by exactly the gas constant $R$, whatever the gas, and their ratio $\gamma$ controls how the gas cools, how it warms and how fast sound travels in it.

## Constant volume

The **molar heat capacity** in a given process is the heat absorbed per mole and per kelvin, $\delta Q/(n\,\dd T)$, in $\mathrm{J/(mol\,K)}$, where $n$ is the number of moles. The general idea is on the page [heat capacity](../temperature-and-heat/heat-capacity.md); here we apply it to gases.

At constant volume the gas does no work. The [first law](first-law-of-thermodynamics.md), $\delta Q = \dd U + p\,\dd V$, leaves $\delta Q = \dd U$, so

$$
C_V = \frac1n\left(\frac{\partial U}{\partial T}\right)_V ,
$$

where $U$ is the internal energy in joules. For an ideal gas $U$ depends only on the temperature, as shown by [free expansion](free-expansion.md). The derivative is then an ordinary one, and

$$
\dd U = nC_V\,\dd T
$$

holds in **every** process of an ideal gas, whether or not the volume is constant. The subscript says how $C_V$ is measured, not where it may be used.

## Constant pressure and Mayer's relation

Now keep the pressure $p$ fixed and let the volume $V$ change. Put the last result into the first law:

$$
\delta Q = nC_V\,\dd T + p\,\dd V .
$$

The ideal gas law is $pV = nRT$, with $R = 8.314\unit{J/(mol\,K)}$. Differentiating it gives $p\,\dd V + V\,\dd p = nR\,\dd T$. At constant pressure $\dd p = 0$, so $p\,\dd V = nR\,\dd T$, and therefore

$$
\delta Q = nC_V\,\dd T + nR\,\dd T = n(C_V + R)\,\dd T .
$$

The factor multiplying $n\,\dd T$ is by definition $C_p$. This is **Mayer's relation**:

$$
C_p = C_V + R .
$$

The extra $R$ is the work done by one mole when it warms by one kelvin at constant pressure, $8.314\unit{J}$. It does not depend on the pressure chosen: at a higher pressure the gas expands less, and the product $p\,\Delta V$ is the same.

![Left: one mole of a monatomic ideal gas warmed from 300 K to 400 K at constant volume (vertical arrow) and at constant pressure (horizontal arrow). Both end on the same isotherm, so the internal energy rises by the same 1247 J; the second path also does 831 J of work, the hatched area. Right: molar heat capacities in units of R for helium, nitrogen and carbon dioxide near room temperature; the step from constant volume to constant pressure is R for all three.](../../../figures/thermodynamics/first-law/cv-and-cp-paths.svg)

The figure shows why the difference is universal. The two paths end on the same isotherm, so $\Delta U$ is common to both, and only the area under the horizontal path is left over.

## The ratio γ and the kinds of molecule

The **heat capacity ratio** is the pure number

$$
\gamma = \frac{C_p}{C_V} = 1 + \frac{R}{C_V},
\qquad\text{so}\qquad
C_V = \frac{R}{\gamma - 1}, \quad C_p = \frac{\gamma R}{\gamma - 1}.
$$

Since $C_V$ is positive, $\gamma$ is always greater than $1$. The more ways a molecule has of storing energy, the larger $C_V$ and the closer $\gamma$ comes to $1$.

| Gas near room temperature | $C_V$ | $C_p$ | $\gamma$ |
|---|---|---|---|
| monatomic (He, Ar) | $\frac32R$ | $\frac52R$ | $5/3 \approx 1.67$ |
| diatomic (N₂, O₂, air) | $\frac52R$ | $\frac72R$ | $7/5 = 1.40$ |
| water vapour | about $3R$ | about $4R$ | about $1.33$ |
| carbon dioxide | about $3.5R$ | about $4.5R$ | about $1.29$ |

The simple fractions come from the [equipartition of energy](../kinetic-theory-of-gases/equipartition-of-energy.md), which assigns $\frac12R$ to each quadratic term in the energy of a molecule: three for flight, and two more for the rotation of a diatomic molecule. Carbon dioxide does not give a round number, because its vibrations are only partly active at room temperature. As a gas gets hotter, vibrations take up more energy and $\gamma$ falls. For dry air it is $1.40$ at $20^\circ\mathrm{C}$ but about $1.32$ at $1000^\circ\mathrm{C}$.

## Worked example: warming the air in a cylinder

Heat $2.0\unit{mol}$ of air from $20$ to $80^\circ\mathrm{C}$, a rise of $60\unit{K}$.

- **Constant volume:** $Q = nC_V\,\Delta T = 2.0\times\frac52\times8.314\times60 = 2494\unit{J}$.
- **Constant pressure:** $Q = nC_p\,\Delta T = 2.0\times\frac72\times8.314\times60 = 3492\unit{J}$.

The difference, $998\unit{J}$, is the work of expansion, and it equals $nR\,\Delta T = 2.0\times8.314\times60$, as it should. A fraction $R/C_p = 2/7$ of the heat supplied at constant pressure ends up as work. The internal energy rises by $2494\unit{J}$ in *both* cases.

## Measuring γ, and Mayer's argument

$C_V$ is awkward to measure directly, because the flask that holds the volume fixed absorbs much more heat than the gas in it. It is easier to measure $C_p$ in a steady flow of gas, and $\gamma$ by another route. Sound is one. Its speed in an ideal gas is $v = \sqrt{\gamma RT/M}$, with $M$ the molar mass ([sound in fluids](../../mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids.md)). In dry air at $293.15\unit{K}$, $v = 343.2\unit{m/s}$ and $M = 0.028965\unit{kg/mol}$ give

$$
\gamma = \frac{Mv^2}{RT} = \frac{0.028965\times343.2^2}{8.314\times293.15} = 1.40 .
$$

In 1842 Mayer turned the reasoning around. Heat was then measured in calories and work in mechanical units, with no agreed exchange rate. Warming $1\unit{g}$ of air by $1\unit{K}$ takes, in modern values, $0.240\unit{cal}$ at constant pressure and $0.240/1.40 = 0.171\unit{cal}$ at constant volume. The difference, $0.0686\unit{cal}$, must be the expansion work, which is $R/M = 0.287\unit{J}$ for that gram. So $1\unit{cal} = 0.287/0.0686 = 4.18\unit{J}$. With the less accurate data of his day Mayer found about $3.6\unit{J}$, one of the first values of the mechanical equivalent of heat.

## Limits of the model

Mayer's relation needs only the ideal gas law and the fact that $U$ depends on $T$ alone. It remains true when $C_V$ varies with temperature. It fails for dense gases near condensation, where the forces between molecules matter. For any substance, thermodynamics gives the general result

$$
C_{p} - C_{V} = \frac{TV_m\beta^2}{\kappa_T}
$$

per mole, where $V_m$ is the molar volume, $\beta$ the volume expansion coefficient and $\kappa_T$ the isothermal compressibility ([response functions](../thermodynamic-potentials/response-functions.md)).

**Check.** For an ideal gas $\beta = 1/T$ and $\kappa_T = 1/p$, so the right side becomes $pV_m/T = R$. For liquid water at $25^\circ\mathrm{C}$ it is only $0.79\unit{J/(mol\,K)}$, about one per cent of $C_p$, because water hardly expands.

## Common mistakes

- **Using $\Delta U = nC_p\,\Delta T$ at constant pressure.** The *heat* is $nC_p\,\Delta T$; the internal energy still changes by $nC_V\,\Delta T$.
- **Mixing molar and specific values.** Per kilogram the relation reads $c_p - c_V = R/M$, which is different for each gas.
- **"A gas has two heat capacities."** It has infinitely many, one for each process; the [polytropic process](polytropic-process.md) even gives negative ones.
- **Treating $\gamma = 1.40$ as a constant of nature.** It suits air at ordinary temperatures, not hot combustion gases.

## Connections

This page combines the [first law](first-law-of-thermodynamics.md) with the [ideal gas law](../temperature-and-heat/ideal-gas-law.md). Its results feed the [ideal gas processes](ideal-gas-processes.md). In particular, $\gamma$ is the exponent of the [adiabatic process](adiabatic-process.md), and through it sets the efficiency of the [Otto cycle](../second-law/otto-cycle.md).
