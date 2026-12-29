---
id: geology/tectonics-and-mountain-building/mantle-convection-and-plate-driving-forces
title: Mantle convection and plate driving forces
summary: Why the solid mantle convects, how large its Rayleigh number is, and how slab pull, ridge push and basal drag act on plates that are themselves the cold upper boundary layer of mantle convection.
prerequisites: [geophysics/solid-earth/plate-tectonics, fluid-dynamics/instabilities-and-turbulence/rayleigh-benard-convection]
tags: [geology, geophysics, tectonics, mantle, convection]
aliases: [convezione del mantello, forze motrici delle placche]
references:
  - title: "The Global Perspective (Astronomy 2e, section 8.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59825/index.cnxml
    license: CC-BY-4.0
    note: Checked that the mantle extends to 2900 km depth, that mantle rock deforms and flows slowly, and the mantle density range.
  - title: "Earth's Crust (Astronomy 2e, section 8.2)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59826/index.cnxml
    license: CC-BY-4.0
    note: Checked average spreading rates of about 5 cm per year, upwelling at rifts, and that crust destroyed at subduction zones roughly balances crust made at rifts.
  - title: "Mantle convection"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mantle_convection
    license: CC-BY-SA-4.0
    note: "Checked: Rayleigh number of order 10^7, speeds of a few cm per year, strain rates 10^-14 to 10^-16 per second, creep mechanisms, passive upwelling under ridges."
  - title: "Slab pull"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Slab_pull
    license: CC-BY-SA-4.0
    note: "Checked: slab pull as the strongest force (Forsyth and Uyeda 1975), ridge push 5 to 10 percent, plates that move without subducting."
  - title: "Ridge push"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ridge_push
    license: CC-BY-SA-4.0
    note: "Checked: body force over the whole young plate, active to about 90 Ma, slab pull mostly cancelled in the mantle, net 2 to 3 times ridge push, Nazca and South American plates."
  - title: "Plate tectonics"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Plate_tectonics
    license: CC-BY-SA-4.0
    note: "Checked: plates attached to slabs move faster, the contrary study of the East Pacific Rise, forces still debated, area created and destroyed in balance."
  - title: "Pacific plate"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pacific_plate
    license: CC-BY-SA-4.0
    note: "Checked: speed 56 to 102 mm per year; the Eurasian plate article gives 7 to 14 mm per year."
  - title: "Rayleigh number"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Rayleigh_number
    license: CC-BY-SA-4.0
    note: "Checked: ratio of diffusion time to flow time, superadiabatic temperature difference, convection carries almost all deep heat."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The mantle is solid rock: it transmits shear waves and would ring like a bell if struck. Yet over millions of years it creeps, at strain rates of about $10^{-16}$ to $10^{-14}\unit{s^{-1}}$, and the hot interior of the Earth drives that creep into convection. The plates at the surface are not rafts carried along on top of this flow. They are its cold, stiff upper boundary layer: rock that has cooled at the surface, grown dense and eventually sinks back into the mantle at subduction zones. Asking what drives the plates is therefore the same as asking how mantle convection is organised, and the most widely held answer is that the sinking cold slabs do most of the driving.

## Why a solid convects

[Rayleigh-Bénard convection](../../fluid-dynamics/instabilities-and-turbulence/rayleigh-benard-convection.md) begins when the Rayleigh number

$$
\mathrm{Ra} = \frac{\rho g \alpha\,\Delta T\,h^3}{\eta\,\kappa}
$$

exceeds a critical value of order a thousand. Here $\rho$ is density, $g$ gravity, $\alpha$ the thermal expansion coefficient, $\Delta T$ the temperature difference across the layer beyond the adiabatic increase, $h$ the layer depth, $\eta$ the dynamic viscosity and $\kappa$ the thermal diffusivity. The number compares the time heat would take to diffuse across the layer, $h^2/\kappa$, with the time a warm blob would take to rise through it under its own buoyancy, $\eta/(\rho g \alpha \Delta T h)$. When rising is much faster than diffusing, the layer overturns.

Rock at mantle temperatures and pressures deforms by the slow motion of crystal defects, and over geological times this behaves like a fluid of enormous viscosity. The uplift of land after ice sheets melt (see [isostasy](isostasy.md)) points to values around $10^{21}\unit{Pa\,s}$, some $10^{24}$ times that of water, and the lower mantle is thought to be stiffer. A single number is a simplification: the viscosity depends on temperature, pressure, water content and often on the stress itself. What matters is not the viscosity on its own but the product with the other factors in $\mathrm{Ra}$, and the $h^3$ makes a layer thousands of kilometres deep very easy to set convecting.

## Worked example: the Rayleigh number of the mantle

Use the whole mantle, $h = 2.9\times10^{6}\unit{m}$, with assumed representative values $\rho = 4000\unit{kg/m^3}$, $g = 9.8\unit{m/s^2}$, $\alpha = 3\times10^{-5}\unit{K^{-1}}$, a superadiabatic temperature difference $\Delta T = 1300\unit{K}$, $\eta = 10^{22}\unit{Pa\,s}$ and $\kappa = 10^{-6}\unit{m^2/s}$. Then

$$
\mathrm{Ra} = \frac{4000 \times 9.8 \times 3\times10^{-5} \times 1300 \times (2.9\times10^6)^3}{10^{22}\times10^{-6}} = 3.7\times10^{6}.
$$

That is about two thousand times the critical value of 1708 for a layer between rigid boundaries. Published estimates are of order $10^7$; the difference lies in the assumed values, above all the viscosity. Even a viscosity ten times higher leaves the mantle far into the convecting regime. The diffusion time across the mantle, $h^2/\kappa$, is $8.4\times10^{18}\unit{s}$, about 270 billion years, much longer than the age of the Earth, so conduction alone could not remove the interior heat: convection must.

In vigorous convection the hot and cold boundary layers thin until their own local Rayleigh number is near critical, and boundary-layer theory then gives a velocity scale $u \sim (\kappa/h)\,\mathrm{Ra}^{2/3}$. With the numbers above that is about $8\times10^{-9}\unit{m/s}$, or roughly $26\unit{cm/yr}$. The scaling ignores numerical prefactors of order 0.1 to 1, so the estimate runs from about $3$ to $26\unit{cm/yr}$. The observed average spreading rate of about $5\unit{cm/yr}$ lies in that range: plate speeds are of the size that mantle convection would produce.

## The forces on a plate

Consider an oceanic plate from its ridge to its trench. The main forces on it are these.

**Slab pull** is the weight of the cold, dense slab hanging into the mantle at a subduction zone, transmitted up the slab to the plate at the surface. The [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md) page estimates it from the excess mass of a cooled plate as roughly $4\times10^{13}\unit{N}$ per metre of trench at most.

**Ridge push** is not a push at the ridge axis but a body force spread over the whole young plate. New plate at the ridge is hot and stands high; older plate is cold, dense and lower. The elevated, hot part presses sideways on the colder part, and the plate tends to slide away from the ridge. For a plate cooling as a half-space, the net horizontal force per unit length on plate of age $t$ is approximately

$$
F_\text{rp} \approx g\,\rho\,\alpha\,\Delta T\,\kappa\, t,
$$

neglecting a correction of about 4% for the relief of the sea floor under the ocean water. It follows from integrating the excess pressure of the hot column over depth: the excess mass per unit area grows as $\sqrt{\kappa t}$, the depth over which it acts also grows as $\sqrt{\kappa t}$, and their product grows as $\kappa t$. The formula holds for young plate: beyond about 80 to 90 million years plates cool and subside little more, and the force levels off.

**Slab suction** is a further effect of the slab: as it sinks it stirs the mantle around it, and this flow draws nearby plates towards the trench.

**Resisting forces** include drag at the base of the plate, the viscous resistance of the mantle to the sinking slab, and friction on faults where plates meet. *Basal drag* can resist or assist: if the mantle beneath moves faster than the plate, it drags the plate along; if slower, it holds it back.

![Schematic cross-section, not to scale, of an oceanic plate from a ridge to a trench. Thick arrows mark the driving forces: ridge push near the ridge and slab pull along the sinking slab. Thin arrows mark the resisting forces: drag at the base of the plate, which can act either way, and the resistance of the mantle to the slab. A dashed arrow shows mantle return flow closing the convection cell.](../../../figures/geology/tectonics-and-mountain-building/plate-driving-forces.svg)

## Worked example: ridge push compared with slab pull

For plate $80$ million years old, $t = 80\times10^6\times3.156\times10^7\unit{s} = 2.5\times10^{15}\unit{s}$. With $\rho = 3300\unit{kg/m^3}$, $\alpha = 3\times10^{-5}\unit{K^{-1}}$, $\Delta T = 1300\unit{K}$ and $\kappa = 10^{-6}\unit{m^2/s}$,

$$
F_\text{rp} \approx 9.8\times3300\times3\times10^{-5}\times1300\times10^{-6}\times2.5\times10^{15} = 3.2\times10^{12}\unit{N/m}.
$$

That is a little less than a tenth of the upper estimate of slab pull. Both are forces per metre along the plate boundary; spread over a plate $100\unit{km}$ thick, the ridge push corresponds to a horizontal stress of about $30\unit{MPa}$. Most of the slab pull is spent overcoming the resistance of the mantle to the sinking slab, so the net pull transmitted to the surface plate is much smaller than its gross value. Some estimates put it at only two or three times the ridge push for most plates. For the Nazca plate, whose slab is young, the two have been estimated as about equal, and for the South American plate, which has only small slabs, ridge push is the larger.

## Checks and evidence

The units of $F_\text{rp}$ are $\mathrm{m\,s^{-2}\cdot kg\,m^{-3}\cdot K^{-1}\cdot K\cdot m^2 s^{-1}\cdot s} = \mathrm{kg\,s^{-2}} = \mathrm{N/m}$, a force per unit length as required. As $t \to 0$ the ridge push vanishes, which makes sense: plate of zero age has no colder, denser neighbour to slide over.

An observational test is to compare plate speeds with plate geometry: plates with a large fraction of their edge attached to subducting slabs, such as the Pacific plate ($56$ to $102\unit{mm/yr}$), move faster than plates with little attached slab, such as the Eurasian plate ($7$ to $14\unit{mm/yr}$). This correlation is the main argument for slab pull. It does not settle everything. Plates with almost no slab still move, so other forces must act on them, and one study of the plates around the East Pacific Rise attributes their motion mainly to traction from a mantle upwelling. The balance of forces is still a subject of research.

The budget of area is a separate check: the Earth does not grow, so the crust destroyed at subduction zones must roughly balance what is created at ridges.

## Common misconceptions

The familiar picture of plates carried on top of neat convection cells, like boxes on a conveyor belt, is misleading. The plates are part of the flow, and in the prevailing view their sinking edges drive much of it. Nor do hot plumes force the plates apart at most ridges: these are thought to be passive, and mantle wells up beneath them because the plates are pulled away. The mantle is not liquid: shear waves cross it, so it is solid on short time scales, and what lets plates move over the asthenosphere is mainly its low viscosity, not a molten layer. Finally, the Rayleigh number does not set plate speeds by itself: the strength of the plates and the faults between them matter, and planets with similar interiors can have very different surfaces.

## Connections

The convection threshold comes from [Rayleigh-Bénard convection](../../fluid-dynamics/instabilities-and-turbulence/rayleigh-benard-convection.md), and plate kinematics and the cooling plate model from [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md). The same slow creep that allows convection also restores [isostasy](isostasy.md) after an ice sheet melts. The sinking edge is described in detail in [subduction zones](subduction-zones.md); [mid-ocean ridges and seafloor spreading](mid-ocean-ridges-and-seafloor-spreading.md) and the [supercontinent cycle](supercontinent-cycle.md) build on the picture given here, as will a later page on *mantle convection and stagnant-lid tectonics* on other planets.
