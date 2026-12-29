---
id: planetary-science/planetary-interiors/bulk-density-and-planetary-composition
title: Bulk density and planetary composition
summary: How a planet's mass and radius give its mean density, and how that one number limits the mix of iron, rock, ice and gas inside it, with the effect of self-compression.
prerequisites: [planetary-science/solar-system-overview/architecture-of-the-solar-system]
tags: [planetary-science, planetary-interiors, density, composition]
aliases: [densità media dei pianeti, composizione dei pianeti]
references:
  - title: "Overview of Our Planetary System (Astronomy 2e)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59816/index.cnxml
    license: CC-BY-4.0
    note: Took the masses, diameters and tabulated densities (Jupiter 1.3, Saturn 0.7, Uranus 1.3, Neptune 1.6) of the planets and the worked density of Mimas.
  - title: "The Global Perspective (Astronomy 2e, 8.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59825/index.cnxml
    license: CC-BY-4.0
    note: Checked Earth's mean density of 5.5, surface rock near 3 g/cm3 and mantle density rising from 3.5 to over 5 g/cm3 from compression.
  - title: "Composition and Structure of Planets (Astronomy 2e, 7.2)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59819/index.cnxml
    license: CC-BY-4.0
    note: Checked that Earth, Venus and Mars are about one third iron alloys and two thirds silicates by mass.
  - title: "Measurements (Chemistry 2e)"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68674/index.cnxml
    license: CC-BY-4.0
    note: Checked the room-pressure densities of iron (7.9 g/cm3) and ice (0.92 g/cm3).
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

We cannot drill into a planet, but we can weigh it and measure its size. Dividing one by the other gives the mean, or bulk, density, and that single number already sorts the planets into families. A body denser than any common rock must contain metal; a body barely denser than water must be mostly ice, or mostly hydrogen and helium squeezed by its own gravity. Bulk density does not tell us how the material is arranged inside, only how much of each ingredient there could be, so it is the first and coarsest constraint on a planet's composition, which other measurements then sharpen.

## Mass, radius and mean density

The mean density of a body of mass $M$ and mean radius $R$ is

$$
\bar\rho = \frac{M}{\tfrac{4}{3}\pi R^3},
$$

in $\mathrm{kg/m^3}$; planetary scientists often quote it in $\mathrm{g/cm^3}$, where water is 1 and $1\unit{g/cm^3} = 1000\unit{kg/m^3}$. Treating the planet as a sphere is good to a few per cent even for the flattened giants, provided $R$ is the mean radius and not the equatorial one; for Saturn the equatorial radius would underestimate the density by about a tenth. Their shapes are discussed on the page on the [hydrostatic shape of rotating planets](hydrostatic-shape-of-rotating-planets.md).

The mass comes from gravity. A moon or a spacecraft at distance $a$ that orbits with period $P$ obeys Kepler's third law in Newton's form, $GM = 4\pi^2 a^3/P^2$, so timing an orbit gives $GM$ directly; the gravitational constant $G$ is the least precisely known factor. Planets without moons, Mercury and Venus, were weighed through their pull on other planets and, more recently, on passing spacecraft. The radius comes from the angular size at a known distance, from stellar occultations or from spacecraft imaging and radar.

## Why density points to composition

A planet is a mixture of a few families of material whose densities at room pressure differ widely: water ice about $0.92\unit{g/cm^3}$, crustal silicate rock about $3\unit{g/cm^3}$, iron $7.9\unit{g/cm^3}$, and hydrogen and helium far less than any of them unless compressed. If a body is made of two components with densities $\rho_1$ and $\rho_2$, and $x$ is the mass fraction of component 1, the volumes simply add:

$$
\frac{M}{\bar\rho} = \frac{xM}{\rho_1} + \frac{(1-x)M}{\rho_2}
\quad\Longrightarrow\quad
\frac{1}{\bar\rho} = \frac{x}{\rho_1} + \frac{1-x}{\rho_2}.
$$

Solving for $x$,

$$
x = \frac{1/\bar\rho - 1/\rho_2}{1/\rho_1 - 1/\rho_2}.
$$

The mean density is therefore a harmonic average weighted by mass, not an arithmetic one. With two components the measurement fixes the mixture; with three or more it fixes only a line or a surface of allowed mixtures, which is why bulk density alone cannot settle a composition. It also says nothing about layering: a uniform blend and an iron core under a rock mantle with the same proportions have the same mean density. Whether the iron has sunk to the centre is a separate question, answered by the *moment of inertia factor* and by gravity-field measurements.

![Mean density of each planet as tabulated by OpenStax, labelled in grams per cubic centimetre; dashed lines mark ice, crustal rock and iron at room pressure. The terrestrial planets all lie between rock and iron, the giants between 0.7 and 1.6, close to the density of water ice.](../../../figures/planetary-science/planetary-interiors/planet-bulk-densities.svg)

## The solar system by density

The tabulated mean densities put the four inner planets between about $3.9$ and $5.5\unit{g/cm^3}$: Mercury 5.4, Venus 5.2, Earth 5.5 and Mars 3.9. All lie between rock and iron, so all must contain metal as well as silicate. The giants are very different: Jupiter 1.3, Saturn 0.7, Uranus 1.3 and Neptune 1.6. Saturn's mean density is lower than that of liquid water. No mixture of rock and ice can be that light, so most of Saturn's mass must be hydrogen and helium; Jupiter, with a similar composition but over three times the mass, is compressed to nearly twice Saturn's density. Uranus and Neptune are smaller yet denser than Saturn, which requires a larger share of heavier material, ices and rock, beneath their hydrogen envelopes. Small icy moons fall near $1$ to $2\unit{g/cm^3}$.

## Worked example: iron in Mercury, rock in Mimas

Mercury has $M = 3.3\times10^{23}\unit{kg}$ and diameter $4878\unit{km}$, so $R = 2.439\times10^{6}\unit{m}$. Its volume is $\tfrac43\pi R^3 = 6.08\times10^{19}\unit{m^3}$ and its mean density $3.3\times10^{23}/6.08\times10^{19} = 5.43\times10^{3}\unit{kg/m^3}$.

Model it as iron ($\rho_1 = 7900\unit{kg/m^3}$) plus rock ($\rho_2 = 3000\unit{kg/m^3}$) and take $\bar\rho = 5400\unit{kg/m^3}$:

$$
x = \frac{1/5400 - 1/3000}{1/7900 - 1/3000} = \frac{-1.481\times10^{-4}}{-2.068\times10^{-4}} = 0.72 .
$$

Iron would be about 72 per cent of Mercury's mass. By volume it is $x\bar\rho/\rho_1 = 0.72\times5400/7900 = 0.49$, about half. Compare the OpenStax statement that Earth, Venus and Mars are roughly one third iron alloys by mass: Mercury is anomalously metal-rich. The two densities chosen for the components are room-pressure values; this is a deliberate simplification discussed below.

Saturn's moon Mimas, with a mass of about $4\times10^{19}\unit{kg}$ and a radius of $200\unit{km}$, has a volume of $3.3\times10^{16}\unit{m^3}$ and a density of $1.2\times10^{3}\unit{kg/m^3}$. As ice ($920\unit{kg/m^3}$) plus rock ($3000$), the formula gives a rock mass fraction $x = (1/1200 - 1/920)/(1/3000 - 1/920) = 0.34$: a body mostly of ice with about a third rock.

## Checks and limiting cases

The mixing formula behaves as it should at the ends. If $\bar\rho = \rho_1$ it returns $x = 1$, and if $\bar\rho = \rho_2$ it returns $x = 0$. A measured density outside the range $[\rho_2, \rho_1]$ gives $x$ outside $[0, 1]$, which is a sign that the chosen ingredients cannot explain the body: Saturn, run through an ice and rock model, gives a negative rock fraction, the arithmetic telling us that a lighter component is needed. Dimensionally, $x$ is a ratio of inverse densities and so is a pure number.

## Self-compression and other misconceptions

The commonest mistake is to compare raw bulk densities as if they reflected composition directly. Large planets compress their interiors: the OpenStax account of Earth's mantle has its density rising from about $3.5$ to more than $5\unit{g/cm^3}$ with depth purely from the weight above. Earth's mean density of $5.5\unit{g/cm^3}$ exceeds Mercury's, yet Mercury holds a larger fraction of iron; corrected to zero pressure, Earth's material is lighter than Mercury's. Planetary scientists therefore compare *uncompressed densities*, computed from models of how each material compresses. The same effect makes the giant planets denser than their hydrogen would be at the surface, and makes the room-pressure numbers in the worked example only a first estimate, better for small Mercury than for Earth.

A second mistake is to read a low density as "made of gas". Hydrogen in Jupiter and Saturn is mostly a dense fluid, not a gas, and their low mean density reflects light atoms rather than a tenuous state. A third is to think density reveals structure: it constrains proportions, not where the iron sits. Finally, porosity matters for small bodies. A rubble-pile asteroid full of voids can have a bulk density well below that of its grains, so a low value there need not mean ice.

## Where this leads

This page builds on the inventory of masses and sizes in [the architecture of the solar system](../solar-system-overview/architecture-of-the-solar-system.md). The arrangement of the materials, which bulk density leaves open, is the subject of *planetary differentiation and core formation* and of *the moment of inertia factor as a probe of interiors*, while the flattening of a spinning planet and its *gravity field and J2 coefficient* give further, independent constraints. For the giants, the high-pressure behaviour of hydrogen that the density hints at is treated in *interiors of giant planets*.
