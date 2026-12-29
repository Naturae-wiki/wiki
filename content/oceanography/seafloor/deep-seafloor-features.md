---
id: oceanography/seafloor/deep-seafloor-features
title: "Abyssal plains, seamounts and trenches"
summary: "Features of the deep ocean floor: abyssal plains and hills, seamounts and guyots, fracture zones and trenches."
prerequisites: [oceanography/seafloor/ocean-basins, geology/tectonics-and-mountain-building/subduction-zones]
tags: [oceanography, abyssal-plains, seamounts, fracture-zones, ocean-trenches]
aliases: [piane abissali, monti sottomarini, fosse oceaniche]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Abyssal plain"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Abyssal_plain"
    license: "CC-BY-SA-4.0"
    note: "Depth range, burial of rough crust by turbidites and pelagic sediment, roughness against spreading rate, scarcity of plains in the Pacific, discovery in 1947."
  - title: "Seamount"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Seamount"
    license: "CC-BY-SA-4.0"
    note: "Definition (1000 m), numbers and areas of mapped seamounts and guyots, evolution, chains, hotspot link."
  - title: "Oceanic trench"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Oceanic_trench"
    license: "CC-BY-SA-4.0"
    note: "Width, relief, total length, wall angles, control of depth by plate age and sediment, depths of the Mariana, Tonga and Peru-Chile trenches."
  - title: "Fracture zone"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fracture_zone"
    license: "CC-BY-SA-4.0"
    note: "Difference between transform faults and fracture zones, step in depth due to different ages, uplifted walls, use in reconstructing plate motion."
  - title: "Seafloor depth versus age"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Seafloor_depth_versus_age"
    license: "CC-BY-SA-4.0"
    note: "Coefficient 350 m per square root of a million years, plate-model formula and their ranges of validity."
---
The deep seafloor contains some of the flattest places on Earth and also the greatest depths. Within one ocean there can be plains hundreds of kilometres wide, volcanoes up to about $4\unit{km}$ high that never reach the surface, scars thousands of kilometres long, and trenches almost $11\unit{km}$ deep.

This variety comes from a few processes acting on a moving plate. New crust is born rough and hot. It cools and sinks. Volcanoes grow on it. Sediment covers it. Finally it bends and returns to the mantle. Each feature of the deep floor records one of these stages, and its height or depth can often be estimated from the age of the crust.

## Abyssal hills and abyssal plains

Crust leaves a ridge broken by faults into long, low ridges and valleys, the **abyssal hills**. They are among the most common landforms on the planet. The slower the spreading, the rougher the crust: slow ridges, opening at less than about $20\unit{mm/yr}$, leave a more rugged floor than fast ones, above $100\unit{mm/yr}$.

An **abyssal plain** is the same rough crust after burial. Plains lie mostly between $3000$ and $6000\unit{m}$, typically between the foot of a [continental rise](continental-margins.md) and the hills on the flank of a ridge.

Which sediment does the levelling? Deep-sea ooze accumulates at about $10\unit{m}$ per million years and clay at about $1$ (see [marine sediments](marine-sediments.md)). To cover hills of $300\unit{m}$, taken as an example, would require $30$ million years of ooze or $300$ million of clay, and clay would need more time than ocean floor normally exists. Moreover, this slow rain drapes hills and valleys alike, as snow does. Turbidity currents behave differently. They flow along the bottom, seek the low places and pond there, filling valleys first. They are the main levelling agent.

This explains the distribution. Plains are common in the Atlantic, whose margins send sediment straight to the deep floor. They are less common in the Pacific, where many of the bordering trenches intercept the flows, and abyssal hills remain exposed over wide areas.

## Seamounts and guyots

A **seamount** is an isolated rise of at least $1000\unit{m}$ above the surrounding floor that does not reach the surface. Most are extinct volcanoes, formed near ridges, above mantle [hotspots](../../geology/igneous-rocks-and-volcanism/hotspots-and-large-igneous-provinces.md) or near subduction zones. Some stand in chains, such as the Emperor Seamounts that continue the Hawaiian Islands. One compilation mapped $9951$ seamounts and $283$ guyots, covering $8.8\times10^6\unit{km^2}$, or $2.4\%$ of the ocean floor. The total number is uncertain, because smaller ones escape [satellite mapping](bathymetry-and-seafloor-mapping.md); estimates reach $100\,000$.

A **guyot** is a seamount with a flat top. The usual history has three steps: a volcano grows into an island, waves cut it down to sea level after it becomes extinct, and it then sinks with the plate.

How deep should the top be today? Assume that the volcano is carried passively by a plate that follows the half-space law of [ocean basins](ocean-basins.md), $d = d_0 + C\sqrt t$ with $C = 350\unit{m\,Myr^{-1/2}}$, that sea level is constant and that no reef grows on top. If the summit was at sea level when the crust had age $t_0$, at age $t_1$ its depth is

$$
\Delta d = C\left(\sqrt{t_1} - \sqrt{t_0}\right).
$$

**Worked example.** For $t_0 = 20$ and $t_1 = 80$ million years, $\Delta d = 350\,(8.94 - 4.47) = 1570\unit{m}$. The plate model, $d = 6400 - 3200\,e^{-t/62.8}$ metres, gives $1430\unit{m}$. The two agree to about $10\%$, and place the top of the guyot well below the reach of waves. In practice a hotspot also lifts the plate around it, and the weight of the volcano bends it, so the real subsidence can be larger than this. Where corals manage to grow upwards as fast as the island sinks, the outcome is an atoll and not a guyot.

## Transform faults and fracture zones

Ridges are cut into segments offset sideways. Between the ends of two segments the plates slide past each other: this is an active [transform fault](../../geology/tectonics-and-mountain-building/transform-plate-boundaries.md). Beyond the ends, both sides belong to the same plate and move together. The line continues across the floor as a **fracture zone**, a mostly inactive scar that can be thousands of kilometres long.

A fracture zone is visible because it joins crust of different ages. Let the ridge be offset by $L$ and let each plate move away from it at speed $u$. At any point beyond the transform fault, the crust on one side left its ridge earlier by

$$
\Delta t = \frac{L}{u} ,
$$

a constant along the zone as long as spreading has been steady. If the younger side has age $t$ and both sides follow the half-space law independently, the step in depth is

$$
\delta(t) = C\left(\sqrt{t+\Delta t} - \sqrt t\right) = \frac{C\,\Delta t}{\sqrt{t+\Delta t} + \sqrt t} .
$$

The younger side stands higher. The step is largest where it begins, $\delta(0) = C\sqrt{\Delta t}$, and for $t\gg\Delta t$ it decays as $C\,\Delta t/(2\sqrt t)$.

**Example.** An offset $L = 200\unit{km}$ with $u = 20\unit{km/Myr}$ ($2\unit{cm/yr}$) gives $\Delta t = 10$ million years. The step is $350\sqrt{10} = 1110\unit{m}$ beside the ridge and $350\,(\sqrt{50}-\sqrt{40}) = 260\unit{m}$ where the younger side is $40$ million years old.

This is only the thermal part of the relief. Real zones also have deep central valleys and uplifted walls, whose origin is still discussed, and these do not simply fade with age. The two sides are also welded, so they cannot sink quite independently. The direction of a fracture zone is as useful as its height: it records the past motion of the plates, much as a wake records the course of a ship.

![Left: idealised section of the deep floor, with vertical exaggeration (schematic, not a real profile); at the right the plate bends into a trench. Right: step in depth across a fracture zone against the age of the younger side, from the half-space law, for two age differences; the points are the example in the text.](../../../figures/oceanography/seafloor/deep-floor-and-fracture-step.svg)

## Trenches

A **trench** is the line along which a plate bends down into the mantle at a [subduction zone](../../geology/tectonics-and-mountain-building/subduction-zones.md). Trenches are narrow, $50$ to $100\unit{km}$ wide, and their floor lies typically $3$ to $4\unit{km}$ below the neighbouring seafloor. In all there are about $50\,000\unit{km}$ of them, mostly around the Pacific, but they occupy only about $0.5\%$ of the ocean's area.

The section is an asymmetric V. The outer wall, on the plate going down, slopes at about $5°$: it is the bent plate, often broken by faults. The inner wall, on the overriding plate, is steeper, $8°$ to $20°$, and is kept near its limit of stability by earthquakes and landslides.

*Check.* A trench with $3.5\unit{km}$ of relief needs $3.5/\tan5° = 40\unit{km}$ for the outer wall and $3.5/\tan20°$ to $3.5/\tan8°$, that is $10$ to $25\unit{km}$, for the inner one. The sum is $50$ to $65\unit{km}$, within the observed range.

Depth depends first on the plate that enters. Old plate is already deep, and tends to descend at a steeper angle. By the plate model, seafloor of $150$ million years lies at $6400 - 3200\,e^{-150/62.8} = 6110\unit{m}$, and the typical extra $3$ to $4\unit{km}$ makes $9$ to $10\unit{km}$. The Mariana and Tonga trenches, where old Pacific plate descends, exceed even this at their deepest points, between $10.8$ and $11\unit{km}$. Seafloor of $40$ million years lies at $4710\unit{m}$, and the same addition gives $7.7$ to $8.7\unit{km}$. The Peru–Chile trench, entered by younger plate, is about $8.1\unit{km}$ deep at most.

Sediment matters as well. Where a continent supplies a lot of it, a trench can be filled. Off Cascadia, on the west coast of North America, subduction goes on beneath $3$ to $4\unit{km}$ of sediment and there is hardly any trench to see. In northern Chile, beside the Atacama Desert, the trench is nearly empty.

The deepest known point is the **Challenger Deep** in the Mariana Trench. Published values range from about $10\,925$ to $10\,994\unit{m}$. With a mean density of about $1050\unit{kg/m^3}$, since water is slightly compressed at depth, the pressure there is $\rho g d \approx 1050\times9.81\times10\,950 = 1.13\times10^8\unit{Pa}$, over a thousand atmospheres.

## Common mistakes

- **Calling the whole deep floor an abyssal plain.** Much of the area between $4$ and $6\unit{km}$ of depth is not flat: hills, seamounts and ridge flanks take a large share.
- **Treating a fracture zone as a plate boundary.** Only the transform segment between the two ridge ends is one.
- **Looking for the deepest water in mid-ocean.** Trenches lie at the edges of plates, often close to land.
- **Reading a flat top as a lava plateau.** On a guyot it is a surface of erosion, sometimes capped by reef limestone.

On and near the ridges the young, hot floor has features of its own, described in [hydrothermal vents](hydrothermal-vents.md).
