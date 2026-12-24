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
  - title: "Thermal expansion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermal_expansion"
    license: "CC-BY-SA-4.0"
    note: "Table of linear and volumetric expansion coefficients at 20 °C."
  - title: "Properties of water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Properties_of_water"
    license: "CC-BY-SA-4.0"
    note: "Temperature of maximum density of liquid water (about 3.98 °C)."
aliases: [dilatazione termica, dilatazione lineare, dilatazione volumica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Most materials grow when heated and shrink when cooled. The effect is small, a few parts in a hundred thousand per kelvin for a metal, but it is everywhere: the gaps in bridges and railway lines, the liquid column of a thermometer, the cracking of a cold glass filled with boiling water, the bending strip in an old thermostat. For small temperature changes the change of size is simply proportional to the change of temperature, and one number per material, the expansion coefficient, captures it.

## Linear expansion

A rod of length $L_0$ heated by $\Delta T$ lengthens by

$$
\Delta L = \alpha L_0\,\Delta T
$$

where $\alpha$ is the **coefficient of linear expansion**. Since $\Delta L/L_0$ is a pure number (a strain), $\alpha$ has units of $\mathrm{K^{-1}}$; because a kelvin and a degree Celsius are the same size, $\mathrm{K^{-1}}$ and $(^\circ\mathrm{C})^{-1}$ are the same unit. Precisely, $\alpha$ is a local derivative,

$$
\alpha = \frac1L\frac{\dd L}{\dd T}
$$

and it varies somewhat with temperature. The linear formula is the first-order Taylor expansion of $L(T)$; over a wide range one integrates, $L = L_0\exp\left(\int\alpha\,\dd T\right)$, which reduces to $L_0(1 + \alpha\Delta T)$ when $\alpha\Delta T \ll 1$.

| Material | $\alpha$ ($10^{-6}\unit{K^{-1}}$, near $20^\circ\mathrm{C}$) |
|---|---|
| fused quartz | $0.59$ |
| invar (Fe–Ni) | $1.2$ |
| borosilicate glass (Pyrex type) | $3.3$ |
| ordinary glass | $8.5$ |
| steel | $11$ to $13$ |
| concrete | $12$ |
| copper | $17$ |
| brass | $19$ |
| aluminium | $23.1$ |

Two pairings in the table matter in engineering. Steel and concrete have almost the same $\alpha$, which is why reinforced concrete does not tear itself apart with the seasons. Brass and steel differ, which is how a **bimetallic strip** works: two strips bonded together and heated grow by different amounts, so the pair must curve, with the faster-expanding metal on the outside.

**Example.** A $1.0\unit{km}$ steel railway track experiences a temperature range of $50\unit{K}$ over the year: $\Delta L = 12\times10^{-6}\times1000\unit{m}\times50 = 0.6\unit{m}$. Expansion joints, or rails clamped under tension at installation, prevent buckling.

## Volume expansion

For volumes the coefficient is

$$
\Delta V = \beta V_0\,\Delta T, \qquad \beta = \frac1V\left(\frac{\partial V}{\partial T}\right)_p
$$

taken at constant pressure, since squeezing also changes the volume. For an **isotropic** solid each of the three dimensions grows by the factor $1 + \alpha\Delta T$, so a block of volume $V_0 = xyz$ becomes

$$
V = V_0(1 + \alpha\Delta T)^3 = V_0\left[1 + 3\alpha\Delta T + 3(\alpha\Delta T)^2 + (\alpha\Delta T)^3\right]
$$

Dropping the higher powers, $\beta = 3\alpha$. By the same argument an area grows with coefficient $2\alpha$. The neglected terms are tiny: for aluminium heated by $100\unit{K}$, $3\alpha\Delta T = 6.93\times10^{-3}$ while $3(\alpha\Delta T)^2 = 1.6\times10^{-5}$.

**Holes and cavities expand as if they were made of the material around them.** Heating is a uniform magnification of an unstressed body, and a magnification enlarges every length, including the diameter of a hole. This is why a tight metal lid comes free under hot water and why a steel ring is heated before being slipped onto a shaft.

For liquids only $\beta$ is meaningful. Near $20^\circ\mathrm{C}$, water has $\beta \approx 2.07\times10^{-4}\unit{K^{-1}}$, mercury $1.81\times10^{-4}\unit{K^{-1}}$, ethanol $7.5\times10^{-4}\unit{K^{-1}}$ and petrol about $9.5\times10^{-4}\unit{K^{-1}}$: roughly three to thirty times more than common metals. For an ideal gas at constant pressure, $V = nRT/p$ gives $(\partial V/\partial T)_p = nR/p = V/T$, so

$$
\beta_\text{gas} = \frac1T
$$

about $3.4\times10^{-3}\unit{K^{-1}}$ at room temperature, sixteen times that of water.

## Worked examples: liquids in containers

When a liquid is heated in a container, both expand; what one sees is the **apparent expansion**, with coefficient $\beta_\text{liquid} - \beta_\text{container}$.

*A mercury thermometer.* A glass bulb of $200\unit{mm^3}$ feeds a capillary of diameter $0.10\unit{mm}$ (cross-section $7.85\times10^{-3}\unit{mm^2}$). Per kelvin the mercury's apparent volume grows by $200\times(181 - 25.5)\times10^{-6} \approx 0.031\unit{mm^3}$, using $\beta = 3\times8.5\times10^{-6}$ for glass. The column rises $0.031/0.00785 \approx 4.0\unit{mm}$ per kelvin: a tiny bulb expansion becomes a readable length because the capillary is so thin. This is the mechanism behind the liquid-in-glass [thermometer](thermometry.md).

*A full fuel tank.* A steel tank is filled to the brim with $60\unit{L}$ of petrol at $10^\circ\mathrm{C}$ and left in the sun until it reaches $30^\circ\mathrm{C}$. The petrol grows by $9.5\times10^{-4}\times60\times20 \approx 1.14\unit{L}$, the tank by only about $36\times10^{-6}\times60\times20 \approx 0.04\unit{L}$, so about $1.1\unit{L}$ overflows.

## Thermal stress

If expansion is prevented, stress builds up. Take a bar clamped between rigid walls and heated by $\Delta T$. Free, it would lengthen by $\alpha L\Delta T$; the walls push it back to its original length, which is the same as compressing it by a strain $\varepsilon = \alpha\Delta T$. By Hooke's law the compressive stress is

$$
\sigma = Y\alpha\Delta T
$$

where $Y$ is Young's modulus. The length of the bar cancels out. For steel ($Y \approx 2\times10^{11}\unit{Pa}$) and $\Delta T = 30\unit{K}$: $\sigma = 2\times10^{11}\times12\times10^{-6}\times30 = 72\unit{MPa}$, a sizeable fraction of the stress at which ordinary structural steel starts to yield. **Check:** $Y$ is in pascals and $\alpha\Delta T$ is dimensionless, so $\sigma$ is a pressure, as it must be; for $\Delta T\to0$ or $\alpha\to0$ the stress vanishes. The same idea explains thermal shock: when hot water hits cold ordinary glass, the inner surface expands while the outer does not, and the resulting stress can crack it. Borosilicate glass, with an $\alpha$ less than half as large, survives the same treatment.

## The anomaly of water

Water contracts when heated from $0$ to about $4^\circ\mathrm{C}$ and expands above: its density is maximum near $3.98^\circ\mathrm{C}$, so $\beta$ is negative below that temperature and passes through zero there. In winter the surface water of a lake cools, becomes denser and sinks, until the whole lake is near $4^\circ\mathrm{C}$. Further cooling makes the surface water *lighter*, so it stays on top and eventually freezes; ice, less dense than liquid water, floats. Lakes therefore freeze from the top down, and the water beneath stays liquid.

![Density of liquid water against temperature near freezing, with a maximum at about 4 degrees Celsius.](../../../figures/thermodynamics/temperature-and-heat/water-density.svg)

The curve in the figure is very flat near its peak, which is why the density of water changes by only about one part in ten thousand between $0$ and $8^\circ\mathrm{C}$, yet that small difference is enough to drive the overturn of a lake.

## Microscopic origin

Atoms in a solid sit in potential wells that are not symmetric: steep on the compressed side, where electron clouds overlap, and gentler on the stretched side. As temperature rises the atoms vibrate with larger amplitude, and in an asymmetric well a larger swing carries the atom further out on the soft side than in on the steep side, so the *average* separation grows. A perfectly harmonic (parabolic) well would give no expansion at all ([anharmonic oscillations](../../mechanics/oscillations/anharmonic-oscillations.md)). This is also why expansion coefficients fall towards zero at low temperature, where the vibrations become small and quantized, in step with the [heat capacity](heat-capacity.md).

## Common mistakes and connections

- **Holes shrink when heated.** They grow, as explained above.
- **Using $\beta = 3\alpha$ for every solid.** It holds for isotropic materials; crystals such as graphite or quartz have different coefficients along different axes.
- **Assuming $\alpha$ is constant over hundreds of kelvin.** It is a derivative that depends on temperature; for large ranges integrate it.
- **Forgetting the container.** A liquid's visible rise is its expansion minus the container's.
- **Thinking thermal stress depends on length.** It depends only on $Y$, $\alpha$ and $\Delta T$.

Thermal expansion is one of the response coefficients of the [equation of state](equations-of-state.md), where $\beta$ appears beside the compressibility, and the ideal-gas value $\beta = 1/T$ connects it to the [ideal gas law](ideal-gas-law.md). Thermodynamics later links $\beta$ to entropy through the [Maxwell relations](../thermodynamic-potentials/maxwell-relations.md).
