---
id: geology/igneous-rocks-and-volcanism/origin-of-magma
title: "Origin of magma"
summary: "Why the mostly solid mantle and crust melt: decompression melting, flux melting by water and heating, with the solidus and geotherm."
prerequisites: [geology/igneous-rocks-and-volcanism/rock-cycle, geophysics/solid-earth/earths-internal-structure]
tags: [magma, partial-melting, solidus, geotherm, mantle]
aliases: ["origine dei magmi", "fusione parziale", "genesi del magma"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Magma"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked: geothermal gradients, solidus slope of 3-4 degrees per km, wet and dry solidus at 100 km, effect of carbon dioxide, Tibet, diopside-anorthite eutectic."
  - title: "Partial melting"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Partial_melting
    license: CC-BY-SA-4.0
    note: "Checked: decompression and flux melting as the main mechanisms, their settings, the minor role of conduction and heating of crust by basalt."
  - title: "Flux melting"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Flux_melting
    license: CC-BY-SA-4.0
    note: "Checked: release of water from hydrous minerals of the subducting crust into the mantle wedge, and the mafic magma that results."
---

It is tempting to picture volcanoes as taps on an ocean of liquid rock beneath the crust. There is no such ocean. Shear waves, which cannot cross a liquid, travel through the whole mantle, so it is almost entirely solid. Magma has to be *made*, in particular places, out of solid rock. The surprise is that heating is usually not how this happens. Most magma forms because the pressure on hot rock falls, or because water reaches it. In both cases the rock stays at nearly the same temperature, and it is the melting point that moves past it.

## Solidus, liquidus and partial melting

A mineral of fixed composition usually melts at one temperature, for a given pressure. A rock is a mixture of minerals and melts over an interval. The **solidus** is the temperature at which the first liquid appears, and the **liquidus** the temperature at which the last crystal disappears. Between them the rock is **partially molten**, and the **melt fraction** $F$ is the mass of liquid divided by the total mass.

The solidus of a mixture lies below the melting points of its minerals, for the same reason that salt lowers the melting point of ice. Diopside melts at $1392\unit{^\circ C}$ and anorthite at $1553\unit{^\circ C}$, but a mixture of the two starts to melt at $1274\unit{^\circ C}$. That is the [eutectic](../../physical-chemistry/mixtures-and-interfaces/solid-liquid-phase-diagrams.md) temperature, and the first liquid contains about $43\%$ anorthite by mass whatever the proportions of the solid.

This has a large consequence: *a partial melt does not have the composition of its source*. The mantle is **peridotite**, rich in olivine and poor in silica. Its first melts are richer in silica, and are **basalt**. Since melt is less dense than the crystals, it seeps upwards and leaves the refractory minerals behind. Repeated over the history of the [rock cycle](rock-cycle.md), this filtering has separated a crust from the mantle.

## Why the Earth is mostly solid

The **geotherm** is the curve of temperature against depth. In the upper crust the gradient averages about $25\unit{^\circ C/km}$. The solidus of dry peridotite also rises with depth, because melting expands the rock and pressure opposes expansion, as the [Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) requires. Experiments give $3$ to $4\unit{^\circ C/km}$. A straight line that fits them over the outer $150\unit{km}$ is

$$
T_s(z) = T_{s0} + \beta z,\qquad T_{s0} = 1150\unit{^\circ C},\quad \beta = 3.5\unit{^\circ C/km},
$$

which gives $1500\unit{^\circ C}$ at $100\unit{km}$, where the pressure is about $3.2\unit{GPa}$.

If the shallow gradient continued downwards, the two curves would cross at a depth of only about $53\unit{km}$ and melt would be everywhere. It does not continue. Below the rigid plates, whose [internal layers](../../geophysics/solid-earth/earths-internal-structure.md) lose heat by conduction, the mantle is stirred by convection and its temperature is nearly uniform: the gradient drops to a few tenths of a degree per kilometre. The ordinary geotherm therefore bends away before it touches the dry solidus. To make magma, something must bring the two curves together. There are three ways: move the rock, lower the solidus, or add heat.

![Temperature against depth, with simplified curves. Left: mantle rising beneath a ridge (solid line) cools slowly, crosses the dry solidus at 65 km (dot) and is partly molten above it (dotted line), while the geotherm of an old plate (dashed) stays on the solid side. Right: at 100 km water lowers the solidus from about 1500 to about 800 °C, so a mantle wedge at 1200 °C (square) starts to melt without being heated. The wet solidus is sketched between its values at the surface and at 100 km](../../../figures/geology/igneous-rocks-and-volcanism/mantle-melting-paths.svg)

## Decompression melting

Where plates move apart, mantle rises to fill the gap. Conduction would need of the order of $h^2/\kappa \approx 300$ million years to change the temperature across $h = 100\unit{km}$ of rock (with thermal diffusivity $\kappa = 10^{-6}\unit{m^2/s}$), whereas rising that distance at $5\unit{cm/yr}$ takes two million. The ascent is therefore almost [adiabatic](../../thermodynamics/first-law/adiabatic-process.md). The rock cools slightly because it expands, at the rate

$$
\Gamma = \frac{\alpha gT}{c_p} \approx \frac{(3\times10^{-5})(9.81)(1650)}{1250}\unit{K/m} \approx 0.4\unit{^\circ C/km},
$$

where $\alpha$ is the thermal expansivity in $\mathrm{K^{-1}}$, $T$ the absolute temperature and $c_p$ the specific heat in $\mathrm{J/(kg\,K)}$. Sources quote values from about $0.3$ upwards. The solidus falls much faster, so the path must meet it.

**Depth of first melting.** Let $T_p$ be the temperature the rock would have if it reached the surface without melting, its *potential temperature*. The path is $T = T_p + \Gamma z$, and it meets the solidus at

$$
z_m = \frac{T_p - T_{s0}}{\beta - \Gamma}.
$$

With $T_p = 1350\unit{^\circ C}$, a typical estimate for the mantle under ridges, $z_m = 200/3.1 = 65\unit{km}$.

**Amount of melt.** At depth $z < z_m$ the unmelted path would be hotter than the solidus by $(\beta - \Gamma)(z_m - z)$. This excess is spent in two ways: as [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) $L$, and in warming the residue above the solidus, because each further step of melting needs a higher temperature. Call $W$ the interval from solidus to liquidus and take the temperature to rise by $WF$. The energy balance $c_p[(\beta-\Gamma)(z_m - z) - WF] = LF$ gives

$$
F = \frac{(\beta-\Gamma)(z_m - z)}{L/c_p + W}.
$$

With $L = 4\times10^5\unit{J/kg}$ and $W = 600\unit{K}$, the denominator is $920\unit{K}$ and $F$ grows by $0.34\%$ per kilometre of ascent. Rock that reaches the top has melted by about $20\%$: the mantle never comes close to melting completely.

**Check against the sea floor.** If all the melt is collected at the ridge, it forms a layer of thickness $\int_0^{z_m}F\,\dd z = \frac12(0.0034\unit{km^{-1}})(65\unit{km})^2 \approx 7\unit{km}$. Oceanic crust is in fact $5$ to $10\unit{km}$ thick. The estimate neglects the density difference between melt and rock, and it is sensitive to temperature: $T_p = 1300$ or $1400\unit{^\circ C}$ would give $4$ or $11\unit{km}$. The thickness of the crust is thus a thermometer for the mantle.

The same mechanism works under continental rifts, in back-arc basins and at hotspots. Under an old plate $100\unit{km}$ thick, mantle at $1350\unit{^\circ C}$ cannot rise to $65\unit{km}$, so nothing melts. With $T_p = 1550\unit{^\circ C}$ melting would start at $129\unit{km}$, below the plate. That is the *plume* explanation of volcanoes in plate interiors. A rival view attributes many of them to stretching of the plate, and the debate is open.

## Flux melting

At a subduction zone a cold plate sinks and cools its surroundings, yet a line of volcanoes stands above it. The cause is water. Sea-floor rocks react with seawater and lock it in hydrous minerals. As the plate sinks, pressure and heat break these minerals down, and the water enters the **mantle wedge** above. Water dissolves in silicate melt far better than in the crystals, so it stabilises the liquid. At $100\unit{km}$ peridotite with excess water starts to melt near $800\unit{^\circ C}$ instead of $1500\unit{^\circ C}$.

Wedge rock at $1200\unit{^\circ C}$ is $300$ degrees below the dry solidus and $400$ above the wet one. The amount of melt is limited by the supply of water: most of the rock stays solid. Carbon dioxide acts similarly but matters less overall. It lowers the peridotite solidus by about $200\unit{^\circ C}$ near $70\unit{km}$ and is linked with rare magmas such as kimberlites. How much melt also comes from the slab itself is still discussed.

## Melting by heating

Inside continental crust, heating is the usual cause. Basalt rising from the mantle can stall in the crust, crystallise and give up its heat. Suppose it arrives at $1200\unit{^\circ C}$ and cools to $850\unit{^\circ C}$, a reasonable temperature for melting crustal rock, and that both rocks have $L = 4\times10^5\unit{J/kg}$ and $c_p = 1250\unit{J/(kg\,K)}$. Each kilogram of basalt releases $L + c_p(350\unit{K}) = 8.4\times10^5\unit{J}$. Crust already at $500\unit{^\circ C}$ needs the same amount to melt, so one kilogram of basalt melts at most one of crust. Crust at $20\unit{^\circ C}$ needs $1.44\times10^6\unit{J/kg}$, and the ratio falls to $0.58$. Such melts are rich in silica and form granite and rhyolite. Heat losses lower the yield.

Crust thickened by collision also warms. In Tibet, where it is about $80\unit{km}$ thick, electrical soundings show a conducting layer, interpreted as containing melt, that extends for at least $1000\unit{km}$.

## Common mistakes and limits

- **"The mantle is molten."** It is solid rock that creeps. Even where magma is made, liquid is a minor part.
- **"Friction on the slab melts it."** Water is the main agent under arcs, and the slab is the coldest part of the system.
- **"Rising rock melts because it warms up."** It cools. The solidus falls faster.
- **Straight lines.** The real solidus is curved and flattens with depth, and depends on composition. The formulas here are estimates for the outer $150\unit{km}$ or so, not a substitute for experiments.

## Connections

What the new liquid is like is the subject of [magma properties and viscosity](magma-properties-and-viscosity.md). As it cools it crystallises in the order of [Bowen's reaction series](bowens-reaction-series.md) and changes by [magmatic differentiation](magmatic-differentiation.md). The three mechanisms correspond to different [tectonic settings](igneous-rocks-and-tectonic-setting.md), above all [mid-ocean ridges](../tectonics-and-mountain-building/mid-ocean-ridges-and-seafloor-spreading.md) and [subduction zones](../tectonics-and-mountain-building/subduction-zones.md).
