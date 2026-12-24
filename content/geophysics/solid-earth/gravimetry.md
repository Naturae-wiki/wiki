---
id: geophysics/solid-earth/gravimetry
title: "Gravimetry"
summary: "Measurement of Earth's gravitational field and its anomalies to probe subsurface density."
prerequisites: [geophysics/solid-earth/earths-internal-structure]
tags: [geophysics, solid-earth, gravity, gravity-anomaly, bouguer-anomaly, density]
references:
  - title: "Gravimetry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gravimetry"
    license: "CC-BY-SA-4.0"
    note: "Gal = 1 cm/s2, absolute free-fall gravimeters to about 0.002 mGal, superconducting gravimeters, LaCoste and Romberg 1936, GRACE 2002, GOCE 2009, tides about 1000 nm/s2."
  - title: "Gravity anomaly"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gravity_anomaly"
    license: "CC-BY-SA-4.0"
    note: "Free-air correction 0.3086 mgal/m, Bouguer plate correction 0.0419e-3 rho h, density 2670 kg/m3, normal-gravity constants, Alps about -150 mgal, sign of Bouguer anomaly on oceans and continents."
  - title: "Theoretical gravity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Theoretical_gravity"
    license: "CC-BY-SA-4.0"
    note: "Normal gravity about 9.780 m/s2 at the equator, 9.806 at 45 degrees and 9.832 at the poles."
aliases: [gravimetria, anomalie gravimetriche, anomalia di Bouguer]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Gravity is not quite the same everywhere. Stand above a buried body of dense ore and you weigh very slightly more; stand above a cave, a salt dome or a sedimentary basin and you weigh very slightly less. The differences are tiny, often less than a millionth of $g$, but they can be measured, and they carry information about what lies underground that no other method gives so directly: the distribution of *mass*. **Gravimetry** is the measurement of the gravitational field and the interpretation of its small variations, the **gravity anomalies**, in terms of density below the surface. The mean density of the Earth in [Earth's internal structure](earths-internal-structure.md) is the first and crudest result of gravimetry; this page shows how the same physics, applied with more care, maps the crust under our feet.

## Units and the size of the signal

Gravimetry has its own unit, the gal: $1\unit{Gal} = 1\unit{cm/s^2} = 10^{-2}\unit{m/s^2}$. The practical unit is the milligal, $1\unit{mGal} = 10^{-5}\unit{m/s^2}$, about a millionth of $g$. The sizes involved span many orders of magnitude:

- from the equator to the poles, $g$ grows by about $5200\unit{mGal}$, because of the Earth's rotation and flattening;
- the tides of the Moon and Sun change $g$ at any place by up to about $0.1\unit{mGal}$ ([tides](../../mechanics/gravitation-and-central-forces/tides.md));
- the Bouguer anomaly under the central Alps is about $-150\unit{mGal}$;
- a buried ore body or cavity may give a fraction of a milligal.

The instruments match this range. **Absolute gravimeters** drop a mirror in a vacuum and follow its fall with a laser interferometer, reaching about $0.002\unit{mGal}$. **Relative gravimeters**, such as the spring instrument developed by Lucien LaCoste and Arnold Romberg in 1936, measure only the *difference* in $g$ between sites, by how much a mass on a very sensitive spring moves; they are light enough to carry from station to station. **Superconducting gravimeters**, which levitate a sphere in a magnetic field, record changes of $g$ at one site continuously. From space, the GRACE satellites (launched 2002) mapped changes in the field from the varying distance between two spacecraft, and GOCE (launched 2009) mapped the static field from orbit.

## From measured gravity to an anomaly

A measured value of $g$ mixes many effects, and gravimetry is largely the art of removing the ones we understand. The **normal gravity** of a smooth, rotating reference ellipsoid at latitude $\varphi$ is given by the international gravity formula

$$
g_0(\varphi) = 9.780327\unit{m/s^2}\left(1 + 0.0053024\sin^2\varphi - 0.0000058\sin^2 2\varphi\right),
$$

which gives $9.7803\unit{m/s^2}$ at the equator, $9.8062\unit{m/s^2}$ at $45°$ and $9.8322\unit{m/s^2}$ at the poles. Two further corrections account for the height $h$ of the station above the reference surface.

**Free-air correction.** Outside a spherical Earth of mass $M$, the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) gives $g(r) = GM/r^2$, so

$$
\frac{\dd g}{\dd r} = -\frac{2GM}{r^3} = -\frac{2g}{r} \approx -\frac{2\times9.81\unit{m/s^2}}{6.371\times10^6\unit{m}} = -3.08\times10^{-6}\unit{s^{-2}} = -0.308\unit{mGal/m}.
$$

The value used in practice, $0.3086\unit{mGal/m}$, comes from the same calculation for the ellipsoid. Gravity falls by about $0.3\unit{mGal}$ for every metre one climbs, which is why heights must be known to a few centimetres. The **free-air anomaly** is

$$
\Delta g_\text{FA} = g_\text{obs} - g_0(\varphi) + 0.3086\unit{mGal/m}\times h .
$$

**Bouguer correction.** The free-air correction treats the station as if it were floating in air at height $h$, but on land there is rock between the station and the reference level. Model that rock as an infinite horizontal slab of density $\rho$ and thickness $h$. By [Gauss's law for gravity](../../mechanics/gravitation-and-central-forces/gausss-law-for-gravity.md), a slab produces a uniform field above it: take a box of face area $A$ straddling the slab; by symmetry the field is vertical and equal in size on both faces, so $2gA = 4\pi G\rho h A$, and

$$
g_\text{slab} = 2\pi G\rho h .
$$

With the standard crustal density $\rho = 2670\unit{kg/m^3}$, $2\pi G\rho = 1.12\times10^{-6}\unit{s^{-2}} = 0.112\unit{mGal/m}$. Subtracting it gives the **Bouguer anomaly**,

$$
\Delta g_\text{B} = \Delta g_\text{FA} - 2\pi G\rho h ,
$$

which, after a further terrain correction for nearby hills and valleys, reflects only density differences *below* the reference level.

**Worked example 1: reducing a station.** A station at latitude $45°$ and height $h = 500\unit{m}$ measures $g_\text{obs}$ lower than $g_0(45°)$ by $110\unit{mGal}$. The free-air correction adds $0.3086\times500 = 154.3\unit{mGal}$, giving $\Delta g_\text{FA} = +44.3\unit{mGal}$. The Bouguer correction subtracts $0.112\times500 = 56.0\unit{mGal}$, giving $\Delta g_\text{B} \approx -11.7\unit{mGal}$: once the rock of the hill itself is accounted for, there is a slight *mass deficit* below this station.

## The anomaly of a buried sphere

The simplest body to interpret is a sphere of radius $a$ whose density differs from its surroundings by $\Delta\rho$, with its centre at depth $z$. By the shell theorem its extra attraction is that of a point of mass $\Delta M = \tfrac43\pi a^3\Delta\rho$ at the centre. A gravimeter measures only the vertical component, so at horizontal distance $x$ from the point above the centre,

$$
\Delta g_z(x) = \frac{G\,\Delta M}{x^2 + z^2}\,\frac{z}{\sqrt{x^2 + z^2}} = \frac{G\,\Delta M\,z}{(x^2 + z^2)^{3/2}} .
$$

The peak, at $x = 0$, is $G\Delta M/z^2$. The anomaly falls to half its peak where $(1 + x^2/z^2)^{3/2} = 2$, that is at

$$
x_{1/2} = z\sqrt{2^{2/3} - 1} \approx 0.766\,z .
$$

This is the key to interpretation: *the width of an anomaly tells the depth*, and its peak and depth together give the excess mass.

**Worked example 2: an ore body.** A sphere of radius $a = 50\unit{m}$ with $\Delta\rho = +500\unit{kg/m^3}$ lies with its centre at $z = 100\unit{m}$. Then $\Delta M = \tfrac43\pi(50\unit{m})^3(500\unit{kg/m^3}) = 2.62\times10^8\unit{kg}$, and the peak anomaly is

$$
\Delta g_\text{max} = \frac{6.674\times10^{-11}\times2.62\times10^8}{(100)^2}\unit{m/s^2} = 1.75\times10^{-6}\unit{m/s^2} = 0.175\unit{mGal}.
$$

It falls to half, $0.087\unit{mGal}$, at $77\unit{m}$ on either side. Nearly a hundred times the precision of the best gravimeters, it is easy to detect, but much smaller than the $154\unit{mGal}$ change for $500\unit{m}$ of height in example 1: the reductions must be right first.

![Top: vertical gravity anomaly against horizontal distance over a buried sphere with excess mass $2.62\times10^8\unit{kg}$, with its centre at 100 m (solid) and at 200 m (dashed); the half-widths at half maximum, $0.766$ times the depth, are marked. Bottom: cross-section with the two sphere positions.](../../../figures/geophysics/solid-earth/buried-sphere-anomaly.svg)

The figure shows why depth matters so much: the same mass twice as deep gives a peak four times smaller and twice as wide.

## Checks

- **Dimensions.** $G\Delta M/z^2$ has units $(\mathrm{m^3\,kg^{-1}\,s^{-2}})(\mathrm{kg})/\mathrm{m^2} = \mathrm{m/s^2}$; so has $2\pi G\rho h$.
- **Far away.** For $x \gg z$, $\Delta g_z \approx G\Delta M z/x^3$, falling faster than $1/x^2$ because the pull becomes nearly horizontal and the gravimeter sees only its vertical part.
- **Slab limit.** A slab's field does not depend on the distance above it, so the Bouguer correction depends only on the thickness of rock, not on where the station sits on it.
- **Consistency.** The free-air gradient $2g/R$ uses the same $g$ and $R$ that give the mean density $3g/(4\pi GR)$ in [Earth's internal structure](earths-internal-structure.md).

## Common mistakes

- **Expecting a unique answer.** Many different bodies give the same anomaly at the surface: by the shell theorem, any spherically symmetric body with the same $\Delta M$ and centre gives exactly the same field outside it. Gravity alone fixes the excess mass, not the shape; geology, drilling or seismic data are needed to choose between models.
- **Confusing density with density contrast.** Only the *difference* from the surroundings produces an anomaly. A dense body in equally dense rock is invisible.
- **Forgetting the sign of the corrections.** Going up lowers $g$, so the free-air correction is *added*; the rock beneath raises $g$, so the Bouguer correction is *subtracted*.
- **Reading the Bouguer anomaly as the "true" field.** It is a reduced quantity that depends on the chosen density. Over mountains it is strongly negative, over oceans positive, because high ground is supported by light roots and ocean floors by denser mantle beneath, the principle of *isostasy*.

## Connections

Gravimetry builds on [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md), the [gravitational potential](../../mechanics/gravitation-and-central-forces/gravitational-potential.md) and the layered Earth of [Earth's internal structure](earths-internal-structure.md). It works alongside *seismic waves*: seismology finds boundaries and speeds, gravity weighs what lies between them. Later pages on *isostasy* and the *geoid* use the anomalies defined here to explain how mountains float on the mantle and what shape the sea surface takes.
