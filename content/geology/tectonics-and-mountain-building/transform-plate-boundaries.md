---
id: geology/tectonics-and-mountain-building/transform-plate-boundaries
title: "Transform plate boundaries"
summary: "Oceanic fracture zones and continental transforms such as the San Andreas Fault, and their earthquakes."
prerequisites: [geophysics/solid-earth/plate-tectonics, geology/structural-geology/faults]
tags: [plate-tectonics, transform-faults, fracture-zones, san-andreas-fault, earthquakes]
aliases: [margini trasformi, faglie trasformi, zone di frattura]
references:
  - title: "Transform fault"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Transform_fault
    license: CC-BY-SA-4.0
    note: "Checked: definition, conservative boundary, Wilson's prediction of the slip sense and its test, difference from transcurrent faults, examples, repeat time of the Husavik-Flatey fault."
  - title: "Fracture zone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Fracture_zone
    license: CC-BY-SA-4.0
    note: "Checked: fracture zones lie within one plate and are mostly aseismic; Mendocino age and depth steps; offsets of the Vema and Romanche zones."
  - title: "San Andreas Fault"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/San_Andreas_Fault
    license: CC-BY-SA-4.0
    note: "Checked: length, slip rates, segments and creep, Big Bend, 75 percent share of plate motion, origin near 30 Ma, rupture lengths and magnitudes, Parkfield sequence."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two plates that slide past each other neither open a gap nor collide. Sea floor is not made there and not consumed, so the boundary is called **conservative** or **transform**. It is the least spectacular kind on a map: no great volcanic chain and no sinking plate, only a long, straight scar. Yet such faults cut the mid-ocean ridges into segments all over the world, and a few cross continents, where they run under fields, reservoirs and cities. The best known is the San Andreas Fault in California.

## What makes a fault a transform

A **transform fault** is a [strike-slip fault](../structural-geology/faults.md) that forms a plate boundary and ends, at both ends, at another plate boundary: a ridge, a trench or another transform. At its ends the horizontal sliding is *transformed* into spreading or subduction, which is where the name comes from. An ordinary strike-slip fault inside a plate is called *transcurrent*, and its slip simply dies out towards its tips.

The fault must be parallel to the relative motion of the plates. On a sphere this means that it follows a circle about the [Euler pole](../../geophysics/solid-earth/plate-tectonics.md), so transforms show the direction of motion directly. The slip is **dextral** (right-lateral) if the far side moves to the right for someone facing the fault, and **sinistral** (left-lateral) if it moves to the left. The result is the same from either side.

Can a transform change length? Let the plates move past each other at speed $v$. A trench stays with the *overriding* plate. A ridge that spreads symmetrically moves at the mean of the two plate velocities. So:

- **ridge to ridge:** both ends move together, and the length is constant;
- **ridge to trench:** the length grows or shrinks at $v/2$, depending on which plate overrides;
- **trench to trench:** the length is constant if the same plate overrides at both ends; otherwise it changes at $v$.

## Wilson's paradox: which way does it slip?

Look at the left part of the figure. The upper ridge lies to the right of the lower one. If the ridge had once been straight and a fault had then cut and displaced it, the upper side would have moved to the right. In 1965 Wilson argued the opposite. The ridges are not being pulled apart at all. Each makes new floor on both sides, and between the two ridge tips the floor north of the fault is moving *left*, away from the upper ridge, while the floor south of it is moving *right*, away from the lower ridge. The offset stays constant while the slip accumulates.

The two ideas predict opposite directions of slip, so [earthquake focal mechanisms](../../geophysics/solid-earth/earthquake-seismology.md) could decide. They showed Wilson's direction. It was one of the clear early tests of plate tectonics.

![Left: sketch map of two ridge segments joined by a transform; darker sea floor is older, black arrows show plate motion and crosses earthquakes. Beyond the ridge tips both sides move together. Right: step in depth across a fracture zone, calculated from the age of its younger side, for age differences of 25 and 10 million years; the band is the step observed at the Mendocino zone](../../../figures/geology/tectonics-and-mountain-building/transform-and-fracture-zone.svg)

## Fracture zones: scars that do not slip

The active fault exists only *between* the ridge tips. Beyond them, the floor on both sides belongs to the same plate and moves the same way. The line continues all the same, for hundreds or thousands of kilometres, as a **fracture zone**: a fossil trace of the transform, usually without earthquakes. The names are misleading, because the active parts are often called fracture zones too.

The trace is visible because it separates floors of different age. Young floor is hot and stands high. In the Pacific the depth in metres, for an age $t$ in millions of years up to about 75, follows roughly

$$
d(t) = 2500 + 350\sqrt t .
$$

If one side is older by $\Delta t$, the step is

$$
\Delta d = 350\left(\sqrt{t + \Delta t} - \sqrt t\right).
$$

**Example: Mendocino.** Off northern California the rocks north of the Mendocino fracture zone are 23 to 27 million years younger than those to the south, and the floor there is 800 to $1200\unit{m}$ shallower. For $\Delta t = 25$ million years the formula gives $1000\unit{m}$ when the younger side is about $9$ million years old, $800\unit{m}$ at $19$ and $1200\unit{m}$ at $4$. The observed step is what cooling predicts for young floor. The step shrinks as both sides age, though it never quite vanishes in this model.

**Where does $\Delta t$ come from?** From the ridge offset $L$ and the speed of one plate away from the ridge, $\Delta t = L/(u/2)$, where $u$ is the full spreading rate. The Vema zone shifts the Mid-Atlantic Ridge by about $320\unit{km}$. With $u \approx 25\unit{mm/yr}$, an assumed typical Atlantic rate, $\Delta t \approx 26$ million years.

Transform valleys can be very deep. The Romanche zone, which offsets the ridge near the equator by more than $640\unit{km}$, reaches $7758\unit{m}$. The course of a fracture zone preserves the direction of plate motion in the past.

## The San Andreas Fault

This dextral transform runs for some $1200\unit{km}$ through California, from the Salton Sea in the south to the Mendocino triple junction in the north. The Pacific plate, on its western side, moves north-west relative to North America.

**Origin.** About 30 million years ago the North American trench began to swallow the ridge between the Pacific plate and the Farallon plate. Where the ridge disappeared, the Pacific plate touched North America directly. Their relative motion was nearly parallel to the coast, so the trench was replaced by a transform. The southern part of the present fault is only about 5 million years old; older strands did the work before.

**A plate boundary is wider than a fault.** The [plate model](../../geophysics/solid-earth/plate-tectonics.md) gives about $46\unit{mm/yr}$ of relative motion. The San Andreas and its branches take up about 75% of it, that is $35\unit{mm/yr}$, in agreement with the 33 to $37\unit{mm/yr}$ found for the slip across California. Most of the remainder passes east of the Sierra Nevada, through the Walker Lane.

**Bends make relief.** Where a fault turns so that the sides press together, a *restraining bend*, the crust is squeezed up: the Big Bend north of Los Angeles is linked to the Transverse Ranges. Where it steps so that the sides separate, a hole opens. Small ones hold ponds; the largest are *pull-apart basins*, as in the Salton Trough.

## Earthquakes and the slip budget

Transform earthquakes are shallow, because only the cold upper part of the plate can break suddenly. The San Andreas shows two contrasting kinds of behaviour. The southern and northern segments are locked and slip in rare large shocks: about $350\unit{km}$ broke in 1857 (magnitude 7.9) and about $430\unit{km}$ in 1906 (7.8). The central segment *creeps*, slipping almost continuously without large earthquakes.

**How long does it take to load a 1906?** The seismic moment is $M_0 = \mu A D$, and $M_w = 7.8$ means $M_0 = 10^{1.5\times7.8 + 9.1} = 6.3\times10^{20}\unit{N\,m}$. Assume a shear modulus $\mu = 30\unit{GPa}$ and a locked depth of $12\unit{km}$. The mean slip is

$$
D = \frac{6.3\times10^{20}}{3\times10^{10}\times4.3\times10^5\times1.2\times10^4} = 4.1\unit{m}.
$$

At $35\unit{mm/yr}$ this is stored in about $120$ years. With magnitude 7.9, also quoted for 1906, the slip becomes $5.8\unit{m}$ and the time about $165$ years. Both times are low estimates, because $35\unit{mm/yr}$ is shared with parallel branches. If the northern San Andreas alone takes 20 to $25\unit{mm/yr}$, $4.1\unit{m}$ needs about 160 to 200 years. This is only an order of magnitude, comparable with the 140 to 160 years estimated from the geology of the southern fault. It is not a forecast.

**A warning from Parkfield.** Here shocks of about magnitude 6 came in 1857, 1881, 1901, 1922, 1934 and 1966, on average every $22$ years. The next was expected around 1988 to 1993. It came in 2004, after $38$ years. The budget fixes the average rate, not the date.

## Common mistakes and limits

- **"The ridge offset grows with each earthquake."** It does not, as long as spreading is symmetric.
- **Reading the slip direction from the offset of the ridge.** It gives the wrong answer.
- **Expecting earthquakes along the whole fracture zone.** They cluster between the ridge tips.
- **"California will fall into the sea."** The western side moves *along* the coast. At $35\unit{mm/yr}$ Los Angeles needs some 16 million years to cover the $560\unit{km}$ to San Francisco.
- **Treating the rigid-plate picture as exact on land.** Continental crust is weak, so deformation spreads over many faults, and a little compression or extension is common.

## Connections

The segments that transforms connect are described in [mid-ocean ridges and seafloor spreading](mid-ocean-ridges-and-seafloor-spreading.md). Displaced streams and fences, the field evidence of slip, belong to [faults](../structural-geology/faults.md). Other continental transforms include the North Anatolian Fault in Turkey, the Dead Sea Transform and the Alpine Fault of New Zealand.
