---
id: planetary-science/small-bodies/kuiper-belt
title: The Kuiper belt and scattered disc
summary: The belt of icy bodies beyond Neptune, divided into cold classical, hot classical, resonant and scattered populations, with its tiny total mass and the orbital record it keeps of how Neptune migrated outwards.
prerequisites: [planetary-science/solar-system-overview/giant-planet-migration-and-the-nice-model]
tags: [planetary-science, small-bodies, trans-neptunian-objects, celestial-mechanics]
aliases: [fascia di Kuiper, disco diffuso, oggetti transnettuniani]
references:
  - title: "The Origin and Fate of Comets and Related Objects"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59869/index.cnxml
    license: CC-BY-4.0
    note: Checked the extent to about 50 AU, the estimate of more than 100,000 bodies above 100 km, the Arrokoth flyby on 1 January 2019 and the outward drift of the outer planets.
  - title: "The hot main Kuiper belt size distribution from OSSOS"
    author: Petit, Gladman, Kavelaars, Bannister, Alexandersen, Volk et al.
    url: https://arxiv.org/abs/2309.01530
    license: CC-BY-4.0
    note: Checked the main belt between the 3:2 and 2:1 resonances (39.4 to 47.7 au), the cold cuts a > 42.4 au and q > 39 au, free inclination as best split, and the masses 0.014 and 1/7 cold.
  - title: "The Giant Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59858/index.cnxml
    license: CC-BY-4.0
    note: Checked Neptune's distance of 30.0 AU and orbital period of 164.8 years used in the worked example.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Beyond Neptune, from about $30$ to roughly $50\unit{au}$, the Sun is circled by a broad, thick ring of icy bodies: the **Kuiper belt**. Pluto was the first of them to be found, and its members range from dwarf planets more than a thousand kilometres across down to bodies far too small to see. Farther out and on more stretched orbits lies the **scattered disc**, whose members swing in to perihelion near Neptune's orbit and out to hundreds of astronomical units. Together they are the leftovers of the planetesimal disc from which the outer planets grew. What makes them valuable is not their mass, which is tiny, but their orbits. They are arranged in a pattern of resonances, sharp edges and separate families that a quiet, unchanging planetary system would not have produced, and that pattern is one of the strongest pieces of evidence that the giant planets moved after they formed.

## The populations

Astronomers sort trans-Neptunian objects by their orbits rather than by their physical nature. The **main classical belt** holds non-resonant objects with semimajor axes between Neptune's 3:2 and 2:1 mean-motion resonances, that is between about $39.4$ and $47.7\unit{au}$. Within it there are two overlapping groups. The **cold classicals** have nearly circular orbits of low inclination, and are found only beyond about $42.4\unit{au}$ with perihelia beyond about $39\unit{au}$. The **hot classicals** share the same range of semimajor axis but have larger eccentricities and inclinations. The best single quantity for telling them apart is the inclination, measured from the local Laplace plane rather than the ecliptic. The groups probably differ physically too, and mass estimates assign them different albedos; the hot objects are also spread over a much larger area of sky because of their inclinations.

The **resonant objects** have orbital periods in a simple ratio to Neptune's. The most populated resonance is the 3:2, whose members, Pluto among them, are called plutinos. The **scattered disc** contains objects with perihelia close enough to Neptune that close encounters keep changing their orbits, so they diffuse in semimajor axis over the age of the solar system. Beyond them, a smaller group of **detached** objects have perihelia too distant for Neptune to affect much, and their origin is still debated. The figure shows how these groups sit in the plane of semimajor axis and eccentricity.

![Eccentricity against semimajor axis from 30 to 100 au. A solid curve marks orbits whose perihelion touches Neptune's orbit at 30 au, and a dashed curve marks perihelion 39 au. Dotted vertical lines show Neptune's 3:2 resonance at 39.4 au and 2:1 resonance at 47.7 au, and a shaded box between 42.4 and 47.7 au at low eccentricity marks the cold classical belt. The scattered disc lies at large semimajor axis with perihelia near the solid curve, and the detached objects lie below the dashed curve at large distance.](../../../figures/planetary-science/small-bodies/kuiper-belt-a-e.svg)

## Where the resonances lie, and why they protect

A body in a $p\!:\!q$ resonance with Neptune completes $q$ orbits while Neptune completes $p$, so its period is $T = (p/q)\,T_N$. Kepler's third law, $T^2 \propto a^3$ for bodies orbiting the Sun, then fixes its semimajor axis:

$$
\frac{a}{a_N} = \left(\frac{T}{T_N}\right)^{2/3} = \left(\frac{p}{q}\right)^{2/3}.
$$

For the 3:2 resonance $(1.5)^{2/3} = 1.310$, and for the 2:1 resonance $2^{2/3} = 1.587$.

A resonance protects as well as locates. A plutino may have an eccentricity large enough for its perihelion to fall inside Neptune's orbit, yet it never meets Neptune. The reason is timing. Because the periods are locked in a fixed ratio, the conjunctions, the moments when the body and Neptune line up with the Sun, always happen at the same points of the body's orbit. For the plutinos those points stay far from perihelion: whenever the body is at its closest to the Sun, Neptune is far away along its own orbit. If a conjunction starts to drift towards perihelion, Neptune's pull on the body near that point changes its period slightly in the direction that pushes the conjunction back. The angle measuring where conjunctions occur therefore oscillates, or librates, about a stable value instead of drifting, and close approaches are avoided indefinitely.

## Mass and size

The Kuiper belt is enormous in volume and tiny in mass. Surveys estimate more than $100\,000$ members larger than $100\unit{km}$ across. Converting the observed brightness distribution into sizes and mass requires assumed densities and albedos, and the albedo alone makes the number of bodies above a given size uncertain by up to an order of magnitude. A recent debiased estimate for the main classical belt gives about $0.002$ Earth masses in the cold population and $0.012$ in the hot, a total of about $0.014$ Earth masses. The resonant, scattered and detached populations add to this, but the belt holds far less mass than the disc of solids needed to build bodies the size of Pluto by accretion at those distances in the time available, so most of the original material has been removed.

## A worked example: plutinos and the 3:2 resonance

Neptune orbits at $a_N = 30.0\unit{au}$ with a period of $164.8$ years. A body in the 3:2 resonance therefore has

$$
T = 1.5 \times 164.8 = 247.2\ \text{years}, \qquad a = 30.0 \times 1.310 = 39.3\unit{au}.
$$

With the more precise value $a_N = 30.07\unit{au}$ the result is $39.4\unit{au}$, matching the boundary of the main belt quoted above; the 2:1 resonance falls at $30.07 \times 1.587 = 47.7\unit{au}$. Now take, for illustration, a plutino with eccentricity $e = 0.25$. Its perihelion is $q = a(1-e) = 39.4 \times 0.75 = 29.6\unit{au}$, slightly inside Neptune's orbit, and its aphelion is $a(1+e) = 49.3\unit{au}$. Without the resonance such an orbit would be crossed by Neptune and destroyed by a close encounter within a small fraction of the solar system's age; with it, the body survives.

The mass converts just as simply. Using $5.97\times10^{24}\unit{kg}$ for the Earth's mass, $0.014$ Earth masses is about $8.4\times10^{22}\unit{kg}$, and the cold classical share of $0.002$ Earth masses is about $1.2\times10^{22}\unit{kg}$.

## A check: what migration predicts

If Neptune had always been at $30\unit{au}$ and the disc had always been quiet, the belt should be a smooth extension of the planetesimal disc, with low eccentricities and inclinations everywhere and no particular crowding at resonances. Instead the 3:2 resonance is heavily populated, the hot classicals have much larger inclinations than a quiet disc would give, and the main belt ends close to the 2:1 resonance. A planet that migrates outwards slowly drags its resonances outwards with it, and bodies caught in a moving resonance are carried along while their eccentricities are pumped up. That naturally fills the 3:2 resonance with eccentric objects like Pluto. The hot population, which resembles bodies formed closer to the Sun, fits a picture in which objects were scattered outwards during the instability of the giant planets described in the [Nice model](../solar-system-overview/giant-planet-migration-and-the-nice-model.md) and then captured into stable orbits. The cold classicals, with their near-circular, nearly flat orbits and a size distribution like that expected from planetesimal formation in a low-density disc, are most simply explained as having formed where they are now, in a part of the disc that the migration left largely undisturbed.

## Common misconceptions

The Kuiper belt is not a scaled-up asteroid belt of crowded rocks: its members are icy, and the typical distance between them is enormous. Pluto was demoted to dwarf planet not because it is unusual in the belt but because it is one of many similar bodies. The belt is not the source of long-period comets; those come from the far more distant Oort cloud, while the scattered disc and the belt feed the Jupiter-family comets. Nor does the belt end at $50\unit{au}$ in the sense of empty space beyond: the scattered disc and detached objects extend far farther, but the dense, low-eccentricity population does drop sharply near the 2:1 resonance.

## Connections

This page builds on the account of planetary migration in the [Nice model](../solar-system-overview/giant-planet-migration-and-the-nice-model.md) and on the overall layout in the [architecture of the solar system](../solar-system-overview/architecture-of-the-solar-system.md). Later pages go further: *Pluto and Charon* and *Eris, Haumea, Makemake and other large trans-Neptunian objects* describe individual members, *short- and long-period comets and their reservoirs* follows bodies leaking out of the scattered disc, and *the Oort cloud* covers the much more distant spherical reservoir.
