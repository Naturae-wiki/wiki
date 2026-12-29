---
id: planetary-science/solar-system-overview/classification-of-solar-system-bodies
title: Planets, dwarf planets and small bodies
summary: How solar system bodies are sorted into planets, dwarf planets, satellites and small bodies, the 2006 IAU definition, and the physics of the two tests behind it, a rounded shape and a cleared orbit.
prerequisites: [planetary-science/solar-system-overview/architecture-of-the-solar-system]
tags: [planetary-science, solar-system, classification, dwarf-planets]
aliases: [pianeti nani, corpi minori del sistema solare, definizione di pianeta]
references:
  - title: "IAU definition of planet"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/IAU_definition_of_planet
    license: CC-BY-SA-4.0
    note: Checked the wording of Resolution 5A and 6A, the date of 24 August 2006, the vote count, the size thresholds for roundness and the objections about Mercury and orbit clearing.
  - title: "Physical and Orbital Data for the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Masses, diameters, densities and semi-major axes of the planets and of Ceres, Pluto, Haumea, Makemake and Eris used in the example and the figure.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Sorting the bodies that orbit the Sun into classes looks like bookkeeping, but behind the labels sit two physical questions. Is a body massive enough that its own gravity has pulled it into a rounded shape? And is it massive enough to dominate the region of its orbit, so that it has scattered or swept up the smaller bodies that once shared that zone? A body that passes both tests is a planet; one that passes only the first is a dwarf planet; one that passes neither is a small body. The interesting part is that both tests are thresholds on mass, but very different ones: roundness needs a few times $10^{20}\unit{kg}$, while dominance depends steeply on distance from the Sun, and the solar system turns out to have a wide gap between the bodies that dominate and those that do not.

## The categories and the 2006 definition

The [architecture of the solar system](architecture-of-the-solar-system.md) contains bodies spanning more than twenty orders of magnitude in mass. Until 2006 there was no formal definition of a planet, and the word had been stretched before: Ceres was hailed as a planet after its discovery in 1801, then reclassified as an asteroid once many similar bodies turned up between Mars and Jupiter. The discovery from the 1990s onwards of Kuiper belt objects comparable to Pluto, and of Eris, which in 2006 seemed slightly larger, forced the question again.

On 24 August 2006 the General Assembly of the International Astronomical Union in Prague adopted Resolution 5A. In it a **planet** is a celestial body that (a) orbits the Sun, (b) has enough mass for its self-gravity to overcome rigid-body forces, so that it takes a hydrostatic equilibrium (nearly round) shape, and (c) has cleared the neighbourhood around its orbit. A **dwarf planet** meets (a) and (b), has not cleared its neighbourhood and is not a satellite. Everything else orbiting the Sun, apart from satellites, is a **small solar system body**: most asteroids, comets and trans-Neptunian objects. Resolution 6A named Pluto a dwarf planet and the prototype of the trans-Neptunian dwarf planets, later called plutoids. The definition leaves eight planets; the dwarf planets recognised by the IAU are Ceres, Pluto, Haumea, Makemake and Eris, with many more candidates in the outer solar system.

Satellites are classified by what they orbit, not by their size: Ganymede and Callisto are about as large as Mercury, and the Moon is larger than Pluto, yet all three are moons. The definition is also restricted to the Sun; bodies around other stars are classified by separate working definitions.

## Why large bodies are round

A small body keeps whatever shape its formation and collisions gave it, because the rock or ice is strong enough to support the weight of its own bumps. As a body grows, the pressure inside rises until the material yields and flows, and the body relaxes towards the shape of a fluid in equilibrium: a sphere if it does not spin, a slightly flattened spheroid if it does.

The pressure scale is easy to estimate. For a sphere of uniform density $\rho$ and radius $R$, the mass inside radius $r$ is $m(r) = \tfrac43\pi\rho r^3$, so the gravitational acceleration is $g(r) = Gm/r^2 = \tfrac43\pi G\rho r$. Hydrostatic equilibrium, $\dd P/\dd r = -\rho g$, then gives

$$
\frac{\dd P}{\dd r} = -\frac43\pi G\rho^2 r
\quad\Rightarrow\quad
P(r) = \frac23\pi G\rho^2\left(R^2-r^2\right),
$$

using $P(R)=0$ at the surface. The central pressure is

$$
P_\text c = \frac23\pi G\rho^2R^2 .
$$

Check the units: $\mathrm{N\,m^2\,kg^{-2}}\times\mathrm{kg^2\,m^{-6}}\times\mathrm{m^2} = \mathrm{N\,m^{-2}}$, a pressure. A body becomes round roughly when $P_\text c$ exceeds the stress its material can sustain over geological time, $\sigma$, which gives a critical radius

$$
R_\text{crit}\approx\sqrt{\frac{3\sigma}{2\pi G\rho^2}} .
$$

The threshold grows with the strength and falls with the density. That is why icy bodies, which are weaker and creep more readily, can become round at a few hundred kilometres across, while rocky bodies need more. A draft IAU resolution put the typical requirement at about $5\times10^{20}\unit{kg}$ or $800\unit{km}$ in diameter for rock, and estimates for cold icy bodies run from about $200$ to $400\unit{km}$. Because strength depends on temperature and on history, there is no single line: Mercury, now cold and rigid, is not quite in hydrostatic equilibrium today, but is a planet by explicit inclusion.

## What clearing the neighbourhood means

The third criterion is dynamical. A massive body perturbs every small body whose orbit brings it nearby. Over many encounters, those small bodies are either accreted, flung onto very different orbits, or locked into protected resonances (Jupiter's Trojans, Neptune's Plutinos) where the large body controls them. A body has cleared its neighbourhood when it is gravitationally dominant in this sense, not when its orbit is literally empty: Earth shares its region with many near-Earth asteroids, and Jupiter with a large swarm of Trojans.

A rough measure follows from counting encounters. A small body passing a mass $M$ at relative speed $u$ is strongly deflected if it comes within a distance of order $GM/u^2$, so the cross-section for a strong scattering scales as $M^2$. The number of chances for such an encounter in a given time scales with the number of orbits completed, that is, inversely with the orbital period $P\propto a^{3/2}$ by Kepler's third law. If the encounter speeds are treated as similar, the ability to clear a zone in a given time scales as

$$
\Lambda\propto\frac{M^2}{a^{3/2}} .
$$

Parameters of this form have been proposed as dynamical criteria for planethood; here it is used only as a scaling, without a numerical prefactor, so only ratios between bodies mean anything. Lines of constant $\Lambda$ are lines $M\propto a^{3/4}$ on a logarithmic plot.

![Mass against semi-major axis for the eight planets (filled circles) and five dwarf planets (open squares), both on logarithmic scales; dashed lines join points of equal clearing parameter, mass squared over orbital period, and the dwarf planets lie more than five orders of magnitude in that parameter below every planet.](../../../figures/planetary-science/solar-system-overview/planet-clearing-parameter.svg)

## A worked comparison: Earth, Neptune, Pluto and Ceres

Take the masses and semi-major axes in Earth units: Earth $M=1$, $a=1\unit{AU}$; Neptune $M=17.2$, $a=30.06\unit{AU}$; Pluto $M=0.0024$, $a=39.5\unit{AU}$; Ceres $M=0.0002$, $a=2.77\unit{AU}$. Relative to Earth, the clearing parameter is $M^2/a^{3/2}$:

$$
\Lambda_\text{Nep} = \frac{17.2^2}{30.06^{1.5}} = \frac{296}{164.8} = 1.80,
\qquad
\Lambda_\text{Plu} = \frac{(0.0024)^2}{39.5^{1.5}} = \frac{5.76\times10^{-6}}{248} = 2.3\times10^{-8},
$$

and $\Lambda_\text{Cer} = (0.0002)^2/2.77^{1.5} = 4\times10^{-8}/4.61 = 8.7\times10^{-9}$. Neptune, despite being thirty times farther out, beats Earth because of its mass. Pluto falls short of Neptune by a factor of about $8\times10^7$, and short of Earth by about $4\times10^7$. Mars, the least dominant planet by this measure, has $\Lambda = 0.11^2/1.52^{1.5} = 6.5\times10^{-3}$, still more than five orders of magnitude above Pluto.

For roundness, Ceres has diameter $950\unit{km}$ and density $2200\unit{kg/m^3}$, so

$$
P_\text c = \tfrac23\pi\,(6.674\times10^{-11})(2200)^2(4.75\times10^5)^2\unit{Pa}\approx1.5\times10^{8}\unit{Pa},
$$

about $150\unit{MPa}$, or some 1500 times atmospheric pressure at Earth's surface. A comparable icy body of $150\unit{km}$ radius and $1000\unit{kg/m^3}$ has a central pressure of only about $3\unit{MPa}$, which makes the wide spread of quoted roundness thresholds plausible: the answer depends on how weak the material is.

## Checks and limiting cases

The scaling behaves sensibly at the extremes. As $M\to0$ the clearing parameter vanishes quadratically, so dust and pebbles never dominate anything. As $a\to\infty$ at fixed mass it also falls, because a distant body completes few orbits in the age of the solar system; a Mars-sized body in the inner Oort cloud would therefore fail criterion (c), an objection raised against the definition, since it makes planethood depend on location. The central-pressure formula, too, has the right limits: $P_\text c\propto R^2$ means a body twice as large has four times the central pressure, so roundness switches on fairly abruptly with size. And the gap seen in the figure is the strongest check that criterion (c) is not arbitrary: among the bodies plotted, the least dominant planet (Mars) and the most dominant dwarf planet (Pluto) differ by a factor of about $3\times10^5$ in $\Lambda$, so small changes in the prefactor or in the assumed encounter speeds cannot move any body across the line.

## Common misconceptions

"Cleared" does not mean "empty". The criterion is about dominance, so Trojans and near-Earth asteroids do not disqualify Jupiter or Earth. Nor is roundness alone enough for planethood: several moons are round, and so are the dwarf planets. A dwarf planet is not a kind of planet in the IAU scheme; an amendment that would have made "planet" an umbrella term covering both was voted down. Pluto did not shrink or change in 2006; only its category did, after new discoveries showed it belongs to a large population. Finally, size is a poor guide to category: Ganymede and Callisto rival Mercury in size but are satellites, and Mercury's slight departure from equilibrium did not cost it its status.

## Where this leads

This page uses the inventory of the [architecture of the solar system](architecture-of-the-solar-system.md). Why the small bodies sit where they do, rocky asteroids inside and icy objects outside, is the subject of *the snow line and the composition gradient of the solar system*, and how the Kuiper belt got its structure is part of *giant planet migration and the Nice model*. Tidal limits on what can orbit a planet appear in the [Roche limit](../magnetospheres-and-tides/roche-limit.md).
