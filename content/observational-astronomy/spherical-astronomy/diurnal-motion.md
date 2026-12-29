---
id: observational-astronomy/spherical-astronomy/diurnal-motion
title: Diurnal motion, rising and setting
summary: The apparent daily rotation of the sky about the celestial poles, circumpolar stars, the hour angle as a clock, and how to compute when and where a star rises, culminates and sets.
prerequisites: [observational-astronomy/spherical-astronomy/celestial-sphere, astrophysics/observational-foundations/celestial-coordinates]
tags: [astronomy, spherical-astronomy, positional-astronomy]
aliases: [moto diurno, sorgere e tramontare degli astri, angolo orario]
references:
  - title: "The Sky Above"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59770/index.cnxml
    license: CC-BY-4.0
    note: Checked the sky at the pole and equator, pole altitude equal to latitude, circumpolar zones at 38 degrees north and the Sun rising about 4 minutes later each day relative to the stars.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Watch the sky for a few hours and it turns as one rigid body. Every star keeps its place relative to the others while the whole pattern wheels about a fixed point, the celestial pole, carrying stars up over the eastern horizon, across the meridian and down in the west. This is **diurnal motion**, and it is nothing but Earth's rotation seen from the inside. Because the motion is a uniform rotation about a known axis, it can be turned into a clock: the angle through which the sky has turned since a star crossed the meridian, the hour angle, tells you where that star is, and a single spherical-triangle formula tells you when it will rise and set and how high it will climb.

## A rigid rotation about the pole

On the [celestial sphere](celestial-sphere.md) each star stays at a fixed declination $\delta$ while Earth turns, so its daily path is a small circle parallel to the celestial equator, of angular radius $90^\circ - \delta$ around the north celestial pole. For an observer at latitude $\varphi$ the pole stands at altitude $\varphi$ above the north point of the horizon, so the circles are tilted with respect to the horizon by $90^\circ - \varphi$. That tilt decides everything. A circle that lies entirely above the horizon belongs to a circumpolar star, one entirely below belongs to a star that is never seen, and a circle that the horizon cuts belongs to a star that rises and sets. The horizon cuts the celestial equator exactly in half, which is why a star on the equator is up for half the day at every latitude except the poles, where the equator lies along the horizon.

The rotation rate is set by one turn of Earth relative to the stars, the **sidereal day**. The solar day is longer because Earth moves along its orbit by about one degree a day, so the Sun drifts east among the stars and the planet has to turn a little more than once to bring it back to the meridian. In one year Earth makes one more turn relative to the stars than relative to the Sun. With $N = 365.2422$ solar days in a year there are $N+1$ sidereal days in the same time, so

$$
t_\text{sid} = \frac{N}{N+1}\times 24\unit{h} = 23.934\unit{h} \approx 23\unit{h}\ 56.1\unit{min}.
$$

A star therefore rises about $3.9$ minutes earlier each solar day, and the night sky at a given clock time shifts westward through the year.

## The hour angle as a clock

The natural coordinate for diurnal motion is the **hour angle** $H$, measured along the celestial equator westward from the meridian to the star's hour circle, in hours from $0$ to $24$ (or $-12$ to $+12$, negative meaning east of the meridian). As defined in [celestial coordinates](../../astrophysics/observational-foundations/celestial-coordinates.md), it is linked to right ascension $\alpha$ by the local sidereal time, $H = \text{LST} - \alpha$. Because LST advances by exactly $24$ sidereal hours per sidereal day, $H$ grows uniformly at $15^\circ$ per sidereal hour for every star. The star crosses the meridian (upper culmination) at $H = 0$, when $\text{LST} = \alpha$, and is at lower culmination, below the pole, at $H = 12\unit{h}$.

The altitude $h$ follows from the spherical triangle formed by the pole, the zenith and the star. Its sides are $90^\circ - \varphi$ (pole to zenith), $90^\circ - \delta$ (pole to star) and $90^\circ - h$ (zenith to star), and the angle at the pole is $H$. The spherical law of cosines for the side opposite that angle gives

$$
\cos(90^\circ - h) = \cos(90^\circ-\varphi)\cos(90^\circ-\delta) + \sin(90^\circ-\varphi)\sin(90^\circ-\delta)\cos H,
$$

that is,

$$
\sin h = \sin\varphi\,\sin\delta + \cos\varphi\,\cos\delta\,\cos H .
$$

At $H = 0$ the right-hand side becomes $\cos(\varphi - \delta)$, so the altitude at upper culmination is $h_\text{max} = 90^\circ - |\varphi - \delta|$, the result already found geometrically on the celestial-sphere page.

![Altitude against hour angle over one sidereal day for stars of declination +60, +20, 0, −20 and −45 degrees seen from latitude 38 degrees north, computed from the altitude formula. Each curve peaks at the meridian, H = 0; the +60 degree star never drops below the horizon, the equatorial star spends exactly 12 hours above it, and southern stars spend progressively less.](../../../figures/observational-astronomy/spherical-astronomy/diurnal-arcs.svg)

## Rising and setting

A star rises or sets when its centre crosses the geometric horizon, $h = 0$. Putting $\sin h = 0$ in the altitude formula gives the hour angle of setting $H_0$:

$$
\cos H_0 = -\tan\varphi\,\tan\delta .
$$

The star sets at $H = +H_0$ and rises at $H = -H_0$, symmetric about the meridian, so it spends $2H_0$ above the horizon. This interval is the *diurnal arc*; with $H_0$ in degrees, the time above the horizon is $2H_0/15$ sidereal hours. In local sidereal time the events happen at $\text{LST}_\text{rise} = \alpha - H_0$ and $\text{LST}_\text{set} = \alpha + H_0$.

The formula has a solution only when $|\tan\varphi\tan\delta| \le 1$. If $\tan\varphi\tan\delta > 1$, which for a northern observer means $\delta > 90^\circ - \varphi$, the cosine would have to exceed one in magnitude on the negative side: the star never sets. If $\tan\varphi\tan\delta < -1$, meaning $\delta < -(90^\circ - \varphi)$, it never rises. These are the circumpolar conditions written as a failure of the rising equation.

Where on the horizon does the star rise? At $h = 0$ the triangle has a side of $90^\circ$ from zenith to star, and the cosine rule for the side from pole to star gives $\sin\delta = \cos\varphi\cos A$, where $A$ is the azimuth measured from north. So

$$
\cos A_\text{rise} = \frac{\sin\delta}{\cos\varphi},
$$

with the rising point in the east ($A$ between $0^\circ$ and $180^\circ$) and the setting point at $360^\circ - A$, its mirror image in the west. A star on the celestial equator rises due east and sets due west from any latitude except the poles.

## Worked example from San Francisco

Take the latitude used by OpenStax, $\varphi = 38^\circ$ N, and two illustrative stars at $\delta = +20^\circ$ and $\delta = -20^\circ$.

For $\delta = +20^\circ$: $\tan 38^\circ = 0.7813$ and $\tan 20^\circ = 0.3640$, so $\cos H_0 = -0.2844$ and $H_0 = 106.5^\circ = 7.10\unit{h}$. The star is above the horizon for $14.20$ sidereal hours. Its rising azimuth is $\cos A = \sin 20^\circ/\cos 38^\circ = 0.3420/0.7880 = 0.4340$, so $A = 64.3^\circ$, about $26^\circ$ north of east. It culminates at $90^\circ - 38^\circ + 20^\circ = 72^\circ$ in the south.

For $\delta = -20^\circ$ the signs flip: $\cos H_0 = +0.2844$, $H_0 = 73.5^\circ = 4.90\unit{h}$, $9.80$ hours above the horizon, rising at $A = 115.7^\circ$, $26^\circ$ south of east, and culminating at only $32^\circ$. The two arcs add up to $24$ hours, because the declinations are equal and opposite: the horizon cuts the two mirror-image circles into complementary pieces.

To time the events, suppose the first star has $\alpha = 3\unit{h}\ 00\unit{min}$ (an illustrative value). It rises when $\text{LST} = 3.00 - 7.10 = -4.10\unit{h}$, that is $19.90\unit{h} = 19\unit{h}\ 54\unit{min}$ of sidereal time, and sets at $\text{LST} = 10.10\unit{h} = 10\unit{h}\ 06\unit{min}$. Converting LST to civil time needs the date and longitude, which the page on *astronomical time scales* explains.

```python
import numpy as np
phi, r = 38.0, np.radians
for dec in (20.0, -20.0):
    H0 = np.degrees(np.arccos(-np.tan(r(phi)) * np.tan(r(dec))))
    A = np.degrees(np.arccos(np.sin(r(dec)) / np.cos(r(phi))))
    print(f"dec {dec:+.0f}: H0 = {H0/15:.2f} h, up {2*H0/15:.2f} h, rises at azimuth {A:.1f}")
```

```output
dec +20: H0 = 7.10 h, up 14.20 h, rises at azimuth 64.3
dec -20: H0 = 4.90 h, up 9.80 h, rises at azimuth 115.7
```

## Checks at special latitudes

At the equator, $\varphi = 0$, $\tan\varphi = 0$, so $\cos H_0 = 0$ and $H_0 = 6\unit{h}$ for every declination: each star is up for exactly twelve hours and rises perpendicular to the horizon, as OpenStax describes. The rising azimuth becomes $\cos A = \sin\delta$, so a star rises $\delta$ degrees north of east. At the North Pole, $\tan\varphi \to \infty$: the product $\tan\varphi\tan\delta$ is infinitely large for any $\delta \ne 0$, so every northern star is circumpolar and every southern one invisible, and stars move parallel to the horizon at constant altitude $h = \delta$. Setting $\delta = 0$ at any intermediate latitude gives $H_0 = 6\unit{h}$ and $A = 90^\circ$, the equator split evenly by the horizon.

A useful rate also drops out. Differentiating the altitude formula at the horizon for an equatorial star, $\dd h/\dd t = 15^\circ\unit{h^{-1}}\times\cos\varphi$, about $11.8^\circ$ per hour at $38^\circ$ N. Near the poles stars skim along the horizon, which is why twilight lasts much longer at high latitudes than in the tropics.

## Common mistakes

The formulas give the rising of a point at the geometric horizon. Real observations differ: atmospheric refraction lifts objects near the horizon by a fraction of a degree, so they appear minutes before the geometric rising, and for the Sun and Moon the convention refers to the upper limb, not the centre. These corrections are treated with *atmospheric refraction and extinction*. Mountains and the observer's height change the visible horizon too.

The hour angle runs on sidereal time, not civil time. Using $15^\circ$ per solar hour introduces an error of about four minutes per day that accumulates quickly. Mixing up the direction of $H$, which grows westward, with right ascension, which grows eastward, swaps rising and setting.

The Sun, Moon and planets are not fixed on the sphere. Their declinations change during the day, the Moon's noticeably, so for them the rising formula must be iterated with updated coordinates. A star's rising and setting are symmetric about the meridian; the Moon's in general are not.

Finally, circumpolar does not mean always visible: a circumpolar star is above the horizon all day, but it is seen only when the sky is dark.

## Connections

This page puts the static picture of the [celestial sphere](celestial-sphere.md) into motion using the hour angle from [celestial coordinates](../../astrophysics/observational-foundations/celestial-coordinates.md). The altitude formula is one case of the general *transformations between celestial coordinate systems*. Rising and setting times of the Sun and Moon need the corrections of *atmospheric refraction and extinction* and the time systems of *astronomical time scales*; the planning of any night's observing, from airmass to the visibility of a target through the year, starts from the diurnal arc computed here.
