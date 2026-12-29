---
id: geology/igneous-rocks-and-volcanism/rock-cycle
title: The rock cycle
summary: How igneous, sedimentary and metamorphic rocks turn into one another through melting, weathering, burial and uplift, and how plate tectonics and the Earth's internal heat keep the cycle running.
prerequisites: [geophysics/solid-earth/plate-tectonics]
tags: [geology, petrology, plate-tectonics]
aliases: [ciclo delle rocce, ciclo litogenetico]
references:
  - title: "Astronomy 2e, section 8.2: Earth's crust"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59826/index.cnxml
    license: CC-BY-4.0
    note: Checked the three rock classes, the quartzite example, 60,000 km of rifts at about 5 cm per year, ocean crust renewed in about 100 million years, and subduction and erosion.
  - title: "The Global Perspective (Astronomy 2e, section 8.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59825/index.cnxml
    license: CC-BY-4.0
    note: Checked that oceanic crust covers 55 percent of the surface and is mostly basalt, and that continental crust is largely granite.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

No rock on the Earth's surface is permanent. A granite exposed on a mountainside crumbles into sand; the sand is carried to the sea, buried and hardened into sandstone; the sandstone, dragged deep into a mountain belt, is cooked into quartzite; and if it goes deeper still it may melt and start again as magma. The **rock cycle** is the name for this web of transformations among the three great classes of rock. It is not a fixed sequence but a set of possible paths, and which path a given piece of rock follows depends on where plate motions carry it. The energy comes from two sources: the Sun, which drives the weather, water and ice that wear rock down at the surface, and the Earth's internal heat, which drives the plates, buries rock and melts it.

## Three kinds of rock

**Igneous rocks** have solidified from molten rock, magma underground or lava at the surface. The oceanic crust is mostly basalt and the continents contain much granite, both igneous; all volcanic rock is igneous. How fast the melt cooled sets the grain size, and its composition sets the minerals, topics for the pages on *igneous textures* and *classification of igneous rocks*.

**Sedimentary rocks** form at the surface from fragments of older rock or from the shells and skeletons of organisms, laid down by water or wind and cemented together without melting. Sandstone, shale and limestone are the common examples. They cover much of the continents as a thin skin and record past environments in their layers and fossils.

**Metamorphic rocks** are igneous or sedimentary rocks changed in the solid state by high temperature or pressure, often with the help of fluids. Minerals recrystallise and new ones grow that are stable at depth: shale becomes slate and then schist, limestone becomes marble, sandstone becomes quartzite. Metamorphic rocks reach the surface only because tectonic activity carries rock down to considerable depths and then brings it back up.

## The processes that link them

Each arrow of the cycle is a physical process with its own driver.

*Melting* turns any rock into magma once its temperature exceeds the melting range at its depth. Inside the Earth this happens mainly for three reasons treated on the page on the *origin of magma*: decompression of rising mantle, addition of water that lowers the melting point, and heating. *Crystallisation* turns magma back into igneous rock, either slowly at depth or quickly at the surface.

*Weathering* breaks rock down at the surface, physically by frost, heating and roots, and chemically as water and dissolved carbon dioxide attack minerals. *Erosion* and transport move the products downhill by rivers, glaciers, wind and waves. *Deposition*, *burial* and *lithification* turn the loose sediment into rock: the weight of overlying layers squeezes out water, and minerals precipitated from pore fluids cement the grains.

*Metamorphism* acts when burial, collision of plates or contact with hot magma raises temperature and pressure without melting the rock. Finally *uplift* brings deep rock back to the surface, where the cycle can restart with weathering.

The cycle has short cuts. An igneous rock can be metamorphosed directly without ever becoming sediment. A metamorphic or sedimentary rock can be uplifted and eroded into new sediment. A sedimentary rock can be weathered and redeposited many times. A block of quartzite may have passed through several of these loops before reaching its present form.

![Diagram of the rock cycle. Five boxes, magma, igneous rock, sediment, sedimentary rock and metamorphic rock, are joined by solid arrows for the main loop, labelled with cooling and crystallisation, weathering and erosion, burial and cementation, heat and pressure, and melting; dashed arrows show two short cuts, igneous rock metamorphosed directly and metamorphic rock uplifted and eroded into sediment.](../../../figures/geology/igneous-rocks-and-volcanism/rock-cycle.svg)

## Plate tectonics as the engine

Where the cycle takes place is set by [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md). At **mid-ocean ridges** mantle rises, partially melts by decompression and erupts as basalt, creating new igneous crust. As that crust ages it is covered by marine sediment. At **subduction zones** the oceanic plate sinks into the mantle, carrying basalt and sediment down to high pressure and temperature: here rocks are metamorphosed, and water released from the slab lowers the melting point of the mantle above it, feeding the volcanoes of island arcs and continental margins. Where **continents collide**, crust is thickened, buried rocks are metamorphosed, and the mountains raised are attacked by ice and water, which supply new sediment to the basins around them. Without plate motions, burial and uplift would be rare and the cycle would slow almost to a halt, as on the Moon and Mercury, which have neither active plates nor running water and moving ice.

## A worked example: how fast is ocean crust recycled?

About $60\,000\unit{km}$ of active rifts spread at an average of about $5\unit{cm}$ per year. The area of new crust made each year is length times rate:

$$
A = 6\times10^7\unit{m}\times0.05\unit{m/yr} = 3\times10^6\unit{m^2/yr} = 3\unit{km^2/yr}.
$$

The Earth's surface area is $4\pi R^2$ with $R = 6371\unit{km}$, which is $5.10\times10^8\unit{km^2}$. Oceanic crust covers about 55 percent of it, $2.8\times10^8\unit{km^2}$. In a steady state, subduction destroys crust as fast as ridges make it, so the time to replace all of it is

$$
\tau = \frac{2.8\times10^8\unit{km^2}}{3\unit{km^2/yr}}\approx 0.9\times10^8\unit{yr}.
$$

This is close to the textbook estimate of a little more than 100 million years. It is less than 3 percent of the age of the Earth, so the present ocean basins are among the youngest features of the planet.

**Check.** The units reduce correctly: $\mathrm{km^2}/(\mathrm{km^2/yr}) = \mathrm{yr}$. If spreading stopped, $A\to0$ and $\tau\to\infty$: the ocean floor would simply grow old. The same argument shows why continental rocks are far older than oceanic ones. Continental crust is too buoyant to subduct easily, so it escapes this conveyor and is recycled mainly by erosion and metamorphism, much more slowly.

## Common misconceptions

The rock cycle is not a single ordered loop that every rock follows from igneous to sedimentary to metamorphic and back; the short cuts are as real as the main path. It is not fast or uniform: some sediment is buried within thousands of years, while some continental rocks have survived for billions. Metamorphism is not melting; a metamorphic rock changed entirely in the solid state, and once a rock melts its product is igneous. Finally, not all sedimentary rocks are made of fragments: limestone and many other rocks are built from shells or precipitated from water, which ties the rock cycle to the carbon cycle and to life.

## Connections

The engine of the cycle is [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md), fed by heat from the [Earth's interior](../../geophysics/solid-earth/earths-internal-structure.md). Ice is one of the agents of erosion; how it moves is described under *glacier formation and flow*. Later pages take each arrow in detail: the *origin of magma*, *igneous textures*, *Bowen's reaction series*, weathering and sedimentary processes, and metamorphism, while *subduction zones* show the cycle at its most active.
