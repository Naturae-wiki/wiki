---
id: planetary-science/small-bodies/dwarf-planets
title: Dwarf planets
summary: The bodies massive enough to pull themselves round but not to clear their orbits, Ceres, Pluto, Eris, Haumea and Makemake, with how their masses, sizes, densities and shapes are measured and what those numbers reveal.
prerequisites: [planetary-science/solar-system-overview/classification-of-solar-system-bodies, planetary-science/small-bodies/kuiper-belt]
tags: [planetary-science, small-bodies, dwarf-planets, trans-neptunian-objects]
aliases: [pianeti nani, pianeta nano]
references:
  - title: "Physical and Orbital Data for the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Took diameters, masses, densities, rotation periods, semimajor axes, periods, eccentricities and inclinations of Ceres, Haumea, Makemake and Eris.
  - title: "Selected Moons of the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59999/index.cnxml
    license: CC-BY-4.0
    note: Took the orbits of Dysnomia (38,000 km, 16 d) and Charon (19,700 km, 6.39 d) and the Moon's diameter.
  - title: "Pluto and Charon"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59864/index.cnxml
    license: CC-BY-4.0
    note: Checked Pluto's diameter of 2370 km from New Horizons, density 1.9 g/cm3, and that its mass was measured only after Charon was found.
  - title: "The Origin and Fate of Comets and Related Objects"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59869/index.cnxml
    license: CC-BY-4.0
    note: Checked that Eris, Makemake and Haumea are dwarf planets among the trans-Neptunian objects, and their numbers of known moons.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A dwarf planet is a body that orbits the Sun and is massive enough for its own gravity to have pulled it into a nearly round shape, but not massive enough to have swept its orbital zone clear of other bodies. The category sits between the eight planets and the irregular asteroids and comets. Five bodies are currently recognised by the International Astronomical Union: Ceres in the asteroid belt and Pluto, Eris, Haumea and Makemake beyond Neptune. Many more trans-Neptunian objects are probably large enough to qualify, but their shapes have not been measured well enough to decide. This page is about the measured properties of these worlds, and what their sizes, masses, densities and spins tell us.

## The recognised dwarf planets

The [classification page](../solar-system-overview/classification-of-solar-system-bodies.md) explains the two criteria, hydrostatic shape and orbit clearing, and why the boundary falls where it does. In practice the five recognised bodies are a mixed group. Ceres, about $950\unit{km}$ across, is the largest body in the main asteroid belt and orbits at $2.77\unit{au}$ with a period of $4.6$ years. The other four live in the [Kuiper belt and scattered disc](kuiper-belt.md). Pluto, $2370\unit{km}$ across, orbits at a mean $39.5\unit{au}$ in the $3{:}2$ resonance with Neptune that protects it from close encounters. Haumea and Makemake orbit at $43.1$ and $45.8\unit{au}$ in the classical belt. Eris, $2326\unit{km}$ across, follows a highly eccentric ($e = 0.44$) and steeply inclined ($44^\circ$) orbit with semimajor axis $68.0\unit{au}$ and period $561$ years, typical of the scattered disc.

![The five recognised dwarf planets and the Moon drawn to the same scale, with their mean diameters, densities and semimajor axes: Pluto and Eris are similar in size but Eris is denser, and Haumea, drawn with an illustrative axis ratio, is strongly elongated.](../../../figures/planetary-science/small-bodies/dwarf-planets-to-scale.svg)

All five are smaller than the Moon, whose diameter is $3476\unit{km}$. None of them has an orbit that dominates its neighbourhood: Ceres shares its zone with the rest of the asteroid belt, and the trans-Neptunian dwarfs share theirs with thousands of known Kuiper belt objects.

## How masses and sizes are measured

Size and mass are measured separately, and density, the most informative number, needs both.

Sizes come from imaging where spacecraft have visited (Dawn at Ceres, New Horizons at Pluto) and otherwise from stellar occultations, in which the body passes in front of a star and observers at several sites time how long the star disappears. Combined with the known speed of the shadow across the Earth, the chord lengths outline the body's silhouette. Thermal measurements and brightness give rougher estimates, since a body's brightness depends on both its size and its albedo.

Masses come from gravity. Where a dwarf planet has a moon, Kepler's third law gives the mass directly. For a moon of negligible mass on an orbit of semimajor axis $a$ and period $P$,

$$
M = \frac{4\pi^2 a^3}{G P^2}.
$$

This is why Pluto's mass was unknown until Charon was found: the mass of a distant body without a satellite or a spacecraft visit can at best be estimated from its weak pull on other bodies, or guessed from its size and an assumed density. Of the five, only Ceres has no known moon, and its mass is best known from tracking the Dawn spacecraft in orbit around it.

## Worked example: the mass and density of Eris

Eris has one known moon, Dysnomia, with an orbital semimajor axis of $38\,000\unit{km}$ and a period of $16$ days. Converting to SI, $a = 3.8\times10^{7}\unit{m}$ and $P = 16 \times 86\,400 = 1.382\times10^{6}\unit{s}$. Then

$$
M = \frac{4\pi^2\,(3.8\times10^{7})^3}{6.674\times10^{-11}\times(1.382\times10^{6})^2} = \frac{2.17\times10^{24}}{1.27\times10^{2}} \approx 1.7\times10^{22}\unit{kg}.
$$

That agrees with the tabulated mass of $0.0028$ Earth masses, $1.67\times10^{22}\unit{kg}$. With the radius $R = 1163\unit{km}$, the volume is $\tfrac43\pi R^3 = 6.59\times10^{18}\unit{m^3}$ and the density

$$
\rho = \frac{1.7\times10^{22}}{6.59\times10^{18}} \approx 2.6\times10^{3}\unit{kg/m^3}.
$$

The same calculation with Charon's orbit ($19\,700\unit{km}$, $6.39$ days) gives $1.48\times10^{22}\unit{kg}$, but that is the mass of Pluto and Charon together, because Charon is too massive to neglect. Eris is thus slightly smaller than Pluto but more massive, a result that only orbit-based masses could reveal.

## What the densities say

A density between that of water ice, about $1000\unit{kg/m^3}$, and that of rock, about $3000\unit{kg/m^3}$, points to a mixture. For a body made of rock of density $\rho_\text{r}$ and ice of density $\rho_\text{i}$, with rock mass fraction $f$, the volumes add:

$$
\frac{1}{\rho} = \frac{f}{\rho_\text{r}} + \frac{1-f}{\rho_\text{i}}
\quad\Longrightarrow\quad
f = \frac{1/\rho - 1/\rho_\text{i}}{1/\rho_\text{r} - 1/\rho_\text{i}}.
$$

With those round values, Pluto ($1.9\unit{g/cm^3}$) comes out at about $70\,\%$ rock by mass and Eris ($2.5\unit{g/cm^3}$, the tabulated value) at about $90\,\%$. The estimate ignores porosity, which lowers the bulk density, and compression, which raises it, so the fractions are indicative rather than exact. The picture that emerges is of bodies built from the rock-ice mixture typical of material formed beyond the snow line, with differences between them that may reflect collisions that stripped ice from some.

## Shapes and spins: Haumea as a check

A body in hydrostatic equilibrium that spins slowly is close to a sphere, flattened slightly by rotation. Spin it fast enough and the equilibrium shape becomes a triaxial ellipsoid. The scale for "fast" comes from comparing the centripetal acceleration at the equator with surface gravity: for a sphere of density $\rho$, $\omega^2 R = \tfrac43\pi G\rho R$ when the period is

$$
P_\text{crit} = \sqrt{\frac{3\pi}{G\rho}}.
$$

The radius cancels, so the limit depends only on density. For $\rho = 3000\unit{kg/m^3}$ it is $1.9$ hours, and for $2000\unit{kg/m^3}$, $2.3$ hours. Haumea rotates in $0.163$ days, or $3.9$ hours, within a factor of about two of that limit, and it is indeed strongly elongated. Ceres, rotating in about $9$ hours, is close to a slightly flattened sphere. The contrast is a useful check that the equilibrium idea works: the faster spinner is the more distorted one.

## Common misconceptions

A dwarf planet is not a kind of planet in the IAU scheme; it is a separate category, just as a dwarf planet is not simply a large asteroid, since many large asteroids such as Vesta are not round. Being round is also not a sharp size threshold: icy bodies relax into equilibrium shapes at smaller sizes than rocky ones, because ice is weaker. Finally, Pluto was not demoted because it was found to be smaller than thought; it was reclassified once Eris and other similar bodies showed that it belongs to a population rather than standing alone.

## Connections

Individual worlds have their own pages: *Ceres*, *Pluto and Charon*, and *Eris, Haumea, Makemake and other large trans-Neptunian objects*. The density argument is the one developed on the page on [bulk density and planetary composition](../planetary-interiors/bulk-density-and-planetary-composition.md), and whether a dwarf planet has separated into ice mantle and rocky core is the question of *Planetary differentiation and core formation*. The occultation technique used to measure their sizes is described on the page on [stellar occultations](../exploration-methods/stellar-occultations-by-solar-system-bodies.md).
