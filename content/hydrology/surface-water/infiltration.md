---
id: hydrology/surface-water/infiltration
title: "Infiltration"
summary: "How rain enters the soil, infiltration capacity, the Horton and Green-Ampt models, and the effect of land use."
prerequisites: [hydrology/surface-water/soil-moisture-and-the-unsaturated-zone]
tags: [hydrology, infiltration, green-ampt, horton]
aliases: [infiltrazione, capacità di infiltrazione, modello di Green-Ampt]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Infiltration (hydrology)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Infiltration_(hydrology)"
    license: "CC-BY-SA-4.0"
    note: "Infiltration capacity, factors, Horton and Green-Ampt formulas with their integrated forms, litter cover increasing infiltration up to nine times."
  - title: "Runoff curve number"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Runoff_curve_number"
    license: "CC-BY-SA-4.0"
    note: "Curve number equation, initial abstraction 0.2S, soil group B final rate 3.8 to 7.6 mm/h, values 55, 78 and 98 used in the example."
---
Pour water on a flower pot with dry soil. At first it vanishes as fast as you pour. After a while a film appears on top, and if you keep pouring at the same rate it overflows. Nothing has blocked the soil; it has only become wetter, and wet soil draws in water more slowly than dry soil. Whether a storm feeds plants and groundwater or runs off to the river depends on this race between the rain and the soil.

## Rate, capacity and cumulative depth

**Infiltration** is the entry of water into the soil through its surface. Three quantities describe it:

- the **infiltration rate** $f$, volume per unit area and time, usually in $\mathrm{mm/h}$;
- the **infiltration capacity** $f_p$, the greatest rate the soil can accept in its present state;
- the **cumulative infiltration** $F = \int f\,\dd t$, a depth in $\mathrm{mm}$.

If rain falls with intensity $i$ and no water stands on the surface, the actual rate is the smaller of supply and capacity:

$$
f = \min(i, f_p) .
$$

The difference $i - f$ first fills small hollows and then runs off. The moment when capacity falls to the rain intensity, and water begins to stand, is the **ponding time** $t_p$.

## Why capacity falls

Two forces pull water down: gravity and the suction of dry soil. Gravity gives a constant gradient of one metre of head per metre of depth. Suction acts between the wet surface and the dry soil below, over a distance that grows as the wet layer thickens. The same difference of head spread over a longer path gives a weaker gradient. In a uniform, deep soil the capacity therefore starts very high and tends to the **saturated conductivity** $K$, when gravity alone drives the flow.

Other processes can add to the decline: swelling of clay, and the beating of raindrops, which breaks up aggregates and washes fine particles into the pores.

## The Green-Ampt model

Green and Ampt proposed in 1911 a simplified picture of the process that the Richards equation describes in full in [Soil moisture and the unsaturated zone](soil-moisture-and-the-unsaturated-zone.md). Assume that

1. the soil is uniform and deep, with the same initial water content everywhere;
2. the water advances as a sharp **wetting front** at depth $L$; above it the soil is saturated, below it unchanged;
3. at the front the pressure head is $-\psi$, a constant of the soil;
4. the depth of water standing on the surface is negligible.

Let $\Delta\theta$ be the increase of water content across the front. Conservation of mass gives $F = L\,\Delta\theta$. Take the soil surface as the zero of height. The total head is $0$ there and $-\psi - L$ at the front, so [Darcy's law](../../structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils.md) over the length $L$ gives

$$
f_p = K\,\frac{0-(-\psi-L)}{L} = K\left(1+\frac{\psi}{L}\right) = K\left(1+\frac{\psi\,\Delta\theta}{F}\right).
$$

Capacity depends on how much water has already entered, not directly on the clock. Write $B = \psi\,\Delta\theta$, a depth.

**If water stands on the surface from the start,** $\dd F/\dd t = K(F+B)/F$. Separate the variables, using $F/(F+B) = 1 - B/(F+B)$, and integrate from $F=0$ at $t=0$:

$$
F - B\ln\left(1+\frac{F}{B}\right) = Kt .
$$

For short times, $\ln(1+x)\approx x - x^2/2$ gives $F \approx \sqrt{2KBt}$: suction dominates and $F$ grows as the square root of time. For long times $F$ grows at a rate close to $K$.

**If steady rain with $i>K$ falls on unponded soil,** all of it enters until $f_p = i$. Setting $i = K(1+B/F_p)$,

$$
F_p = \frac{KB}{i-K}, \qquad t_p = \frac{F_p}{i} .
$$

Afterwards the same differential equation is integrated from $F_p$ at $t_p$:

$$
F - F_p - B\ln\frac{B+F}{B+F_p} = K(t-t_p) .
$$

If $i \le K$, this model predicts no ponding, however long the rain lasts.

## Worked example: a two-hour storm

Take $K = 10\ \mathrm{mm/h}$, $\psi = 150\ \mathrm{mm}$ and $\Delta\theta = 0.25$, so $B = 37.5\ \mathrm{mm}$; these are illustrative values. Rain falls at $30\ \mathrm{mm/h}$ for two hours, $60\ \mathrm{mm}$ in all.

- Ponding begins when $F_p = 10\times37.5/20 = 18.75\ \mathrm{mm}$, at $t_p = 0.625\ \mathrm{h}$, or $37.5$ minutes.
- At $t = 2\ \mathrm{h}$, solving the implicit equation by iteration gives $F = 48.4\ \mathrm{mm}$.
- The remaining $11.6\ \mathrm{mm}$ is rainfall excess.

**Check.** Insert $F = 48.36$: $29.61 - 37.5\ln(85.86/56.25) = 29.61 - 15.86 = 13.75\ \mathrm{mm}$, which equals $K(t-t_p) = 10\times1.375$. The capacity at the end is $10(1+37.5/48.4) = 17.8\ \mathrm{mm/h}$, still well above $K$, and the front has reached $48.4/0.25 = 193\ \mathrm{mm}$.

![Computed Green-Ampt solution for the worked example, with the rain continued to three hours. Infiltration capacity falls and meets the rain intensity of 30 millimetres per hour at 0.625 hours, marked by a dot. The shaded area between the two lines is rainfall excess. A dotted line marks the saturated conductivity, 10 millimetres per hour, which the capacity approaches slowly](../../../figures/hydrology/surface-water/green-ampt-ponding.svg)

If compaction halves $K$ and nothing else changes, ponding starts after $15$ minutes and the excess rises from $11.6$ to $26.8\ \mathrm{mm}$. Halving the conductivity more than doubles the excess.

## Horton's equation

Horton described the decline of capacity with an empirical exponential:

$$
f_p(t) = f_c + (f_0-f_c)\,e^{-kt}, \qquad
F(t) = f_c t + \frac{f_0-f_c}{k}\left(1-e^{-kt}\right),
$$

from an initial value $f_0$ to a final one $f_c$, with a decay constant $k$ fitted to measurements. It is easy to use but its parameters are fitted rather than derived (only $f_c$ has a clear counterpart, the conductivity $K$), and $t$ is the time since the surface was *ponded*.

This point causes a frequent error. Let $f_0 = 60$, $f_c = 10\ \mathrm{mm/h}$ and $k = 2\ \mathrm{h^{-1}}$, with the same storm. Read against the clock, capacity drops to $30\ \mathrm{mm/h}$ after $0.458\ \mathrm{h}$, and the excess over two hours comes out as $21.3\ \mathrm{mm}$. But in $0.458\ \mathrm{h}$ the rain supplied only $13.7\ \mathrm{mm}$, while the curve assumes $19.6\ \mathrm{mm}$. The soil is drier than the formula thinks. The usual correction makes capacity depend on $F$: ponding then occurs when $19.6\ \mathrm{mm}$ have fallen, at $0.653\ \mathrm{h}$, and the excess is $17.6\ \mathrm{mm}$.

## The effect of land use

The surface often matters more than the soil beneath it. Plants and litter shield the ground from raindrops, and roots and burrowing animals open wide channels. In semi-arid savannas on sandy loam, the rate under litter can be nine times that on bare, crusted ground. Trampling and machinery compact the soil. Some fires leave a water-repellent layer. Paving stops infiltration almost completely.

An empirical way to express this is the **curve number** $CN$, between $30$ and $100$. The runoff from a storm of depth $P$ is

$$
Q = \frac{(P-0.2S)^2}{P+0.8S}\quad (P>0.2S), \qquad S = \frac{25\,400}{CN}-254\ \mathrm{mm} .
$$

For $P = 60\ \mathrm{mm}$ on a soil of moderate infiltration rate (group B), with average antecedent moisture, it gives:

| Cover | $CN$ | $S$ (mm) | $Q$ (mm) |
|---|---|---|---|
| Woods, good condition | 55 | 208 | 1.5 |
| Row crops, straight rows, good condition | 78 | 72 | 18 |
| Paved surface | 98 | 5 | 54 |

The numbers come from a fit to small catchments and hillslope plots in the United States. They should not be read as a description of the mechanism, nor applied to annual rainfall.

## Measurement and common mistakes

A **ring infiltrometer** is a metal ring pushed into the ground and kept filled; an outer ring reduces the error from water spreading sideways. Rainfall simulators test larger plots and include the effect of drops. Values can differ greatly between points a few metres apart, so a single test says little about a field.

- **"Capacity is the actual rate."** In gentle rain the rate equals the rain intensity.
- **"The final rate is zero."** In a deep soil it tends to $K$. It can approach zero if the soil fills up from below, a different mechanism.
- **"Dry soil always accepts more."** Crusted or water-repellent dry soil may accept less, and cracked clay more, than the model says.

What becomes of the excess, and why runoff can occur even in rain gentler than the capacity, is the subject of [Runoff generation](runoff-generation.md). The water that enters may later become [evapotranspiration](../water-cycle/evapotranspiration.md) or [groundwater recharge](../groundwater/groundwater-recharge.md).
