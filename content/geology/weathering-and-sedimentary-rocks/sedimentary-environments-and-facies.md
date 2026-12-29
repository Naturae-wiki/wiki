---
id: geology/weathering-and-sedimentary-rocks/sedimentary-environments-and-facies
title: "Sedimentary environments and facies"
summary: "Continental, coastal and marine settings of deposition, facies and Walther's law, and how ancient environments are read from rocks."
prerequisites: [geology/weathering-and-sedimentary-rocks/bedforms-and-sedimentary-structures, geology/weathering-and-sedimentary-rocks/clastic-sedimentary-rocks]
tags: [sedimentology, facies, walthers-law, turbidites, transgression]
aliases: ["ambienti sedimentari e facies", "legge di Walther", "facies sedimentarie"]
references:
  - title: "Depositional environment"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Depositional_environment
    license: CC-BY-SA-4.0
    note: "Checked: definition, continental, transitional and marine settings with their typical sediments, evidence used, lack of modern analogues for some old rocks."
  - title: "Facies"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Facies
    license: CC-BY-SA-4.0
    note: "Checked: Gressly 1838, lithofacies and biofacies, descriptive or interpretative use, list of descriptors, Walther's law and its Russian name."
  - title: "Turbidite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Turbidite
    license: CC-BY-SA-4.0
    note: "Checked: Bouma 1962, order of the divisions, incomplete sequences, high-density flows, triggers, use as records of earthquakes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Walk from a coastal hill down to the sea and the ground changes under your feet: river gravel, marsh mud, beach sand, and then, if you could go on, the mud of the sea floor. All of them are being deposited *today*, side by side. Now look at a cliff and find beach sand, with sea-floor mud above it and limestone above that. The layers were not made by three different worlds. The same belts existed all along, and they moved. This is the central idea of the page: a pile of rock is a record of environments that shifted sideways.

A **sedimentary environment** (or depositional environment) is a setting with its own combination of physical, chemical and biological processes. A **facies** is the rock that results: a body of rock with characteristics that distinguish it from its neighbours. The Swiss geologist Amanz Gressly introduced the term in 1838.

## The main environments

| Setting | Main processes | Typical deposits |
|---|---|---|
| Alluvial fan | floods, debris flows | coarse, often poorly sorted gravel |
| River | channel flow, overbank floods | cross-bedded sand and gravel, mud on the floodplain |
| Lake | settling, weak currents | fine laminated mud, sand near the shore |
| Desert | wind | well-sorted sand in large cross-beds |
| Glacier | ice, meltwater | till: unsorted, unlayered; layered outwash |
| Delta | river meeting the sea | sand, silt and mud, coarsening upwards |
| Tidal flat, lagoon | tides, quiet water | thin sand and mud layers, ripples |
| Beach and shoreface | waves | well-sorted sand, gravel |
| Shelf | storms, tides, organisms | mud and sand; carbonates in warm, clear water |
| Reef | growth of organisms | massive limestone and its debris |
| Deep sea | settling, turbidity currents | fine clay, shell oozes, turbidites |

The first five are *continental*, the next three *transitional* and the last three *marine*. The entries are typical, not certain. No single feature proves an environment: cross-bedded sand, for instance, forms in rivers, on tidal shores and in deserts.

## Describing a facies, then interpreting it

Good practice keeps two steps apart.

1. **Description.** Record composition, grain size and sorting, [sedimentary structures](bedforms-and-sedimentary-structures.md), geometry of the beds, nature of the contacts, fossils and colour. A facies defined by rock type is a *lithofacies*; one defined by fossils is a *biofacies*. A neutral name would be "well-sorted fine sandstone with low-angle lamination".
2. **Interpretation.** Ask which process made each feature, then which environment brings those processes together. The name "beach facies" already contains this conclusion.

If the steps are mixed, later evidence cannot correct the first guess. Facies are also interpreted in groups. Rooted mudstone *with* channel sands that fine upwards *with* freshwater shells indicates a river plain much more firmly than any of the three alone. Such a group is a **facies association**. [Trace fossils](../stratigraphy-and-dating/trace-fossils.md) are especially useful, because burrows and tracks are seldom moved from where the animals lived.

## Walther's law

Johannes Walther gave the rule its usual form, and in Russia it also carries the name of Nikolai Golovkinsky. In a succession **without breaks**, facies that lie on top of one another were formed in environments that lay next to one another.

The reason is geometric. Suppose that sea level rises and the shore moves landwards. A point that was on the beach is later covered by shallow water, and later still by deeper water. It receives sand, then mud, then perhaps lime mud. At any moment these three are neighbours on the map; at one place they arrive in turn. This landward shift is a **transgression**. A **regression**, the opposite shift, leaves the opposite order, with sand above mud.

**A worked case.** Let sea level rise at $r = 2\unit{mm/yr}$ over land that slopes by $\beta = 1\unit{m}$ per kilometre, $10^{-3}$. If the shore gains no extra sediment, it retreats at

$$
v = \frac r\beta = \frac{2\times10^{-3}}{10^{-3}} = 2\unit{m/yr}.
$$

In 30,000 years it moves $60\unit{km}$, while the sea rises $60\unit{m}$. How thick is the sand it leaves? Let the sand belt extend from the shore to a distance $W$, where the water is $d$ deep. The sand at a point begins when the shore passes and ends after a time $W/v$. In that time the sea has risen by $rW/v = \beta W$. Of this height, $d$ is water and the rest is sediment:

$$
H = \beta W - d .
$$

With $W = 15\unit{km}$ and $d = 8.7\unit{m}$, $H = 15 - 8.7 = 6.3\unit{m}$. A thin, very wide sheet results. The equation also shows a limit: if $d$ reaches $\beta W$, no sand is left at all, and the old land surface passes directly beneath mud.

The sheet looks like one layer, but it is not one age. Its base is 30,000 years younger at the landward end. The boundary between sand and mud cuts across time lines: it is **diachronous**. This is why matching rock types from place to place is not the same as matching time, a central problem of [stratigraphic correlation](../stratigraphy-and-dating/stratigraphic-correlation.md).

![Left: calculated section through a transgression, with the numbers of the text; the sea is on the right and heights are strongly exaggerated. The belts of sand, mud and lime mud climb landwards. Dashed lines are the sea floor at intervals of 10,000 years and cross all three. Right: sketch of an ideal turbidite bed, with the five Bouma divisions; the width shows relative grain size and the base is an erosion surface](../../../figures/geology/weathering-and-sedimentary-rocks/transgression-section-and-turbidite-bed.svg)

## Turbidites: sand in the deep sea

It was once assumed that nothing could carry coarse sand to the deep-sea floor. Yet sandstones with deep-water shales between them are common. The carrier is the **turbidity current**: water loaded with suspended sediment is denser than clear water and runs down the slope along the bottom. It may start with a slope failure, sometimes set off by an earthquake, or with a river in flood.

As the current slows, it drops its load in order. The resulting bed, a **turbidite**, was described by Arnold Bouma in 1962. From the bottom:

- **A**, graded or massive coarse sand on an eroded base;
- **B**, sand with flat lamination;
- **C**, fine sand with ripples;
- **D**, laminated silt;
- **E**, mud, passing into the normal deep-sea clay.

Most real beds lack some divisions, because the next current removes the top, or because far from the source only the fine part arrives. Beds from very concentrated flows follow another pattern.

**How fast?** In still water a sand grain of $0.2\unit{mm}$ sinks at about $23\unit{mm/s}$ and falls through $100\unit{m}$ in $1.2$ hours. A clay particle of $2\unit{\mu m}$ sinks at $3.6\unit{\mu m/s}$ by [Stokes' law](../../fluid-dynamics/viscous-fluids/stokes-flow.md) and would need $320$ days, less if the particles clump, as they do in salt water. Suppose that $5\unit{cm}$ of ordinary clay lies between two turbidites and that clay accumulates at $5\unit{cm}$ per thousand years. Then a thousand years of quiet separate two events that each lasted hours or days. Most of the *thickness* may record almost none of the *time*.

## How ancient environments are tested

The starting point is comparison with modern settings, where process and deposit can be seen together. Measured logs from several places are then compared, and current directions from cross-beds are mapped. An interpretation should predict something new: if a sandstone is a river channel, it should be a ribbon, not a sheet, and pass sideways into floodplain mud. In the subsurface, cores, well logs and seismic images play the part of outcrops.

The method has a limit. For very old rocks a modern equivalent may not exist. [Banded iron formations](../earth-history/banded-iron-formations.md) formed in seas with a chemistry no ocean has today.

## Common mistakes

- **Applying Walther's law across a gap.** At an [unconformity](../stratigraphy-and-dating/unconformities.md) the two facies in contact need never have been neighbours. A sharp or eroded contact is a warning.
- **"Sandstone above, sandstone below: same time."** Similar facies recur whenever the environment returns.
- **"Transgression means that sea level rose worldwide."** The land may have sunk instead. If enough sediment arrives, the shore can even advance during a rise.
- **Judging from one feature.** Grain size reflects energy and supply, not depth: turbidite sand lies in deep water.
- **Confusing the terms.** [Metamorphic facies](../metamorphism/metamorphic-facies.md) are defined by pressure and temperature, not by deposition.

## Connections

The page combines the flow signs of [sedimentary structures](bedforms-and-sedimentary-structures.md) with the texture of [clastic rocks](clastic-sedimentary-rocks.md) and [limestones](carbonate-sedimentary-rocks.md). Individual settings are treated in [deltas and alluvial fans](../geomorphology/deltas-and-alluvial-fans.md), [river channel patterns](../geomorphology/river-channel-patterns.md), [deserts and dunes](../geomorphology/deserts-and-dunes.md) and [coastal landforms](../geomorphology/coastal-landforms.md). Repeated shifts of the shore are organised by [sequence stratigraphy](../stratigraphy-and-dating/sequence-stratigraphy.md).
