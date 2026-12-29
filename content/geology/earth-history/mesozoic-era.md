---
id: geology/earth-history/mesozoic-era
title: "The Mesozoic era"
summary: "The Triassic, Jurassic and Cretaceous: breakup of Pangaea, opening of the Atlantic, greenhouse climates and high sea levels."
prerequisites: [geology/earth-history/assembly-of-pangaea]
tags: [mesozoic, pangaea-breakup, atlantic-opening, greenhouse-climate, sea-level]
aliases: ["era mesozoica", "Mesozoico", "era secondaria"]
references:
  - title: "Mesozoic"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mesozoic
    license: CC-BY-SA-4.0
    note: "Checked: era limits and their definitions, the three periods, climate, sea level up to 200 m higher, black shales, plants and animals."
  - title: "Pangaea"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pangaea
    license: CC-BY-SA-4.0
    note: "Checked: phases and dates of the break-up, Central Atlantic magmatic province, South Atlantic opening from south to north, India's speed, monsoon."
  - title: "Mid-ocean ridge"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mid-ocean_ridge
    license: CC-BY-SA-4.0
    note: "Checked: Cretaceous sea level 100 to 170 m higher, link with spreading rate, depth and square root of age, North Atlantic rate of 25 mm per year."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At the start of the Mesozoic one could, in principle, have walked from what is now Australia to what is now Canada. By its end the Atlantic was an ocean, India was an island travelling north, and shallow seas covered large parts of the continents. The era is known for dinosaurs, but its deeper theme is the break-up of a supercontinent and what followed from it. New oceans need new sea floor, young sea floor stands high, and a high sea floor pushes water onto the land. The volcanism that comes with rifting also adds carbon dioxide to the air. Geography, sea level and climate are parts of one story.

## Limits and periods

The **Mesozoic** ("middle life"), a name proposed by John Phillips in 1840, runs from $251.902 \pm 0.024\unit{Ma}$ to $66.0\unit{Ma}$, about $186$ million years. Both limits are mass extinctions. The lower one is fixed at Meishan in China by the first appearance of the conodont *Hindeodus parvus*, close to the peak of the [end-Permian extinction](end-permian-extinction.md). The upper one is fixed at El Kef in Tunisia by the iridium-rich layer of the [end-Cretaceous impact](end-cretaceous-impact.md). The era has three periods; the ages are those of the [geological time scale](../../evolutionary-biology/history-of-life/geological-time-scale.md).

| Period | From (Ma) | To (Ma) | Duration (million years) |
|---|---|---|---|
| Triassic | 251.9 | 201.4 | 50.5 |
| Jurassic | 201.4 | 143.1 | 58.3 |
| Cretaceous | 143.1 | 66.0 | 77.1 |

The start of the Cretaceous has the weakest definition of the three, and older books place it near $145\unit{Ma}$. The Triassic closed with another mass extinction.

## How Pangaea came apart

The supercontinent built during [the assembly of Pangaea](assembly-of-pangaea.md) did not split at once. [Rifting](../tectonics-and-mountain-building/continental-rifting.md) stretched it for tens of millions of years, and many rifts failed.

1. **About 230 Ma.** Fault-bounded basins open between the future North America and Africa. They fill with red sandstone and salt.
2. **About 201 Ma.** The Central Atlantic magmatic province erupts some $3\times10^6\unit{km^3}$ of basalt. It coincides with the end-Triassic extinction and is a leading candidate for its cause.
3. **From about 175 Ma.** The rift between North America and Africa becomes an ocean, the central part of the North Atlantic. Pangaea divides into Laurasia in the north and Gondwana in the south.
4. **From about 150 to 140 Ma.** Gondwana begins to break up. Later in the Cretaceous the South Atlantic opens, from south to north.
5. **About 100 to 90 Ma.** India leaves Madagascar and moves north at up to $15\unit{cm/yr}$, often quoted as a record for a plate.

The split between Greenland and Europe, about 60 to 55 Ma, belongs to [the Cenozoic era](cenozoic-era.md). While the Atlantic grew, ocean floor was consumed elsewhere, chiefly around the Pacific and in the Tethys.

**How wide was the Atlantic?** The North Atlantic now opens at about $25\unit{mm/yr}$. At a constant rate from $175$ to $66\unit{Ma}$, $109$ million years, the width at the end of the era would be

$$
0.025\unit{m/yr}\times1.09\times10^8\unit{yr} = 2.7\times10^6\unit{m} = 2700\unit{km}.
$$

The rate was not in fact constant. Better reconstructions match the magnetic stripes of equal age on the two sides (see [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md)).

![Top: Mesozoic periods and main steps of the break-up, to scale; bars show ranges of dates. "Atlantic opens" refers to the central North Atlantic and "impact" to Chicxulub. Bottom: long-term sea-level rise in the simple model of the text, against the increase in the area of ocean floor made each year. Shaded: 100 to 170 m, an estimate for the Cretaceous.](../../../figures/geology/earth-history/mesozoic-timeline-and-sea-level.svg)

## Why the sea rose

Cretaceous sea level is estimated at 100 to $170\unit{m}$ above today's, and some estimates reach $200\unit{m}$. Shallow seas such as the Western Interior Seaway of North America covered the low ground, and the chalk of Europe settled on flooded shelves. Melting ice explains only part of the rise. Another part comes from the shape of the ocean basins.

Fresh sea floor is hot and stands high. As it ages it cools, contracts and sinks, by an amount close to $k\sqrt t$. The plate tectonics page finds the excess mass of a cooled plate, $m = 2\rho\alpha\,\Delta T\sqrt{\kappa t/\pi}$. Floating balance ([isostasy](../tectonics-and-mountain-building/isostasy.md)) under water requires a sinking of $m/(\rho - \rho_w)$. With the values used there and $\rho_w = 1030\unit{kg/m^3}$,

$$
k = \frac{2\rho\alpha\,\Delta T}{\rho - \rho_w}\sqrt{\frac{\kappa}{\pi}} \approx 360\ \text{m per square root of a million years}.
$$

Now let ridges make an area $C$ of floor per year, and let subduction remove floor of all ages, so that the area of age $t$ falls linearly to zero at a maximum age $T$. The total area is $A = CT/2$. The mean sinking of the floor below the ridge crests is

$$
\bar w = \frac{2}{T}\int_0^T k\sqrt t\left(1 - \frac tT\right)\dd t = \frac{8}{15}\,k\sqrt T .
$$

Today $A \approx 3\times10^8\unit{km^2}$ and $T \approx 180$ million years give $C = 3.3\unit{km^2/yr}$, as observed. If $C$ grows by $15\%$ while $A$ stays the same, $T = 2A/C$ falls to $157$ million years, the mean age of the floor drops, and

$$
\Delta\bar w = \tfrac{8}{15}\times360\times(\sqrt{180} - \sqrt{157}) \approx 170\unit{m}.
$$

The sea does not rise by the whole of this. The value of $k$ includes the weight of the extra water that fills the space above a sinking floor. Here the volume of water, and so its average weight on the floor, is unchanged. The floor, and with it the sea surface, rises relative to the continents only by

$$
\Delta h = \frac{\rho - \rho_w}{\rho}\,\Delta\bar w = 0.69\times170\unit{m} \approx 120\unit{m}.
$$

An increase of 12 to $22\%$ would cover the range of 100 to $170\unit{m}$.

This is an upper estimate. Floor older than about 80 million years sinks more slowly than $\sqrt t$, water that spreads over the land lowers the level, and the new balance takes tens of millions of years to set in. Warm water, the lack of large ice sheets and volcanic plateaus on the sea floor also contributed. How much faster Cretaceous ridges really were is debated, because much of the evidence has been subducted.

## A greenhouse world

The Triassic interior of Pangaea was far from any sea. It had strong seasons, monsoons and deserts, recorded by red beds and evaporites, with wetter episodes such as the one in the Carnian age. In the Jurassic the new seaways brought moisture, and deserts retreated.

The mid-Cretaceous was among the warmest intervals of the last few hundred million years. One estimate puts global temperature about $10\unit{^\circ C}$ above today's. The contrast between equator and poles was weaker, and forests and dinosaurs lived at polar latitudes. High carbon dioxide from ridges, rifts and large basalt provinces is the main explanation. Its concentration, and the reason the poles were so mild, are still uncertain. The deep ocean at times ran short of oxygen, and organic matter that would normally decay was buried as **black shale**, an important [source rock of petroleum](../resources/petroleum-source-rocks-and-maturation.md). A cooling trend began in the Late Cretaceous.

## Life in brief

Recovery from the end-Permian crisis took millions of years. Dinosaurs appeared in the Triassic and dominated land faunas from the Late Triassic or Early Jurassic on. The first mammals were present too, and stayed small. Birds arose from theropod dinosaurs in the Jurassic. Conifers, cycads and ginkgos formed the forests until flowering plants spread in the Cretaceous. In the sea, ammonites evolved so quickly that they are among the best [index fossils](../stratigraphy-and-dating/biostratigraphy-and-index-fossils.md).

## Common mistakes and limits

- **"Dinosaurs lived together."** *Stegosaurus*, of the Late Jurassic, and *Tyrannosaurus*, of the latest Cretaceous, are separated by more time than separates *Tyrannosaurus* from us.
- **"The Atlantic opened like a zip."** It opened in segments, at different times.
- **"Higher seas mean melted ice."** Over tens of millions of years, changes in the shape of ocean basins matter as much or more.
- **"The Mesozoic was uniformly hot."** It had cooler and warmer intervals, and polar winters were dark.
- **"No mountains formed."** The break-up dominated, but subduction built mountains around the Pacific, and collisions continued in Asia.

## Connections

Pangaea's life and death form one turn of the [supercontinent cycle](../tectonics-and-mountain-building/supercontinent-cycle.md). The story of the dominant animals continues in [dinosaurs and the origin of birds](../../evolutionary-biology/history-of-life/dinosaurs-and-the-origin-of-birds.md).
