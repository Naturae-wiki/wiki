---
id: geology/structural-geology/salt-tectonics
title: "Salt tectonics"
summary: "How weak, buoyant rock salt flows to form diapirs, walls and canopies, and why salt structures trap petroleum."
prerequisites: [geology/structural-geology/faults, fluid-dynamics/instabilities-and-turbulence/rayleigh-taylor-instability]
tags: [structural-geology, salt, diapirs, evaporites, petroleum]
aliases: ["tettonica salina", "alocinesi", "diapirismo salino"]
references:
  - title: "Salt tectonics"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Salt_tectonics
    license: CC-BY-SA-4.0
    note: "Checked: densities of salt and sediment, more than 120 basins, passive and active structures, welds, canopies, salt glaciers, detached faults, Zagros."
  - title: "Salt dome"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Salt_dome
    license: CC-BY-SA-4.0
    note: "Checked: repeated flooding, differential loading as main driving force since the 1980s, traps, caprock, Spindletop 1901, over 500 Gulf Coast domes, regional ages of salt."
  - title: "Petroleum trap"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Petroleum_trap
    license: CC-BY-SA-4.0
    note: "Checked: salt as an impermeable barrier across a dipping reservoir, difficulty of imaging below salt."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A block of table salt is a brittle crystal: hit it and it breaks into cubes. Buried under kilometres of sediment and given a few million years, a bed of the same mineral behaves like a very stiff syrup. It flows from places where it is squeezed hard to places where it is squeezed less, swelling here and vanishing there. It arches the rocks above, breaks through them, and may pour out on the surface as a glacier of salt.

**Salt tectonics** studies these movements and the structures they make. More than 120 sedimentary basins contain them.

## Two unusual properties

**Salt is weak.** Most sedimentary rocks in the upper crust break or slide by friction, and grow stronger with depth. Rock salt, made mainly of halite ($\mathrm{NaCl}$), instead [creeps](../../materials-engineering/mechanical-behaviour/creep-of-materials.md) at low stress and low temperature, helped by traces of water. Over geological times it can be treated as a [viscous fluid](../../fluid-dynamics/viscous-fluids/navier-stokes-equations.md). A viscosity of about $10^{18}\unit{Pa\,s}$ is a common order of magnitude, uncertain by a factor of ten or more either way. It depends on grain size, water and stress.

**Salt does not compact.** Pure halite has a density of $2160\unit{kg/m^3}$ and almost no pores, so burial hardly changes it. Mud and sand start lighter, near $2000\unit{kg/m^3}$, but lose pore water and reach about $2500\unit{kg/m^3}$. Shallow salt is heavier than its surroundings, and deep salt is lighter.

The layers themselves are [evaporites](../weathering-and-sedimentary-rocks/chemical-and-organic-sedimentary-rocks.md), left when seawater evaporated in restricted basins. Thick beds need many cycles of flooding and drying ([the budget is worked out here](../minerals/non-silicate-mineral-groups.md)).

## When does salt become buoyant?

Model the sediment as grains of density $\rho_g = 2650\unit{kg/m^3}$ and water of density $\rho_w = 1000\unit{kg/m^3}$, with porosity $\phi = \phi_0e^{-z/\ell}$ at depth $z$. Choose $\phi_0 = 0.394$, which gives $2000\unit{kg/m^3}$ at the top, and $\ell = 2\unit{km}$. Then

$$
\rho(z) = \rho_g - (\rho_g - \rho_w)\,\phi_0e^{-z/\ell},\qquad
\bar\rho(z) = \rho_g - (\rho_g - \rho_w)\,\phi_0\,\frac{\ell}{z}\left(1 - e^{-z/\ell}\right),
$$

where $\bar\rho$ is the mean density from the surface down to $z$. The sediment becomes denser than salt at $0.57\unit{km}$. But a column of salt standing to the surface must be lighter than the *whole* column beside it, so $\bar\rho$ is what counts. It passes $2160\unit{kg/m^3}$ at $1.2\unit{km}$.

A salt layer at $H = 3\unit{km}$ lies under sediment with $\bar\rho = 2313\unit{kg/m^3}$. If a salt column reaches the surface, the pressure available to drive flow is

$$
\Delta P = (\bar\rho - \rho_s)gH = 153 \times 9.81 \times 3000 = 4.5\unit{MPa}.
$$

![Left: sketch, not to scale, of salt structures: a pillow, a diapir that reaches the surface with upturned beds on its flanks, and a canopy whose feeders have closed into salt welds. Black areas are possible petroleum accumulations. Right: density of the sediment in the compaction model of the text (solid), its mean from the surface down (dashed) and the density of salt (dotted)](../../../figures/geology/structural-geology/salt-structures-and-sediment-density.svg)

**How fast could it rise?** Treat a diapir as a vertical pipe of radius $R$ with [Poiseuille flow](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md). The mean speed is $\bar v = R^2\Delta P/(8\eta H)$. For $R = 1\unit{km}$ and $\eta = 10^{18}\unit{Pa\,s}$ this is $1.9\times10^{-10}\unit{m/s}$, or $6\unit{mm}$ a year. The uncertainty in viscosity spreads the answer from $0.6$ to $60\unit{mm}$ a year. Even the slow end crosses $3\unit{km}$ in $5$ million years, so where a passage is open, salt can keep pace with many rates of sedimentation. The estimate ignores the resistance of the source layer, which feeds the pipe and may be the real bottleneck as it thins.

## Buoyancy or loading?

The older picture treated both layers as fluids. Dense sediment over light salt is then the [Rayleigh-Taylor instability](../../fluid-dynamics/instabilities-and-turbulence/rayleigh-taylor-instability.md), slowed by viscosity, and ripples of the boundary grow by themselves. It explains why domes can be spaced regularly.

Its weak point is the overburden, which is a brittle solid. A roof $2\unit{km}$ thick, wet and able to slide with a friction coefficient of $0.6$, resists extension by about $17\unit{MPa}$ at its base and $8\unit{MPa}$ on average ([rock friction](rock-failure-criteria.md)). Both exceed the $4.5\unit{MPa}$ above. The comparison is rough, but it shows why buoyancy alone often cannot open a way through a thick roof. For a roof of $1\unit{km}$ the average is only $3.7\unit{MPa}$, so thin roofs are much easier to break.

Since the 1980s most workers have regarded **differential loading** as the main driving force. Salt flows when the load on it varies from place to place. Suppose flat salt lies under a sediment wedge, $500\unit{m}$ thick at one end and absent at the other, on land. The extra pressure under the thick end would support a column of salt

$$
\Delta h = \frac{\rho}{\rho_s}\times500\unit{m} = \frac{2000}{2160}\times500\unit{m} = 463\unit{m}
$$

high. Salt flows towards the thin end, although this sediment is *lighter* than salt. No density inversion is needed. Loads come from deltas, from erosion, and from faults that thin the roof or move the walls of the salt body.

## Growth of a diapir

1. **Pillow.** Salt moves sideways into swells, and its cover bends without being pierced. Sediment collects in the sinking areas between them and increases the difference in load.
2. **Piercing.** A **diapir** is a body that cuts through its cover. In *reactive* diapirism, regional extension breaks and thins the roof and salt fills the space. In *active* diapirism, salt pressure lifts and pushes aside a roof that has become thin enough.
3. **Passive growth, or downbuilding.** The top stays at or near the surface while sediment accumulates round it. The diapir grows taller mainly because its base sinks.
4. **Spreading.** Salt that arrives faster than it is buried or dissolved spreads sideways. On dry land it makes a **salt glacier**, as in the Zagros Mountains of Iran. Under the sea, neighbouring sheets join into a **canopy**. A long ridge that pierces its cover is a **salt wall**.
5. **Exhaustion.** When a source layer or stem is squeezed out, the rocks on either side touch along a **salt weld**.

Salt also changes how [faults](faults.md) behave. A fault rising from below may stop in thick salt and reappear, displaced, in the cover. In mountain belts, thrust sheets slide on salt.

## Why salt structures trap petroleum

Salt is almost impermeable and heals its own cracks by creep. A trap needs a porous reservoir, a seal and a closed shape, and salt supplies the last two in several ways. Beds arched over a pillow or dome form a closed high. Beds bent upwards against a diapir end at a wall that oil cannot cross. Faults above the crest and sheets of salt lying over younger sands provide more.

The well drilled in 1901 at Spindletop, near Beaumont in Texas, made the connection famous. More than 500 salt domes, fed by the Middle Jurassic Louann Salt, are known along the Gulf Coast. Other provinces rest on the Hormuz salt of the Persian Gulf, the Upper Permian Zechstein of the North Sea and the Aptian salt off Brazil and Angola. Caverns dissolved in domes store oil and gas.

## How salt is found

Reflection [seismology](../../geophysics/solid-earth/seismic-waves.md) maps the bodies, although images beneath irregular salt are difficult. [Gravity](../../geophysics/solid-earth/gravimetry.md) helps too. Model a dome as a sphere of radius $1.5\unit{km}$, centred $3\unit{km}$ down and $240\unit{kg/m^3}$ lighter than its surroundings:

$$
\Delta g = -\frac{4\pi}{3}\,\frac{G\,(240)\,(1500)^3}{3000^2} = -2.5\times10^{-5}\unit{m/s^2} = -2.5\unit{mGal},
$$

which is easily measured.

## Common mistakes and limits

- **"Salt rises because it is hot, like magma."** It moves as a solid that creeps. Heat makes it softer but does not melt it.
- **"Light salt must rise."** A strong roof can hold it down indefinitely, and a load can move salt that is not lighter.
- **"A diapir always pushes its way up."** In downbuilding most of the height comes from burial of the surroundings.
- **Pure halite.** Beds of anhydrite or shale make real salt layers denser and stronger, and may prevent movement.

## Connections

This page applies [viscous flow](../../fluid-dynamics/viscous-fluids/stokes-flow.md) and [faulting](faults.md) to one weak layer. It leads to [petroleum reservoirs and traps](../resources/petroleum-reservoirs-and-traps.md) and to [sedimentary basins](../tectonics-and-mountain-building/sedimentary-basins.md), whose history salt can rearrange.
