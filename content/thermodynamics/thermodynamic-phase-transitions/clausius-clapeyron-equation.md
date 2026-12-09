---
id: thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation
title: "Clausius-Clapeyron equation"
summary: "The slope of a coexistence line, dp/dT = L / (T Delta v), and the vapour pressure curve."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium]
tags: [thermodynamics, phase-transitions, vapour-pressure]
aliases: [equazione di Clausius-Clapeyron]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Clausius–Clapeyron equation** gives the slope of a coexistence curve in the phase diagram in terms of the latent heat and the volume change of the transition.

## Derivation

Along the coexistence curve of phases 1 and 2, $\mu_1(T, p) = \mu_2(T, p)$. Moving along the curve, $\dd\mu_1 = \dd\mu_2$. For a pure substance $\dd\mu = -s\,\dd T + v\,\dd p$ (molar entropy and volume). Hence

$$
-s_1\,\dd T + v_1\,\dd p = -s_2\,\dd T + v_2\,\dd p \quad\Rightarrow\quad \frac{\dd p}{\dd T} = \frac{s_2 - s_1}{v_2 - v_1}
$$

The entropy change of the transition is related to the molar latent heat by $L = T(s_2 - s_1)$, so

$$
\frac{\dd p}{\dd T} = \frac{L}{T\,\Delta v}
$$

This is the **Clapeyron equation**, exact for any first-order transition.

## Melting

For water, $\Delta v = v_\text{liquid} - v_\text{ice} < 0$ while $L > 0$: $\dd p/\dd T < 0$. With $L = 6.01\unit{kJ/mol}$, $\Delta v = -1.63\times10^{-6}\unit{m^3/mol}$ and $T = 273\unit{K}$: $\dd p/\dd T \approx -1.35\times10^7\unit{Pa/K}$, i.e. about $-0.0075\unit{K/atm}$. Pressure lowers the melting point of ice only slightly; ice skating works mainly because of surface melting and frictional heating, not pressure melting.

## Vaporization: the Clausius–Clapeyron approximation

For liquid–gas equilibrium far below the critical point, $v_\text{gas} \gg v_\text{liquid}$ and the vapour is approximately ideal, $v_\text{gas} = RT/p$:

$$
\frac{\dd p}{\dd T} = \frac{Lp}{RT^2} \quad\Rightarrow\quad \frac{\dd\ln p}{\dd(1/T)} = -\frac{L}{R}
$$

If $L$ is roughly constant,

$$
p(T) = p_0\exp\left[-\frac{L}{R}\left(\frac1T - \frac1{T_0}\right)\right]
$$

The vapour pressure rises roughly exponentially with temperature. A plot of $\ln p$ versus $1/T$ is a straight line of slope $-L/R$, which is how latent heats are measured.

![Vapour pressure of water versus temperature: approximately exponential, so that $\ln p$ is nearly linear in $1/T$.](../../../figures/thermodynamics/thermodynamic-phase-transitions/vapour-pressure.svg)

**Example: boiling at altitude.** At $3000\unit{m}$ the pressure is about $70\unit{kPa}$. With $L = 40.7\unit{kJ/mol}$, $T_0 = 373\unit{K}$, $p_0 = 101\unit{kPa}$: $1/T = 1/373 + (R/L)\ln(101/70) \approx 2.681\times10^{-3} + 7.5\times10^{-5}$, so $T \approx 363\unit{K}$, about $90^\circ\mathrm{C}$. Pasta takes longer to cook in the mountains; a pressure cooker at $2\unit{bar}$ raises the boiling point to about $120^\circ\mathrm{C}$.

## Other uses

The same equation explains the humidity of air (the saturation vapour pressure of water roughly doubles every $10\unit{K}$, which is why warm air holds much more water and why global warming intensifies rainfall), the slopes of sublimation curves, and, with the appropriate variables, the dependence of superconducting transitions on magnetic field.
