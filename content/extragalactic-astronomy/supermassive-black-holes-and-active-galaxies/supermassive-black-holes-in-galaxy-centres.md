---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/supermassive-black-holes-in-galaxy-centres
title: Supermassive black holes in galaxy centres
summary: The dynamical evidence that most massive galaxies, quiet ones included, hold a central black hole of millions to billions of solar masses, and why no cluster of stars or remnants can take its place.
prerequisites: [astrophysics/compact-objects/astrophysical-black-holes, astrophysics/galaxies/galactic-dynamics]
tags: [astrophysics, extragalactic-astronomy, black-holes, galactic-nuclei, stellar-dynamics]
aliases: [buco nero supermassiccio, buchi neri supermassicci]
references:
  - title: "Astronomy 2e, section 27.2: Supermassive black holes, what quasars really are"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59965/index.cnxml
    license: CC-BY-4.0
    note: Checked the M87 gas disk at about 550 km/s, at least 3.5 billion suns, the 2019 Event Horizon Telescope image, and the statement that most or all ellipticals and bulged spirals host black holes.
  - title: "Astronomy 2e, section 25.4: The center of the Galaxy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59951/index.cnxml
    license: CC-BY-4.0
    note: Checked 4.6 million solar masses, the 0.3 AU size limit of Sagittarius A*, and the collapse time of any alternative dark cluster.
  - title: "Astronomy 2e, section 27.3: Quasars as probes of evolution in the universe"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59966/index.cnxml
    license: CC-BY-4.0
    note: Checked the ratio of about 1/200 between black hole mass and bulge mass.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Look at the centre of a large galaxy and you usually see nothing remarkable: a concentration of old stars, perhaps some gas. Yet the stars and gas there move faster than the visible mass can explain, and the faster the closer they are to the middle. Something with millions to billions of times the mass of the Sun, and no light of its own, sits in a region far smaller than a star cluster. The only object known that can be that massive, that small and that dark is a black hole. This page sets out the evidence, which is dynamical: it comes from weighing the centre with orbits, not from seeing the hole.

## What is being claimed

A **supermassive black hole** is a black hole of about a million to several billion solar masses. The claim is threefold. First, in the nearby galaxies where the centre can be resolved, a compact dark mass is present. Second, its size is limited so tightly that, at least in the best cases, nothing but a black hole fits. Third, such objects are found in essentially every galaxy with a massive bulge, whether or not the nucleus is active today. The black holes in [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md) and in quasars are the same objects caught while they are being fed.

## The signature in the orbits

For a mass distribution that is roughly spherical, a body on a circular orbit of radius $r$ has speed $v$ given by

$$
v^2 = \frac{G\,M(<r)}{r},
$$

where $G$ is the gravitational constant and $M(<r)$ the mass inside $r$, a consequence of the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md). Two limits matter. If the centre is a core of stars of nearly constant density $\rho_0$, then $M(<r) = \tfrac43\pi\rho_0 r^3$ and $v = r\sqrt{4\pi G\rho_0/3}$: the speed *falls to zero* towards the centre, in proportion to $r$. If instead a point mass $M_\bullet$ dominates, $M(<r)\to M_\bullet$ and $v = \sqrt{GM_\bullet/r}$: the speed *rises* as $r^{-1/2}$. A black hole therefore shows itself as speeds that climb towards the centre where starlight says they should drop.

Stars in a bulge are not on circular orbits; they have random velocities with a dispersion $\sigma$. The same reasoning applies through the virial balance used in [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md): the dispersion measured in a small aperture around the centre rises steeply if a point mass is present. The black hole controls the motions only within its **sphere of influence**, the radius where the speed it would impose, $\sqrt{GM_\bullet/r}$, equals the typical stellar speed $\sigma$:

$$
r_\text{h} = \frac{G M_\bullet}{\sigma^2}.
$$

Dimensions: $\mathrm{(m^3\,kg^{-1}\,s^{-2})\,kg/(m/s)^2 = m}$. Outside $r_\text{h}$ the stars feel mainly each other, and the hole is lost in the noise.

![Circular speed against radius, on logarithmic axes, for an illustrative bulge of twenty billion solar masses with and without a central black hole of one hundred million solar masses. Without the hole the speed falls towards the centre in proportion to radius; with it the speed turns up inside about fifty parsecs and keeps rising as the inverse square root of radius.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/central-velocity-signature.svg)

## How the central mass is measured

Three kinds of tracer are used, and they agree where they overlap. Details of each method belong to the page on *measuring supermassive black hole masses*; here the point is what each contributes to the case.

**Individual stars.** In the Milky Way, infrared imaging with adaptive optics follows single stars around the radio source Sagittarius A\*. Their orbits are Keplerian ellipses about one point, which is exactly the point-mass limit above, and [Kepler's third law](../../mechanics/gravitation-and-central-forces/keplers-laws.md) gives about $4.6\times10^6$ solar masses, as worked out on the [astrophysical black holes](../../astrophysics/compact-objects/astrophysical-black-holes.md) page.

**Gas disks.** Some galaxies have a small disk of ionised gas around the nucleus. Spectra taken on opposite sides show one side approaching and the other receding. In the giant elliptical M87 the rotation speed is about $550\unit{km/s}$ close to the centre, and modelling gives a central mass of at least $3.5\times10^9$ solar masses.

**Integrated starlight.** In most galaxies single stars cannot be resolved, but the spectrum of the summed starlight in each small region gives the mean velocity and the dispersion. Models of the stellar orbits then find the mass profile, and whether a central dark mass is needed beyond the stars. This is the method that extends the census well beyond the few galaxies with resolved stars or gas disks.

## A worked example: how dense is Sagittarius A\*?

Radio interferometry limits the diameter of Sagittarius A\* to about $0.3\unit{AU}$, and the stellar orbits put $M = 4.6\times10^6$ solar masses inside. With $1\unit{AU} = 1.496\times10^{11}\unit m$ and the solar mass $1.989\times10^{30}\unit{kg}$, the radius is $r = 0.15\unit{AU} = 2.24\times10^{10}\unit m$ and the mass is $9.15\times10^{36}\unit{kg}$. The mean density is

$$
\bar\rho = \frac{M}{\tfrac43\pi r^3} = \frac{9.15\times10^{36}}{4.19\times(2.24\times10^{10})^3}\unit{kg/m^3} \approx 1.9\times10^5\unit{kg/m^3}.
$$

That is about 200 times the density of water, which sounds modest until it is expressed per volume of a star cluster: $0.15\unit{AU}$ is $7.3\times10^{-7}\unit{pc}$, so the density is about $3\times10^{24}$ solar masses per cubic parsec. The Schwarzschild radius is

$$
r_\text{s} = \frac{2GM}{c^2} = \frac{2\times6.674\times10^{-11}\times9.15\times10^{36}}{(2.998\times10^8)^2}\unit{m} = 1.36\times10^{10}\unit m = 0.091\unit{AU},
$$

about 20 times the radius of the Sun. The size limit is only $1.65$ Schwarzschild radii. No star, and no cluster of stars, fits in so small a volume with so much mass.

**Can we resolve the effect elsewhere?** For $M_\bullet = 10^8$ solar masses and $\sigma = 200\unit{km/s}$, $r_\text{h}\approx 11\unit{pc}$. At the distance of M87, taken as $16.8\unit{Mpc}$ as on the black holes page, this subtends $11/(1.68\times10^7) = 6.5\times10^{-7}\unit{rad}$, or $0.13$ arcseconds. The diffraction limit of a $2.4\unit{m}$ space telescope at $500\unit{nm}$ is $1.22\lambda/D = 2.5\times10^{-7}\unit{rad} = 0.05$ arcseconds. The sphere of influence is resolved, but only by a factor of about three, which is why reliable masses come mostly from galaxies within a few tens of megaparsecs, or from the largest black holes.

## Why not a dark cluster?

A sceptic can propose instead a dense cluster of faint stars, neutron stars or stellar black holes. Such a cluster cannot be as dense as the limits above and also be long-lived. Its members would collide and merge, or the cluster would evolve dynamically and collapse, on timescales that shrink as the density grows. For the Galactic Centre the calculated survival time of any such cluster is about $10^5$ years, a tiny fraction of the age of the Galaxy, so we would be extraordinarily lucky to catch one. In M87 and other distant galaxies the size limits from gas and stars are looser, and the dark-cluster alternative is excluded less firmly on dynamics alone. The image of a dark shadow surrounded by a ring of emission, made by the Event Horizon Telescope for M87 in 2019, removes most of the remaining room there.

## How common are they?

The census of nearby galaxies shows that most, and probably all, elliptical galaxies and spirals with bulges contain a central black hole. Their masses scale with the host: the black hole is typically about $1/200$ of the mass of the surrounding bulge, a relation treated on its own page as *the black hole mass and bulge relations*. A separate argument points the same way. Quasars were common billions of years ago, and their radiation came from gas that fell into black holes; those black holes cannot have vanished, so present-day galaxies, most of them quiet, must contain them.

The census has gaps. Galaxies without bulges and dwarf galaxies have smaller black holes, if any, with spheres of influence too small to resolve, so "every massive galaxy" is well supported while "every galaxy" is not established.

## Common misconceptions

A supermassive black hole does not dominate the mass of its galaxy: at a two-hundredth of the bulge, and less of the whole galaxy with its dark halo, it controls only the innermost parsecs to tens of parsecs. It does not suck in the galaxy: outside $r_\text{h}$ orbits are governed by the stars and dark matter. Nor is it necessarily bright. The Milky Way's black hole is very faint because little gas reaches it; activity depends on the fuel supply, not on the presence of the hole. Finally, the evidence is not a picture of the hole itself but a measurement of mass in a volume.

## Connections

This page combines orbits from [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md) with the compact objects of [astrophysical black holes](../../astrophysics/compact-objects/astrophysical-black-holes.md). Its active counterparts are the [quasars](quasars.md) and other [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md). Later pages cover *Sagittarius A\** in detail, the methods of *measuring supermassive black hole masses*, the scaling with the host, and *AGN feedback*, while *galaxy mergers* raise the question of what happens when two such holes meet.
