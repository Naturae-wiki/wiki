---
id: observational-astronomy/spherical-astronomy/proper-motion-and-space-velocity
title: Proper motion and space velocity
summary: How the slow angular drift of a star across the sky is measured, converted with its distance into a transverse velocity, and combined with the Doppler radial velocity into the star's full motion through space.
prerequisites: [astrophysics/observational-foundations/celestial-coordinates, astrophysics/observational-foundations/astronomical-distances]
tags: [astronomy, astrometry, stellar-kinematics, spherical-astronomy]
aliases: [moto proprio, velocità spaziale]
references:
  - title: "Analyzing Starlight, Using Spectra to Measure Stellar Radius, Composition, and Motion"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59896/index.cnxml
    license: CC-BY-4.0
    note: Checked the definitions of proper motion, radial and transverse velocity and space velocity, units of arcseconds per year, and Barnard's Star as the largest proper motion.
  - title: "Celestial Distances, Surveying the Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59905/index.cnxml
    license: CC-BY-4.0
    note: Checked that one parsec is 206,265 AU, the distance at which the parallax is one arcsecond.
  - title: "The Sun: A Garden-Variety Star, Space Weather"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59884/index.cnxml
    license: CC-BY-4.0
    note: Checked the Earth-Sun distance of 1.496 x 10^8 km used for the 4.74 km/s conversion factor.
  - title: "Barnard's Star"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Barnard%27s_Star
    license: CC-BY-SA-4.0
    note: Checked proper motion 10.3 arcsec per year, distance 1.83 pc, radial velocity -110 km/s, transverse 90 and space velocity 142 km/s, closest approach 3.75 ly around 11,800 CE.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The stars are called fixed, but they are not. Each moves through space at tens of kilometres per second, and because they are so far away that motion shows up on the sky as an angular drift of at most about ten arcseconds per year, and far less for almost all stars. That drift is the **proper motion**. On its own it is only an angle per unit time. Combined with a distance it becomes a speed across the line of sight, and combined with the Doppler shift of the star's spectrum, which measures the speed along the line of sight, it gives the full three-dimensional **space velocity**. Proper motions are what let astronomers find nearby stars, trace moving groups and map how the Galaxy rotates.

## What is measured

Proper motion, written $\mu$, is the rate at which a star's position on the [celestial sphere](celestial-sphere.md) changes, measured relative to a frame of very distant objects that do not move appreciably. It is quoted in arcseconds per year, or milliarcseconds per year for most stars. Because positions are given in right ascension $\alpha$ and declination $\delta$, the motion has two components. The change in declination, $\mu_\delta = \dot\delta$, is already an angle on the sky. A change in right ascension is not: lines of constant $\alpha$ converge at the poles, so an interval $\Delta\alpha$ corresponds to an arc $\Delta\alpha\cos\delta$. Catalogues therefore give $\mu_{\alpha*} = \dot\alpha\cos\delta$, and the total proper motion is

$$
\mu = \sqrt{\mu_{\alpha*}^2 + \mu_\delta^2},
$$

with a position angle, measured from north through east, that gives the direction of travel.

Proper motion is not the only reason a star's position changes. Over a year a nearby star also traces a small ellipse caused by Earth's orbital motion, its parallax, as described in [astronomical distances](../../astrophysics/observational-foundations/astronomical-distances.md). The parallax repeats every year while the proper motion accumulates steadily, so observations spread over several years separate the two: the track of the star is a straight line with a periodic wobble on top.

## From angle to speed

A star at distance $d$ moving with speed $v_t$ perpendicular to the line of sight sweeps out an angle $\mu = v_t/d$ per unit time, in radians. Astronomers keep the convenient units: $\mu$ in arcseconds per year and $d$ in parsecs. The parsec is the distance at which one astronomical unit subtends one arcsecond, so a star at $d$ parsecs moving $\mu$ arcseconds per year moves $\mu d$ astronomical units per year across the line of sight. With $1\unit{AU} = 1.496\times10^{8}\unit{km}$ and one year $= 365.25\times86\,400\unit{s} = 3.156\times10^{7}\unit{s}$,

$$
1\ \mathrm{AU/yr} = \frac{1.496\times10^{8}\unit{km}}{3.156\times10^{7}\unit{s}} = 4.74\unit{km/s},
$$

so

$$
v_t = 4.74\,\mu\,d = 4.74\,\frac{\mu}{\varpi}\ \mathrm{km/s},
$$

where $\varpi = 1/d$ is the parallax in arcseconds. Dimensionally the factor $4.74$ carries the units: arcseconds and parsecs cancel by the definition of the parsec, leaving AU per year expressed in kilometres per second.

The **radial velocity** $v_r$ comes from the Doppler shift of spectral lines, $v_r = c\,\Delta\lambda/\lambda$ for speeds much less than $c$, positive when the star recedes. It needs no distance at all. The two components are perpendicular, so the space velocity relative to the Sun has magnitude

$$
v = \sqrt{v_r^2 + v_t^2},
$$

and makes an angle $\theta = \arctan(v_t/|v_r|)$ with the line of sight.

![The space velocity of Barnard's Star drawn to scale: the radial component of 110 kilometres per second points towards the Sun along the line of sight, the transverse component of about 90 kilometres per second is perpendicular to it, and their vector sum is the space velocity of about 142 kilometres per second.](../../../figures/observational-astronomy/spherical-astronomy/space-velocity-components.svg)

## How the motion changes with time

A star moving in a straight line at constant velocity does not keep a constant proper motion or radial velocity. With no force acting, its angular momentum about the Sun per unit mass, $d^2\dot\theta = d^2\mu$, is conserved: this is the statement that a straight line sweeps equal areas in equal times as seen from any point. Differentiating $\mu d^2 = \text{constant}$ with $\dot d = v_r$ gives

$$
\dot\mu = -\frac{2\mu v_r}{d}.
$$

An approaching star ($v_r < 0$) has a growing proper motion: this is the **perspective acceleration**, important for the nearest fast stars. The star passes closest to the Sun when its velocity is perpendicular to the line of sight. Measuring time from now, the separation is smallest at $t = -d\,v_r/v^2$, and the minimum distance is $d_\text{min} = d\,v_t/v$.

## Worked example: Barnard's Star

Barnard's Star has the largest proper motion of any star. Take $\mu = 10.3''/\mathrm{yr}$, distance $d = 1.83\unit{pc}$ (parallax $0.546''$) and radial velocity $v_r = -110\unit{km/s}$. Then

$$
v_t = 4.74 \times 10.3 \times 1.83 = 89.3\unit{km/s}, \qquad v = \sqrt{110^2 + 89.3^2} = 141.7\unit{km/s}.
$$

The star is coming towards us at an angle $\arctan(89.3/110) = 39^\circ$ to the line of sight. The same numbers give its future:

```python
import math
mu, d, vr = 10.3, 1.83, -110.0           # arcsec/yr, pc, km/s
vt = 4.74 * mu * d
v = math.hypot(vr, vt)
d_km = d * 206265 * 1.496e8
yr = 365.25 * 86400
t_min = -d_km * vr / v**2 / yr           # years until closest approach
d_min = d * vt / v                       # pc
mudot = -2 * mu * vr / d_km * yr         # arcsec per year per year
print(f"d = {d:.3f} pc, vt = {vt:.1f} km/s, v = {v:.1f} km/s")
print(f"closest approach {d_min:.2f} pc = {d_min*3.26:.2f} ly in {t_min:.0f} yr")
print(f"dmu/dt = {mudot:.5f} arcsec/yr^2")
```

```output
d = 1.830 pc, vt = 89.3 km/s, v = 141.7 km/s
closest approach 1.15 pc = 3.76 ly in 9801 yr
dmu/dt = 0.00127 arcsec/yr^2
```

In about ten thousand years the star should pass within about $3.8$ light-years of the Sun if its path stays straight, close to the published estimate of about $3.75$ light-years around the year 11,800; and its proper motion grows by about $1.3$ milliarcseconds per year every year, enough to be detected over decades.

## Checks and limiting cases

If the star moves straight towards us, $v_t = 0$, so $\mu = 0$ and $\dot\mu = 0$, and the closest approach is a collision at $d_\text{min} = 0$, as it must be. If it moves purely across the line of sight, $v_r = 0$: the star is already at closest approach, $t = 0$ and $d_\text{min} = d$. Doubling the distance at fixed $v_t$ halves $\mu$, which is why the stars with large proper motion are mostly nearby ones. As a check on scale, OpenStax notes that even Barnard's Star needs about 200 years to move by the width of the full Moon, about $1800''$; at $10.3''$ per year this takes $175$ years.

## Common mistakes

A large proper motion does not mean a fast star; it usually means a near one, and a distant star can move faster through space with a far smaller $\mu$. Forgetting the $\cos\delta$ factor overstates the motion in right ascension, badly so near the poles. Proper motion and radial velocity are measured relative to the Sun, which itself moves around the Galaxy, so the space velocity found here is heliocentric; motions relative to the local standard of rest or the Galactic centre need the Sun's own velocity removed. Finally, the straight-line extrapolation of the worked example ignores the Galaxy's gravity, which is a good approximation over thousands of years but not over millions.

## Connections

This page combines [celestial coordinates](../../astrophysics/observational-foundations/celestial-coordinates.md) with the distances of [astronomical distances](../../astrophysics/observational-foundations/astronomical-distances.md). The measurement itself is the subject of *measuring trigonometric parallax* and *space astrometry with Hipparcos and Gaia*, and the radial-velocity side is treated in *measuring radial velocities*. Later pages on stellar kinematics and Galactic rotation build on the space velocities defined here.
