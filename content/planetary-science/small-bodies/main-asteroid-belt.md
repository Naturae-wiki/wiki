---
id: planetary-science/small-bodies/main-asteroid-belt
title: The main asteroid belt
summary: Where the asteroids between Mars and Jupiter lie, how few and small they are in total, how Jupiter's resonances shape their orbits and why their material never gathered into a planet.
prerequisites: [planetary-science/solar-system-overview/architecture-of-the-solar-system]
tags: [planetary-science, small-bodies, asteroids, celestial-mechanics]
aliases: [fascia principale degli asteroidi, cintura degli asteroidi]
references:
  - title: "Asteroids"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59866/index.cnxml
    license: CC-BY-4.0
    note: Checked the table of largest asteroids, the belt as periods of 3.3 to 6 years, spacing of millions of km, the size distribution, families, C and S reflectivities and Ida's density.
  - title: "Formation of the Solar System"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59873/index.cnxml
    license: CC-BY-4.0
    note: Checked that the belt is one of two regions of stable orbits where planetesimals survived and that Jupiter and Saturn control the distribution of asteroids.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Between the orbits of Mars and Jupiter, the Sun is circled by a broad, thin swarm of rocky and carbon-rich bodies: the main asteroid belt. Popular pictures show it as a crowded field of tumbling boulders, but the real belt is almost empty. Its members are separated, on average, by millions of kilometres, and all of them together would make a body far smaller than the Moon. The belt matters because it is a sample of the planetesimals from which the inner planets were built, preserved in a region where Jupiter's gravity prevented them from finishing the job. Its edges, its gaps and its total mass all carry the mark of that neighbour.

## Where the belt lies

The belt is most simply defined by orbital period: it contains the asteroids whose periods lie between about $3.3$ and $6$ years. More than three quarters of known asteroids are found there, and more than a million asteroids now have well-determined orbits. All of them revolve in the same direction as the planets, and most orbits lie close to the plane of the planets, though inclinations and eccentricities are larger on average than those of the planets.

Kepler's third law turns the period limits into distances. For a body orbiting the Sun, the period $T$ in years and the semimajor axis $a$ in astronomical units obey $T^2 = a^3$, so $a = T^{2/3}$. A period of $3.3$ years gives $a = 2.22\unit{au}$ and a period of $6$ years gives $3.30\unit{au}$. The largest asteroid, Ceres, at $2.77\unit{au}$, sits near the middle.

## Jupiter's resonances shape the edges

Jupiter, with a period of $11.9$ years, is by far the dominant perturber. An asteroid whose period is a simple fraction of Jupiter's, say one third, meets Jupiter at the same points of its orbit again and again. The small tugs at each meeting then add up instead of averaging out, and over millions of years they pump up the asteroid's eccentricity until its orbit crosses that of Mars or the Earth, or it falls into the Sun. Such resonances are therefore emptied, leaving gaps in the distribution of semimajor axes.

A resonance in which the asteroid makes $p$ orbits while Jupiter makes $q$ has period $T = (q/p)\,T_J$, and so

$$
a = \left(\frac{q}{p}\,T_J\right)^{2/3}.
$$

With $T_J = 11.9$ years this places the 4:1 resonance at $2.07\unit{au}$, the 3:1 at $2.51\unit{au}$, the 5:2 at $2.83\unit{au}$ and the 2:1 at $3.28\unit{au}$. The outer limit of the belt coincides closely with the 2:1 resonance, and the inner limit lies a little outside the 4:1: the belt is, in effect, the zone that Jupiter's strongest resonances have left alone. The individual gaps inside it are the subject of *Kirkwood gaps and asteroid families*.

![The semimajor axis from 1.8 to 3.8 au. A shaded band from 2.22 to 3.30 au marks orbital periods of 3.3 to 6 years. Dashed marks show Jupiter's 4:1 resonance at 2.07 au, 3:1 at 2.51 au, 5:2 at 2.83 au and 2:1 at 3.28 au, the 2:1 lying at the belt's outer edge and the 4:1 just inside its inner edge. Circles, sized in proportion to diameter, show eight of the largest asteroids at their semimajor axes, Ceres the largest at 2.77 au.](../../../figures/planetary-science/small-bodies/main-belt-structure.svg)

## How the mass is distributed

The number of asteroids rises steeply as size falls: there are about a hundred times more bodies $10\unit{km}$ across than $100\unit{km}$ across. Write this as a cumulative distribution $N(>D) \propto D^{-2}$, since a factor of ten in diameter gives a factor of $10^2$ in number. The number in a small range of diameters is then $\dd N \propto D^{-3}\,\dd D$, and each body has mass proportional to $D^3$. The mass in that range is

$$
\dd M \propto D^3 \cdot D^{-3}\,\dd D = \dd D,
$$

so the mass in all bodies smaller than some diameter grows only in proportion to that diameter. The total is dominated by the largest bodies, not by the countless small ones. Counting all the small asteroids you like barely changes the total, which is why the belt's mass can be estimated from its few largest members. The real distribution is not a single power law at all sizes, but the conclusion holds over the range where it applies.

## A worked example: weighing the belt

Take the thirteen largest asteroids listed in the OpenStax table, with diameters $940$, $540$, $510$, $410$, $310$, $310$, $280$, $280$, $275$, $265$, $265$, $260$ and $250\unit{km}$. Measured densities vary. Ida's, found from the orbit of its small moon, is about $2500\unit{kg/m^3}$; use that value for all of them as an illustrative round figure. The mass of a sphere is $\tfrac{\pi}{6}D^3\rho$, so Ceres alone is $\tfrac{\pi}{6}(9.4\times10^5\unit m)^3 \times 2500 \approx 1.1\times10^{21}\unit{kg}$, and the thirteen together come to about $1.8\times10^{21}\unit{kg}$, with Ceres holding $60\%$ of it. Since the largest bodies dominate, the whole belt is unlikely to exceed this by more than a modest factor. Compared with the Earth's mass of $5.97\times10^{24}\unit{kg}$, this is about $3\times10^{-4}$ Earth masses. The belt is therefore not the debris of a lost planet: a few ten-thousandths of an Earth mass is a tiny fraction of the mass of any planet.

## Why no planet formed

The material of the belt did start to grow, as the large asteroids show, but it was prevented from finishing. Accretion needs collisions gentle enough that the fragments stay bound. A body of radius $R$ and density $\rho$ has escape speed $v_\text{esc} = R\sqrt{8\pi G\rho/3}$; for $R = 250\unit{km}$ and $\rho = 2500\unit{kg/m^3}$ that is about $0.30\unit{km/s}$. The orbital speed at $2.77\unit{au}$ is $2\pi a/T \approx 17.9\unit{km/s}$. Random velocities between neighbouring orbits are roughly the orbital speed times the typical eccentricity; with an illustrative eccentricity of $0.1$, about $1.8\unit{km/s}$, six times the escape speed. At such speeds collisions shatter bodies rather than merge them. Jupiter's resonances, and probably the early migration of Jupiter and Saturn, raised the eccentricities and removed most of the original mass, leaving the stirred, depleted remnant seen today. Collisions since then have broken parents into the *families* of asteroids that share similar orbits and compositions.

## Checks and misconceptions

A dimensional check on the escape speed: $G\rho$ has units of $\mathrm{s^{-2}}$, so $R\sqrt{G\rho}$ is in metres per second. As a limiting case, if the eccentricities were zero, neighbouring bodies would approach each other only slowly and gentle accretion could have continued, which is what happened in the calmer regions where the terrestrial planets grew.

Spacecraft have crossed the belt many times with negligible risk of collision, because the typical spacing even between kilometre-sized bodies is several million kilometres. The belt is not uniform in composition: dark, carbon-rich C-type asteroids reflecting only 3 to 4% of sunlight dominate the outer belt, while the brighter S-type asteroids, reflecting around 15%, form the second most populous group, a pattern followed on the page on *asteroid spectral types and composition*. Nor are all asteroids in the belt: Trojans share Jupiter's orbit and near-Earth asteroids cross the Earth's.

## Connections

This page fills in one region of the [architecture of the solar system](../solar-system-overview/architecture-of-the-solar-system.md). Later pages take each strand further: *Kirkwood gaps and asteroid families* for the resonances and collisional families, *Ceres* for the largest member, *rubble piles, rotation and binary asteroids* for the bodies themselves, and *Yarkovsky and YORP effects* for how small asteroids drift into resonances and are delivered to near-Earth space.
