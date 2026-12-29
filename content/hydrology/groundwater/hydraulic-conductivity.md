---
id: hydrology/groundwater/hydraulic-conductivity
title: "Hydraulic conductivity and permeability"
summary: "Intrinsic permeability versus hydraulic conductivity, typical values, heterogeneity and anisotropy, and how they are measured."
prerequisites: [hydrology/groundwater/porosity-and-storage-in-aquifers, structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils]
tags: [groundwater, permeability, darcy-law, anisotropy]
aliases: [conducibilità idraulica, permeabilità intrinseca, trasmissività]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hydraulic conductivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydraulic_conductivity"
    license: "CC-BY-SA-4.0"
    note: "Range table after Bear (1972), Hazen formula, laboratory and field methods, transmissivity, layered resistance, lognormal spread, scale dependence."
  - title: "Permeability (materials science)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Permeability_(materials_science)"
    license: "CC-BY-SA-4.0"
    note: "Relation between permeability and conductivity, size of the darcy, conduit model, symmetric permeability tensor."
  - title: "Viscosity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Viscosity"
    license: "CC-BY-SA-4.0"
    note: "Viscosity of water at 10, 20 and 30 °C."
---

Pour a glass of water on gravel and it vanishes. Pour it on clay and it stays on top. Both materials are porous, and clay is often the more porous of the two, so what matters here is not how much empty space there is but how wide the passages are. Hydraulic conductivity measures the ease with which water gets through. Few properties of common materials vary so much: between clean gravel and sound granite there are about twelve powers of ten. It also mixes two causes that are worth separating, the geometry of the pores and the stickiness of the fluid that moves in them.

## Two quantities, one law

In one dimension, [Darcy's law](../../structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils.md) states that the volume of water crossing a unit area per unit time is proportional to the fall of the head $h$ along the path:

$$
q=-K\,\frac{\dd h}{\dd x}.
$$

Since $h$ and $x$ are both lengths, the **hydraulic conductivity** $K$ has the units of $q$, $\mathrm{m/s}$. (Soil engineers often write $k$ for it. Here $k$ is kept for the permeability.) It is not the speed of the water. That is $q/n_e$, with $n_e$ the [effective porosity](porosity-and-storage-in-aquifers.md).

To see what $K$ contains, replace the rock by a bundle of straight capillaries of diameter $d$, all parallel to the flow. In [slow viscous flow](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md) the mean speed in a tube is

$$
v=\frac{d^2}{32\,\mu}\left(-\frac{\dd p^*}{\dd x}\right),\qquad p^*=p+\rho gz=\rho g h,
$$

where $\mu$ is the viscosity and $p^*$ the pressure with the effect of height included. If the tubes occupy a fraction $n$ of the section, $q=nv$, and

$$
q=-\frac{n d^2}{32}\,\frac{\rho g}{\mu}\,\frac{\dd h}{\dd x}.
$$

Comparison with Darcy's law gives

$$
K=\frac{k\,\rho g}{\mu},\qquad k=\frac{n d^2}{32}\quad\text{(parallel tubes)}.
$$

The first relation is general. The factor $\rho g/\mu$ belongs to the fluid, while $k$, the **intrinsic permeability**, belongs to the solid and has units of $\mathrm{m^2}$. The second holds for the model. Real pores twist, narrow and branch, so the number $1/32$ changes, but the lesson survives: $k$ is proportional to the *square* of the pore size. This is why clay, with minute pores, conducts so badly.

Oil engineers measure $k$ in **darcys**: $1\unit{D}\approx10^{-12}\unit{m^2}$. For water at $20\,^\circ\mathrm{C}$, with $\mu=1.00\times10^{-3}\unit{Pa\,s}$, one darcy corresponds to $K\approx10^{-5}\unit{m/s}$.

**Temperature.** The viscosity of water falls from $1.306$ to $0.797\unit{mPa\,s}$ between $10$ and $30\,^\circ\mathrm{C}$. In the same sand $K$ then grows by a factor $1.64$, although $k$ has not changed. Laboratory values are therefore quoted at a reference temperature.

## Typical values

![Order-of-magnitude ranges of the hydraulic conductivity of natural materials for fresh water at 20 °C, read from the table after Bear (1972) in the cited article. The limits are approximate.](../../../figures/hydrology/groundwater/conductivity-ranges.svg)

The ranges in the figure are wide because names such as "sand" cover different sizes and sortings. A quick estimate for clean sand is **Hazen's formula**, $K\approx C\,d_{10}^2$, with $K$ in $\mathrm{cm/s}$, $d_{10}$ in $\mathrm{mm}$ (the size with $10\%$ of the mass finer) and $C$ about $1$.

For $d_{10}=0.2\unit{mm}$ it gives $K=0.04\unit{cm/s}=4\times10^{-4}\unit{m/s}$, so $k=K\mu/(\rho g)=4.1\times10^{-11}\unit{m^2}$. The tube model with $n=0.35$ then requires $d=\sqrt{32k/n}=0.06\unit{mm}$, about a third of the grain size. Passages somewhat narrower than the grains are what one expects, so the formula and the model agree in order of magnitude.

## Layers and anisotropy

A property that changes from place to place is **heterogeneous**. One that depends on direction is **anisotropic**. Layering turns the first into the second. Take horizontal layers of thickness $b_i$ and conductivity $K_i$, each isotropic, with total thickness $b=\sum b_i$.

**Flow along the layers.** All feel the same gradient $J$, and the discharges per unit width add: $Q=\sum K_ib_iJ$. An equivalent uniform layer has $Q=K_h\,b\,J$, hence

$$
K_h=\frac{\sum K_i b_i}{b}.
$$

**Flow across the layers.** In a steady state the same flux $q$ crosses each one, with a loss of head $\Delta h_i=q\,b_i/K_i$. The losses add up to $\Delta h=q\sum b_i/K_i$, and with $q=K_v\,\Delta h/b$

$$
K_v=\frac{b}{\sum b_i/K_i}.
$$

These are the arithmetic and the harmonic mean, so $K_h\ge K_v$ always, with equality only if all the layers are alike.

**Example.** Nine metres of sand with $K=10^{-4}\unit{m/s}$ contain one metre of clay with $10^{-8}\unit{m/s}$. Then

$$
K_h=\frac{9\times10^{-4}+10^{-8}}{10}=9.0\times10^{-5}\unit{m/s},\qquad
K_v=\frac{10}{9\times10^{4}+10^{8}}=1.0\times10^{-7}\unit{m/s}.
$$

The ratio is $900$, although each layer is isotropic. The sand governs the horizontal flow and the clay the vertical one. As a check, removing the clay makes both equal to $10^{-4}\unit{m/s}$.

In three dimensions $K$ becomes a symmetric tensor, $q_i=-\sum_jK_{ij}\,\partial h/\partial x_j$, and the flow is in general not perpendicular to the lines of equal head. If the bedding is horizontal, the tensor is diagonal in horizontal and vertical axes.

For the whole thickness of an aquifer one uses the **transmissivity** $T=K_h\,b$, in $\mathrm{m^2/s}$: the discharge per unit width under a unit gradient. In an unconfined aquifer it falls as the water table falls.

## How it is measured

**Constant head.** Water crosses a sample of length $L$ and section $A$ under a fixed difference of head $\Delta h$. If a volume $V$ passes in a time $t$, then $K=VL/(A\,\Delta h\,t)$. It suits sand and gravel.

**Falling head.** Fine soils pass too little water for that. A thin tube of section $a$ feeds the sample, and its level $h$ is watched as it falls. What leaves the tube crosses the sample:

$$
-a\,\frac{\dd h}{\dd t}=K\,\frac{h}{L}\,A
\quad\Longrightarrow\quad
\int_{h_1}^{h_2}\frac{\dd h}{h}=-\frac{KA}{aL}\int_0^t\dd t'
\quad\Longrightarrow\quad
K=\frac{aL}{At}\ln\frac{h_1}{h_2}.
$$

With $a=1\unit{cm^2}$, $A=50\unit{cm^2}$, $L=0.10\unit{m}$ and a fall from $1.00$ to $0.60\unit{m}$ in $30$ minutes, $K=\dfrac{0.02\times0.10}{1800}\times0.511=5.7\times10^{-7}\unit{m/s}$, in the range of silt.

**In the field.** In a slug test, or in an auger hole, the level is changed suddenly and its recovery is timed. This samples the ground close to the hole. A [pumping test](well-hydraulics.md) gives $T$ over a much larger volume.

The results may differ, and not only because of errors. A small sample can miss the fractures or gravel channels that carry most of the flow, so $K$ depends on the scale of the test. Within one field, auger-hole values have been found to spread by a factor of $25$. They often follow a lognormal distribution, and then the median is the geometric mean, a better typical value than the arithmetic one.

## Common mistakes

- **Mixing $K$ and $k$.** One is in $\mathrm{m/s}$ and depends on the fluid, the other in $\mathrm{m^2}$ and does not. For brine, oil or hot water start from $k$.
- **Deducing $K$ from the porosity.** Clay is very porous and conducts very little.
- **Using $K_h$ for vertical leakage.** With thin clay layers the error can reach orders of magnitude.
- **Applying Darcy's law everywhere.** In coarse gravel or karst conduits the flow may be fast enough for inertia to matter. Above the water table $K$ falls steeply as the pores empty ([unsaturated zone](../surface-water/soil-moisture-and-the-unsaturated-zone.md)).

Combined with the conservation of mass, $K$ and the storage give the [groundwater flow equation](groundwater-flow-equation.md).
