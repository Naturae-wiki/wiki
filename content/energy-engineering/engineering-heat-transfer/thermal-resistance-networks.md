---
id: energy-engineering/engineering-heat-transfer/thermal-resistance-networks
title: "Thermal resistance networks"
summary: "Walls, pipes and films as resistances in series and parallel, the overall heat transfer coefficient and critical insulation radius."
prerequisites: [thermodynamics/temperature-and-heat/thermal-conduction, thermodynamics/temperature-and-heat/convection]
tags: [heat-transfer, thermal-resistance, insulation, u-value]
aliases: [resistenze termiche in serie e in parallelo, trasmittanza termica, raggio critico di isolamento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Thermal resistance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermal_resistance"
    license: CC-BY-SA-4.0
    note: "Checked: definition in K/W, electrical analogy, series resistances add, logarithmic profile in a cylinder, isothermal and adiabatic assumptions give different totals."
---

Heat leaving a warm room must cross a film of air, then plaster, brick, insulation and another film of air. Each stage takes a share of the temperature difference, and the stage that is hardest to cross takes the largest share. This is how a chain of resistors divides a voltage. If each stage is given a **thermal resistance**, a complicated wall becomes a small circuit that can be solved by adding numbers, without solving for the temperature field first.

## Definition and the electrical analogy

Suppose a steady heat flow $P$ (in $\mathrm{W}$) passes between two places at temperatures $T_1 > T_2$. The thermal resistance between them is

$$
R = \frac{T_1 - T_2}{P}, \qquad [R] = \mathrm{K/W} .
$$

Compare [Ohm's law](../../electromagnetism/electric-current/ohms-law.md), $R = V/I$. Temperature difference plays the part of voltage and heat flow the part of current. Conservation of energy replaces conservation of charge: in the steady state nothing is stored, so the heat entering a junction equals the heat leaving it.

Three elements cover many problems. Below, $k$ is the thermal conductivity in $\mathrm{W/(m\,K)}$, $h$ the heat transfer coefficient in $\mathrm{W/(m^2\,K)}$ and $A$ an area in $\mathrm{m^2}$.

- **Slab** of thickness $d$. [Conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md) gives $P = kA\,(T_1 - T_2)/d$, so $R = d/(kA)$.
- **Surface film.** [Convection](../../thermodynamics/temperature-and-heat/convection.md) at a surface follows Newton's law of cooling, $P = hA\,(T_s - T_\infty)$, with $T_s$ the surface temperature and $T_\infty$ that of the distant fluid. So $R = 1/(hA)$.
- **Cylindrical shell** of length $\ell$ between radii $r_1$ and $r_2$. The same $P$ crosses every radius $r$, where the area is $2\pi r\ell$. Fourier's law is $P = -k\,(2\pi r\ell)\,\dd T/\dd r$. Separating the variables and integrating from $r_1$ to $r_2$ gives

$$
\frac{P}{2\pi k\ell}\int_{r_1}^{r_2}\frac{\dd r}{r} = T_1 - T_2
\quad\Longrightarrow\quad
R = \frac{\ln(r_2/r_1)}{2\pi k\ell} .
$$

## Series, parallel and the overall coefficient

**In series** the same $P$ crosses every element, and the temperature drops $PR_i$ add up to the whole difference: $\Delta T = P\,(R_1 + R_2 + \dots)$. Hence $R = \sum_i R_i$.

**In parallel** the elements share the same two end temperatures, and the heat flows add: $P = \Delta T\,(1/R_1 + 1/R_2 + \dots)$. Hence $1/R = \sum_i 1/R_i$.

For a flat wall it is convenient to remove the area. The **overall heat transfer coefficient** $U$, in $\mathrm{W/(m^2\,K)}$, is defined by $P = UA\,\Delta T$, so $UA = 1/R$. For plane layers of thickness $d_i$ between an inner and an outer film,

$$
\frac1U = \frac{1}{h_i} + \sum_i\frac{d_i}{k_i} + \frac{1}{h_o} .
$$

Every term is a resistance for one square metre, in $\mathrm{m^2\,K/W}$. In building work $U$ is called the **U-value**. For a pipe the area depends on the radius, so a value of $U$ means something only together with the area it refers to. The product $UA$ is free of this ambiguity.

## Worked example: an insulated wall

A wall separates a room at $20^\circ\mathrm{C}$ from outside air at $-5^\circ\mathrm{C}$. The coefficients $h_i = 8$ and $h_o = 25\unit{W/(m^2\,K)}$ are typical design values that also include radiation.

| Layer | $d$ (m) | $k$ (W/(m K)) | Resistance (m² K/W) | Drop (K) |
|---|---|---|---|---|
| Inner film | | | 0.125 | 0.91 |
| Plaster | 0.015 | 0.50 | 0.030 | 0.22 |
| Brick | 0.25 | 0.70 | 0.357 | 2.61 |
| Mineral wool | 0.10 | 0.035 | 2.857 | 20.87 |
| Render | 0.010 | 0.80 | 0.0125 | 0.09 |
| Outer film | | | 0.040 | 0.29 |

The resistances add to $3.42\unit{m^2\,K/W}$, so $U = 0.292\unit{W/(m^2\,K)}$ and the flux is $25/3.42 = 7.31\unit{W/m^2}$. Each drop is this flux times the resistance, and the drops add to $25\unit{K}$, as they must. Without the wool the total would be $0.565\unit{m^2\,K/W}$ and the flux $44.3\unit{W/m^2}$, about six times larger. The largest resistance in a series chain dominates: improving the plaster would change almost nothing.

![Left: temperature through the insulated wall of the example. Most of the drop is across the wool; the dashed ends sketch the air films, whose width is not to scale. Right: resistance of one metre of insulated cable against outer radius, for a conductor of radius 3 mm, k = 0.15 W/(m K) and h = 10 W/(m² K). The total has a minimum at 15 mm.](../../../figures/energy-engineering/engineering-heat-transfer/wall-profile-and-critical-radius.svg)

**A parallel path.** Now let timber studs with $k = 0.13\unit{W/(m\,K)}$ replace the wool over $10\%$ of the area. A stud has a resistance of $0.10/0.13 = 0.769\unit{m^2\,K/W}$. There are two simple ways to draw the network.

- **Separate paths.** Each path runs from air to air without exchanging heat sideways, and the two are combined in parallel. This gives $U = 0.338\unit{W/(m^2\,K)}$.
- **Isothermal planes.** The faces of the wool layer are each taken at one uniform temperature, so stud and wool are in parallel within that layer alone: $1/(0.1/0.769 + 0.9/2.857) = 2.247\unit{m^2\,K/W}$. With the other layers the total is $2.81$, and $U = 0.356\unit{W/(m^2\,K)}$.

The two differ because real heat flow bends towards the stud, which neither network describes. The first forbids sideways flow and underestimates the loss. The second makes it free and overestimates the loss. The true value lies between them. Either way, a tenth of the area raises the loss by $16$ to $22\%$: this is a **thermal bridge**.

## Critical insulation radius

Adding insulation to a flat wall increases its resistance. On a thin cylinder it can do the opposite, because a thicker layer also has a larger outer surface, which sheds heat more easily. Let a cylinder of radius $r_1$ carry insulation up to radius $r$, with a constant $h$ outside. The resistance from the cylinder's surface to the air is

$$
R(r) = \frac{\ln(r/r_1)}{2\pi k\ell} + \frac{1}{2\pi r\ell h} .
$$

The first term grows with $r$ and the second falls. Differentiating,

$$
\frac{\dd R}{\dd r} = \frac{1}{2\pi\ell}\left(\frac{1}{kr} - \frac{1}{hr^2}\right) = 0
\quad\Longrightarrow\quad
r_c = \frac kh .
$$

The bracket is negative for $r < r_c$ and positive for $r > r_c$, so this **critical radius** is a *minimum* of the resistance and a maximum of the heat loss. If $r_1 \ge r_c$, any added insulation reduces the loss.

Take a conductor of radius $3\unit{mm}$ in plastic with $k = 0.15\unit{W/(m\,K)}$, and $h = 10\unit{W/(m^2\,K)}$. Then $r_c = 15\unit{mm}$. With the conductor $40\unit{K}$ above the air, it sheds $7.5\unit{W/m}$ bare and $14.4\unit{W/m}$ with insulation out to $15\unit{mm}$. For an electric cable this helps, since the insulation also assists cooling. For a heating pipe wrapped in mineral wool, $r_c = 0.035/10 = 3.5\unit{mm}$, smaller than the radius of ordinary heating pipes, so there the insulation does its job.

## Checks, limits and common mistakes

**Dimensions.** $k/h$ has units $\mathrm{[W/(m\,K)]/[W/(m^2\,K)] = m}$, a length. **Limiting case.** For a thin shell, $r_2 = r_1 + d$ with $d \ll r_1$, we have $\ln(1 + d/r_1) \approx d/r_1$, so $R \approx d/(2\pi r_1\ell k)$. This is the slab formula with $A = 2\pi r_1\ell$, as expected.

- **Forgetting the films.** Using air temperatures with the resistance of the solid alone overestimates the loss. The error is large for thin or conducting walls, such as a single pane of glass.
- **Adding U-values in series.** Resistances add in series; values of $UA$ add in parallel.
- **Assuming perfect contact.** Two pressed solids touch at few points, and the gaps add a **contact resistance** in series.
- **Using the network with storage or sources.** The derivations assume steady flow and no heat generated inside an element. While temperatures are changing, storage matters, as in [transient conduction](transient-heat-conduction.md).
- **Treating $h$ as a constant of the surface.** It depends on the flow, and often on size and temperature, so $r_c = k/h$ is an estimate.

The same circuits return in [fins and heat sinks](fins-and-heat-sinks.md), which lower the film resistance by adding area, in [heat exchangers](heat-exchangers.md), where $UA$ measures the size of the exchanger, and in [radiation between surfaces](radiation-between-surfaces.md), where the resistances act between radiosities instead of temperatures.
