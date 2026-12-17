---
id: thermodynamics/temperature-and-heat/equations-of-state
title: "Equations of state"
summary: "Relations among p, V and T for a substance, and the p-V-T surface."
prerequisites: [thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [thermodynamics, equation-of-state]
aliases: [equazioni di stato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An **equation of state** is a relation $f(p, V, T) = 0$ among the state variables of a substance in equilibrium. It encodes the properties of the material; thermodynamics itself cannot derive it, but it constrains what it may look like.

## The p–V–T surface

For a fixed amount of a simple substance, the equilibrium states form a surface in the space $(p, V, T)$. Projections of this surface give the familiar diagrams: isotherms on the $p$–$V$ plane, the [phase diagram](../thermodynamic-phase-transitions/phase-diagrams.md) on the $p$–$T$ plane. For a real substance the surface has regions for solid, liquid and gas, joined by flat regions where two phases coexist.

![The $p$–$V$–$T$ surface of an ideal gas: each point is an equilibrium state; curves of constant $T$ are hyperbolas.](../../../figures/thermodynamics/temperature-and-heat/pvt-surface.svg)

## Examples

- **Ideal gas:** $pV = nRT$ ([ideal gas law](ideal-gas-law.md)).
- **Van der Waals gas:** $\left(p + a\frac{n^2}{V^2}\right)(V - nb) = nRT$, with corrections for molecular attraction ($a$) and size ($b$) ([van der Waals equation](../thermodynamic-phase-transitions/van-der-waals-equation.md)).
- **Virial expansion:** $\frac{pV}{nRT} = 1 + \frac{B(T)\,n}{V} + \frac{C(T)\,n^2}{V^2} + \dots$ ([virial equation of state](../thermodynamic-phase-transitions/virial-equation-of-state.md)).
- **Solids and liquids**, near a reference state: $V = V_0\left[1 + \beta(T - T_0) - \kappa_T(p - p_0)\right]$.
- **Paramagnet:** Curie's law $M = C\,B/T$ relates magnetization, field and temperature.

## Response coefficients

Partial derivatives of the equation of state are measurable material properties:

$$
\beta = \frac1V\left(\frac{\partial V}{\partial T}\right)_p, \qquad \kappa_T = -\frac1V\left(\frac{\partial V}{\partial p}\right)_T
$$

the volume [expansion coefficient](thermal-expansion.md) and the isothermal compressibility. For an ideal gas $\beta = 1/T$ and $\kappa_T = 1/p$.

Because $p$, $V$, $T$ are linked by one relation, their partial derivatives obey the cyclic rule

$$
\left(\frac{\partial p}{\partial T}\right)_V\left(\frac{\partial T}{\partial V}\right)_p\left(\frac{\partial V}{\partial p}\right)_T = -1 \quad\Rightarrow\quad \left(\frac{\partial p}{\partial T}\right)_V = \frac{\beta}{\kappa_T}
$$

**Example.** Water has $\beta \approx 2.1\times10^{-4}\unit{K^{-1}}$ and $\kappa_T \approx 4.6\times10^{-10}\unit{Pa^{-1}}$ at room temperature. Heating water in a rigid closed container by $1\unit{K}$ raises its pressure by about $\beta/\kappa_T \approx 4.6\times10^5\unit{Pa}$, nearly $5\unit{bar}$: why water pipes burst when water is trapped and heated.

## What thermodynamics adds

The equation of state alone does not fix all properties: energy-related quantities such as heat capacities need a second relation. Thermodynamics shows how the two are linked, for example through the [energy equation](../thermodynamic-potentials/energy-equation.md), and statistical mechanics derives both from the microscopic interactions.
