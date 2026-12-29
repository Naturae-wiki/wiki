---
id: observational-astronomy/spherical-astronomy/ecliptic-and-the-annual-motion-of-the-sun
title: The ecliptic and the Sun's annual motion
summary: The Sun's yearly path among the stars, why it is tilted to the celestial equator, how the Sun's declination and right ascension follow from that tilt, and what equinoxes, solstices and the zodiac are.
prerequisites: [observational-astronomy/spherical-astronomy/celestial-sphere]
tags: [astronomy, spherical-astronomy, celestial-mechanics]
aliases: [eclittica, moto annuo del Sole, obliquità dell'eclittica]
references:
  - title: "Astronomy 2e, 2.1 The Sky Above"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59770/index.cnxml
    license: CC-BY-4.0
    note: Checked the definition of the ecliptic, its tilt of about 23.5 degrees and the Sun rising about 4 minutes later each day relative to the stars.
  - title: "Astronomy 2e, 4.2 The Seasons"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59785/index.cnxml
    license: CC-BY-4.0
    note: Checked solstice and equinox dates, the tropics and polar circles, and the noon altitudes of the Sun at the equator and the tropics.
  - title: "Astronomy 2e, 2.3 Astrology and Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59772/index.cnxml
    license: CC-BY-4.0
    note: Checked that the signs are 12 sectors of 30 degrees and that precession has shifted the constellations by about one sign since astrology was set up.
  - title: "Astronomy 2e, 4.4 The Calendar"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59787/index.cnxml
    license: CC-BY-4.0
    note: Checked the length of the tropical year, 365.2422 days.
  - title: "The Climate Laboratory: Orbital variations, insolation, and the ice ages"
    author: Brian E. J. Rose
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/orbital.ipynb
    license: CC-BY-4.0
    note: Checked the present obliquity near 23.45 degrees, its range of about 22.5 to 24.5 degrees over 40 kyr, and perihelion on 3 January.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Watch the stars that rise in the east just after sunset, night after night, and they change over the weeks: the Sun is slowly drifting eastwards against the background stars, by roughly a degree per day, and it takes one year to go once around the sky. The great circle it traces on the [celestial sphere](celestial-sphere.md) is the ecliptic. Because Earth's rotation axis is tilted with respect to its orbit, this circle is tilted with respect to the celestial equator, and that one angle explains why the Sun's noon height changes through the year, where the tropics and polar circles lie, and why the equinoxes and solstices fall where they do.

## The ecliptic as the projection of Earth's orbit

Seen from the Sun, Earth moves around a nearly circular orbit in a fixed plane. Seen from Earth, the same motion makes the Sun appear to move around us, in the same plane, in the same sense and with the same period. Projected onto the celestial sphere, that plane cuts a great circle: the ecliptic. The direction perpendicular to it defines the north and south ecliptic poles.

Earth's rotation axis is not perpendicular to the orbital plane. The angle between the axis and the orbit normal is the obliquity of the ecliptic, $\varepsilon \approx 23.44^\circ$ at present. Since the celestial equator is the projection of Earth's equator, which is perpendicular to the rotation axis, the same angle $\varepsilon$ appears between the celestial equator and the ecliptic on the sky. Two great circles inclined to each other cross at two opposite points. The point where the Sun crosses from south to north of the celestial equator is the March equinox (also called the vernal equinox or first point of Aries); the opposite node is the September equinox. Halfway between them, $90^\circ$ along the ecliptic, the Sun reaches its greatest distance from the equator at the solstices.

Positions along the ecliptic are measured by ecliptic longitude $\lambda$, counted eastwards from the March equinox, and ecliptic latitude $\beta$, the angle from the ecliptic. By definition the Sun has $\beta \approx 0$ at all times, so its position is fixed by $\lambda$ alone, which increases through $360^\circ$ in a year.

## From ecliptic longitude to equatorial coordinates

The equatorial coordinates of the Sun, right ascension $\alpha$ and declination $\delta$, follow from a single rotation. Put a unit vector towards the Sun in ecliptic axes: $x$ towards the March equinox, $z$ towards the north ecliptic pole, $y$ completing a right-handed set. With $\beta = 0$,

$$
\vec s_\text{ecl} = (\cos\lambda,\ \sin\lambda,\ 0).
$$

The equatorial frame shares the $x$ axis (the equinox lies on both circles) and is obtained by rotating about $x$ through $\varepsilon$, which carries the ecliptic pole into the celestial pole. The components transform as

$$
x_\text{eq} = \cos\lambda,\qquad y_\text{eq} = \cos\varepsilon\,\sin\lambda,\qquad z_\text{eq} = \sin\varepsilon\,\sin\lambda .
$$

In the equatorial frame the same vector is $(\cos\delta\cos\alpha,\ \cos\delta\sin\alpha,\ \sin\delta)$. Comparing components gives

$$
\sin\delta = \sin\varepsilon\,\sin\lambda,\qquad \tan\alpha = \cos\varepsilon\,\tan\lambda ,
$$

with $\alpha$ taken in the same quadrant as $\lambda$. All quantities are angles, so the relations are dimensionless as they must be. The first equation shows that the declination swings between $+\varepsilon$ at $\lambda = 90^\circ$ and $-\varepsilon$ at $\lambda = 270^\circ$. The second shows that right ascension does not grow uniformly even if $\lambda$ does: near the equinoxes the ecliptic crosses the hour circles obliquely, so $\alpha$ advances more slowly than $\lambda$, while near the solstices, where the hour circles converge, it advances faster. As a result $\alpha$ trails $\lambda$ between an equinox and the following solstice and leads it between a solstice and the following equinox. The two agree at all four cardinal points.

![The Sun's declination (solid blue curve) and the difference between its right ascension (RA) and ecliptic longitude (dashed red curve), both computed from the rotation by 23.44 degrees and plotted against ecliptic longitude. Declination peaks at the solstices, while the right-ascension offset vanishes at equinoxes and solstices and reaches about 2.5 degrees in between.](../../../figures/observational-astronomy/spherical-astronomy/sun-declination-ecliptic.svg)

The Sun's mean motion along the ecliptic is $360^\circ$ per tropical year of $365.2422$ days, about $0.986^\circ$ per day. Because the Sun moves east by roughly a degree a day, Earth must turn a little more than once relative to the stars to bring the Sun back to the meridian, which is why the Sun rises about four minutes later each day relative to the stars. Earth's orbit is slightly elliptical, so the true rate varies around this mean, faster near perihelion around 3 January and slower near aphelion in July.

## Equinoxes, solstices, tropics and polar circles

At an equinox $\delta = 0$: the Sun lies on the celestial equator, and every place on Earth has day and night of roughly equal length, apart from small corrections from refraction and the size of the solar disc. At the June solstice $\delta = +\varepsilon$; at the December solstice $\delta = -\varepsilon$. The dates drift by a day or two from year to year because the calendar year and the tropical year differ by a fraction of a day, which leap years correct only in steps.

The noon altitude of the Sun at latitude $\phi$ is $h = 90^\circ - |\phi - \delta|$. Setting $h = 90^\circ$ shows that the Sun can pass through the zenith only where $|\phi| \le \varepsilon$: the tropics of Cancer and Capricorn are the circles $\phi = \pm\varepsilon$. A place sees the Sun circumpolar for a full day when $\delta \ge 90^\circ - \phi$, which first happens at the June solstice for $\phi = 90^\circ - \varepsilon \approx 66.56^\circ$, the Arctic Circle; the Antarctic Circle is its mirror image.

## A worked example: the Sun in late May seen from London

Around 21 May the Sun's ecliptic longitude is close to $\lambda = 60^\circ$. Its declination is

$$
\sin\delta = \sin 23.44^\circ \times \sin 60^\circ = 0.3978 \times 0.8660 = 0.3445,\qquad \delta = 20.15^\circ .
$$

Its right ascension follows from $\tan\alpha = \cos 23.44^\circ \tan 60^\circ = 0.9175 \times 1.7321 = 1.589$, so $\alpha = 57.82^\circ$, or $3.855\ \mathrm{h}$ at $15^\circ$ per hour. Right ascension trails longitude by $2.18^\circ$, consistent with the dashed curve in the figure.

From London, at $\phi = 51.5^\circ$ N, the Sun's noon altitude that day is $h = 90^\circ - (51.5^\circ - 20.15^\circ) = 58.65^\circ$. For comparison, at the June solstice it reaches $90^\circ - 51.5^\circ + 23.44^\circ = 61.94^\circ$ and at the December solstice only $15.06^\circ$. The range between the two solstices is $2\varepsilon = 46.88^\circ$, whatever the latitude, as long as the Sun stays on the same side of the zenith.

```python
import numpy as np
eps = np.radians(23.44)
for lam_deg in (0, 60, 90, 180, 270):
    lam = np.radians(lam_deg)
    dec = np.degrees(np.arcsin(np.sin(eps) * np.sin(lam)))
    ra = np.degrees(np.arctan2(np.cos(eps) * np.sin(lam), np.cos(lam))) % 360
    print(f"lambda={lam_deg:3d}  dec={dec:+6.2f}  ra={ra:6.2f}")
```

```output
lambda=  0  dec= +0.00  ra=  0.00
lambda= 60  dec=+20.15  ra= 57.82
lambda= 90  dec=+23.44  ra= 90.00
lambda=180  dec= +0.00  ra=180.00
lambda=270  dec=-23.44  ra=270.00
```

## Checks and limiting cases

If the obliquity were zero, $\sin\delta = 0$ for every $\lambda$: the Sun would stay on the celestial equator all year, the tropics would collapse onto the equator and the polar circles onto the poles, and there would be no seasonal change in day length. If $\varepsilon$ approached $90^\circ$, the Sun would pass over both poles in the course of a year, as happens on a planet that rotates nearly on its side. At $\lambda = 90^\circ$ the formula gives $\delta = \varepsilon$ exactly, which is the definition of the solstice, and at $\lambda = 0$ and $180^\circ$ it gives $\delta = 0$, the equinoxes. These checks fix both the geometry and the sign conventions.

## Signs, constellations and other misreadings

The zodiac is the band of constellations through which the ecliptic passes. It is easy to assume the Sun spends equal times in twelve constellations, but constellation boundaries are irregular, so the times are unequal, and the ecliptic also crosses Ophiuchus, which is not one of the traditional twelve, so each year the Sun spends part of its time in a thirteenth constellation. The astrological signs are a different thing: twelve equal $30^\circ$ sectors counted from the March equinox. Because the equinox itself moves slowly westwards along the ecliptic, the signs and the constellations of the same name no longer line up.

A second misreading is that the ecliptic is fixed. The obliquity changes slowly, between about $22.5^\circ$ and $24.5^\circ$ over roughly $40\,000$ years, and the equinox points drift; both are treated on the pages on *precession and nutation of Earth's axis*. A third is that the seasons come from the varying Earth to Sun distance. The distance varies by only a few per cent, and Earth is nearest the Sun in January, during northern winter; the tilt, through the declination derived above, is what matters.

## Where this leads

This page assumes the celestial sphere, its equator, poles and meridian. The declination formula feeds directly into *the seasons*, where day length and insolation are computed from $\delta$ and $\phi$. The non-uniform growth of right ascension is half of *the equation of time*; the other half is the eccentricity of the orbit. The rotation used here is a special case of the general *transformations between celestial coordinate systems*, and the drift of the equinox along the ecliptic is the subject of *precession*.
