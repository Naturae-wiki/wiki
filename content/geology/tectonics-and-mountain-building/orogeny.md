---
id: geology/tectonics-and-mountain-building/orogeny
title: "Orogeny and mountain building"
summary: "The life cycle of mountain belts: fold-and-thrust belts, metamorphism, uplift, erosion and gravitational collapse."
prerequisites: [geology/tectonics-and-mountain-building/continental-collision, geology/structural-geology/folds]
tags: [orogeny, mountain-building, fold-and-thrust-belt, terranes, exhumation]
aliases: ["orogenesi", "formazione delle catene montuose", "ciclo orogenetico"]
references:
  - title: "Orogeny"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Orogeny
    license: CC-BY-SA-4.0
    note: "Checked: collisional and accretionary orogens with examples, foreland basin parts, flysch to molasse, delamination, Laramide ages, von Buch's dating principle."
  - title: "Accretionary wedge"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Accretionary_wedge
    license: CC-BY-SA-4.0
    note: "Checked: critical taper, role of pore pressure, range of taper angles, similarity to thin-skinned thrust belts."
  - title: "Terrane"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Terrane
    license: CC-BY-SA-4.0
    note: "Checked: definition, fault boundaries, stitching plutons and overlap formations, origin of the concept in western North America."
  - title: "Geology of the Himalayas"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geology_of_the_Himalayas
    license: CC-BY-SA-4.0
    note: "Checked: shortening of 900-1500 km across the Himalaya, uplift near 10 mm per year at Nanga Parbat, South Tibetan detachment."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Push a rug against a wall and it rucks up into folds. A mountain belt starts in a similar way, but it does not simply stay where it was pushed. It is heavy enough to sink into the mantle, hot enough inside to recrystallise and soften, and high enough for rivers and ice to attack it at once. Its height is a balance: plate motion thickens the crust, while erosion and the belt's own weight thin it again. An **orogeny** is the whole episode, commonly tens of millions of years long. The deformed belt it leaves behind, an **orogen**, can be recognised billions of years after the mountains are gone.

## Kinds of orogen

Most orogenies happen where plates converge. Subduction alone is not enough: mountains grow only if the overriding plate is *compressed*, which depends on how fast the plates converge and how strongly they grip each other.

- **Andean type.** Oceanic plate sinks beneath a continent. The margin is shortened, and magma adds to the crust.
- **Collisional.** An ocean closes and two continents meet, as in the Alps and the Himalaya; see [continental collision](continental-collision.md).
- **Accretionary.** Island arcs, slices of ocean floor and small continental fragments arrive one after another and are added to a continent, without a final collision between large continents. The North American Cordillera is the standard example.

The added fragments are **terranes**: blocks bounded by faults whose geological history does not match that of their neighbours. Fossils, rock types and [magnetic latitude](../../geophysics/solid-earth/geomagnetism.md) may show that a terrane came from thousands of kilometres away. Its arrival can be dated. It came *before* the oldest sediment that covers both it and its neighbour, and before the oldest granite that cuts across their boundary.

## The fold-and-thrust belt

At the outer edge of the orogen, sedimentary layers are detached from the rock beneath along a weak horizon, often shale or salt, called the **décollement**. Above it the layers are [folded](../structural-geology/folds.md) and stacked in sheets by thrust faults that merge downwards into the detachment. When the rocks beneath stay undeformed, the style is called **thin-skinned**. Far-travelled sheets are **nappes**. New thrusts usually form in front of older ones, so the belt grows outwards.

Why does the whole stack move, instead of crumpling only at the back? The accepted model compares it with snow in front of a plough. Snow piles up until the wedge is steep enough to overcome friction at its base, then slides forward and keeps its shape as it grows. This **critical taper**, the angle between the surface and the base, depends on friction. High water pressure in the pores weakens the base and flattens the wedge. Models of submarine wedges in front of trenches give tapers from about $2.5°$, with high water pressure, to between $8°$ and $12.5°$ when water drains easily.

A belt that erodes becomes too thin for its critical taper, so it must shorten inside to rebuild it. Erosion can therefore influence deformation. How strongly it does so in real mountains is debated.

![(a) Sketch of a collisional belt, not to scale, with the height strongly exaggerated relative to the root: thrusts merge into a detachment, the foreland basin lies in front, and late normal faults cut the high part. (b) Simple model of the text: height (solid, left axis) and total thickness of rock eroded (dashed, right axis) for crust thickened by 35 km in 15 million years (shaded) and then left to erode](../../../figures/geology/tectonics-and-mountain-building/mountain-belt-section-and-history.svg)

## Thickness, height and heat

**From shortening to height.** Suppose a belt $600\unit{km}$ wide, with crust $35\unit{km}$ thick, is squeezed to $300\unit{km}$ with no loss of rock. Conservation of area in the section gives a thickness of $35\times600/300 = 70\unit{km}$. By [isostasy](isostasy.md), extra crust of thickness $\Delta c$ and density $\rho_c$ floating on mantle of density $\rho_m$ raises the surface by

$$
h = \Delta c\left(1 - \frac{\rho_c}{\rho_m}\right) = 35\unit{km}\times\left(1 - \frac{2800}{3300}\right) = 5.3\unit{km}.
$$

Most of the thickening, almost $30\unit{km}$, goes down into a **root**. Across the Himalaya the shortening is estimated at 900 to 1500 km.

**Heat comes late.** Rock buried by thrusting is at first too cold for its depth. Heat needs a time of order $H^2/(\pi^2\kappa)$ to spread through a thickness $H$. With $H = 70\unit{km}$ and thermal diffusivity $\kappa = 10^{-6}\unit{m^2/s}$, that is 16 million years. The crust warms by its own radioactivity and by heat from the mantle, often after most of the thickening is over. This is why minerals in many belts record their highest temperature after their highest pressure, as described under [pressure-temperature-time paths](../metamorphism/pressure-temperature-time-paths.md). In the hottest parts the crust begins to melt and yields granite.

## Erosion: how deep rocks reach the surface

The page on [landscape evolution](../geomorphology/landscape-evolution.md) uses a simple law, erosion rate $= h/\tau$ with $\tau = 4$ million years. When the top is removed, the root rises and restores much of the height. The mean surface falls only by $1 - \rho_c/\rho_m = 0.15$ of what is eroded. If thickening adds crust at the rate $q$,

$$
\frac{\dd h}{\dd t} = \left(1 - \frac{\rho_c}{\rho_m}\right)\left(q - \frac h\tau\right).
$$

For $q = 35\unit{km}$ in $15$ million years, the mean height reaches $4.0\unit{km}$, not $5.3$, because $8\unit{km}$ of rock is eroded meanwhile. When shortening stops, the height falls by a factor $e$ every $\tau/0.15 = 26$ million years. Fifty million years later it is $0.6\unit{km}$, and $31\unit{km}$ of rock has gone in total. To remove the mountains completely, erosion must remove all the added crust, $35\unit{km}$.

Flat, old belts therefore expose gneiss and granite from deep in the crust: their roots. The rise of rock towards the surface is **exhumation**. It must not be confused with *surface uplift*, the rise of the ground itself. In a steady range rock rises while the mean height stays the same. At Nanga Parbat the uplift rate is nearly 10 mm per year.

The eroded material fills the [foreland basin](sedimentary-basins.md), which the weight of the range has bent down. Its fill commonly passes upwards from deep-sea **flysch**, deposited early, to shallow-water and river **molasse**, shed from the high range.

## Collapse under its own weight

A high plateau pushes outwards on the lowlands. The push per metre of the belt's length is the difference in vertical stress between the two columns, added up over depth. The difference grows from zero to $\rho_cgh$ between the plateau surface and sea level, is constant through the normal crustal thickness $c_0$, and falls back to zero across the root. The sum is

$$
F = \rho_c g h\left(c_0 + \frac{\Delta c}{2}\right) = 2800\times9.81\times5300\times52\,500 = 7.6\times10^{12}\unit{N/m}.
$$

Spread over a plate 100 km thick, that is a stress of 76 MPa, and it is comparable with the forces that [drive plates](mantle-convection-and-plate-driving-forces.md). As long as convergence pushes back, the plateau stands. If convergence slows, or the crust becomes hot and weak, the belt spreads: normal faults cut the highest parts while thrusting may continue at the edges. This is **gravitational** or **extensional collapse**.

A second trigger may be loss of the cold, dense mantle root, which can peel off and sink (*delamination*). The belt is then buoyed up, spreads and receives new magma. The Sierra Nevada of California is a proposed case.

## How orogenies are dated

Leopold von Buch stated the basic rule in the nineteenth century: an orogeny is younger than the youngest rock it deformed and older than the oldest rock that lies undeformed on top, across an [unconformity](../stratigraphy-and-dating/unconformities.md). [Radiometric ages](../stratigraphy-and-dating/radiometric-dating-principles.md) of metamorphic minerals, granites and grains in the foreland basin fill in the stages between. The Laramide orogeny in western North America lasted from about 75 to 35 Ma.

## Common mistakes and limits

- **"The highest mountains are the oldest."** Height is a sign of recent activity, though a thick root keeps an old belt raised for tens of millions of years.
- **"The rocks are as old as the mountains."** Marine limestones on Himalayan peaks are much older than the range.
- **Equating rock uplift with growth in height.** The difference is erosion.
- **Taking the numbers above too literally.** The model has one erosion law, uniform densities and a mantle part of the plate that does not change. A thick cold mantle root would lower the surface, and its loss would raise it.

## Connections

The page joins [continental collision](continental-collision.md) and [folds](../structural-geology/folds.md) to surface processes. [Types of metamorphism](../metamorphism/types-of-metamorphism.md) describes what happens in the core of the belt. The repeated closing of oceans that builds orogens is the [supercontinent cycle](supercontinent-cycle.md), with the Caledonian and Variscan belts of [the Paleozoic](../earth-history/paleozoic-era.md) as examples.
