---
id: observational-astronomy/spherical-astronomy/precession-of-the-equinoxes
title: Precession and nutation of Earth's axis
summary: The slow conical motion of Earth's rotation axis, driven by the pull of the Moon and Sun on the equatorial bulge, the smaller nodding called nutation, and how both shift star coordinates and the zodiac over centuries.
prerequisites: [observational-astronomy/spherical-astronomy/ecliptic-and-the-annual-motion-of-the-sun, mechanics/rigid-body/precession-and-nutation]
tags: [astronomy, spherical-astronomy, earth-rotation, celestial-mechanics]
aliases: [precessione degli equinozi, nutazione, precessione lunisolare]
references:
  - title: "Astronomy 2e, 2.2 Ancient Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59763/index.cnxml
    license: CC-BY-4.0
    note: Checked the cause (Sun and Moon pulling on the equatorial bulge), the period of about 26,000 years, Hipparchus, Thuban 5000 years ago and Vega in 14,000 years.
  - title: "Astronomy 2e, 2.3 Astrology and Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59772/index.cnxml
    license: CC-BY-4.0
    note: Checked that over 2000 years the zodiac constellations have slipped by about one sign relative to the signs.
  - title: "Validating Updated Precession and Nutation Formulations for the Next IERS Conventions"
    author: Karbon, Belda, Böhm, Lambert, Nilsson, Escapa et al.
    url: https://arxiv.org/abs/2611.16633
    license: CC-BY-4.0
    note: Checked that precession and nutation are modelled and tested with VLBI at milliarcsecond level and that the longest nutation term has an 18.6 year period.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Earth's rotation axis is not fixed in space. It sweeps slowly round a cone, like the axis of a leaning top, completing one circuit in about 26,000 years. Because the celestial poles and the celestial equator are defined by that axis, they move too: the north celestial pole drifts among the stars, and the equinoxes, where the equator crosses the ecliptic, slide westward along the ecliptic by about 50 seconds of arc a year. This is the **precession of the equinoxes**. On top of the smooth cone the axis also nods with smaller, periodic motions, the **nutation**. Neither is noticeable in a night, but over decades both change the coordinates of every star, which is why a catalogue position always comes with an epoch.

## What drives the cone

Earth is not a sphere: it bulges at the equator, and the bulge is tilted by the obliquity $\varepsilon \approx 23.44^\circ$ to the ecliptic, close to which the Sun always lies and the Moon nearly so. The near side of the bulge is pulled slightly more strongly than the far side, and the net effect, averaged over a year for the Sun and over a month for the Moon, is a torque that tries to pull the bulge into the ecliptic plane, that is, to stand the axis upright on the orbit. As the page on [precession and nutation](../../mechanics/rigid-body/precession-and-nutation.md) of a top shows, a torque perpendicular to a large spin angular momentum $\vec L$ does not tip it over. It changes $\vec L$ by $\dd\vec L = \vec\tau\,\dd t$, sideways, so the axis swings round the direction about which the torque acts, here the pole of the ecliptic, at a rate $\Omega = \tau/(L\sin\varepsilon)$ while keeping its tilt. The Moon contributes more than the Sun because, although far less massive, it is much closer, and tidal torques fall off as the cube of distance. The combined effect is the **lunisolar precession**. The planets add a much smaller term by slowly tilting the plane of Earth's orbit itself.

The north celestial pole therefore traces a circle of angular radius $\varepsilon$ round the north ecliptic pole. Today it lies near Polaris; about 5,000 years ago it lay near Thuban, and in about 14,000 years it will be closest to Vega. The discovery is credited to Hipparchus, who found that star positions had shifted relative to older records.

![The north celestial pole moves on a circle of angular radius 23.44 degrees round the north ecliptic pole, completing one circuit in about 26,000 years; half a cycle from now it will be on the opposite side of the circle, 47 degrees from where it is today.](../../../figures/observational-astronomy/spherical-astronomy/precession-pole-circle.svg)

## The rate and its effect on coordinates

A circuit of $360^\circ$ in about 26,000 years is a rate of

$$
p = \frac{360 \times 3600''}{26\,000\unit{yr}} \approx 49.8''\ \text{per year}.
$$

In ecliptic coordinates the effect is simple. The ecliptic itself barely moves, so a star's ecliptic latitude $\beta$ stays the same, while its ecliptic longitude $\lambda$, counted from the moving equinox, grows by $p$ each year. In equatorial coordinates the effect depends on where the star is, and can be found by differentiating the transformation between the two systems. The rotation of the equinox by $\dd\lambda = p\,\dd t$ about the ecliptic pole can be split into a rotation by $p\cos\varepsilon\,\dd t$ about the celestial pole and a rotation by $p\sin\varepsilon\,\dd t$ about the line to the equinox. The first adds equally to every right ascension. The second, a small rotation about the $x$ axis of the equatorial system, moves a star at $(\alpha, \delta)$ by $\dd\delta = p\sin\varepsilon\cos\alpha\,\dd t$ in declination and by $\dd\alpha = p\sin\varepsilon\sin\alpha\tan\delta\,\dd t$ in right ascension. Altogether

$$
\frac{\dd\alpha}{\dd t} = p\left(\cos\varepsilon + \sin\varepsilon\,\sin\alpha\,\tan\delta\right), \qquad
\frac{\dd\delta}{\dd t} = p\,\sin\varepsilon\,\cos\alpha .
$$

With $\varepsilon = 23.44^\circ$ the two coefficients are $p\cos\varepsilon = 45.7''$ and $p\sin\varepsilon = 19.8''$ per year. The $\tan\delta$ makes right ascension change fast near the poles, where meridians crowd together, and a star exactly at the pole has no defined right ascension at all.

## Worked example: fifty years of drift

Take a star at $\alpha = 3\unit{h} = 45^\circ$, $\delta = +30^\circ$ (a position chosen for illustration) and ask how far its coordinates move in 50 years. Here $\sin\alpha = \cos\alpha = 0.7071$ and $\tan\delta = 0.5774$. The annual rates are

$$
\dot\alpha = 49.85''\,(0.9175 + 0.3978\times0.7071\times0.5774) = 53.8''\ \text{per year}, \qquad
\dot\delta = 49.85''\times0.3978\times0.7071 = 14.0''\ \text{per year}.
$$

In 50 years the right ascension grows by $2690''$, which in time units ($15''$ per second) is $179\unit{s}$, almost exactly three minutes, and the declination grows by $701''$, nearly twelve arcminutes. Both are larger than the field of view of many research instruments, so pointing a telescope with an old catalogue without precessing the coordinates would miss small targets entirely.

A check on the small-angle formulae is to do the rotation exactly: convert the star to ecliptic coordinates, add $50p$ to its longitude, and convert back.

```python
import numpy as np
p, eps, a, d = 360 * 3600 / 26000, np.radians(23.44), np.radians(45), np.radians(30)
R = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]])
x, y, z = R @ [np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]
lam, beta = np.arctan2(y, x) + np.radians(50 * p / 3600), np.arcsin(z)
u = R.T @ [np.cos(beta) * np.cos(lam), np.cos(beta) * np.sin(lam), np.sin(beta)]
print(f"exact: d_alpha {np.degrees(np.arctan2(u[1], u[0]) - a) * 3600:.0f} arcsec, "
      f"d_delta {np.degrees(np.arcsin(u[2]) - d) * 3600:.0f} arcsec")
```

```output
exact: d_alpha 2696 arcsec, d_delta 696 arcsec
```

The exact result differs from the linear one by less than one per cent, as it should for a rotation of only 0.7 degrees.

## Nutation

The lunisolar torque is not constant. The Sun's pull on the bulge vanishes at the equinoxes and peaks at the solstices, the Moon's varies through the month, and the plane of the Moon's orbit itself turns round slowly. The axis therefore nods about its mean cone with a set of periodic terms, together called nutation; the largest has a period of 18.6 years and is tied to the slow turning of the Moon's orbital plane. Nutation is far smaller than the accumulated precession over a few decades, but it cannot be ignored at the arcsecond level. Modern precession and nutation models are tested against very long baseline interferometry of distant radio sources, to the level of thousandths of an arcsecond, with remaining differences attributed partly to Earth's fluid core, which the rigid-top picture leaves out.

## Checks and limiting cases

If the obliquity were zero, the bulge would lie in the ecliptic and the averaged torque would vanish: no precession. In the formulae, $\varepsilon = 0$ gives $\dot\delta = 0$ and $\dot\alpha = p$, a mere relabelling of longitudes, and the driving torque itself vanishes. If Earth were spherical there would be no bulge to pull on, and again no lunisolar precession. Over a full cycle the formula for $\dot\delta$ averages to zero for every star, as it must, since after 26,000 years the pole returns to its starting point. And the zodiac check: in 2,000 years the equinox moves by $2000 \times 49.8'' = 27.7^\circ$, about the $30^\circ$ width of one sign, which is why the astrological signs and the constellations of the same names no longer coincide.

## Common misconceptions

Precession does not change the obliquity: the cone keeps its opening angle, and the separate, slow oscillation of the obliquity is caused by planetary perturbations of Earth's orbit. Precession is not the free wobble of a rigid body, which would happen without any torque and has a much shorter period. The precession of the equinoxes is also distinct from the precession of the perihelion of Earth's orbit, although both combine in climate work to set the date of perihelion relative to the seasons. Finally, the drift is a motion of the coordinate system, not of the stars: the stars' own motions are described by [proper motion](proper-motion-and-space-velocity.md).

## Connections

This page applies the mechanics of the [symmetric top and its precession](../../mechanics/rigid-body/precession-and-nutation.md) to Earth and uses the geometry of [the ecliptic and the Sun's annual motion](ecliptic-and-the-annual-motion-of-the-sun.md). Correcting catalogue positions for precession is part of the chain of [transformations between celestial coordinate systems](coordinate-transformations-on-the-sky.md), and the moving equinox underlies the definition of [sidereal time](sidereal-time.md). The *astronomical reference frames* page explains how modern astronomy avoids a moving reference altogether by tying coordinates to distant quasars, and the slow change in the season of perihelion matters for [the seasons](seasons.md) over tens of thousands of years.
