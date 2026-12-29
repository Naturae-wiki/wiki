---
id: structural-engineering/geotechnical-and-hydraulic-engineering/consolidation-of-clay
title: "Consolidation of clay"
summary: "Slow settlement as water leaves loaded clay: compression index, Terzaghi's diffusion equation and settlement time."
prerequisites: [structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress, structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils, differential-equations/partial-differential-equations/heat-equation]
tags: [soil-mechanics, consolidation, settlement, clay, diffusion]
aliases: [consolidazione delle argille, consolidazione monodimensionale, consolidazione edometrica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Consolidation (soil)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Consolidation_(soil)
    license: CC-BY-SA-4.0
    note: "Checked in words: spring analogy, primary and secondary consolidation, compression and recompression index, preconsolidation stress, time factor with drainage path."
---

Press a wet sponge under a plate and it shrinks as fast as the water can escape. Now make the pores thousands of times finer. The sponge must still lose water in order to shrink, but the water needs years to find its way out. A building on saturated clay is in this position. The grains and the water hardly compress, so the clay can become thinner only by expelling water, and clay lets water through very slowly. The settlement can therefore continue long after construction ends. Two questions follow: **how much** will the ground settle, and **how long** will it take? They have separate answers, and depend on different properties of the clay.

## A spring in a cylinder of water

The classic model is a cylinder full of water, closed by a piston that rests on a spring. The spring stands for the skeleton of particles, the water for the pore water. A small hole in the piston stands for the low permeability.

Put a load on the piston. At first no water has left, so the spring has not shortened and carries none of the new load: the water carries it all, by a rise in pressure. Water then leaks out, the piston sinks, the spring takes a growing share and the pressure falls. When the extra pressure is gone, the spring carries the whole load and movement stops.

In terms of [effective stress](effective-stress.md), with compression positive as usual in soil mechanics, a wide load $\Delta\sigma$ first raises the pore pressure by $\Delta\sigma$. **Primary consolidation** is the gradual transfer of $\Delta\sigma$ from excess pore pressure to effective stress $\sigma'$.

## How much: the compression index

Under a load much wider than the clay is thick, the soil can move only vertically. Let the layer have thickness $H$ and initial [void ratio](soil-phase-relations.md) $e_0$. With a volume of solids equal to 1, the total volume is $1 + e_0$, and only the voids change. So a change $\Delta e$ gives the relative shortening

$$
\frac{s}{H} = \frac{-\Delta e}{1 + e_0} ,
$$

where $s$ is the settlement in $\mathrm{m}$. Tests on clay that has never carried more than its present load show that $e$ falls nearly along a straight line against the logarithm of $\sigma'$. The slope, taken positive, is the **compression index** $C_c$, a pure number:

$$
\Delta e = -C_c\log_{10}\frac{\sigma'_0 + \Delta\sigma}{\sigma'_0}, \qquad
s = \frac{H\,C_c}{1 + e_0}\log_{10}\frac{\sigma'_0 + \Delta\sigma}{\sigma'_0} .
$$

Such clay is **normally consolidated**. A clay that once carried more, for example under ice or under soil since eroded, is **overconsolidated**. Up to the old maximum, the **preconsolidation stress**, it follows a much flatter line, with a recompression index $C_r$ that is several times smaller. The same load then causes far less settlement.

## How long: Terzaghi's equation

Let $u(z,t)$ be the *excess* pore pressure, above the hydrostatic value, at depth $z$ in the clay. Assume saturated uniform clay, flow and strain only vertical, small strains, [Darcy's law](seepage-through-soils.md), and constant conductivity $k$ and compressibility. The compressibility is described by the **coefficient of volume compressibility** $m_v$, in $\mathrm{m^2/kN}$: an increase $\dd\sigma'$ reduces unit volume by $m_v\,\dd\sigma'$.

**Flow.** The excess head is $u/\gamma_w$, so the discharge velocity is $v = -(k/\gamma_w)\,\partial u/\partial z$.

**Balance.** The net volume of water leaving unit volume of soil per second is $\partial v/\partial z$. It must equal the rate at which the volume shrinks, $m_v\,\partial\sigma'/\partial t$. The total stress is constant after loading, so $\partial\sigma'/\partial t = -\partial u/\partial t$. Hence

$$
-\frac{k}{\gamma_w}\frac{\partial^2u}{\partial z^2} = -m_v\frac{\partial u}{\partial t}
\qquad\Rightarrow\qquad
\frac{\partial u}{\partial t} = c_v\,\frac{\partial^2u}{\partial z^2}, \qquad c_v = \frac{k}{m_v\gamma_w} .
$$

This is the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md), with excess pressure in place of temperature. The **coefficient of consolidation** $c_v$, in $\mathrm{m^2/s}$, plays the part of thermal diffusivity. Clay that is less permeable or more compressible consolidates more slowly.

## Solution and time factor

Suppose the clay lies between two layers of sand. Water leaves at both faces, where $u = 0$. The longest **drainage path** is then half the thickness, $H_d = H/2$. If the clay drains at one face only, $H_d = H$. A uniform load gives $u = \Delta\sigma$ at every depth at $t = 0$.

Look for solutions $\sin(m\pi z/2H_d)$ times a function of time, with $m = 1, 2, 3, \dots$ They vanish at $z = 0$ and $z = 2H_d$. Inserted in the equation, each decays as $\exp(-m^2\pi^2c_vt/4H_d^2)$. The [Fourier sine series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) of the constant $\Delta\sigma$ has coefficients

$$
\frac{1}{H_d}\int_0^{2H_d}\Delta\sigma\,\sin\frac{m\pi z}{2H_d}\,\dd z = \frac{2\Delta\sigma}{m\pi}\,(1 - \cos m\pi) ,
$$

which is $4\Delta\sigma/(m\pi)$ for odd $m$ and zero for even $m$. Therefore

$$
u = \sum_{m\ \text{odd}}\frac{4\Delta\sigma}{m\pi}\,\sin\!\left(\frac{m\pi z}{2H_d}\right)\mathrm{e}^{-m^2\pi^2T_v/4}, \qquad T_v = \frac{c_v\,t}{H_d^2} .
$$

Time enters through one pure number, the **time factor** $T_v$. The **degree of consolidation** $U$ is the settlement so far divided by the final one. With constant $m_v$ it equals one minus the mean of $u/\Delta\sigma$ over the layer. The mean of the sine is $2/(m\pi)$ for odd $m$, so

$$
U = 1 - \sum_{m\ \text{odd}}\frac{8}{m^2\pi^2}\,\mathrm{e}^{-m^2\pi^2T_v/4} .
$$

The higher terms die quickly. Keeping $m = 1$ and setting $U = 0.9$ gives $T_v = (4/\pi^2)\ln(80/\pi^2) = 0.848$. Half of the settlement is reached at $T_v = 0.197$. Early on, while the middle still feels no drainage, $U \approx \sqrt{4T_v/\pi}$: settlement grows as the square root of time.

![The clay of the worked example. Left: excess pore pressure against depth, with drainage at both faces, at four values of the time factor. It falls first near the faces and last in the middle. Right: settlement against time for drainage at both faces and at one face, which ends at the same value but takes four times as long.](../../../figures/structural-engineering/geotechnical-and-hydraulic-engineering/clay-consolidation-isochrones.svg)

## Worked example

A layer of normally consolidated clay, $H = 4\unit{m}$ thick, lies between sands. It has $e_0 = 1.10$, $C_c = 0.30$ and $k = 7\times10^{-10}\unit{m/s}$. At its middle $\sigma'_0 = 60\unit{kPa}$. A wide fill adds $\Delta\sigma = 50\unit{kPa}$.

**Final settlement.**

$$
s = \frac{4\times0.30}{2.10}\,\log_{10}\frac{110}{60} = 0.571\times0.263 = 0.150\unit{m} .
$$

**Coefficient of consolidation.** Over this load step the average compressibility is $m_v = (s/H)/\Delta\sigma = 0.0376/50 = 7.5\times10^{-4}\unit{m^2/kN}$, so

$$
c_v = \frac{7\times10^{-10}}{7.5\times10^{-4}\times9.81} = 9.5\times10^{-8}\unit{m^2/s} = 3.0\unit{m^2} \text{ per year} .
$$

**Times.** With $H_d = 2\unit{m}$, half of the settlement takes $t_{50} = 0.197\times4/3.0 = 0.26$ years, about three months. For $90\%$, $t_{90} = 0.848\times4/3.0 = 1.13$ years. After one year $U = 87\%$ and the ground has gone down by $131\unit{mm}$.

If rock instead of sand lay below, $H_d$ would be $4\unit{m}$ and $t_{90}$ would be $4.5$ years. The final settlement would be the same $150\unit{mm}$.

## Checks, mistakes and limits

**Dimensions.** $k/(m_v\gamma_w)$ is $\mathrm{(m/s)/\big((m^2/kN)(kN/m^3)\big) = m^2/s}$.

**Limiting cases.** At $t = 0$ the sum of $8/(m^2\pi^2)$ over odd $m$ is 1, so $U = 0$. As $t \to \infty$, $U \to 1$.

Mistakes to avoid:

- **Taking the full thickness as drainage path when both faces drain.** Time goes with $H_d^2$, so the error is a factor of 4.
- **Thinking that a slower clay settles less.** Conductivity controls the time, not the final amount.
- **Using $C_c$ for overconsolidated clay.** Below the preconsolidation stress, $C_r$ applies, and $C_c$ would greatly overestimate the settlement.
- **Mixing excess and total pore pressure.** The equation is for the excess. The hydrostatic part stays.

The theory treats $k$ and $m_v$ as constants, although both fall as clay compresses. Thin seams of sand, often missed in borings, shorten the drainage path and speed things up. After the excess pressure has gone, many clays, and especially organic soils, continue to creep at constant effective stress: this is **secondary consolidation**.

The factor $H_d^2$ suggests the remedy. Vertical drains installed close together let water travel horizontally over a short distance, and a temporary extra load brings the required settlement forward. As $\sigma'$ rises, the clay also becomes stronger, so an embankment may be built in stages ([shear strength of soils](soil-shear-strength.md)). Settlement is a separate check from the [bearing capacity of foundations](bearing-capacity-of-foundations.md).
