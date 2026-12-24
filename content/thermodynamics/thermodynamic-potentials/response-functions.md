---
id: thermodynamics/thermodynamic-potentials/response-functions
title: "Response functions"
summary: "Heat capacities, compressibilities and the expansion coefficient, with C_p - C_V = T V alpha^2 / kappa_T."
prerequisites: [thermodynamics/thermodynamic-potentials/maxwell-relations]
tags: [thermodynamics, heat-capacity, compressibility]
aliases: [funzioni risposta, coefficienti termodinamici]
references:
  - title: "Relations between heat capacities"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Relations_between_heat_capacities"
    license: "CC-BY-SA-4.0"
    note: "Outline of the derivations of the difference and ratio of heat capacities, ideal-gas check, and sign conditions."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Poke a substance gently and see what it does. Add a little heat: how much does it warm? Raise the pressure a little: how much does it shrink? Warm it: how much does it swell? The answers are the **response functions**: heat capacities, compressibilities and the expansion coefficient. They are the numbers found in tables of materials, because they are what laboratories measure. They look like separate properties, but thermodynamics ties them together. Three of them determine the others, so that a quantity hard to measure, such as the heat capacity of a liquid at constant volume, can be computed from easier ones. They also say how close a substance is to an instability: a very large response is a warning that its state is about to change.

## The main response functions

Let $S$ be the entropy, $T$ the absolute temperature, $p$ the pressure and $V$ the volume of a fixed amount of substance. The **heat capacities** at constant volume and pressure, in $\mathrm{J/K}$, are

$$
C_V = T\left(\frac{\partial S}{\partial T}\right)_V, \qquad C_p = T\left(\frac{\partial S}{\partial T}\right)_p ,
$$

since the heat absorbed reversibly is $T\,\dd S$. The **expansion coefficient**, in $\mathrm{K^{-1}}$, and the **isothermal** and **adiabatic compressibilities**, in $\mathrm{Pa^{-1}}$, are

$$
\beta = \frac1V\left(\frac{\partial V}{\partial T}\right)_p, \qquad
\kappa_T = -\frac1V\left(\frac{\partial V}{\partial p}\right)_T, \qquad
\kappa_S = -\frac1V\left(\frac{\partial V}{\partial p}\right)_S .
$$

The minus signs make the compressibilities positive, since volume falls as pressure rises. Dividing by $V$ makes $\beta$, $\kappa_T$ and $\kappa_S$ independent of the size of the sample.

All of them are second derivatives of a potential. For the [Gibbs free energy](gibbs-free-energy.md), $S = -(\partial G/\partial T)_p$ and $V = (\partial G/\partial p)_T$, so

$$
C_p = -T\,\frac{\partial^2G}{\partial T^2}, \qquad V\beta = \frac{\partial^2G}{\partial T\,\partial p}, \qquad V\kappa_T = -\frac{\partial^2G}{\partial p^2} .
$$

A function of two variables has three second derivatives. That is why three response functions, $C_p$, $\beta$ and $\kappa_T$, are enough to find the rest.

## A tool: the pressure at constant volume

Both relations below need the rate at which pressure rises when a substance is heated in a rigid container. Write $V(T, p)$ and use the definitions:

$$
\dd V = V\beta\,\dd T - V\kappa_T\,\dd p .
$$

At constant volume $\dd V = 0$, hence

$$
\left(\frac{\partial p}{\partial T}\right)_V = \frac{\beta}{\kappa_T} .
$$

For water at $25^\circ\mathrm{C}$, with $\beta = 2.57\times10^{-4}\unit{K^{-1}}$ and $\kappa_T = 4.52\times10^{-10}\unit{Pa^{-1}}$, this is $5.7\times10^5\unit{Pa/K}$: between five and six atmospheres for each degree. A completely filled, closed bottle bursts for this reason, and it is why $C_V$ of a liquid is so hard to measure directly.

## Difference of the heat capacities

Consider the entropy as a function of $T$ and $V$, and let $V$ itself follow the temperature at constant pressure. The chain rule gives

$$
\left(\frac{\partial S}{\partial T}\right)_p = \left(\frac{\partial S}{\partial T}\right)_V + \left(\frac{\partial S}{\partial V}\right)_T\left(\frac{\partial V}{\partial T}\right)_p .
$$

The last factor is $V\beta$. The one before it is not directly measurable, but a [Maxwell relation](maxwell-relations.md) turns it into $(\partial S/\partial V)_T = (\partial p/\partial T)_V = \beta/\kappa_T$. Multiplying by $T$,

$$
C_p - C_V = \frac{TV\beta^2}{\kappa_T} .
$$

**Units.** $\mathrm{K}\cdot\mathrm{m^3}\cdot\mathrm{K^{-2}}/\mathrm{Pa^{-1}} = \mathrm{Pa\,m^3/K} = \mathrm{J/K}$, as required.

**Ideal gas.** Here $\beta = 1/T$ and $\kappa_T = 1/p$, so $C_p - C_V = pV/T = nR$, Mayer's relation.

Since $\beta$ enters squared and $\kappa_T > 0$ in a stable substance ([stability conditions](stability-conditions.md)), $C_p$ is never smaller than $C_V$. They are equal where $\beta = 0$. This holds even where a substance shrinks on warming, as water does between $0$ and $4^\circ\mathrm{C}$. For gases most of the extra heat pays for the work of expansion; for liquids and solids most of it goes into pulling the molecules further apart against their attraction.

## Ratio of the heat capacities

For three variables linked by one equation, such as $S$, $T$ and $p$, the triple product rule says $(\partial S/\partial T)_p\,(\partial T/\partial p)_S\,(\partial p/\partial S)_T = -1$. Solving for the first factor, and doing the same with $V$ in place of $p$,

$$
\left(\frac{\partial S}{\partial T}\right)_p = -\left(\frac{\partial S}{\partial p}\right)_T\left(\frac{\partial p}{\partial T}\right)_S, \qquad
\left(\frac{\partial S}{\partial T}\right)_V = -\left(\frac{\partial S}{\partial V}\right)_T\left(\frac{\partial V}{\partial T}\right)_S .
$$

Divide the first by the second. The two derivatives at constant $T$ combine into $(\partial V/\partial p)_T = -V\kappa_T$. The two at constant $S$ combine into $(\partial p/\partial V)_S = -1/(V\kappa_S)$. Therefore

$$
\frac{C_p}{C_V} = \frac{\kappa_T}{\kappa_S} = \gamma .
$$

A substance is stiffer when compressed too fast for heat to escape, because compression usually warms it and the warming resists further compression. The factor by which it is stiffer is exactly the ratio of its heat capacities.

## Worked example: water, copper and sound

**Water at $25^\circ\mathrm{C}$.** The molar volume is $V = 1.807\times10^{-5}\unit{m^3}$ and $C_p = 75.3\unit{J/(mol\,K)}$. Then

$$
C_p - C_V = \frac{298.15\times1.807\times10^{-5}\times(2.57\times10^{-4})^2}{4.52\times10^{-10}} = 0.79\unit{J/(mol\,K)},
$$

about $1\,\%$ of $C_p$, so $C_V = 74.5\unit{J/(mol\,K)}$ and $\gamma = 1.011$.

**Copper at $25^\circ\mathrm{C}$.** With $V = 7.09\times10^{-6}\unit{m^3/mol}$, $\beta = 4.95\times10^{-5}\unit{K^{-1}}$ and $\kappa_T = 7.3\times10^{-12}\unit{Pa^{-1}}$, the difference is $0.71\unit{J/(mol\,K)}$, about $3\,\%$ of $C_p = 24.4\unit{J/(mol\,K)}$. For condensed matter the difference is small, and tables usually list only the value at constant pressure.

![Liquid water at 1 atm between 0 and 99 °C. Left: specific heat at constant pressure (solid) and at constant volume (dashed). Right: isothermal (solid) and adiabatic (dashed) compressibility. In both panels the two curves touch at 4 °C, where the expansion coefficient vanishes, and separate on warming; at each temperature the ratio of the curves is the same in the two panels.](../../../figures/thermodynamics/thermodynamic-potentials/water-response-functions.svg)

The figure shows both relations at work on water. The curves meet at $4^\circ\mathrm{C}$ and draw apart as $\beta$ grows; near boiling $\gamma$ reaches $1.12$. "The difference is small" is therefore a statement about a temperature range, not a law.

**Sound.** The speed of [sound](../../acoustics/acoustics/acoustic-wave-equation.md) is $v = 1/\sqrt{\rho\kappa_S}$, with $\rho$ the density: the compressions are too quick for heat to flow between crests and troughs. For water, $\kappa_S = \kappa_T/\gamma = 4.47\times10^{-10}\unit{Pa^{-1}}$ and $\rho = 997\unit{kg/m^3}$ give $1497\unit{m/s}$. For air at $20^\circ\mathrm{C}$, with $\gamma = 1.40$, the choice matters more: the adiabatic value gives $343\unit{m/s}$, as observed, and the isothermal one $290\unit{m/s}$.

## Limits and common mistakes

- **Expecting finite values everywhere.** At a boiling point heat is absorbed with no rise in temperature, so $C_p$ is infinite there. On approaching a *critical point*, $\kappa_T$, $\beta$ and $C_p$ grow without bound. Small pressure differences then produce large differences in density, and the fluid turns milky (critical opalescence).
- **Treating them as constants.** They depend on $T$ and $p$. At low temperature $C_p$, $C_V$ and $\beta$ all tend to zero, as the [third law](third-law.md) requires.
- **Confusing linear and volume expansion.** Tables for solids often give the linear coefficient $\alpha$. For a solid that expands equally in all directions, $\beta = 3\alpha$. Some books also write $\alpha$ for the volume coefficient.
- **Mixing molar and specific quantities.** If $C_p$ is per mole, $V$ must be the molar volume; if per kilogram, $V = 1/\rho$.
- **Using $C_p - C_V = nR$ for liquids and solids.** That is the ideal-gas case only. For water at $25^\circ\mathrm{C}$ it would be ten times too large.

## Connections

The definitions rest on [entropy](../second-law/entropy.md) and on the potentials, and the two relations on the [Maxwell relations](maxwell-relations.md). The signs of $C_V$ and $\kappa_T$ are the subject of [stability conditions](stability-conditions.md). The combination $T\beta - 1$ decides whether a gas cools when throttled, in the [Joule–Thomson effect](joule-thomson-effect.md). Jumps and divergences of the response functions are used to sort phase transitions into kinds, in the [Ehrenfest classification](../thermodynamic-phase-transitions/ehrenfest-classification.md). The heat capacity itself, with its measurement and its values for common substances, is introduced in [heat capacity](../temperature-and-heat/heat-capacity.md).
