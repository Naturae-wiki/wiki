---
id: geology/resources/petroleum-reservoirs-and-traps
title: "Petroleum migration, reservoirs and traps"
summary: "Migration of oil and gas, porosity and permeability of reservoirs, seals, and structural and stratigraphic traps."
prerequisites: [geology/resources/petroleum-source-rocks-and-maturation, geology/structural-geology/faults]
tags: [petroleum, porosity, permeability, migration, traps]
aliases: ["migrazione del petrolio", "rocce serbatoio e trappole petrolifere", "rocce magazzino"]
references:
  - title: "Petroleum reservoir"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Petroleum_reservoir
    license: CC-BY-SA-4.0
    note: "Checked: capillary seals, membrane and hydraulic leakage, hydrodynamic traps, unconventional reservoirs, porosity 20-35 percent, recovery factor 30-35 percent."
  - title: "Petroleum trap"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Petroleum_trap
    license: CC-BY-SA-4.0
    note: "Checked: structural and stratigraphic classes, anticline, spill point, fault, clay smear, salt dome, pinch-out and hybrid traps, structural traps holding most petroleum."
  - title: "Permeability (porous media)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Permeability_(porous_media)
    license: CC-BY-SA-4.0
    note: "Checked: Darcy's law, the darcy unit, 100 millidarcy guideline, values for loose sands and measured sandstones and shales, dependence on pore diameter squared."
  - title: "Porosity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Porosity
    license: CC-BY-SA-4.0
    note: "Checked: definition, effect of sorting and packing, clays porous but poorly conductive, connected and unconnected pores, primary and secondary porosity."
  - title: "Oil in place"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Oil_in_place
    license: CC-BY-SA-4.0
    note: "Checked: volumetric estimate, correction from reservoir to surface volume, difference from reserves, recovery factors of 10 to 60 percent."
  - title: "Petroleum geology"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Petroleum_geology
    license: CC-BY-SA-4.0
    note: "Checked: source, reservoir, seal, trap, timing, maturation and migration; common seals; appraisal wells, wireline logs, cores and seismic surveys."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An oil field is not an underground lake. The oil sits in the tiny spaces between grains of sand or in cracks, like water in a wet sponge made of stone. It was not born there either. It formed in a [source rock](petroleum-source-rocks-and-maturation.md), usually a fine mud rich in organic matter, was squeezed out, and rose through water-filled rock because it is lighter than water. Most rising oil and gas would end at the surface as a seep, or be dispersed on the way. A field exists where something stopped the rise: a layer whose pores are too narrow for oil to enter, bent or cut into a shape from which oil cannot escape sideways. Four things must therefore come together, a source, a reservoir, a seal and a trap, and in the right order.

## Porosity and permeability

The **porosity** of a rock is the fraction of its volume that is not solid,

$$
\phi = \frac{V_\text{pores}}{V_\text{total}} .
$$

It says how much fluid the rock can hold. For equal spheres it does not depend on their size: the loosest regular packing, a cubic one, leaves $1-\pi/6 = 48\%$ empty, whether the spheres are marbles or sand grains. What lowers porosity is poor sorting, because small grains fill the gaps between large ones, and then compaction and cement during [burial](../weathering-and-sedimentary-rocks/diagenesis-and-lithification.md). Reservoir rocks commonly have $20$ to $35\%$ or less. Dissolution and fracturing can add *secondary* porosity later, which is important in limestones.

The **permeability** $k$ says how easily fluid moves through the connected pores. **Darcy's law** gives the volume of fluid crossing a unit area per second:

$$
q = \frac{k}{\eta}\,\frac{\Delta p}{L} ,
$$

where $\eta$ is the viscosity in $\mathrm{Pa\,s}$ and $\Delta p$ the pressure drop over a length $L$, beyond what the weight of the fluid at rest explains. The units of $k$ are $\mathrm{m^2}$; the oil industry uses the **darcy**, about $10^{-12}\unit{m^2}$, and the millidarcy (mD). This $k$ belongs to the rock alone. The hydraulic conductivity used for [seepage in soils](../../structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils.md), often written with the same letter, also contains the density and viscosity of water.

Permeability depends on the *width* of the passages: as in [flow through a narrow tube](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md), it grows roughly with the square of the pore diameter. So two rocks with the same porosity can differ enormously. Clays are often more porous than sands, yet they hardly let water pass. Loose sands can exceed $5000\unit{mD}$. An oil reservoir that flows without artificial fracturing needs roughly $100\unit{mD}$ or more, and gas, which is less viscous, manages with less.

## Migration: slow for us, fast for geology

**Primary migration** is the expulsion of oil and gas from the source rock, driven mainly by the pressure that compaction and the generation of the fluids themselves build up. **Secondary migration** is the journey through permeable *carrier beds*. Here the engine is [buoyancy](../../fluid-dynamics/fluid-statics/buoyancy.md): a volume of oil in water is pushed upwards with a force $\Delta\rho\,g$ per unit volume, where $\Delta\rho$ is the density difference. In a bed that dips at an angle $\alpha$ under a seal, only the part $\Delta\rho\,g\sin\alpha$ acts along the bed, and Darcy's law gives

$$
q = \frac{k\,\Delta\rho\,g\sin\alpha}{\eta}, \qquad v = \frac{q}{\phi} ,
$$

with $v$ the speed of advance.

**Example.** Take $k = 10^{-13}\unit{m^2}$ ($100\unit{mD}$), $\Delta\rho = 250\unit{kg/m^3}$, $\eta = 2\times10^{-3}\unit{Pa\,s}$, a dip of $3^\circ$ and $\phi = 0.20$. Then $q = 6.4\times10^{-9}\unit{m/s}$ and $v = 1.0\unit{m}$ per year. A journey of $100\unit{km}$ takes about $100\,000$ years, short beside the tens of millions of years for which many fields have existed. The figure is an upper bound: it assumes that oil fills the pores, whereas real oil shares them with water, which slows it, and part is left behind as isolated droplets.

## What makes a seal

Shale, rock salt and anhydrite are common seals. A seal is not a rock without pores. It is a rock with pores too *narrow*. Grains are commonly coated with water, and to enter a water-filled throat of radius $r$ the oil must bend its surface to fit. As the page on [capillarity](../../fluid-dynamics/fluid-statics/capillarity.md) shows, this requires an excess pressure

$$
p_c = \frac{2\gamma\cos\theta}{r} ,
$$

with $\gamma$ the oil-water interfacial tension and $\theta$ the contact angle. At the top of an oil column of height $h$, the oil pressure exceeds the water pressure by $\Delta\rho\,g\,h$, because pressure falls more slowly upwards in the lighter fluid. The seal holds as long as $\Delta\rho\,g\,h < p_c$. The tallest column is

$$
h_\text{max} = \frac{2\gamma\cos\theta}{r\,\Delta\rho\,g} .
$$

With $\gamma = 0.03\unit{N/m}$, $\theta = 0$ and the same $\Delta\rho$, throats of $20\unit{nm}$ need $p_c = 3.0\unit{MPa}$ and hold $1220\unit{m}$ of oil. Sandstone throats of $10\unit{\mu m}$ hold only $2.4\unit{m}$, so oil passes them easily once it gathers into a short connected column. For the same $\gamma$, a gas with $\Delta\rho = 800\unit{kg/m^3}$ would be held to $380\unit{m}$ only: gas tests a seal harder than oil.

If the limit is passed, a *membrane seal* leaks through its pores until the excess is gone, then closes again. In salt or very tight shale, the pressure needed to enter the pores is larger than that needed to crack the rock. Such a *hydraulic seal* fails by [fracturing](../structural-geology/joints-and-fractures.md) instead.

![Left: sketches, not to scale, of four traps in vertical section; oil and gas collect at the highest accessible part of the reservoir, against shale or salt. Dotted line: level at which the anticline would overflow. Right: the tallest oil column a water-wet rock can hold against the radius of its pore throats, for an interfacial tension of 0.03 N/m and a density difference of 250 kg per cubic metre](../../../figures/geology/resources/petroleum-traps-and-column-height.svg)

## Traps

- **Structural traps** come from deformation, and hold the majority of known petroleum. In an *anticline* the seal forms an arch. It fills from the top down to the **spill point**, the highest level at which oil can escape around the edge. In a [fault](../structural-geology/faults.md) trap, movement has placed the reservoir against a tight rock, or clay smeared along the fault closes it. If sand lies against sand and there is no smear, the fault can leak.
- **Stratigraphic traps** come from deposition or erosion: a sand that pinches out into mud, a buried reef wrapped in mudstone, or tilted beds cut off by an [unconformity](../stratigraphy-and-dating/unconformities.md) and covered by shale.
- **Combination traps** mix the two. Around [salt domes](../structural-geology/salt-tectonics.md), impermeable salt cuts through beds that it has also bent upwards; authors class them differently.
- **Hydrodynamic traps**, much rarer, owe their shape to flowing groundwater, which tilts the oil-water contact.

Inside a trap the fluids are layered by density: gas above oil above water. Not every trap has all three. **Timing** matters as much as shape: an anticline that folds after the oil has passed is empty.

## How much oil is there?

Seismic surveys map the shape of the trap. Wells locate the oil-water contact, and cores and electrical logs give porosity and water content. The oil initially in place, measured at surface conditions, is

$$
N = \frac{V\,G\,\phi\,(1-S_w)}{B_o} ,
$$

where $V$ is the rock volume above the contact, $G$ the fraction that is reservoir rock (*net-to-gross*), $S_w$ the fraction of pore space filled with water, and $B_o$ the ratio of the oil's volume in the reservoir to its volume at the surface, where it has lost its dissolved gas.

**Example.** A dome $100\unit{m}$ high and $2\unit{km}$ in radius at the contact is a spherical cap of volume $V \approx \tfrac12\pi(2000)^2(100) = 6.3\times10^8\unit{m^3}$. With $G = 0.80$, $\phi = 0.22$, $S_w = 0.25$ and $B_o = 1.3$, $N = 6.4\times10^7\unit{m^3}$, or $400$ million barrels of $0.159\unit{m^3}$. Each cubic metre of the dome thus yields about a tenth of a cubic metre of oil in place, measured at the surface. A recovery factor of $30$ to $35\%$, a common value, gives $120$ to $140$ million barrels.

## Common mistakes and limits

- **Confusing porosity with permeability.** Storage and flow are different properties, as clay shows.
- **Treating oil in place as reserves.** Reserves are the part that can be recovered with known technology and at a profit. Worldwide recovery factors range from about $10$ to $60\%$.
- **Thinking that every accumulation needs a trap.** In *unconventional* reservoirs, such as shales, oil and gas remain in rock so tight that capillary forces hold them, and must be freed by fracturing. This page does not apply to them.
- **Trusting one average.** Real reservoirs are divided by faults and mud layers, and $k$ varies by orders of magnitude within one field. The example is a first estimate only.

The same physics is used in reverse in [geological carbon storage](geological-carbon-storage.md), where people inject a buoyant fluid beneath a seal and need it to stay there.
