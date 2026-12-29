---
id: geology/weathering-and-sedimentary-rocks/clastic-sedimentary-rocks
title: "Clastic sedimentary rocks"
summary: "Conglomerate, sandstone, siltstone and shale: grain size, sorting, rounding and composition as clues to source and transport."
prerequisites: [geology/weathering-and-sedimentary-rocks/diagenesis-and-lithification]
tags: [sedimentary-rocks, sandstone, shale, grain-size, provenance]
aliases: ["rocce sedimentarie clastiche", "rocce detritiche", "arenarie, conglomerati e argilliti"]
references:
  - title: "Clastic rock"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Clastic_rock
    license: CC-BY-SA-4.0
    note: "Checked: conglomerate and breccia, share of conglomerates, average quartz and feldspar in sandstones, size limits of silt and clay."
  - title: "Grain size"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Grain_size
    license: CC-BY-SA-4.0
    note: "Checked: phi scale of 1934, size classes, formula of the inclusive graphic standard deviation and names of the sorting classes."
  - title: "Sandstone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sandstone
    license: CC-BY-SA-4.0
    note: "Checked: 20 to 25 percent of sedimentary rocks, Dott scheme with 90 percent quartz and 15 percent matrix, arkose over 25 percent feldspar."
  - title: "QFL diagram"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/QFL_diagram
    license: CC-BY-SA-4.0
    note: "Checked: 1979 paper by Dickinson and Suczek and the positions of craton, basement uplift, recycled orogen and arc sands."
  - title: "Shale"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Shale
    license: CC-BY-SA-4.0
    note: "Checked: average composition, fissility, colours, flocculation, share of organic matter in mudrocks."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pick up a piece of sandstone and look at it through a lens. You see grains, each of which was once part of another rock. Someone who knows how to read them can say whether they came from a granite or a volcano, whether a river or a glacier brought them, and whether the trip was short or long. The clues are few: how big the grains are, how equal in size, how round, and what they are made of.

A **clastic** rock is made of *clasts*, broken pieces of older rocks and minerals, carried by water, wind, ice or gravity and later bound together. The pieces are supplied by weathering, and the binding is the work of [diagenesis](diagenesis-and-lithification.md). This page is about the rocks whose clasts are mostly silicates. Fragments of shells and reefs make [limestone](carbonate-sedimentary-rocks.md).

## Grain size gives the name

Sizes range over many powers of ten, so geologists use a logarithmic scale. The **phi scale**, introduced by W. C. Krumbein in 1934, is

$$
\phi = -\log_2\frac{D}{D_0},\qquad D_0 = 1\unit{mm},
$$

with $D$ the grain diameter. Because of the minus sign, *larger phi means finer grains*. One step of phi is a factor of two.

| Sediment | Diameter | $\phi$ | Rock |
|---|---|---|---|
| gravel | over $2\unit{mm}$ | below $-1$ | conglomerate (rounded), breccia (angular) |
| sand | $0.0625$ to $2\unit{mm}$ | $-1$ to $4$ | sandstone |
| silt | $3.9$ to $62.5\unit{\mu m}$ | $4$ to $8$ | siltstone |
| clay | under $3.9\unit{\mu m}$ | above $8$ | claystone |

Silt and clay together are *mud*, and rocks with more than half mud are **mudrocks**. A mudrock that splits into thin sheets is **shale**. Some authors use *shale* for all mudrocks. Here "clay" is a size; the [clay minerals](../minerals/clay-minerals.md) are a family of crystals, and a clay-sized grain may be quartz.

Mudrocks are the most common sedimentary rocks. Sandstones make up about 20 to 25%, and conglomerates 1% or less.

## Why sizes are separated

A current sorts grains because they settle at different speeds. For small grains [Stokes' law](../../fluid-dynamics/viscous-fluids/stokes-flow.md) gives

$$
w = \frac{(\rho_s-\rho)\,g\,D^2}{18\,\eta} .
$$

Take quartz in water: $\rho_s-\rho = 1650\unit{kg/m^3}$ and $\eta = 1.0\times10^{-3}\unit{Pa\,s}$. A sand grain of $0.1\unit{mm}$ sinks at about $9\unit{mm/s}$ and crosses $100\unit{m}$ of water in 3 hours. A clay particle of $2\unit{\mu m}$, 50 times smaller, is 2500 times slower: $0.31\unit{m}$ per day, or 320 days for the same depth. In a current of $5\unit{cm/s}$ it would drift about $1400\unit{km}$ meanwhile.

So sand is dropped where the current slackens and mud only in quiet water: lakes, lagoons, floodplains and the sea floor below the reach of waves. Real clay does not travel quite so far, because in salt water the particles stick together in *flocs* tens to hundreds of micrometres across. A floc of $100\unit{\mu m}$ with an assumed excess density of $100\unit{kg/m^3}$ sinks $100\unit{m}$ in about two days.

Gravel has the opposite meaning. Moving it takes a fast flow or a steep slope, so conglomerates point to mountain streams, storm beaches or debris flows. Breccia, with its sharp corners, has hardly travelled: it forms, for example, as rock debris at the foot of a fault scarp.

## Texture: sorting and rounding

**Sorting** says how equal the grain sizes are. The *inclusive graphic standard deviation* is

$$
\sigma_I = \frac{\phi_{84}-\phi_{16}}{4} + \frac{\phi_{95}-\phi_5}{6.6},
$$

where $\phi_{84}$ is the value of phi that 84% of the mass does not exceed, and so on. For a bell-shaped ([Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md)) spread in phi, $\sigma_I$ is almost exactly the standard deviation. Values below 0.35 are called very well sorted, 0.35 to 0.5 well sorted, 0.5 to 1 moderately, 1 to 2 poorly and 2 to 4 very poorly sorted.

**Example.** Two sands have the curves on the left of the figure. The first has $\phi_5, \phi_{16}, \phi_{84}, \phi_{95} = 1.54, 1.80, 2.60, 2.86$, so

$$
\sigma_I = \frac{0.80}{4} + \frac{1.32}{6.6} = 0.40 ,
$$

well sorted, like many dune and beach sands. The second has $-2.11, -0.49, 4.49, 6.11$ and gives $1.245 + 1.245 = 2.49$, very poorly sorted. Its middle 68% runs from $1.4\unit{mm}$ to $0.045\unit{mm}$. Ice and debris flows leave deposits like this, because they carry all sizes together.

![Left: share of mass coarser than each grain size for two model sediments with bell-shaped size distributions; sorting is the inclusive graphic standard deviation. Right: triangle of quartz, feldspar and rock fragments, with the 90 percent quartz line and the 1 to 1 line between feldspar and rock fragments. A, B and C are illustrative compositions, not measurements](../../../figures/geology/weathering-and-sedimentary-rocks/grain-size-curves-and-qfl.svg)

**Rounding** describes how smooth the corners are. It grows with abrasion, quickly for pebbles and very slowly for sand. A well-rounded quartz grain may therefore owe its shape to several cycles of erosion and burial, or to time in wind-blown dunes, rather than to one long river. Do not confuse it with *sphericity*, the overall closeness to a sphere: a skimming stone is round-edged but far from spherical.

A sandstone with no mud, good sorting and round grains is called **texturally mature**.

## Composition: what the source supplied and what survived

An average sandstone framework has about 65% quartz, 15% feldspar and 10 to 15% rock fragments. In granite feldspar is more abundant than quartz. The difference is the effect of [chemical weathering](chemical-weathering.md), which turns feldspar into clay and spares quartz. A sand that is nearly all quartz is **compositionally mature**.

Sandstones are named in two steps. First, count a few hundred grains in a thin section and work out the shares of quartz (Q), feldspar (F) and lithic, that is rock, fragments (L). In R. H. Dott's scheme of 1964:

- over 90% Q: **quartz arenite**;
- less Q, and more F than L: **feldspathic arenite**;
- less Q, and more L than F: **lithic arenite**.

Second, look at the muddy matrix. Above a limit of 15% the word *arenite* becomes *wacke*. (Some texts put the limit at 10%.) Two older names persist: **arkose**, with over 25% feldspar, and **greywacke**, a dark sandstone of angular grains in much fine matrix.

**Example.** In 300 grains there are 180 of quartz, 90 of feldspar and 30 of rock. The shares are 60, 30 and 10%, point A. With 5% matrix the rock is a feldspathic arenite and also an arkose. The feldspar survived, so weathering was weak or burial quick, as in a basin beside rising granite mountains.

In 1979 William Dickinson and Christopher Suczek showed that sands from different plate-tectonic settings fall in different parts of the QFL triangle. Stable continental interiors plot near Q. Uplifted basement blocks plot towards F. Older sediments recycled from mountain belts (like B) are quartz-rich with many rock fragments, and volcanic arcs (like C) plot near the F-L side.

## Shale: most of the record

An average shale has about 58% clay minerals, 28% quartz, 6% feldspar, 5% carbonate and 2% iron oxides. As mud is buried, the clay flakes turn parallel and the rock gains its *fissility*, the ability to split.

Colour is a clue to oxygen. Red shale contains hematite, green shale iron in its reduced form. Black shale has more than about 1% of carbon-rich matter and formed where the bottom water lacked oxygen. Shales and other mudrocks hold about 95% of all organic matter in sedimentary rocks, which makes some of them [petroleum source rocks](../resources/petroleum-source-rocks-and-maturation.md).

## Common mistakes and limits

- **"Higher phi means coarser."** It is the reverse.
- **"Sandstone means quartz."** The name refers to size. Hawaiian beaches of olivine sand would make a sandstone too.
- **Reading one clue alone.** Fine grain may mean quiet water or simply a source that supplied no sand.
- **Maturity as age or distance.** Climate, recycling and waves matter as much as the length of the trip.
- **Forgetting burial.** Feldspar can dissolve and soft rock fragments can be squashed into false matrix after deposition, shifting a rock's place in the triangle.
- **Tectonic fields as proof.** They are statistical, and a mixed or strongly weathered sand can fall in the wrong field.

## Connections

How grains are lifted and carried is explained in [erosion and sediment transport](erosion-and-sediment-transport.md), and the patterns they form in [bedforms and sedimentary structures](bedforms-and-sedimentary-structures.md). Putting texture, structures and fossils together gives the [sedimentary environment](sedimentary-environments-and-facies.md). Well-sorted sandstones with open pores are major [petroleum reservoirs](../resources/petroleum-reservoirs-and-traps.md) and [aquifers](../../hydrology/groundwater/aquifers-and-aquitards.md).
