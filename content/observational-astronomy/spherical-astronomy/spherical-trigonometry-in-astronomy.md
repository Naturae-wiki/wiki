---
id: observational-astronomy/spherical-astronomy/spherical-trigonometry-in-astronomy
title: Spherical trigonometry in astronomy
summary: Triangles drawn on the celestial sphere, the spherical cosine and sine rules derived from vectors, spherical excess, and how they give the angle between two stars from their right ascension and declination.
prerequisites: [observational-astronomy/spherical-astronomy/celestial-sphere]
tags: [astronomy, spherical-astronomy, geometry]
aliases: [trigonometria sferica, triangolo sferico, triangolo astronomico]
references:
  - title: "Astronomy 2e, Appendix: The Brightest Twenty Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m60003/index.cnxml
    license: CC-BY-4.0
    note: Took the J2000 right ascensions and declinations of Betelgeuse, Rigel, Vega, Deneb and Altair used in the worked examples.
  - title: "Determining the Qibla Direction by Astronomical and Geometrical Methods"
    author: Abdullah
    url: https://arxiv.org/abs/2512.03271
    license: CC-BY-4.0
    note: Checked the use of the spherical law of cosines on a unit sphere to find directions between two points given by latitude and longitude.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every position on the [celestial sphere](celestial-sphere.md) is a direction, so every question about the sky that involves two or three directions at once is a question about a triangle drawn on a sphere. How far apart are two stars? In which direction does one lie from the other? How high will a star be at a given hour? Plane trigonometry gives wrong answers as soon as the triangle is more than a few degrees across, because the sides are arcs of great circles, not straight lines. Spherical trigonometry supplies the replacements: a cosine rule and a sine rule that hold on the sphere and reduce to the familiar plane rules when the triangle is small.

## Spherical triangles and what their sides mean

A great circle is the intersection of the sphere with a plane through its centre; the celestial equator, the meridian and every hour circle are great circles. A spherical triangle is the figure bounded by arcs of three great circles joining three points $A$, $B$, $C$. On a unit sphere the length of an arc equals the angle it subtends at the centre, so the sides $a$, $b$, $c$ (opposite $A$, $B$, $C$) are themselves angles, measured in degrees or radians. The angle of the triangle at a vertex, written with the vertex letter, is the angle between the two planes of the great circles that meet there.

Unlike a plane triangle, a spherical triangle has angles that add up to more than $180^\circ$. The excess $E = A + B + C - \pi$ is positive, and on a sphere of radius $R$ the area of the triangle is $E R^2$. Each side is taken between $0$ and $\pi$, the shorter way round.

The triangle astronomers use most often has one vertex at the north celestial pole $P$ and the other two at objects $X_1$ and $X_2$. The side from the pole to an object with declination $\delta$ is the polar distance $90^\circ - \delta$, and the angle at the pole is the difference of right ascensions $\Delta\alpha$, because hour circles through the two objects meet at the pole at exactly that angle. The third side is the angular separation $\theta$ we usually want.

![A spherical triangle with one vertex at the north celestial pole P and the others at two stars X1 and X2. The two blue sides from the pole have lengths 90 degrees minus each star's declination, the angle between them at P is the difference in right ascension, and the red side is the separation theta found with the cosine rule.](../../../figures/observational-astronomy/spherical-astronomy/pole-star-triangle.svg)

## Deriving the cosine and sine rules

Place the triangle on a unit sphere with centre $O$ and write the vertices as unit vectors $\vec A$, $\vec B$, $\vec C$. By the definition of the sides, $\vec B \cdot \vec C = \cos a$, $\vec C \cdot \vec A = \cos b$ and $\vec A \cdot \vec B = \cos c$.

Choose axes with $\vec A$ along $z$ and $\vec B$ in the $xz$ plane. Then $\vec A = (0, 0, 1)$ and $\vec B = (\sin c, 0, \cos c)$. The point $C$ lies at angular distance $b$ from $A$, and the plane $AOC$ makes the angle $A$ with the plane $AOB$, so $\vec C = (\sin b\cos A,\ \sin b\sin A,\ \cos b)$. Taking the dot product,

$$
\cos a = \vec B\cdot\vec C = \sin c\,\sin b\,\cos A + \cos c\,\cos b .
$$

This is the spherical cosine rule:

$$
\cos a = \cos b\,\cos c + \sin b\,\sin c\,\cos A .
$$

For the sine rule, solve the cosine rule for $\cos A$, square it and form $\sin^2 A = 1 - \cos^2 A$:

$$
\sin^2 A = \frac{\sin^2 b\,\sin^2 c - (\cos a - \cos b\cos c)^2}{\sin^2 b\,\sin^2 c}.
$$

Expanding the numerator with $\sin^2 = 1 - \cos^2$ gives $1 - \cos^2 a - \cos^2 b - \cos^2 c + 2\cos a\cos b\cos c$, which is symmetric in $a$, $b$, $c$. Dividing both sides by $\sin^2 a$ therefore gives an expression that is the same whichever vertex we started from, so

$$
\frac{\sin A}{\sin a} = \frac{\sin B}{\sin b} = \frac{\sin C}{\sin c}.
$$

Both rules relate angles only, so they are dimensionless on any sphere.

## Angular separation from equatorial coordinates

Apply the cosine rule to the pole triangle: the sides adjacent to $P$ are $90^\circ - \delta_1$ and $90^\circ - \delta_2$, the angle between them is $\Delta\alpha$, and $\cos(90^\circ - \delta) = \sin\delta$. The separation $\theta$ obeys

$$
\cos\theta = \sin\delta_1\,\sin\delta_2 + \cos\delta_1\,\cos\delta_2\,\cos\Delta\alpha .
$$

The same formula with latitude and longitude gives the great-circle distance between two places on Earth, and with ecliptic or galactic coordinates in place of equatorial ones it gives separations in those systems. The sine rule then gives the position angle, the direction of one object from the other measured from north through east.

## Worked example: Orion's shoulder and foot

The J2000 coordinates of Betelgeuse are $\alpha = 5^\mathrm{h}\,55.2^\mathrm{m}$, $\delta = +7^\circ 24'$, and of Rigel $\alpha = 5^\mathrm{h}\,14.5^\mathrm{m}$, $\delta = -8^\circ 12'$. The difference in right ascension is $40.7^\mathrm{m}$, which at $15^\circ$ per hour is $\Delta\alpha = 10.175^\circ$. In decimal degrees $\delta_1 = 7.400^\circ$ and $\delta_2 = -8.200^\circ$. Then

$$
\cos\theta = \sin 7.4^\circ\,\sin(-8.2^\circ) + \cos 7.4^\circ\cos 8.2^\circ\cos 10.175^\circ = -0.01837 + 0.96610 = 0.94773,
$$

so $\theta = 18.61^\circ$. For a triangle this small a flat-sky estimate, $\theta^2 \approx (\Delta\alpha\cos\bar\delta)^2 + (\Delta\delta)^2$ with $\bar\delta$ the mean declination, gives $18.62^\circ$, already close. Notice that $\Delta\alpha$ is multiplied by $\cos\bar\delta$: an hour of right ascension spans $15^\circ$ of arc only on the equator.

For a larger figure, take the Summer Triangle of Vega, Deneb and Altair. The code below finds its sides with the cosine rule, its angles by solving the cosine rule for the angle, and checks the sine rule and the excess.

```python
import numpy as np
r = np.radians
stars = {"Vega": (18 + 36.9/60, 38 + 47/60), "Deneb": (20 + 41.4/60, 45 + 17/60),
         "Altair": (19 + 50.8/60, 8 + 52/60)}
def sep(s, t):
    (a1, d1), (a2, d2) = [(r(15 * h), r(d)) for h, d in (stars[s], stars[t])]
    return np.arccos(np.sin(d1)*np.sin(d2) + np.cos(d1)*np.cos(d2)*np.cos(a1 - a2))
a, b, c = sep("Deneb", "Altair"), sep("Vega", "Altair"), sep("Vega", "Deneb")
ang = lambda o, x, y: np.arccos((np.cos(o) - np.cos(x)*np.cos(y)) / (np.sin(x)*np.sin(y)))
A, B, C = ang(a, b, c), ang(b, c, a), ang(c, a, b)
print("sides deg:", np.round(np.degrees([a, b, c]), 2))
print("angles deg:", np.round(np.degrees([A, B, C]), 2))
print("sine rule:", np.round([np.sin(a)/np.sin(A), np.sin(b)/np.sin(B), np.sin(c)/np.sin(C)], 4))
print("excess deg:", round(float(np.degrees(A + B + C) - 180), 2))
```

```output
sides deg: [38.02 34.2  23.85]
angles deg: [82.06 64.68 40.56]
sine rule: [0.6218 0.6218 0.6218]
excess deg: 7.3
```

The angles add to $187.3^\circ$. The excess of $7.3^\circ$, or $0.127\ \mathrm{sr}$, is the solid angle the triangle covers, about $418$ square degrees. A protractor on a flat star chart would have suggested $180^\circ$ and hidden this.

## Checks and the plane limit

For a triangle with sides much smaller than a radian, expand $\cos x \approx 1 - x^2/2$ and $\sin x \approx x$. The cosine rule becomes $1 - a^2/2 \approx (1 - b^2/2)(1 - c^2/2) + bc\cos A$; dropping fourth-order terms leaves $a^2 = b^2 + c^2 - 2bc\cos A$, the plane cosine rule. The sine rule becomes $\sin A / a = \sin B / b$, also the plane result, and the excess tends to zero as the area shrinks. In the pole triangle, setting $\Delta\alpha = 0$ gives $\cos\theta = \cos(\delta_1 - \delta_2)$, so two objects on the same hour circle are separated by their difference in declination, as they should be.

A practical check concerns precision. For separations of an arcsecond, $1 - \cos\theta \approx 1.2\times10^{-11}$. Ordinary double-precision arithmetic stores $\cos\theta$ to about 16 significant digits, so only about five of them describe the departure from 1, and the arccosine returns $\theta$ with most of its precision lost. Astrometric software uses the haversine form, built on $\sin^2(\theta/2)$, or an arctangent of the cross and dot products, for that reason.

## Common pitfalls

The most frequent mistake is subtracting right ascensions and treating the result as an arc on the sky without the factor $\cos\delta$; near the pole two stars an hour apart in right ascension can be very close together. A second is using the sine rule to find an angle: $\sin A$ does not tell an acute angle from its supplement, so the cosine rule, or a check on which side is longest, must settle the ambiguity. A third is forgetting that the sides of a spherical triangle are angles, and adding them to linear distances.

## Where this is used

The pole triangle extended to the zenith becomes the astronomical triangle linking hour angle, declination, altitude and azimuth, the basis of *diurnal motion* and of *transformations between celestial coordinate systems*. The same separations are needed for proper motions, for the [aberration of starlight](aberration-of-starlight.md), and for the Sun's position along the ecliptic in *the ecliptic and the Sun's annual motion*.
