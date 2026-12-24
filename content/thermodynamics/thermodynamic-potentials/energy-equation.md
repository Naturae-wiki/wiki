---
id: thermodynamics/thermodynamic-potentials/energy-equation
title: "Energy equation"
summary: "(dU/dV)_T = T (dp/dT)_V - p and its consequences for ideal and van der Waals gases."
prerequisites: [thermodynamics/thermodynamic-potentials/maxwell-relations]
tags: [thermodynamics, internal-energy, maxwell-relations]
aliases: ["equazione dell'energia"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Let a gas expand at constant temperature. Does its internal energy change? If the molecules ignored each other it would not: their kinetic energy is fixed by the temperature, and spreading them out costs nothing. If they attract, pulling them apart raises their potential energy, and the internal energy grows with volume. This growth is hard to measure directly. The **energy equation** gives it from quantities that are easy to measure: pressure, temperature and volume. It is a striking use of the second law, because it turns an equation of state, which says nothing explicit about energy, into a statement about energy.

## Statement

For a fixed amount of a substance with internal energy $U$ (in joules), volume $V$, pressure $p$ and absolute temperature $T$,

$$
\left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial p}{\partial T}\right)_V - p .
$$

The left side is the rate at which energy must be stored to increase the volume at constant temperature. Its unit is $\mathrm{J/m^3} = \mathrm{Pa}$, so it is often called the **internal pressure**. The right side contains only the equation of state $p(T, V)$. The formula holds in equilibrium for any simple substance, gas, liquid or solid, whose only work is $p\,\dd V$.

## Derivation

Start from the [fundamental relation](fundamental-thermodynamic-relation.md), with $S$ the entropy:

$$
\dd U = T\,\dd S - p\,\dd V .
$$

Let the volume change by $\dd V$ with the temperature held fixed, and divide by $\dd V$:

$$
\left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial S}{\partial V}\right)_T - p .
$$

The derivative of the entropy is not directly measurable, but a [Maxwell relation](maxwell-relations.md), which follows from the Helmholtz free energy, replaces it:

$$
\left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial p}{\partial T}\right)_V .
$$

Inserting this gives the energy equation. The two terms have a simple reading. The first is the heat absorbed per unit of volume in a reversible isothermal expansion; the second is the work done. What is left over stays in the substance.

**A graphical reading.** Plot $p$ against $T$ at constant volume and draw the tangent at the state of interest. Followed back to $T = 0$, the tangent reaches the height $p - T(\partial p/\partial T)_V$, which is minus the internal pressure. For an ideal gas the line passes through the origin. For an attracting gas it meets the axis below it.

![Left: pressure against temperature for one mole of gas in 1 litre. The ideal gas (dotted) points to the origin. The line for carbon dioxide in the van der Waals model (solid, extended dashed) meets zero temperature at −3.6 bar, which is minus the internal pressure. Right: internal energy of carbon dioxide against molar volume at 300 K (solid) and 293.6 K (dashed). A free expansion from 1 to 2 litres keeps the energy fixed, so it moves horizontally to the colder curve.](../../../figures/thermodynamics/thermodynamic-potentials/internal-pressure-and-cooling.svg)

## Ideal gas and radiation

**Ideal gas.** From $p = nRT/V$, with $n$ the number of moles and $R = 8.314\unit{J/(mol\,K)}$, $T(\partial p/\partial T)_V = nRT/V = p$. The two terms cancel:

$$
\left(\frac{\partial U}{\partial V}\right)_T = 0 .
$$

The internal energy of a gas that obeys $pV = nRT$ depends on temperature alone. The [free expansion](../first-law/free-expansion.md) suggested this by experiment; here it is a consequence of the equation of state and the second law. The same happens for any equation of state of the form $p = T\,g(V)$, with $g$ any function of volume. Hard spheres, which repel on contact but do not attract, are of this kind.

**Radiation.** Thermal radiation in a cavity exerts a pressure $p = u/3$, where the energy density $u = U/V$ depends only on $T$. Then $(\partial U/\partial V)_T = u$, and the energy equation reads

$$
u = \frac{T}{3}\,\frac{\dd u}{\dd T} - \frac{u}{3}, \qquad\text{or}\qquad \frac{\dd u}{u} = 4\,\frac{\dd T}{T} .
$$

Integrating, $u \propto T^4$. The fourth power that governs [thermal radiation](../temperature-and-heat/thermal-radiation.md) comes out of a few lines of thermodynamics. Only the constant in front needs quantum theory.

## Van der Waals gas

The [van der Waals equation](../thermodynamic-phase-transitions/van-der-waals-equation.md) is $p = nRT/(V - nb) - an^2/V^2$, where the constant $a$ describes the attraction and $b$ the size of the molecules. Here $T(\partial p/\partial T)_V = nRT/(V - nb)$, which is $p + an^2/V^2$, so

$$
\left(\frac{\partial U}{\partial V}\right)_T = \frac{an^2}{V^2} > 0 .
$$

The size $b$ has dropped out; attraction alone matters. To integrate, we need to know how the heat capacity $C_V$ depends on volume. Differentiating the energy equation with respect to $T$ and exchanging the order of the derivatives,

$$
\left(\frac{\partial C_V}{\partial V}\right)_T = T\left(\frac{\partial^2p}{\partial T^2}\right)_V ,
$$

which is zero here, because $p$ is linear in $T$. If the molar heat capacity $C_{V,\text m}$ is also constant in the temperature range considered,

$$
U = nC_{V,\text m}T - \frac{an^2}{V} + \text{const} .
$$

In a free expansion from $V_1$ to $V_2$ neither heat nor work is exchanged, so $U$ is unchanged and the gas **cools**:

$$
\Delta T = -\frac{an}{C_{V,\text m}}\left(\frac1{V_1} - \frac1{V_2}\right) .
$$

**Worked example.** Take $1\unit{mol}$ of CO₂, with $a = 0.364\unit{Pa\,m^6/mol^2}$ and $C_{V,\text m} = 28.5\unit{J/(mol\,K)}$, expanding freely from $1\unit{L}$ to $2\unit{L}$. At the start the internal pressure is $0.364/(10^{-3})^2 = 3.64\times10^5\unit{Pa}$, or $3.6\unit{bar}$, the intercept in the figure. The potential energy rises by $0.364\times(1000 - 500) = 182\unit{J}$, and the temperature changes by $-182/28.5 = -6.4\unit{K}$.

**Limit.** For nitrogen at $300\unit{K}$ and atmospheric pressure, $a = 0.137\unit{Pa\,m^6/mol^2}$ gives an internal pressure of about $230\unit{Pa}$, only $0.2\,\%$ of the actual pressure. Dilute gases are nearly ideal in this respect too.

## Liquids

For a liquid or solid it is convenient to use the [response functions](response-functions.md): $(\partial p/\partial T)_V = \beta/\kappa_T$, with $\beta$ the expansion coefficient and $\kappa_T$ the isothermal compressibility. Then

$$
\left(\frac{\partial U}{\partial V}\right)_T = \frac{T\beta}{\kappa_T} - p .
$$

For water at $25^\circ\mathrm{C}$, $\beta/\kappa_T = 5.7\times10^5\unit{Pa/K}$, so the internal pressure is about $1.7\times10^8\unit{Pa}$, some $1700$ times atmospheric pressure. For many liquids it is a rough measure of how firmly the molecules hold together, but not for water, whose hydrogen bonds make it unusual. It is not even always positive: between $0$ and $4^\circ\mathrm{C}$ water has $\beta < 0$, and its energy at constant temperature falls as the volume grows.

## The companion equation for enthalpy

The same steps applied to $\dd H = T\,\dd S + V\,\dd p$, with the Maxwell relation $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$, give

$$
\left(\frac{\partial H}{\partial p}\right)_T = V - T\left(\frac{\partial V}{\partial T}\right)_p = V(1 - T\beta) .
$$

For an ideal gas $\beta = 1/T$, and the [enthalpy](enthalpy.md) too depends on temperature alone. For real gases this expression is the starting point of the [Joule–Thomson effect](joule-thomson-effect.md).

## Common mistakes

- **Reading $\dd U = T\,\dd S - p\,\dd V$ as if $(\partial U/\partial V)_T = -p$.** The derivative equal to $-p$ is the one at constant *entropy*.
- **Writing $\dd U = C_V\,\dd T$ for every substance.** In general $\dd U = C_V\,\dd T + \left[T(\partial p/\partial T)_V - p\right]\dd V$. The second term vanishes for ideal gases, or at constant volume.
- **Confusing internal pressure with pressure.** A gauge reads $p$. The internal pressure is a rate of change of energy, and adds to $p$ in the van der Waals equation.
- **Differentiating at the wrong thing fixed.** $(\partial p/\partial T)_V$ is measured in a rigid container. At constant pressure the derivative of $p$ would be zero.
- **Using it across a phase boundary.** At fixed temperature, a boiling liquid gains energy as it turns to vapour along a line of constant pressure. There the slope of the [vapour-pressure curve](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md) takes the place of $(\partial p/\partial T)_V$.
