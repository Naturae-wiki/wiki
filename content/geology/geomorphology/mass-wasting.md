---
id: geology/geomorphology/mass-wasting
title: "Mass wasting and landslides"
summary: "Creep, slumps, slides, rockfalls and debris flows, their triggers, the factor of safety, and landslide hazard."
prerequisites: [geology/weathering-and-sedimentary-rocks/mechanical-weathering, structural-engineering/geotechnical-and-hydraulic-engineering/earth-pressure-and-slope-stability]
tags: [geomorphology, landslides, slope-stability, natural-hazards]
aliases: ["movimenti di massa", "movimenti gravitativi", "frane"]
references:
  - title: "Mass wasting"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mass_wasting
    license: CC-BY-SA-4.0
    note: "Checked: definition, creep and solifluction, passive and activating causes, deposits, Gaillard Cut volumes, Oso 2014, mitigation methods."
  - title: "Landslide"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Landslide
    license: CC-BY-SA-4.0
    note: "Checked: types of movement, earthflow speeds, shallow and deep slides, rock avalanches, Storegga and Vajont figures, hazard maps, monitoring methods."
  - title: "Slope stability"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Slope_stability
    license: CC-BY-SA-4.0
    note: "Checked: factor of safety as strength over stress, lowest value over all surfaces, triggers, role of roots and of drainage."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Every slope is a contest. Gravity pulls soil and rock downhill, and friction and cohesion hold them back. Most of the time the holding side wins, but the margin can be small, and it changes with every wet season, every tree that dies and every metre a river cuts away at the foot. When the margin is used up, the ground moves. **Mass wasting** (or mass movement) is the movement of rock or soil down a slope under gravity, without being carried *in* a flowing medium such as a river, the wind or a glacier. Water often helps, but it is not the vehicle.

## Types of movement

A movement is named by *how* the material moves and by *what* moves (rock, or soil of various grain sizes).

- **Fall**: blocks detach from a steep face and travel mostly through the air, bouncing and rolling. They collect at the foot as a **talus** (scree) slope. A block that drops freely through $100\unit{m}$ lands after $4.5\unit{s}$ at $\sqrt{2gh} = 44\unit{m/s}$.
- **Topple**: blocks rotate forwards out of a face.
- **Slide**: a body moves on a distinct surface or thin shear zone and may stay largely intact. On a flat surface, such as a bedding plane or the top of the bedrock, the slide is **planar**. On a spoon-shaped surface it is **rotational**, also called a **slump**: the block tilts backwards and leaves a curved scarp at its head.
- **Spread**: a layer cracks and extends sideways, for example when sand below it liquefies in an earthquake.
- **Flow**: the material deforms throughout, like a thick fluid. Debris flows and mudflows are wet, but dry debris can flow too. A debris flow leaves a long, narrow track of very poorly sorted material, often with raised banks (levees) on both sides.
- **Slow slope deformation**: this includes **soil creep**, in which small displacements caused by wetting and drying or by [freezing and thawing](../weathering-and-sedimentary-rocks/mechanical-weathering.md) add up to a slow drift downhill. **Solifluction** is the creep of water-soaked soil in cold climates, described on the page on [permafrost](periglacial-processes-and-permafrost.md).

Speeds cover an enormous range. Earthflows alone run from about $1\unit{mm}$ per year to many kilometres per hour.

![Left: sketches, not to scale, of four types of movement; the moving mass is outlined and arrows show its direction. Right: factor of safety of the worked example against the saturated fraction of the soil layer. The solid line is for soil held by roots, the dashed line for the same soil without cohesion. Dots mark failure, where the factor of safety equals 1.](../../../figures/geology/geomorphology/landslide-types-and-safety.svg)

## The factor of safety

The page on [slope stability](../../structural-engineering/geotechnical-and-hydraulic-engineering/earth-pressure-and-slope-stability.md) defines the **factor of safety** $F$ as the shear strength available on a surface divided by the shear stress acting on it. The slope is as weak as its weakest surface, so the lowest $F$ counts, and failure begins when it reaches 1.

For a shallow slide, take a soil layer of vertical thickness $z$ and unit weight $\gamma$ on a long slope of angle $\beta$. The lower part of the layer, a fraction $m$ of its thickness, is saturated, and water flows in it parallel to the slope. On the base of the layer:

- the shear stress is $\tau = \gamma z\sin\beta\cos\beta$;
- the normal stress is $\sigma = \gamma z\cos^2\beta$, compression being positive;
- the pore water pressure is $u = m\gamma_wz\cos^2\beta$, with $\gamma_w = 9.81\unit{kN/m^3}$.

Friction depends on the [effective stress](../../structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress.md) $\sigma - u$. With cohesion $c'$ and friction angle $\varphi'$,

$$
F = \frac{c' + (\sigma - u)\tan\varphi'}{\tau} = \frac{c' + (\gamma - m\gamma_w)\,z\cos^2\beta\,\tan\varphi'}{\gamma z\sin\beta\cos\beta} .
$$

For simplicity $\gamma$ is taken the same above and below the water table.

**Worked example.** A forested hillside has $\beta = 32^\circ$, $z = 1.5\unit{m}$, $\gamma = 19\unit{kN/m^3}$ and $\varphi' = 35^\circ$. The soil itself is sandy and has no cohesion, but roots act like $c' = 5\unit{kPa}$ (an illustrative value). Then $\tau = 12.8\unit{kPa}$ and $\sigma = 20.5\unit{kPa}$.

1. *Dry*: $F = (5 + 20.5 \times 0.700)/12.8 = 1.51$. The slope is safe.
2. *Fully saturated*: $u = 10.6\unit{kPa}$, so $F = (5 + 9.9 \times 0.700)/12.8 = 0.93$. It fails. Setting $F = 1$ gives the critical level, $m = 0.88$: only an exceptionally wet spell reaches it.
3. *Roots gone*, after a fire or clear-cutting: dry, $F = 1.12$, and the slope still stands. But now $m = 0.21$ is enough for failure, which a much more ordinary storm can produce.

The forest did not prevent landslides. It made them rare.

## Causes and triggers

It helps to separate the conditions that make a slope *susceptible* from the event that finally *triggers* the movement. Susceptibility comes from weak or loose material, from bedding planes and faults that dip out of the slope, from permeable layers over impermeable ones, which trap water, from steepness and from lack of vegetation. Triggers act either on the numerator or on the denominator of $F$:

- **Rain and snowmelt** raise $u$. This lowers the strength and leaves the stress almost unchanged.
- **Undercutting** by rivers, waves or road cuts removes the support of the toe and steepens the slope.
- **Loading** by buildings or fill adds shear stress.
- **Earthquakes** add an inertial force. Suppose the ground acceleration is $0.15g$ directed so that the extra force pushes the layer horizontally out of the slope. This adds $0.15\,\gamma z\cos^2\beta$ to $\tau$ and subtracts $0.15\,\gamma z\sin\beta\cos\beta$ from $\sigma$. In the example with roots and $m = 0.5$, $F$ falls from $1.22$ to $0.90$. The force reverses direction within a second or so, and a brief moment with $F < 1$ may cause only a few centimetres of slip. The slope collapses if the slip, or liquefaction, destroys the strength.

Often no single trigger can be identified. Weathering lowers the strength for centuries, and the last storm gets the blame.

## Runaway and size

Once a slide has moved, its broken material is often weaker than before, and the lost strength lets it accelerate. The largest **rock avalanches** travel much farther over gentle ground than ordinary friction would allow. The reason is not settled. Proposals include frictional heating that vaporises pore water and builds up pressure, melting on the slip surface, and very fine rock powder that acts as a lubricant.

Sizes vary as much as speeds. In 1963 about $2.6\times10^8\unit{m^3}$ of rock slid from Monte Toc into the Vajont reservoir in Italy, and the wave killed about 2000 people. The submarine Storegga Slide, off Norway some 8,000 years ago, moved about $3500\unit{km^3}$. That is some 13,000 times more, and its tsunami reached the lands around the North Sea.

## Observing the ground and estimating hazard

Old landslides are recognised by curved scarps, stepped or hummocky ground, tilted trees and fences, and badly sorted deposits. Active ones are measured. Inclinometers in boreholes find the depth of the slip surface, piezometers record $u$, and satellite radar interferometry (InSAR) and GPS follow the surface displacement. Repeated laser surveys (LiDAR) give the volume that has moved.

A **hazard map** combines an inventory of past slides with slope, rock type, land use and water, on the assumption that future slides will occur under the same conditions as past ones. Hazard includes *how often*. If a slope fails on average once in 100 years, and years are independent, the probability of at least one failure during the 50-year life of a house is $1 - 0.99^{50} = 0.39$. **Risk** also counts what stands in the way: the same slide on an empty mountain is no disaster.

Protection follows the formula. Drainage lowers $u$, flattening lowers $\beta$, walls and piles add resistance, and trees add root strength to shallow soil. Where the slope itself cannot be held, nets, ditches and catchment dams stop the debris. The cost can be large: of the $129$ million cubic metres dug from the Gaillard Cut of the Panama Canal, $56$ million were removed because of landslides.

## Common mistakes and limits

- **"Water lubricates the slope."** Its main effect is pore pressure, which carries part of the weight and so reduces friction.
- **Reading $F = 1.2$ as "20% safe".** $F$ is computed from uncertain strengths and water levels. A slope with $F$ slightly above 1 needs attention.
- **Expecting trees to stop deep slides.** Roots reach a metre or a few. A slip surface far below them is not affected.
- **Using the formula everywhere.** It holds for thin layers on long, uniform slopes. Slumps need curved surfaces, and rock slopes are governed by their fractures.

## Connections

Mass wasting feeds loose material to rivers and glaciers, which carry it away, and so links [weathering](../weathering-and-sedimentary-rocks/mechanical-weathering.md) to [erosion and sediment transport](../weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md). Rivers that cut down steepen the slopes beside them, as described in [river profiles and base level](river-profiles-and-base-level.md), and the balance between the two shapes [landscape evolution](landscape-evolution.md). Debris flows build the upper parts of many [alluvial fans](deltas-and-alluvial-fans.md). The strength law used here is the one of [shear strength of soils](../../structural-engineering/geotechnical-and-hydraulic-engineering/soil-shear-strength.md).
