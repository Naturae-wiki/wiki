---
id: geology/structural-geology/brittle-and-ductile-deformation
title: "Brittle and ductile deformation"
summary: "How temperature, pressure, strain rate and fluids decide whether rocks fracture or flow, and the brittle-ductile transition."
prerequisites: [geology/structural-geology/strain-in-rocks, materials-engineering/mechanical-behaviour/creep-of-materials]
tags: [structural-geology, rheology, creep, brittle-ductile-transition]
aliases: ["deformazione fragile e duttile", "transizione fragile-duttile"]
references:
  - title: "Brittle–ductile transition zone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Brittle%E2%80%93ductile_transition_zone
    license: CC-BY-SA-4.0
    note: "Checked: definition by the crossing of brittle and ductile strength, depths, 250 to 400 C, effects of strain rate, heat flow and fluids, mixed fault rocks, Austrian example."
  - title: "Dislocation creep"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Dislocation_creep
    license: CC-BY-SA-4.0
    note: "Checked: glide and climb of dislocations, role of vacancies and temperature, subgrains and recrystallisation, power law with an Arrhenius factor, stress exponents."
  - title: "Byerlee's law"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Byerlee%27s_law
    license: CC-BY-SA-4.0
    note: "Checked: friction coefficient 0.85 below a normal stress of 200 MPa, near independence of rock type at higher stress, James Byerlee's 1978 paper."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hit a quartz pebble with a hammer and it shatters. Yet in many mountain belts there are quartz veins bent into tight loops, and pebbles stretched into cigars, without a crack. The mineral is the same. What differs is where, and how slowly, it was deformed. Near the surface rocks break and slide; deep in the crust, hot and given millions of years, they flow while remaining solid. The boundary between the two styles controls how deep most earthquakes occur, which rocks form in a fault, and where the crust is strongest.

## Two ways to change shape

**Brittle** deformation breaks the rock. Cracks open, or two blocks slide on a surface. Movement is concentrated on a few surfaces and the rock between them hardly changes shape.

**Ductile** deformation spreads the change of shape through the rock without visible breaks, at the scale at which we look. The [strain](strain-in-rocks.md) can be very large.

The words describe what is seen, not what the atoms do. A mass of crushed grains rolling past one another looks ductile from a distance, although each grain is broken. For the mechanism, geologists use separate names: *cataclasis* for fracture and frictional sliding of grains, *crystal plasticity* for flow inside crystals. Neither should be confused with **elastic** strain, which is small and disappears when the stress is removed.

## Brittle strength: friction grows with pressure

The crust is full of cracks in many directions, so its brittle strength is roughly the stress needed to slide on them. Laboratory measurements collected by James Byerlee in 1978 showed that, once the rocks are pressed firmly together, friction depends surprisingly little on rock type. Near the surface, roughness matters, and some clay minerals slide more easily. For effective normal stress $\sigma_n'$ below $200\unit{MPa}$, the shear stress for sliding is

$$
\tau = 0.85\,\sigma_n'.
$$

The prime means that the pressure of water in the pores has been subtracted, because water carries part of the load ([rock failure and friction](rock-failure-criteria.md)). Two consequences follow. Brittle strength *increases* with depth, since the weight above presses the surfaces together. And it hardly depends on temperature or speed.

To express this as a differential stress $\sigma_1 - \sigma_3$ (compression positive), use the [Mohr circle](../../structural-engineering/strength-of-materials/mohrs-circle.md). For friction coefficient $\mu$, the circle touches the sliding line when

$$
\frac{\sigma_1'}{\sigma_3'} = \left(\sqrt{\mu^2+1} + \mu\right)^2 = 4.68\quad\text{for }\mu = 0.85.
$$

Where the crust is being stretched, $\sigma_1$ is vertical and equals the weight of rock. With rock density $\rho = 2700$ and water density $\rho_w = 1000\unit{kg/m^3}$, and water pressure equal to that of a column reaching the surface,

$$
\sigma_1 - \sigma_3 = \left(1 - \frac1{4.68}\right)(\rho - \rho_w)gz .
$$

This is $13.1\unit{MPa}$ for each kilometre of depth $z$.

## Ductile strength: creep falls with temperature

At high temperature crystals deform by moving **dislocations**, line defects that let one part of a lattice slip over another a step at a time. An obstacle stops a dislocation until it *climbs* to another plane, which requires vacancies to diffuse. Diffusion is slow when cold and fast when hot. Deforming crystals also rebuild themselves: dislocations gather in walls, which divide a crystal into subgrains and finally into new, smaller grains. This *recrystallisation* keeps the rock soft.

The resulting steady flow obeys the same law as the [creep of metals](../../materials-engineering/mechanical-behaviour/creep-of-materials.md):

$$
\dot\varepsilon = A\,(\sigma_1-\sigma_3)^n\,e^{-Q/(RT)}
\quad\Rightarrow\quad
\sigma_1 - \sigma_3 = \left(\frac{\dot\varepsilon}{A}\right)^{1/n}e^{Q/(nRT)} .
$$

Here $\dot\varepsilon$ is the strain rate in $\mathrm{s^{-1}}$ and $R = 8.314\unit{J/(mol\,K)}$. For quartz rock containing some water, take the laboratory values $A = 1.1\times10^{-4}\unit{MPa^{-n}s^{-1}}$, $n = 4$ and $Q = 223\unit{kJ/mol}$. Other experiments give other values, so the results below are estimates.

Ductile strength therefore *decreases* rapidly with temperature, and *increases* with strain rate, but only as the fourth root.

**Slowness replaces heat.** Laboratory tests must finish in days and use rates near $10^{-5}\unit{s^{-1}}$. Under $100\unit{MPa}$ this law needs about $1015\unit{^\circ C}$ to flow so fast. Nature works at about $10^{-14}\unit{s^{-1}}$, at which a strain of 1 (a change of shape as large as the rock itself) takes about $3$ million years. For that, about $370\unit{^\circ C}$ is enough. The comparison also shows the main weakness of the method: results are extrapolated over nine powers of ten.

## Where the two strengths cross

At every depth the crust yields in the easier way, so its strength is the smaller of the two. Put $T = 10\unit{^\circ C} + Gz$, with a gradient $G = 25\unit{^\circ C/km}$ and $\dot\varepsilon = 10^{-14}\unit{s^{-1}}$.

| Depth | Temperature | Frictional strength | Creep strength | Outcome |
|---|---|---|---|---|
| $10\unit{km}$ | $260\unit{^\circ C}$ | $131\unit{MPa}$ | $895\unit{MPa}$ | brittle |
| $12\unit{km}$ | $310\unit{^\circ C}$ | $157\unit{MPa}$ | $304\unit{MPa}$ | brittle |
| $14\unit{km}$ | $360\unit{^\circ C}$ | $184\unit{MPa}$ | $123\unit{MPa}$ | ductile |
| $20\unit{km}$ | $510\unit{^\circ C}$ | $262\unit{MPa}$ | $16\unit{MPa}$ | ductile |

The curves cross at $13.2\unit{km}$ and $340\unit{^\circ C}$, where the strength is greatest, $173\unit{MPa}$. This is the **brittle-ductile transition**.

![Strength of quartz-rich crust against depth, computed from rock friction and a laboratory creep law for crust that is being stretched. Strength rises along the friction line, reaches a maximum at the transition (dots) and falls as creep takes over. Left: straining a hundred times faster (dashed) moves the transition down by 2.4 km. Right: a cooler crust (dashed) moves it from 13 to 20 km](../../../figures/geology/structural-geology/crustal-strength-envelope.svg)

What moves it?

- **Heat.** With $15\unit{^\circ C/km}$ the crossing is at $20.4\unit{km}$; with $35\unit{^\circ C/km}$, at $9.9\unit{km}$. The transition is shallow in hot, young crust and deep in cold, old crust.
- **Strain rate.** A rate of $10^{-12}$ instead of $10^{-14}\unit{s^{-1}}$ moves it down to $15.6\unit{km}$. Sudden loading, as in a large earthquake, can fracture rock that normally flows.
- **Fluids.** Water under pressure weakens friction, and a little water in the lattice weakens quartz against creep. Fluids also allow slow flow at shallow levels, by dissolving minerals where stress is high and depositing them where it is low.
- **Mineral.** Quartz flows at lower temperature than feldspar, and feldspar at lower temperature than olivine. A granite near the transition contains flowing quartz and broken feldspar. In layered crust, strength can rise and fall several times with depth, giving a "saw-tooth" profile.

Published estimates for continental crust usually lie between $10$ and $30\unit{km}$, at $250$ to $400\unit{^\circ C}$. The calculated values fall in this range or at its edge.

## Reading the transition in rocks

Faults exhumed from different depths show the change. Shallow ones contain broken rock and clay-rich powder; deep ones contain *mylonite*, a fine-grained, streaky rock made by crystal plasticity ([shear zones](shear-zones-and-tectonic-fabrics.md)). Rocks from the transition mix both: fragments of mylonite in a crushed matrix, or crushed rock later sheared. A fault system in the Austrian Alps exposes such rocks. Active crust gives a second test: most shallow [earthquakes](../../geophysics/solid-earth/earthquake-seismology.md) stop near the predicted depth, because rock that creeps does not store the stress needed for sudden slip.

## Common mistakes and limits

- **"Ductile rock was molten."** It was solid. Molten rock has no crystals to stretch.
- **"Pressure makes rocks flow."** Pressure mainly suppresses fracture, by raising friction. Heat and time make crystals flow.
- **Treating the transition as a surface.** It is a zone several kilometres thick, and it shifts during an earthquake cycle.
- **Confusing it with the base of the plates.** The [lithosphere](../../geophysics/solid-earth/plate-tectonics.md) ends much deeper, where the mantle becomes weak.
- **Trusting the peak value.** The sharp point in the figure comes from two idealised laws. Near the crossing both mechanisms act, and the real peak is lower and rounder. Real faults may also be weaker than Byerlee's law predicts, which is still debated.

## Connections

Brittle behaviour leads to [joints](joints-and-fractures.md) and [faults](faults.md), ductile behaviour to [folds](folds.md) and shear zones. The temperature at which quartz begins to flow falls in the low [metamorphic grades](../metamorphism/metamorphic-grade-and-index-minerals.md), so minerals and structures can be read together. The same competition between fracture and flow makes the upper part of a [glacier](../geomorphology/glacier-formation-and-flow.md) crack while its base flows.
