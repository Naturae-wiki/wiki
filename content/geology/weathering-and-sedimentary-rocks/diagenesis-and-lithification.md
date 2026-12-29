---
id: geology/weathering-and-sedimentary-rocks/diagenesis-and-lithification
title: "Diagenesis and lithification"
summary: "How loose sediment becomes rock through compaction and cementation, and the chemical changes that follow burial."
prerequisites: [geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport]
tags: [diagenesis, compaction, cementation, porosity, burial]
aliases: ["diagenesi", "litificazione", "compattazione e cementazione"]
references:
  - title: "Diagenesis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Diagenesis
    license: CC-BY-SA-4.0
    note: "Checked: definition and limits, replacement, order of microbial reactions, kerogen, stages by hydrocarbon and coal formation."
  - title: "Compaction (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Compaction_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: initial porosities of mud, sand and carbonates, Athy's law of 1930, differential compaction."
  - title: "Sandstone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sandstone
    license: CC-BY-SA-4.0
    note: "Checked: eogenesis, mesogenesis and telogenesis, depths of compaction and cementation, pressure solution, quartz overgrowths and other cements, orthoquartzite."
  - title: "Limestone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Limestone
    license: CC-BY-SA-4.0
    note: "Checked: early cementation, hardgrounds, aragonite to calcite, stylolites, loss of porosity to below 10%, secondary porosity."
  - title: "Porosity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Porosity
    license: CC-BY-SA-4.0
    note: "Checked: definition, exponential depth law, porosity from density, role of sorting, primary and secondary porosity."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Squeeze a handful of wet beach sand and it holds together for a moment, then falls apart. Break a piece of sandstone and you find the same grains, yet the rock can carry a building. No melting took place in between. The sand was buried, its grains were pressed into closer contact, and minerals grew from the water between them and glued them together. **Lithification** is this change from loose sediment to rock. **Diagenesis** is the wider term: all the physical, chemical and biological changes in a sediment after deposition, except weathering at the surface and metamorphism at depth.

The change to [metamorphism](../metamorphism/types-of-metamorphism.md) is gradual. The boundary is usually placed between about $100$ and $200\unit{^\circ C}$. Diagenesis thus begins at the sea floor, in the last layer laid down by [sediment transport](erosion-and-sediment-transport.md), and can continue for hundreds of millions of years.

## Porosity: what has to disappear

The **porosity** of a sediment is the fraction of its volume that is not solid,

$$
\phi = \frac{V_\text{pores}}{V_\text{total}} .
$$

Below the water table the pores are full of water. Fresh mud often has $\phi$ above 60%, sand about 40%, and carbonate sediment as much as 70%. Mud starts higher because its tiny clay flakes settle in open, card-house structures held apart by surface forces.

Geometry gives a useful scale for sand. Equal spheres stacked in a simple cubic pattern leave $1 - \pi/6 = 48\%$ of empty space. In the tightest possible packing they leave $1 - \pi/(3\sqrt2) = 26\%$. The size of the spheres does not enter. Shifting grains can therefore not bring a well-sorted sand below about 26%. A sandstone with 10% porosity must have lost the rest in another way: grains were deformed or dissolved, or something filled the pores. If sorting is poor, small grains fill gaps between large ones and the porosity is low from the start.

## Compaction

**Mechanical compaction.** Each new layer adds load. The part of the load carried by grain contacts, the [effective stress](../../structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress.md), pushes grains together, bends soft flakes such as mica, and drives water out. In sand most of this happens in the first kilometre.

**Chemical compaction.** Where two grains touch, the stress is concentrated, and a stressed mineral is slightly more soluble. It dissolves at the contact, diffuses through a thin film of water and precipitates on free surfaces nearby. This is **pressure solution**. Grains fit together ever more closely, and the pores receive cement at the same time. In limestone it leaves **stylolites**: jagged seams lined with insoluble clay, which mark places where a good part of the bed may have dissolved.

Porosity measured in wells often falls with depth $z$ roughly as

$$
\phi(z) = \phi_0\,e^{-kz},
$$

a relation known as **Athy's law** after L. F. Athy's work of 1930. It is an empirical fit, and $k$ depends on the type of sediment.

**Example: how much does a bed shrink?** During compaction water leaves but the volume of solid stays the same. A bed of thickness $H$ holds a solid thickness $H(1 - \phi)$, so

$$
H_1(1 - \phi_1) = H_2(1 - \phi_2).
$$

Take $\phi_0 = 0.63$ and $k = 0.51\unit{km^{-1}}$ for mud, $0.40$ and $0.27\unit{km^{-1}}$ for sand; these are typical values, not universal ones. At $3\unit{km}$ the mud has $\phi = 0.63\,e^{-1.53} = 0.136$. A layer that was $100\unit{m}$ thick at the sea floor is now $100\times0.37/0.864 = 43\unit{m}$ thick. It has lost $57\unit{m^3}$ of water for every square metre. The sand has $\phi = 0.18$ and keeps $73\unit{m}$.

This difference has visible effects. Mud settles more than a neighbouring sand body or a buried ridge, so later beds drape over the hard feature in a gentle arch, without any folding. It is called **differential compaction**.

![Left: porosity against burial depth from Athy's law with the constants of the text, for mud (solid) and sand (dashed). The dotted line at 26% is the least that rearranging equal spheres can achieve. Right: plane sketches of the three states of a sand: loose with water between touching grains, compacted with contacts flattened by pressure solution, and cemented with quartz or calcite in the remaining pores](../../../figures/geology/weathering-and-sedimentary-rocks/porosity-with-depth-and-cementation.svg)

## Cementation

A **cement** is a mineral that precipitates in the pores. Quartz and calcite are the most common in sandstone. Iron oxides, clays, gypsum and others also occur.

- **Quartz** usually grows on the quartz grains themselves, continuing their crystal structure as an **overgrowth**. Most cementation in sandstone occurs at depths of about $2$ to $5\unit{km}$, because heat speeds up the reaction.
- **Calcite** can form much earlier. In limestone some cement appears while the sediment still lies under the sea, making *hardgrounds*, and the bulk typically within less than a million years. Rainwater entering after the sea has withdrawn speeds the process up, partly by dissolving [aragonite](../minerals/carbonate-minerals.md) and depositing the less soluble calcite.

**Where does the quartz come from?** Suppose hot water rises through sandstone and cools. At $100\unit{^\circ C}$ water in equilibrium with quartz holds about $60\unit{mg}$ of silica per kilogram, and loses about $1.1\unit{mg/kg}$ for each kelvin of cooling. Filling 10% of the volume of one cubic metre of sandstone takes $0.10\times2650 = 265\unit{kg}$ of quartz. While cooling by one kelvin inside that cubic metre, the water needed would be

$$
\frac{265\unit{kg}}{1.1\times10^{-6}} \approx 2.4\times10^8\unit{kg},
$$

some $240\,000\unit{m^3}$. In reality the cooling across one metre is hundredths of a kelvin, so the need is larger still. Such flows are implausible in most basins. This is a strong argument that much quartz cement comes from close by, by pressure solution and from reactions in neighbouring shales. How far silica travels is still debated.

## Chemical changes with burial

It helps to follow a layer downwards.

1. **Near the sea floor.** Microbes consume organic matter, using the most profitable oxidant available: oxygen, then nitrate, manganese and iron oxides, then sulfate; fermentation follows. Reduced iron and sulfide combine to form pyrite. Burrowing animals mix the sediment.
2. **Deeper burial.** Compaction and cementation do most of their work. The [clay mineral](../minerals/clay-minerals.md) smectite loses interlayer water and turns gradually into illite. Organic matter becomes *kerogen*, then releases [oil and gas](../resources/petroleum-source-rocks-and-maturation.md). Peat becomes [coal](../resources/coal-formation-and-rank.md).
3. **Uplift.** If erosion brings the rock back near the surface, fresh water enters again. It can dissolve cement or grains and create **secondary porosity**.

These stages are called *eogenesis*, *mesogenesis* and *telogenesis*. The names need care: some authors use the similar word "telodiagenesis" for the hottest stage of burial, when dry gas forms, not for uplift.

Minerals may also be *replaced*: shells by pyrite or silica, calcite by dolomite.

## How it is read

Under the microscope, cements that cut or coat others give the order of events. Quartz overgrowths look like the grain itself in ordinary light, but a rim of dust or a different luminescence reveals the original outline. Porosity is found from cores or from density: a water-filled quartz sandstone with bulk density $2320\unit{kg/m^3}$ has

$$
\phi = \frac{2650 - 2320}{2650 - 1000} = 0.20 .
$$

## Common mistakes and limits

- **"Pressure alone turns sand into rock."** It packs the grains. Cement, or interlocking by pressure solution, provides most of the strength. In mud, compaction plays a larger part.
- **"Porous means permeable."** Clay is very porous, but its pores are so narrow that water hardly moves.
- **"Deeper always means less porous."** Early cement can hold a framework open. Water trapped under a tight seal carries part of the load and slows compaction.
- **"Hard, quartz-cemented sandstone is metamorphic."** Diagenesis alone can bind quartz so firmly that the rock breaks through the grains. This is *orthoquartzite*.
- **Reading $k$ as a constant of nature.** It also absorbs the effects of time and temperature.

## Connections

Soil engineers study the first metres of the same process as the [consolidation of clay](../../structural-engineering/geotechnical-and-hydraulic-engineering/consolidation-of-clay.md). The products are the [clastic](clastic-sedimentary-rocks.md) and [carbonate](carbonate-sedimentary-rocks.md) rocks. The porosity that survives decides whether a rock can be an aquifer or a [reservoir](../resources/petroleum-reservoirs-and-traps.md), and undoing compaction on paper is a basic step in the history of [sedimentary basins](../tectonics-and-mountain-building/sedimentary-basins.md).
