---
id: thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation
title: "Clausius-Clapeyron equation"
summary: "The slope of a coexistence line, dp/dT = L / (T Delta v), and the vapour pressure curve."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium]
tags: [thermodynamics, phase-transitions, vapour-pressure]
references:
  - title: "Clausius–Clapeyron relation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Clausius%E2%80%93Clapeyron_relation"
    license: "CC-BY-SA-4.0"
    note: "History (Clapeyron 1834, Clausius 1850), pressure melting and skating, 7 % more water vapour per degree."
  - title: "Vapour pressure of water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Vapour_pressure_of_water"
    license: "CC-BY-SA-4.0"
    note: "Table of the vapour pressure of water from 0 to 100 °C, used in the text and in the figure."
aliases: [equazione di Clausius-Clapeyron]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Water boils at $100^\circ\mathrm{C}$ at sea level, near $90^\circ\mathrm{C}$ on a $3000\unit{m}$ mountain, and near $120^\circ\mathrm{C}$ in a pressure cooker. How much does the boiling point move for a given change in pressure? The **Clausius–Clapeyron equation** answers this for any border between two phases. The picture to keep in mind is of two phases balanced on a coexistence curve. Raising the temperature favours the phase with more entropy, raising the pressure favours the phase with less volume, and to keep the balance the two changes must compensate. The slope of the curve is the exchange rate between them.

## Statement

Along the curve in the $p$–$T$ plane where phases 1 and 2 of a pure substance coexist,

$$
\frac{\dd p}{\dd T} = \frac{L}{T\,\Delta v} .
$$

Here $T$ is the absolute temperature in kelvins, $L$ the molar [latent heat](../temperature-and-heat/latent-heat.md) absorbed in going from phase 1 to phase 2, in $\mathrm{J/mol}$, and $\Delta v = v_2 - v_1$ the change in molar volume, in $\mathrm{m^3/mol}$. Heat and volume per kilogram work equally well, provided both use the same basis. This form is also called the *Clapeyron equation*, after Émile Clapeyron, who published it in 1834. Rudolf Clausius put it on its modern footing in 1850. It is exact for every first-order transition.

## Derivation

At a point of the curve the two phases have equal [chemical potential](conditions-for-phase-equilibrium.md), $\mu_1(T, p) = \mu_2(T, p)$. Take a neighbouring point of the curve, at $T + \dd T$ and $p + \dd p$. The phases coexist there too, so the chemical potentials are again equal, and subtracting the two equalities gives

$$
\dd\mu_1 = \dd\mu_2 .
$$

![Left: a small step along a coexistence curve. The chemical potentials of the two phases are equal at both ends, so they change by the same amount. Right: error of the integrated formula for the vapour pressure of water against tabulated values. With constant latent heat (circles) it reaches 37 per cent at 0 °C; letting the latent heat fall linearly with temperature (squares) reduces it to about 5 per cent.](../../../figures/thermodynamics/thermodynamic-phase-transitions/coexistence-slope-and-error.svg)

For a pure substance $\dd\mu = -s\,\dd T + v\,\dd p$, with $s$ the molar entropy. Substituting,

$$
-s_1\,\dd T + v_1\,\dd p = -s_2\,\dd T + v_2\,\dd p .
$$

Collect the terms: $(v_2 - v_1)\,\dd p = (s_2 - s_1)\,\dd T$, so

$$
\frac{\dd p}{\dd T} = \frac{s_2 - s_1}{v_2 - v_1} .
$$

The transition takes place reversibly at constant temperature, so the heat absorbed is $L = T\,(s_2 - s_1)$. Replacing the entropy difference by $L/T$ gives the statement.

**Dimensional check.** $L/(T\,\Delta v)$ has units $\mathrm{(J/mol)/(K\cdot m^3/mol)} = \mathrm{J/(m^3\,K)} = \mathrm{Pa/K}$, a pressure per kelvin.

## Melting: why ice is unusual

When ice melts, $L = 6.01\unit{kJ/mol}$ is positive, but the volume *decreases*: $\Delta v = -1.63\times10^{-6}\unit{m^3/mol}$. At $T = 273.15\unit{K}$

$$
\frac{\dd p}{\dd T} = \frac{6010}{273.15\times(-1.63\times10^{-6})} = -1.35\times10^7\unit{Pa/K} .
$$

The melting curve is very steep and leans to the left: each atmosphere lowers the melting point by $101\,325/(1.35\times10^7) = 0.0075\unit{K}$. For most substances $\Delta v > 0$ and the curve leans to the right.

**Does pressure make ice skating possible?** A skater of weight $700\unit{N}$ on a blade touching $1.5\unit{cm^2}$ exerts $4.7\unit{MPa}$, which lowers the melting point by $0.35\unit{K}$. To melt ice at $-7^\circ\mathrm{C}$ would take about $95\unit{MPa}$, twenty times more. Pressure melting cannot be the main reason that skates glide; frictional heating and the mobile surface layer of ice matter more.

## Vaporization: the approximate form

For a liquid and its vapour far below the critical point two approximations are good: the vapour takes up far more room than the liquid, so $\Delta v \approx v_\text{gas}$, and it is nearly ideal, so $v_\text{gas} = RT/p$, with $R = 8.314\unit{J/(mol\,K)}$. Then

$$
\frac{\dd p}{\dd T} = \frac{Lp}{RT^2}, \qquad\text{or}\qquad \frac{1}{p}\frac{\dd p}{\dd T} = \frac{L}{RT^2} .
$$

**Check against the exact equation.** For water at $100^\circ\mathrm{C}$, per kilogram, $L = 2.256\times10^6\unit{J/kg}$ and $\Delta v = 1.671\unit{m^3/kg}$, so the exact slope is $2.256\times10^6/(373.15\times1.671) = 3.62\unit{kPa/K}$. The approximate form gives $3.56\unit{kPa/K}$, about $2\%$ less, because real steam is slightly denser than an ideal gas. Either way, one kelvin of boiling point corresponds to a change of pressure of about $3.6\%$.

If $L$ is taken as constant, both sides can be integrated from a known point $(T_0, p_0)$. The left side gives $\ln(p/p_0)$; the right side gives $-\frac LR\left(\frac1T - \frac1{T_0}\right)$, because the derivative of $-1/T$ is $1/T^2$. Therefore

$$
p(T) = p_0\exp\left[-\frac{L}{R}\left(\frac1T - \frac1{T_0}\right)\right] .
$$

![Vapour pressure of water versus temperature, computed from the formula with constant $L$: $p$ rises steeply, and $\ln p$ is linear in $1/T$.](../../../figures/thermodynamics/thermodynamic-phase-transitions/vapour-pressure.svg)

A plot of $\ln p$ against $1/T$ is a straight line of slope $-L/R$, so a latent heat can be found with a thermometer and a pressure gauge, without measuring heat. From the tabulated vapour pressures $47.37\unit{kPa}$ at $80^\circ\mathrm{C}$ and $101.32\unit{kPa}$ at $100^\circ\mathrm{C}$,

$$
L = \frac{R\ln(101.32/47.37)}{1/353.15 - 1/373.15} = 41.6\unit{kJ/mol} ,
$$

within about $1\%$ of the calorimetric value halfway between.

## Worked example: boiling at altitude

At $3000\unit{m}$ the pressure is about $70\unit{kPa}$. Solve the integrated formula for $1/T$, with $L = 40.65\unit{kJ/mol}$, $T_0 = 373.15\unit{K}$ and $p_0 = 101.3\unit{kPa}$:

$$
\frac1T = \frac1{373.15} + \frac{8.314}{40\,650}\ln\frac{101.3}{70} = 2.6799\times10^{-3} + 0.0756\times10^{-3} = 2.7555\times10^{-3}\unit{K^{-1}} .
$$

This gives $T = 362.9\unit{K}$, or $89.8^\circ\mathrm{C}$; the table lists $70.1\unit{kPa}$ at $90^\circ\mathrm{C}$. Food takes longer to cook there, because boiling water is cooler. In a pressure cooker at an absolute pressure of $200\unit{kPa}$ the same formula gives $120^\circ\mathrm{C}$.

## How good is the approximation?

The right panel of the figure compares the formula, anchored at $100^\circ\mathrm{C}$, with measured values. Near the anchor it is excellent. At $50^\circ\mathrm{C}$ it is $8\%$ too high, and at $0^\circ\mathrm{C}$ it gives $0.84\unit{kPa}$ instead of $0.61$. The main culprit is the constant $L$: the latent heat of water is about $45\unit{kJ/mol}$ at $0^\circ\mathrm{C}$, not $40.65$. The remedy is to use a value of $L$ suited to the temperature range, or to let it vary.

**Limiting case.** Near the critical point both approximations fail, since the vapour is dense and far from ideal. There $L$ and $\Delta v$ both go to zero, while their ratio, and so the slope of the curve, stays finite.

## Uses

- **Humidity and climate.** At $15^\circ\mathrm{C}$, $L/(RT^2) \approx 0.064\unit{K^{-1}}$: the saturation vapour pressure grows by $6$ to $7\%$ per kelvin. It doubles from $0$ to $10^\circ\mathrm{C}$. Warmer air can therefore carry more vapour, which feeds heavier rainfall; see [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md).
- **Sublimation.** The same formula holds with the latent heat of sublimation, $L_s = L_f + L_v$. Since $L_s > L_v$, the sublimation curve is steeper than the vaporization curve where they meet, at the triple point.

## Common mistakes

- **Using Celsius temperatures.** $T$ is absolute, in $L/T$ and in $1/T$ alike.
- **Mixing bases.** $L$ per kilogram goes with volume per kilogram, but $R$ is per mole: the exponential form needs molar $L$.
- **Reversing the difference.** $L$ and $\Delta v$ must refer to the same direction of change.
- **Applying the exponential form to melting.** It assumes an ideal gas on one side. For melting use the exact equation.

## Connections

The equation follows from the [conditions for phase equilibrium](conditions-for-phase-equilibrium.md) and gives the slopes of the borders in [phase diagrams](phase-diagrams.md). It fails for transitions without latent heat or volume change, where $\Delta s$ and $\Delta v$ are both zero; their analogue is discussed in the [Ehrenfest classification](ehrenfest-classification.md).
