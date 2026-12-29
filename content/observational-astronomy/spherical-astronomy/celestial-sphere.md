---
id: observational-astronomy/spherical-astronomy/celestial-sphere
title: The celestial sphere
summary: The model of the sky as a sphere centred on the observer, with its poles, equator, horizon, meridian and zenith, and why the altitude of the celestial pole equals the observer's latitude.
prerequisites: []
tags: [astronomy, spherical-astronomy, positional-astronomy]
aliases: [sfera celeste, volta celeste]
references:
  - title: "Observing the Sky: The Birth of Astronomy, The Sky Above"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59770/index.cnxml
    license: CC-BY-4.0
    note: Checked zenith, horizon, celestial poles and equator, the views from pole and equator, pole altitude equal to latitude and the 38 degree San Francisco example.
  - title: "Celestial Distances, Surveying the Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59905/index.cnxml
    license: CC-BY-4.0
    note: Checked the distance of Barnard's Star, about 56 trillion km, used to show that Earth's size is negligible.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Look up on a clear night far from city lights and the sky seems to be a dome with you at its centre, every star stuck on it at the same distance. Over the hours the whole dome turns, carrying the stars from east to west without changing their patterns. The **celestial sphere** takes that impression and makes it a working model: an imaginary sphere of arbitrary radius, centred on the observer, onto which every object is projected along its line of sight. The stars are, of course, at very different distances. But for the question "in which direction do I look?" distance does not matter, and a direction is exactly a point on a sphere. Everything in positional astronomy, from coordinates to rising times, is built on this picture.

## Directions, not distances

A point on the celestial sphere stands for a direction in space. Two stars that appear close together on the sphere may be separated by hundreds of light-years along the line of sight; the model keeps only the angle between their directions. Angular separations are measured along **great circles**, the circles whose plane passes through the centre of the sphere, and a full great circle spans $360^\circ$.

The model also treats the observer as sitting at the centre of the Earth, as if the planet had no size. That is justified because the stars are so far away. Barnard's Star, one of the nearest, lies about $5.6\times10^{13}\unit{km}$ from us, while Earth's equatorial radius is $6378\unit{km}$. Moving the observer from the centre of the Earth to its surface shifts the direction to that star by at most

$$
\theta \approx \frac{6378\unit{km}}{5.6\times10^{13}\unit{km}} = 1.1\times10^{-10}\ \mathrm{rad} \approx 2\times10^{-5}\ \text{arcseconds},
$$

far below anything a telescope can measure. For the Moon, the Sun and the planets this is no longer true, and their positions have to be corrected for the observer's place on Earth; for the stars the centre of the sphere can be put anywhere on or in the Earth.

## Reference points tied to the observer

Two families of reference points live on the sphere. The first is fixed to the observer. The **zenith** is the point directly overhead, found by extending the local vertical (the direction of a plumb line) upwards; the **nadir** is the opposite point, below the feet. The great circle $90^\circ$ from the zenith is the **horizon**, the mathematical one rather than the line of hills and buildings. The **meridian** is the great circle through the zenith and the two celestial poles; it cuts the horizon at the north and south points and divides the sky into an eastern and a western half. Every object crosses the meridian twice a day, at its highest point (upper culmination) and its lowest (lower culmination).

The angular height of an object above the horizon is its **altitude**, from $0^\circ$ on the horizon to $90^\circ$ at the zenith, and negative below the horizon. These points move with the observer: two people a few hundred kilometres apart have different zeniths and horizons.

## Reference points tied to the rotating Earth

The second family belongs to the sky. Extend Earth's rotation axis outwards and it meets the sphere at the **north and south celestial poles**. Project the plane of Earth's equator outwards and it cuts the sphere in the **celestial equator**, a great circle $90^\circ$ from both poles. Because Earth turns about its axis once a day, the sphere appears to turn the other way about the same axis, and every star traces a circle centred on the celestial pole, parallel to the celestial equator (a great circle only for a star on the equator itself). A star's angular distance north or south of the celestial equator is its **declination** $\delta$, from $+90^\circ$ at the north celestial pole to $-90^\circ$ at the south one. The full coordinate systems built on these circles are treated in [celestial coordinates](../../astrophysics/observational-foundations/celestial-coordinates.md).

## Why the pole stands as high as your latitude

The two families are linked by one geometric fact: the altitude of the celestial pole above the horizon equals the observer's geographic latitude $\varphi$.

Consider an observer at latitude $\varphi$ on a spherical Earth. Their local vertical points along the radius of the Earth, and by the definition of latitude this radius makes an angle $\varphi$ with the equatorial plane. The rotation axis is perpendicular to the equatorial plane, so the angle between the vertical and the axis is $90^\circ - \varphi$. Because the stars are effectively at infinity, the direction to the celestial pole is parallel to the rotation axis wherever the observer stands. The pole therefore lies $90^\circ - \varphi$ from the zenith. The horizon is $90^\circ$ from the zenith, so the pole's altitude is

$$
h_\text{pole} = 90^\circ - (90^\circ - \varphi) = \varphi .
$$

The celestial equator, $90^\circ$ from the pole, then crosses the meridian in the south at altitude $90^\circ - \varphi$.

![The celestial sphere cut along the observer's meridian for latitude 38 degrees north: the north celestial pole stands 38 degrees above the north point of the horizon, the celestial equator is 90 degrees from it, and the dashed lines mark the edges of the cap of stars that never set and the cap of stars that never rise.](../../../figures/observational-astronomy/spherical-astronomy/celestial-sphere-meridian.svg)

From this follow the altitudes at culmination. Going along the meridian from the point where the equator crosses it, a star of declination $\delta$ culminates $\delta$ further north, at

$$
h_\text{upper} = 90^\circ - \varphi + \delta ,
$$

provided this does not exceed $90^\circ$; if it does, the star passes north of the zenith at $h_\text{upper} = 90^\circ + \varphi - \delta$. At lower culmination the star is below the pole by its polar distance $90^\circ - \delta$, so

$$
h_\text{lower} = \varphi - (90^\circ - \delta) = \varphi + \delta - 90^\circ .
$$

A star never sets when $h_\text{lower} \ge 0$, that is when $\delta \ge 90^\circ - \varphi$: these are the **circumpolar** stars. By symmetry, stars with $\delta \le -(90^\circ - \varphi)$ never rise.

## Worked example: the sky from latitude 38 degrees north

Take an observer at San Francisco, $\varphi = 38^\circ$ N. The north celestial pole stands $38^\circ$ above the north point of the horizon, and the celestial equator crosses the meridian $52^\circ$ above the south point.

Stars with $\delta \ge 90^\circ - 38^\circ = 52^\circ$ are circumpolar; stars with $\delta \le -52^\circ$ are never seen. A star at $\delta = +20^\circ$ (an illustrative value) culminates at $90^\circ - 38^\circ + 20^\circ = 72^\circ$ in the south. A star at $\delta = +70^\circ$ would give $90^\circ - 38^\circ + 70^\circ = 122^\circ$, more than $90^\circ$, so it culminates north of the zenith at $90^\circ + 38^\circ - 70^\circ = 58^\circ$; at lower culmination it is still $38^\circ + 70^\circ - 90^\circ = 18^\circ$ above the north horizon. A star at $\delta = -45^\circ$ peaks at only $90^\circ - 38^\circ - 45^\circ = 7^\circ$.

How much of the sky is circumpolar? The cap of stars that never set has angular radius $\varphi$ around the pole. A cap of angular radius $\theta$ has solid angle $2\pi(1-\cos\theta)$, out of $4\pi$ for the whole sphere, so the fraction is

$$
f = \frac{1-\cos\varphi}{2} = \frac{1 - \cos 38^\circ}{2} = \frac{1 - 0.788}{2} = 0.106 .
$$

About $10.6$ percent of the sky never sets, the same fraction never rises, and the remaining $78.8$ percent rises and sets each day.

## Checks at the pole and the equator

At the North Pole, $\varphi = 90^\circ$: the formula puts the north celestial pole at the zenith and the celestial equator on the horizon. The circumpolar condition becomes $\delta \ge 0$, so every star north of the celestial equator circles without setting and the whole southern half of the sky is never seen, and indeed the cap fraction is $(1-\cos 90^\circ)/2 = 1/2$. At the equator, $\varphi = 0$: both poles sit on the horizon, no star is circumpolar ($f = 0$), and every star spends half of each day above the horizon. Both limits match what an observer actually sees, which is a good test of the derivation.

## Misconceptions and limits of the model

The sphere is a projection, not a structure; nothing in the model says that the stars are at equal distances, and treating it as a real shell leads to wrong ideas about how far apart stars are. The rotation is Earth's, not the sky's. Polaris marks the north celestial pole only approximately, and only in the present era: the axis slowly changes direction, as described in *precession of the equinoxes*. The horizon in the formulas is the mathematical one; real horizons are raised by terrain and lowered by elevation, and atmospheric refraction lifts objects near the horizon so that stars are seen slightly before they geometrically rise.

## Where this leads

The celestial sphere is the stage for [celestial coordinates](../../astrophysics/observational-foundations/celestial-coordinates.md), which attach numbers to the points described here, and for the later pages on *diurnal motion*, *the ecliptic and the Sun's annual motion* and *coordinate transformations on the sky*. The same projection underlies the measurement of [proper motion](proper-motion-and-space-velocity.md), the slow drift of stars across the sphere.
