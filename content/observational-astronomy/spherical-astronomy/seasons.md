---
id: observational-astronomy/spherical-astronomy/seasons
title: The seasons
summary: Why the tilt of Earth's axis, and not its changing distance from the Sun, causes the seasons, with day length, noon solar elevation and daily mean insolation computed for different latitudes.
prerequisites: [observational-astronomy/spherical-astronomy/ecliptic-and-the-annual-motion-of-the-sun]
tags: [astronomy, spherical-astronomy, climate, insolation]
aliases: [stagioni, stagioni astronomiche, insolazione]
references:
  - title: "Astronomy 2e, 4.2 The Seasons"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59785/index.cnxml
    license: CC-BY-4.0
    note: Checked the tilt argument, the 3 per cent distance variation, perihelion in January, the two effects of elevation and day length, and the tropics and polar circles.
  - title: "Insolation"
    author: Brian E. J. Rose (The Climate Laboratory)
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/insolation.ipynb
    license: CC-BY-4.0
    note: Checked the zenith-angle formula, the sunrise hour angle and the derivation and form of the daily mean insolation; orbital.ipynb gave eccentricity 0.017 and perihelion in early January.
  - title: "Astronomy 2e, Appendix: Some Useful Constants for Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59997/index.cnxml
    license: CC-BY-4.0
    note: Took the solar constant, 1.368 times 10 to the 3 watts per square metre.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Summer is warm because the Sun stands higher and stays up longer, and both happen because Earth's rotation axis is tilted to its orbit and keeps pointing the same way in space as Earth goes round the Sun. For half the year the northern hemisphere leans towards the Sun and for the other half it leans away. The distance to the Sun does change through the year, but by too little to matter much, and in the wrong sense: Earth is closest to the Sun in early January, in the middle of the northern winter. The picture to keep is a fixed, tilted spinning top carried round a lamp. This page turns that picture into numbers: how high the Sun gets at noon, how long it stays above the horizon, and how much solar energy a square metre of ground receives in a day.

## Tilt, declination and the subsolar point

The [ecliptic](ecliptic-and-the-annual-motion-of-the-sun.md) is tilted to the celestial equator by the obliquity $\varepsilon \approx 23.44^\circ$, so through the year the Sun's declination $\delta$ swings between $+\varepsilon$ near 21 June and $-\varepsilon$ near 21 December, passing zero at the equinoxes. Declination has a direct geographical meaning: it is the latitude of the subsolar point, the place on Earth where the Sun is at the zenith at that moment. At the June solstice the subsolar point lies on the Tropic of Cancer, at latitude $+23.44^\circ$; at the December solstice it lies on the Tropic of Capricorn.

Two quantities follow from $\delta$ and the observer's latitude $\phi$. The first is the Sun's elevation at local noon. On the meridian the Sun is $|\phi - \delta|$ from the zenith, so its noon elevation is

$$
a_\text{noon} = 90^\circ - |\phi - \delta| .
$$

The second is the length of the day. The [diurnal motion](diurnal-motion.md) page shows that an object of declination $\delta$ rises and sets at hour angles $\pm h_0$ with

$$
\cos h_0 = -\tan\phi\,\tan\delta ,
$$

and since the hour angle advances by $15^\circ$ per hour, the Sun is above the horizon for $2h_0/15^\circ$ hours. When $\phi$ and $\delta$ have the same sign, $\cos h_0 < 0$, so $h_0 > 90^\circ$ and the day is longer than twelve hours. When $|\tan\phi\tan\delta| > 1$ there is no solution: the Sun never sets (midnight sun) or never rises (polar night). At the solstices this happens poleward of $90^\circ - 23.44^\circ = 66.56^\circ$, the polar circles.

## Daily insolation from the geometry

A beam of sunlight of flux $S$ (power per unit area perpendicular to the beam) falling on level ground at a zenith angle $\theta_s$ spreads over an area larger by $1/\cos\theta_s$, so the flux per unit area of ground is $S\cos\theta_s$. This is the first seasonal effect: a low Sun delivers less power per square metre. In the spherical triangle formed by the pole, the zenith and the Sun, the side from pole to zenith is $90^\circ - \phi$, from pole to Sun $90^\circ - \delta$, and the angle at the pole is the hour angle $h$. The spherical cosine rule then gives

$$
\cos\theta_s = \sin\phi\,\sin\delta + \cos\phi\,\cos\delta\,\cos h .
$$

Setting $\cos\theta_s = 0$ recovers the sunrise hour angle above. The flux at the top of the atmosphere also scales with distance as $(\bar d/d)^2$, where $\bar d$ is the mean Sun–Earth distance at which the solar constant $S_0$ is defined. The instantaneous insolation is therefore $Q = S_0(\bar d/d)^2\cos\theta_s$ while the Sun is up and zero at night. To average over a whole day we integrate over hour angle, which runs through $2\pi$ radians in 24 hours:

$$
\overline{Q} = \frac{1}{2\pi}\int_{-h_0}^{h_0} S_0\left(\frac{\bar d}{d}\right)^2 \left(\sin\phi\sin\delta + \cos\phi\cos\delta\cos h\right)\dd h .
$$

The first term is constant in $h$ and integrates to $2h_0\sin\phi\sin\delta$; the second integrates to $2\cos\phi\cos\delta\sin h_0$. Hence

$$
\overline{Q} = \frac{S_0}{\pi}\left(\frac{\bar d}{d}\right)^2 \left(h_0\sin\phi\sin\delta + \cos\phi\cos\delta\sin h_0\right),
$$

with $h_0$ in radians. Both seasonal effects are in this one formula: the $\cos\theta_s$ factor carries the Sun's height, and the limits $\pm h_0$ carry the day length. Under midnight sun $h_0 = \pi$; under polar night $h_0 = 0$ and $\overline{Q} = 0$. The dimensions are those of $S_0$, a flux in $\mathrm{W/m^2}$, because the bracket is a pure number.

## Worked example: London at the solstices

Take London, $\phi = 51.5^\circ$, the solar constant $S_0 = 1368\unit{W/m^2}$ and an orbital eccentricity $e = 0.017$, so that the distance is about $\bar d(1+e)$ near aphelion in early July and $\bar d(1-e)$ near perihelion in early January. For the June solstice, $\delta = +23.44^\circ$. The noon elevation is $90^\circ - 28.06^\circ = 61.94^\circ$. Then $\tan 51.5^\circ = 1.257$ and $\tan 23.44^\circ = 0.4335$, so $\cos h_0 = -0.545$ and $h_0 = 123.0^\circ = 2.147\unit{rad}$, a day of $2 \times 123.0/15 = 16.4$ hours. Inside the bracket, $h_0\sin\phi\sin\delta = 2.147 \times 0.7826 \times 0.3978 = 0.668$ and $\cos\phi\cos\delta\sin h_0 = 0.6225 \times 0.9175 \times 0.8386 = 0.479$, a sum of $1.147$. The distance factor is $1/1.017^2 = 0.967$, so $\overline{Q} = (1368/\pi) \times 0.967 \times 1.147 = 483\unit{W/m^2}$.

At the December solstice the signs of $\delta$ flip. The noon Sun stands only $15.06^\circ$ high, $h_0 = 57.0^\circ$, the day lasts 7.6 hours, and with the perihelion distance factor $1/0.983^2 = 1.035$ the daily mean is about $76\unit{W/m^2}$. The code below repeats the calculation.

```python
import numpy as np
S0, e, eps, phi = 1368.0, 0.017, np.radians(23.44), np.radians(51.5)
for name, dec, dist in (("June", eps, 1 + e), ("December", -eps, 1 - e)):
    h0 = np.arccos(-np.tan(phi) * np.tan(dec))
    Q = S0 / np.pi / dist**2 * (h0 * np.sin(phi) * np.sin(dec) + np.cos(phi) * np.cos(dec) * np.sin(h0))
    print(f"{name}: noon {90 - abs(np.degrees(phi - dec)):.2f} deg, day {2 * np.degrees(h0) / 15:.1f} h, Q {Q:.0f} W/m2")
```

```output
June: noon 61.94 deg, day 16.4 h, Q 483 W/m2
December: noon 15.06 deg, day 7.6 h, Q 76 W/m2
```

Midsummer London receives more than six times the daily solar energy of midwinter London, at the top of the atmosphere. The distance factors alone differ by $(1.017/0.983)^2 = 1.07$, a 7 per cent effect that slightly favours the northern winter. The tilt wins by almost two orders of magnitude in leverage.

![Daily mean insolation at the top of the atmosphere against latitude for the June solstice (solid), the equinoxes (dashed) and the December solstice (dotted). At the solstices the summer pole receives more than the equator because the Sun never sets there, while the winter hemisphere falls to zero inside the polar circle.](../../../figures/observational-astronomy/spherical-astronomy/seasons-daily-insolation.svg)

## Checks at the equator and the poles

At the equator $\tan\phi = 0$, so $h_0 = 90^\circ$ on every day of the year: day and night are always twelve hours each, as the formula and the figure both show. The bracket reduces to $\cos\delta$, so equatorial insolation peaks at the equinoxes, when the noon Sun is at the zenith, and dips slightly at both solstices. The equator has two weak maxima a year, not one summer.

At the north pole $\sin\phi = 1$ and $\cos\phi = 0$. In northern summer $h_0 = \pi$ and $\overline{Q} = S_0(\bar d/d)^2\sin\delta$, the flux of a Sun that circles the horizon at constant elevation $\delta$. At the June solstice that is $1368 \times 0.967 \times 0.398 = 526\unit{W/m^2}$, more than the $387\unit{W/m^2}$ the equator gets on the same day. The pole wins by sheer hours of daylight, not by intensity. At the equinoxes $\delta = 0$ and the pole receives nothing in this idealised model, which ignores refraction and the Sun's finite disc.

## What people get wrong

The most common error is to blame distance. The distance changes by about 3 per cent between perihelion and aphelion, and the two hemispheres have opposite seasons at the same distance, which no distance theory can explain. A second error is to think the solstice is the hottest day. Insolation peaks at the solstice, but oceans and land take weeks to warm, so the warmest weeks at mid-latitudes typically come later; that lag is a matter of heat capacity, studied in climate science, not of astronomy. A third is to think the axis tilts back and forth during the year. It keeps a fixed direction in space; what changes is where Earth is on its orbit, and so which hemisphere faces the Sun. Finally, the formula above is for the top of the atmosphere. Clouds, absorption and the longer slant path of a low Sun reduce what reaches the ground, so surface values are lower than these.

## Connections

This page uses the Sun's declination from [the ecliptic and the Sun's annual motion](ecliptic-and-the-annual-motion-of-the-sun.md), the sunrise condition from [diurnal motion](diurnal-motion.md) and the cosine rule from [spherical trigonometry](spherical-trigonometry-in-astronomy.md). The slow drift of the axis described in [precession and nutation of Earth's axis](precession-of-the-equinoxes.md) changes which season falls at perihelion over tens of thousands of years, which is the basis of the orbital theory of ice ages treated in climate science. The daily mean insolation computed here is the input to energy balance models of the climate, and its unevenness between equator and poles is what drives the atmospheric and oceanic heat transport.
