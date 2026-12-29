---
id: oceanography/seafloor/ocean-basins
title: "Ocean basins and their features"
summary: "The major ocean basins, their area and depth, the hypsometric curve, and how plate tectonics shapes them."
prerequisites: [geophysics/solid-earth/plate-tectonics]
tags: [oceanography, ocean-basins, hypsometry, seafloor-spreading, isostasy]
aliases: [bacini oceanici, curva ipsografica, bacino oceanico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Oceanic basin"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Oceanic_basin"
    license: "CC-BY-SA-4.0"
    note: "Areas of the basins, connected ocean, age of the oldest crust, opening of the Atlantic from about 180 million years ago, growing and shrinking basins."
  - title: "Bathymetry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bathymetry"
    license: "CC-BY-SA-4.0"
    note: "Ocean area, volume and mean depth; table of seafloor area by depth range, used for the hypsometric curve."
  - title: "Seafloor depth versus age"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Seafloor_depth_versus_age"
    license: "CC-BY-SA-4.0"
    note: "Half-space law with coefficient 350 m per square root of a million years, ridge crest near 2500 m, plate-model formula, validity up to about 80 million years."
---
An ocean basin is not simply a low place that happened to fill with water. Drain the oceans and the basins would still be there: broad depressions several kilometres deep, with a floor made of a different rock from that of the continents. The continents stand high because their crust is thick and light; the basins lie low because theirs is thin and dense. Water has merely collected where the surface was low.

The basins are also young and temporary. Their floor is made at ridges, sinks as it cools, and disappears into trenches. This page describes the size of the basins, how their depth is distributed, and why age sets the depth of so much of the seafloor.

## The basins and their size

All the oceans are connected, and many oceanographers speak of one ocean. By convention it is divided along the continents. Approximate areas are:

| Basin | Area ($10^6\unit{km^2}$) |
|---|---|
| Pacific (North and South) | 155 |
| Atlantic (North and South) | 75 |
| Indian | 68 |
| Southern | 20 |
| Arctic | 14 |

These add up to $332$, while the whole ocean covers about $362\times10^6\unit{km^2}$, or $71\%$ of the Earth. The gap reflects marginal seas and different choices of limits: such boundaries are conventions. The line between the North and South Atlantic, for example, is the equator, which marks nothing on the bottom.

The ocean holds a volume $V \approx 1.332\times10^9\unit{km^3}$. Its mean depth is therefore

$$
\bar d = \frac{V}{A} = \frac{1.332\times10^9\unit{km^3}}{3.618\times10^8\unit{km^2}} = 3.68\unit{km} .
$$

Compared with a width of thousands of kilometres this is a thin film: a basin $5000\unit{km}$ wide and $3.7\unit{km}$ deep has the proportions of a sheet of A4 card $0.2\unit{mm}$ thick.

## The hypsometric curve

Let $A(z)$ be the area of seafloor lying deeper than $z$. The **hypsometric curve** plots depth against the fraction of area shallower, or deeper, than that depth. It contains the volume too. A horizontal slice of ocean between $z$ and $z + \dd z$ has area $A(z)$, so

$$
V = \int_0^{z_\text{max}} A(z)\,\dd z, \qquad \bar d = \frac{1}{A(0)}\int_0^{z_\text{max}} A(z)\,\dd z .
$$

The measured areas, by depth range, are:

| Depth (m) | Share of the seafloor |
|---|---|
| 0–200 | 7.3% |
| 200–1000 | 4.4% |
| 1000–4000 | 35.2% |
| 4000–6000 | 52.1% |
| below 6000 | 1.0% |

*Check.* If each class is assigned its mid-depth (with the deepest ones split by kilometre), the weighted mean is $3.59\unit{km}$, within $3\%$ of $V/A$. The small deficit is expected, since within the wide $1000$–$4000\unit{m}$ class most of the area lies towards the deep end.

The distribution is strongly uneven. More than half of the seafloor lies between $4$ and $6\unit{km}$. The range from $200$ to $1000\unit{m}$ is four times wider than the first one and yet holds less area: it is a steep zone, the upper [continental slope](continental-margins.md), between two gentler ones. If land is added, the Earth's surface has two favoured levels, one near sea level and one at $4$ to $5\unit{km}$ below it. A planet whose relief came from random bumps on one type of crust would be expected to show a single favoured level. Two levels point to two kinds of crust.

![Left: hypsometric curve of the seafloor, from the measured share of area in each depth range (points at the class limits, joined by straight lines). Right: depth of the seafloor against its age in the half-space model, $2500 + 350\sqrt t$, and in the plate model; depths exclude sediment.](../../../figures/oceanography/seafloor/hypsometry-and-age-depth.svg)

## Why the floor lies low

Over long times the mantle yields, and columns of rock float in it, a balance called [isostasy](../../geology/tectonics-and-mountain-building/isostasy.md): two columns reaching the same deep level must weigh the same. Compare a continent and an ocean, neglecting temperature differences. Take crust of thickness $h_c = 35\unit{km}$ and density $\rho_c = 2850\unit{kg/m^3}$, its top at $e = 0.8\unit{km}$ above sea level; oceanic crust with $h_o = 7\unit{km}$ and $\rho_o = 2900\unit{kg/m^3}$ under water of depth $d$ and density $\rho_w = 1030\unit{kg/m^3}$; and a mantle of $\rho_m = 3300\unit{kg/m^3}$. These are round, typical values.

Down to the base of the continental crust, the ocean column contains $d$ of water, $h_o$ of crust and $h_c - e - d - h_o$ of mantle. Equal weights require

$$
\rho_c h_c = \rho_w d + \rho_o h_o + \rho_m(h_c - e - d - h_o) .
$$

Solving for the depth,

$$
d = \frac{(\rho_m - \rho_c)h_c - (\rho_m - \rho_o)h_o - \rho_m e}{\rho_m - \rho_w}
= \frac{15\,750 - 2800 - 2640}{2270}\unit{km} = 4.5\unit{km} .
$$

This falls inside the most common depth range. The result is sensitive to the inputs: with $\rho_c = 2800\unit{kg/m^3}$ it becomes $5.3\unit{km}$. The calculation explains the scale of the relief, not its details.

## Depth grows with age

The [mid-ocean ridges](../../geology/tectonics-and-mountain-building/mid-ocean-ridges-and-seafloor-spreading.md) are high because the plate there is hot. As it moves away it cools, contracts and sinks. The page on [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md) derives the extra mass per unit area of a half-space that has cooled for a time $t$,

$$
m = \rho_m\alpha\,\Delta T\;2\sqrt{\frac{\kappa t}{\pi}} ,
$$

where $\alpha$ is the thermal expansion coefficient, $\Delta T$ the temperature contrast between mantle and seafloor and $\kappa$ the thermal diffusivity. Isostasy turns this mass into depth. If the seafloor drops by $w$, a layer of mantle of thickness $w$ is replaced by water, which removes $(\rho_m - \rho_w)w$ from the column. The balance $(\rho_m - \rho_w)\,w = m$ gives

$$
w = \frac{2\rho_m\alpha\,\Delta T}{\rho_m - \rho_w}\sqrt{\frac{\kappa t}{\pi}} .
$$

With $\alpha = 3\times10^{-5}\unit{K^{-1}}$, $\Delta T = 1300\unit{K}$ and $\kappa = 10^{-6}\unit{m^2/s}$, one million years gives $w = 359\unit{m}$. The empirical law for the eastern Pacific, with $t$ in millions of years, is

$$
d(t) \approx 2500\unit{m} + 350\unit{m}\,\sqrt{t} ,
$$

so the simple theory reproduces the observed coefficient within a few per cent.

**Worked example.** Seafloor $40$ million years old should lie at $2500 + 350\sqrt{40} = 4710\unit{m}$. At $120$ million years the law gives $6330\unit{m}$, which is too deep. Old seafloor flattens, and is better described by a plate of finite thickness heated from below, for which a fit gives $d = 6400 - 3200\,e^{-t/62.8}$ metres: $4710\unit{m}$ at $40$ million years, in agreement, but only $5930\unit{m}$ at $120$. The square-root law works well up to about $80$ million years. What supplies the heat to old plates is less settled than the flattening itself.

## Basins open and close

The oldest crust in the main ocean basins, in the far western Pacific, is somewhat less than $200$ million years old (part of the eastern Mediterranean floor may be older, but this is debated), against $4.6$ billion for the Earth. Some older pieces have survived on land, but as a rule ocean floor returns to the mantle at [subduction zones](../../geology/tectonics-and-mountain-building/subduction-zones.md).

Basins therefore have histories. The Atlantic began to open around $180$ million years ago, as Pangaea broke up, and its southern part around $130$ million years ago. It has few trenches and is still widening. The Pacific has both ridges and trenches, but trenches consume more than ridges add, and it is shrinking. The Gulf of Mexico formed in the Jurassic and has since mostly collected sediment.

These changes affect sea level. When ridges are long or spread quickly, more of the floor is young and shallow, the basins hold less, and water spills onto the continents. This acts over tens of millions of years, unlike the present [sea-level rise](../../climate-science/carbon-ocean-and-cryosphere/sea-level-rise.md), which comes from added and warmer water.

## Common mistakes

- **Taking the coastline as the edge of the basin.** The shelf is flooded continent. The geological edge, where continental crust gives way to oceanic, lies beneath the slope or the rise.
- **Placing the greatest depth in the middle.** In the Atlantic the middle is a ridge, shallower than the plains on both sides. The deepest points are in [trenches](deep-seafloor-features.md), usually near a margin.
- **Applying the age law to the sediment surface.** It gives the depth of the top of the crust. Several kilometres of [sediment](marine-sediments.md) near a continent make the water much shallower.
- **Using the mean depth as typical.** Only a minority of the floor lies near $3.7\unit{km}$; the most common depths are greater.

How the depths behind these curves are measured is the subject of [bathymetry](bathymetry-and-seafloor-mapping.md).
