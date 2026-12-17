---
id: thermodynamics/temperature-and-heat/thermal-expansion
title: "Thermal expansion"
summary: "Linear and volume expansion coefficients, thermal stress and the anomalous expansion of water."
prerequisites: [thermodynamics/temperature-and-heat/thermometry]
tags: [thermodynamics, thermal-expansion]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Thermal expansion\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.1 \"Temperature and Thermal Energy\"."
aliases: [dilatazione termica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Most materials expand when heated. For small temperature changes the expansion is proportional to the change in temperature.

## Linear expansion

A rod of length $L_0$ heated by $\Delta T$ lengthens by

$$
\Delta L = \alpha L_0\,\Delta T
$$

where $\alpha$ is the **coefficient of linear expansion**, in $\mathrm{K^{-1}}$.

## Volume expansion

$$
\Delta V = \beta V_0\,\Delta T, \qquad \beta = \frac1V\left(\frac{\partial V}{\partial T}\right)_p
$$

For an isotropic solid, each dimension grows by the factor $1 + \alpha\Delta T$, so $V$ grows by $(1 + \alpha\Delta T)^3 \approx 1 + 3\alpha\Delta T$: $\beta = 3\alpha$. Holes and cavities expand as if they were made of the material around them.

| Material | $\alpha$ ($10^{-6}\unit{K^{-1}}$) |
|---|---|
| invar (Fe–Ni) | about $1$ |
| glass (ordinary) | $9$ |
| Pyrex glass | $3$ |
| steel | $12$ |
| aluminium | $23$ |

For liquids only $\beta$ is meaningful: water $2.1\times10^{-4}\unit{K^{-1}}$ at $20^\circ\mathrm{C}$, mercury $1.8\times10^{-4}\unit{K^{-1}}$. For an ideal gas at constant pressure, $\beta = 1/T$.

**Example.** A $1.0\unit{km}$ steel railway track experiences a temperature range of $50\unit{K}$ over the year: $\Delta L = 12\times10^{-6}\cdot1000\cdot50 = 0.6\unit{m}$. Expansion joints, or rails clamped under tension, prevent buckling.

## Thermal stress

If expansion is prevented, a stress builds up. A bar clamped between rigid walls and heated by $\Delta T$ is compressed as if squeezed back by $\alpha L\Delta T$, giving a stress $\sigma = Y\alpha\Delta T$, where $Y$ is Young's modulus. For steel and $\Delta T = 30\unit{K}$: $\sigma \approx 2\times10^{11}\cdot12\times10^{-6}\cdot30 \approx 72\unit{MPa}$.

## The anomaly of water

Water contracts when heated from $0$ to $4^\circ\mathrm{C}$ and expands above: its density is maximum at about $4^\circ\mathrm{C}$. In winter, lake water at $4^\circ\mathrm{C}$ sinks, and the colder water stays at the surface and freezes; ice, less dense than water, floats. Lakes therefore freeze from the top down, and the water below stays liquid.

![Density of liquid water as a function of temperature near freezing: a maximum at about $4^\circ\mathrm{C}$.](../../../figures/thermodynamics/temperature-and-heat/water-density.svg)

## Microscopic origin

Atoms in a solid sit in potential wells that are not symmetric: steeper on the compressed side than on the stretched side. As the thermal vibrations grow, the average separation increases. A perfectly harmonic (parabolic) well would give no expansion at all ([anharmonic oscillations](../../mechanics/oscillations/anharmonic-oscillations.md)).
