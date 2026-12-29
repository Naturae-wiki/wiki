---
id: observational-astronomy/moon-eclipses-and-time/astronomical-units-and-constants
title: Astronomical units and constants
summary: The astronomical unit, parsec and light year, the nominal solar and Earth units, and why astronomers long measured the Solar System in units fixed by gravity rather than by the metre.
prerequisites: [experimental-methods/measurement-and-uncertainty/si-units]
tags: [astronomy, units, astronomical-unit, parsec, constants]
aliases: [unità astronomica, costanti astronomiche, parsec]
references:
  - title: "Astronomical unit"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Astronomical_unit
    license: CC-BY-SA-4.0
    note: Checked the 2012 definition, the 1976 definition through the Gaussian constant, the light time per au and the role of GM of the Sun in ephemerides.
  - title: "Fundamental Units of Distance"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59904/index.cnxml
    license: CC-BY-4.0
    note: Checked radar ranging of Venus in 1961, perihelion and aphelion distances and the au in light-seconds.
  - title: "Surveying the Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59905/index.cnxml
    license: CC-BY-4.0
    note: Checked the parsec as 206265 au and 3.26 light years.
  - title: "The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked the Sun's diameter of 1.39 million km, luminosity 3.8e26 W, effective temperature 5800 K and mass 1.99e30 kg.
  - title: "The Global Perspective"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59825/index.cnxml
    license: CC-BY-4.0
    note: Checked the Earth's radius of 6378 km.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Astronomy needs lengths from the radius of a planet to the distance of a galaxy cluster, a range of more than fifteen powers of ten, and the metre is an awkward ruler at either end. Astronomers therefore use a handful of larger units, each tied to the way the corresponding distances are actually measured. The **astronomical unit** belongs to the Solar System, where radar and the motion of the planets fix relative distances very precisely. The **parsec** belongs to parallax, where a distance follows from an angle and the size of the Earth's orbit. The **light year** belongs to the time light takes to travel, and so to how far back in time we look. Masses, radii and luminosities of stars are expressed in multiples of the Sun's. The units of length are now defined exactly in terms of SI units, but their history explains why they exist and why some astronomical quantities are still known more precisely in these units than in SI ones.

## The units of length

The **astronomical unit** (symbol $\mathrm{au}$) has been, since a resolution of the International Astronomical Union (IAU) in 2012, a fixed length:

$$
1\unit{au} = 149\,597\,870\,700\unit{m}\quad\text{exactly}.
$$

It is close to the mean distance of the Earth from the Sun; the actual distance runs from about $147.1$ million kilometres at perihelion to $152.1$ million at aphelion. Light crosses $1\unit{au}$ in $499.005\unit{s}$, about eight minutes and nineteen seconds.

The **parsec** is the distance at which $1\unit{au}$ subtends an angle of one arcsecond. Since one radian contains $180\times3600/\pi = 206\,264.806$ arcseconds, and the small angle in radians is the ratio of the baseline to the distance,

$$
1\unit{pc} = \frac{648\,000}{\pi}\unit{au} = 206\,264.806\unit{au} = 3.0857\times10^{16}\unit{m}.
$$

A star with parallax $p$ in arcseconds is at $1/p$ parsecs, which is the reason for the unit. Galactic and extragalactic distances use the kiloparsec and megaparsec.

The **light year** is the distance light travels in vacuum in one Julian year of exactly $365.25$ days of $86\,400\unit{s}$:

$$
1\unit{ly} = 299\,792\,458\unit{m/s}\times 365.25\times86\,400\unit{s} = 9.4607\times10^{15}\unit{m},
$$

so $1\unit{pc} = 3.2616\unit{ly}$. The light year is popular in teaching because, for objects in our own Galaxy, a distance in light years is also the age of the light we receive; research papers mostly use parsecs.

![Seven units of length used in astronomy placed on one logarithmic scale in metres, from the Earth's radius of a few million metres, through the Sun's radius near ten to the nine and the astronomical unit near ten to the eleven, the light year and parsec near ten to the sixteen, to the megaparsec near ten to the twenty-two.](../../../figures/observational-astronomy/moon-eclipses-and-time/astronomical-length-units.svg)

## Why the astronomical unit was once defined by gravity

For three centuries astronomers could measure the *shape* of the Solar System much better than its *scale*. Kepler's third law fixes the ratios of the planets' orbital sizes from their periods alone, and periods are known extremely well. What was hard was converting any one of those distances to metres. Before the space age the conversion came from parallax measurements, for example of Venus during its transits, which are difficult and were far less precise than the planets' relative positions. Radar ranging, first achieved with Venus in 1961, timed the echo of a radio pulse and so turned light travel time directly into distance; later spacecraft tracking improved it further.

The natural response was to measure positions in a unit whose value in metres did not need to be known. In the 1976 IAU system of astronomical constants, the astronomical unit was defined as the length for which the **Gaussian gravitational constant** $k$ takes the value $0.01720209895$, when lengths are in astronomical units, masses in solar masses and times in days. Newton's form of Kepler's third law for a small body in a circular orbit of radius $a$ round the Sun reads

$$
\omega^2 a^3 = GM_\odot ,
$$

with $\omega$ the angular velocity. With $a = 1\unit{au}$ and $\omega = k$ radians per day this says that $GM_\odot = k^2\unit{au^3/d^2}$. The definition fixed the product $GM_\odot$ in astronomical units, and the size of the au in metres became a quantity to be measured.

The reason this works so well is that celestial mechanics only ever involves the product $GM$, never $G$ or $M$ separately. The orbit of a planet tells us $GM_\odot$ to about ten significant figures, while the gravitational constant $G$ is known to only about five. Defining units through $GM$ kept ephemerides as precise as the observations. Once radar and spacecraft had measured the au in metres to a few metres, the IAU simply froze the measured value, and since 2012 the astronomical unit is an ordinary unit of length independent of the Sun's mass.

## Solar and Earth units

Stellar properties are given in multiples of the Sun's. Because the Sun's radius and luminosity are themselves measured and slightly variable, the IAU has adopted *nominal* solar values: fixed numbers that define the conversion, chosen close to the best measurements but not themselves claims about the Sun. They lie close to the measured radius of about $6.96\times10^8\unit{m}$, luminosity of about $3.8\times10^{26}\unit{W}$ and effective temperature of about $5800\unit{K}$, and they include a nominal value of the solar mass parameter $GM_\odot$, which the worked example below recovers as $1.32712\times10^{20}\unit{m^3\,s^{-2}}$. Nominal values are defined in the same spirit for the Earth, whose equatorial radius is $6378\unit{km}$.

The Sun's *mass* itself is much less precisely known in kilograms. A solar mass in kilograms is $GM_\odot/G$, and its uncertainty is that of $G$. A mass quoted as a ratio to the Sun's mass can therefore be more precise than the same mass converted to kilograms, whenever the ratio itself is measured better than $G$.

## Worked example: the Sun's mass from the Gaussian constant

Start from $k = 0.01720209895\unit{rad/d}$ and the au in metres. Converting $k$ to SI, $\omega = k/86\,400\unit{s} = 1.99099\times10^{-7}\unit{rad/s}$. Then

$$
GM_\odot = \omega^2 a^3 = (1.99099\times10^{-7}\unit{s^{-1}})^2\times(1.495978707\times10^{11}\unit{m})^3 = 1.32712\times10^{20}\unit{m^3\,s^{-2}},
$$

the heliocentric gravitational constant used in ephemerides.

The orbital period that corresponds to the Gaussian constant is $2\pi/k = 365.2569$ days. That is close to one year, as it should be: $k$ was derived from the Earth's own orbit, so a body circling at $1\unit{au}$ takes about as long as the Earth.

```python
import math
k, au, day, G = 0.01720209895, 149_597_870_700, 86_400, 6.6743e-11
GM = (k / day) ** 2 * au ** 3
print(f"GM_sun = {GM:.6e} m^3/s^2")
print(f"M_sun  = {GM / G:.4e} kg")
print(f"period = {2 * math.pi / k:.4f} d")
print(f"1 pc   = {648_000 / math.pi * au:.4e} m = {648_000/math.pi*au/(299_792_458*365.25*day):.4f} ly")
```

```output
GM_sun = 1.327124e+20 m^3/s^2
M_sun  = 1.9884e+30 kg
period = 365.2569 d
1 pc   = 3.0857e+16 m = 3.2616 ly
```

## Checks

The dimensions of $k^2\,\mathrm{au^3/d^2}$ are $[L]^3[T]^{-2}$, those of $GM$, as they must be. The light time of the au, $1.495978707\times10^{11}\unit{m}$ divided by $c$, is $499.0048\unit{s}$, matching the value used in radar ranging. A parsec divided by a light year is $3.26$, and the closest stars, at a little over one parsec, are some four light years away, consistent with both definitions.

## Common mistakes

The astronomical unit is not "the" Earth–Sun distance, which changes by about $3$ percent over a year; it is a fixed length close to the mean. Nor is the light year a unit of time.

The parsec is defined by a right-angled triangle whose short side, opposite the one-arcsecond angle at the star, is one au, not the full width of the Earth's orbit: a star at $1\unit{pc}$ shifts by one arcsecond either side of its mean position, two arcseconds in total.

Nominal solar values are conversion constants, not measurements. When a better measurement of the Sun's radius appears, the nominal radius does not change; only the ratio between the two does.

## Connections

The page builds on [SI units](../../experimental-methods/measurement-and-uncertainty/si-units.md), where the metre is defined by the speed of light, which in turn makes radar a direct measurement of length. The parsec is the natural unit of [astronomical distances](../../astrophysics/observational-foundations/astronomical-distances.md) and of *measuring trigonometric parallax*. The time scales on which "day" and "year" are defined, and in which ephemerides are computed, are the subject of *astronomical time scales*, and the units met here recur on every page about stars, from [magnitudes](../../astrophysics/observational-foundations/magnitudes.md) to stellar structure.
