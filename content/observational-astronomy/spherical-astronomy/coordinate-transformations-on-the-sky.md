---
id: observational-astronomy/spherical-astronomy/coordinate-transformations-on-the-sky
title: Transformations between celestial coordinate systems
summary: How horizontal, equatorial, ecliptic and galactic coordinates are linked by rotations of axes, written as matrices that can be chained and inverted, with the matching spherical-trigonometry formulae and a worked chain from ecliptic to horizontal coordinates.
prerequisites: [observational-astronomy/spherical-astronomy/spherical-trigonometry-in-astronomy, observational-astronomy/spherical-astronomy/diurnal-motion]
tags: [astronomy, spherical-astronomy, coordinates, rotation-matrices]
aliases: [trasformazioni di coordinate celesti, coordinate celesti, matrici di rotazione]
references:
  - title: "Astronomy 2e, 2.1 The Sky Above"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59770/index.cnxml
    license: CC-BY-4.0
    note: Checked the definitions of the celestial equator, poles, ecliptic and its tilt of about 23.5 degrees, and of right ascension and declination.
  - title: "Insolation"
    author: Brian E. J. Rose (The Climate Laboratory)
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/insolation.ipynb
    license: CC-BY-4.0
    note: Checked the zenith-angle formula in latitude, declination and hour angle, the same relation as the altitude row of the equatorial to horizontal rotation.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every celestial coordinate system describes the same thing, a direction from the observer, and differs from the others only in which great circle it takes as its equator and which point on it as the zero of longitude. Changing from one system to another is therefore a rotation of axes, nothing more, plus in some cases a change in the sense in which longitude is counted. Once that is seen, all the conversion formulae of spherical astronomy collapse into one recipe: turn the two angles into a unit vector, multiply by a rotation matrix, and turn the vector back into two angles. The matrices can be multiplied together to chain conversions and transposed to invert them, which is how software does it. This page builds the recipe, gives the matrices for the common systems, and works one chain through by hand.

## Angles, vectors and the inverse step

A direction with longitude-like angle $\lambda$ and latitude-like angle $\beta$ in some frame is the unit vector

$$
\vec s = (\cos\beta\cos\lambda,\ \cos\beta\sin\lambda,\ \sin\beta),
$$

with $x$ towards the zero of longitude, $z$ towards the pole of the system and $y$ completing a right-handed set, so that longitude increases anticlockwise as seen from the pole. Going back, $\beta = \arcsin s_z$ and $\lambda = \operatorname{atan2}(s_y, s_x)$. The two-argument arctangent matters: $\arctan(s_y/s_x)$ alone cannot tell $\lambda = 30^\circ$ from $210^\circ$, a classic source of errors of exactly $180^\circ$. Latitude needs no such care because it lies between $-90^\circ$ and $+90^\circ$, where the arcsine is single-valued; near the poles, where $\arcsin$ loses precision, $\beta = \operatorname{atan2}(s_z, \sqrt{s_x^2+s_y^2})$ is the safer form.

## Elementary rotations

Rotating the coordinate axes changes the components of a fixed vector. Write $R_x(\theta)$ for the matrix

$$
R_x(\theta) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{pmatrix},
$$

and similarly $R_z(\theta)$ with the $2\times2$ block acting on $x$ and $y$. These matrices are orthogonal: their columns are orthonormal, so $R^{-1} = R^\mathsf{T}$, and the inverse of a rotation by $\theta$ is the rotation by $-\theta$. Lengths and angles between directions are preserved, which is why angular separations computed in any frame agree. A product of rotations is again a rotation, so a conversion from frame A to frame C through B is $M_{CA} = M_{CB}M_{BA}$, and the reverse conversion is $M_{AC} = M_{CA}^\mathsf{T}$. The determinant is $+1$; a matrix with determinant $-1$ would include a reflection, the signature of a longitude counted in the opposite sense.

## The matrices for the common systems

**Ecliptic to equatorial.** The two frames share the $x$ axis, pointing to the March equinox, which lies on both the ecliptic and the celestial equator. The equatorial pole is tilted from the ecliptic pole by the obliquity $\varepsilon$, so $\vec s_\text{eq} = R_x(\varepsilon)\,\vec s_\text{ecl}$. Writing out the $z$ component gives

$$
\sin\delta = \sin\beta\cos\varepsilon + \cos\beta\sin\varepsilon\sin\lambda ,
$$

which for the Sun, with $\beta = 0$, is the familiar $\sin\delta = \sin\varepsilon\sin\lambda$ of [the ecliptic and the Sun's annual motion](ecliptic-and-the-annual-motion-of-the-sun.md).

**Equatorial to hour angle.** The hour angle $H$ is measured westward from the meridian, right ascension eastward from the equinox, and they are related by [local sidereal time](sidereal-time.md), $H = \text{LST} - \alpha$. Because of the opposite senses, this step is a rotation by LST about the pole combined with the reflection $y \to -y$. In practice it is simplest to compute $H$ from the formula and then use $(H, \delta)$ as the input angles, with $y$ towards the west point.

**Hour angle to horizontal.** Both frames contain the meridian. The horizontal pole, the zenith, lies on the meridian $90^\circ - \phi$ from the celestial pole, where $\phi$ is the latitude. Measuring azimuth $A$ from north through east and altitude $a$ above the horizon, the rotation gives

$$
\begin{pmatrix} \cos a\cos A \\ \cos a\sin A \\ \sin a \end{pmatrix}
=
\begin{pmatrix} -\sin\phi & 0 & \cos\phi \\ 0 & -1 & 0 \\ \cos\phi & 0 & \sin\phi \end{pmatrix}
\begin{pmatrix} \cos\delta\cos H \\ \cos\delta\sin H \\ \sin\delta \end{pmatrix}.
$$

The bottom row, $\sin a = \sin\phi\sin\delta + \cos\phi\cos\delta\cos H$, is the altitude formula of [diurnal motion](diurnal-motion.md), and is the spherical cosine rule of [spherical trigonometry](spherical-trigonometry-in-astronomy.md) applied to the triangle pole, zenith, star. The $-1$ in the middle reflects the opposite senses of hour angle (westward) and azimuth (eastward); multiplying out shows that the determinant of the matrix is $\sin^2\phi + \cos^2\phi = +1$, so it is a proper rotation, as it must be.

**Equatorial to galactic.** The galactic frame is fixed relative to the stars but tilted strongly to the equator. Its matrix is a product of three elementary rotations, $R_z\,R_x\,R_z$, whose angles are fixed by convention through the equatorial coordinates of the north galactic pole and the galactic longitude of the north celestial pole. The values are tabulated for a given epoch and then the matrix is used exactly like the others.

![The chain of frames. Ecliptic, equatorial and galactic coordinates are linked by rotations through fixed angles, so they are fixed on the sky apart from the slow precession of the ecliptic and equatorial frames. The step to hour angle uses local sidereal time, and the step to horizontal coordinates tilts the axes by 90 degrees minus the latitude; these two steps depend on when and where the observer is.](../../../figures/observational-astronomy/spherical-astronomy/coordinate-rotation-chain.svg)

## Worked example: a planet from ecliptic to horizontal coordinates

Take a planet at ecliptic longitude $\lambda = 150^\circ$ and latitude $\beta = 1.5^\circ$, seen from latitude $\phi = 45^\circ$ at local sidereal time $8\unit{h}$ (values chosen for illustration), with $\varepsilon = 23.44^\circ$.

First, ecliptic to equatorial. The ecliptic vector is $(\cos 1.5^\circ\cos 150^\circ,\ \cos 1.5^\circ\sin 150^\circ,\ \sin 1.5^\circ) = (-0.8657, 0.4998, 0.0262)$. Applying $R_x(23.44^\circ)$ leaves $x$ alone and gives $y = 0.9175\times0.4998 - 0.3978\times0.0262 = 0.4482$ and $z = 0.3978\times0.4998 + 0.9175\times0.0262 = 0.2229$. Hence $\delta = \arcsin 0.2229 = 12.88^\circ$ and $\alpha = \operatorname{atan2}(0.4482, -0.8657) = 152.63^\circ = 10.175\unit{h}$. Note the quadrant: $x < 0$ and $y > 0$ put $\alpha$ in the second quadrant, where a bare arctangent would have returned $-27.4^\circ$.

Next, the hour angle: $H = 8 - 10.175 = -2.175\unit{h} = -32.6^\circ$, so the planet is east of the meridian and still rising towards culmination.

Last, horizontal coordinates: $\sin a = \sin 45^\circ\sin 12.88^\circ + \cos 45^\circ\cos 12.88^\circ\cos 32.6^\circ = 0.1576 + 0.5805 = 0.7381$, so $a = 47.6^\circ$. For azimuth, $\cos a\cos A = \cos 45^\circ\sin 12.88^\circ - \sin 45^\circ\cos 12.88^\circ\cos 32.6^\circ = -0.4230$ and $\cos a\sin A = -\cos 12.88^\circ\sin(-32.6^\circ) = 0.5257$, giving $A = \operatorname{atan2}(0.5257, -0.4230) = 128.8^\circ$, south-east, as expected for an object east of the meridian at a moderate declination.

```python
import numpy as np
c, s = np.cos, np.sin
r = np.radians
Rx = lambda t: np.array([[1, 0, 0], [0, c(t), -s(t)], [0, s(t), c(t)]])
lam, beta, eps, phi, lst = r(150), r(1.5), r(23.44), r(45), 8.0
v = Rx(eps) @ [c(beta) * c(lam), c(beta) * s(lam), s(beta)]
ra, dec = np.arctan2(v[1], v[0]) % (2 * np.pi), np.arcsin(v[2])
H = r(15 * lst) - ra
M = np.array([[-s(phi), 0, c(phi)], [0, -1, 0], [c(phi), 0, s(phi)]])
h = M @ [c(dec) * c(H), c(dec) * s(H), s(dec)]
print(f"RA {np.degrees(ra) / 15:.3f} h, dec {np.degrees(dec):.2f} deg")
print(f"alt {np.degrees(np.arcsin(h[2])):.1f} deg, az {np.degrees(np.arctan2(h[1], h[0])) % 360:.1f} deg")
```

```output
RA 10.175 h, dec 12.88 deg
alt 47.6 deg, az 128.8 deg
```

## Checks

Each matrix should reproduce known special cases. With $\varepsilon = 0$, $R_x$ is the identity and ecliptic and equatorial coordinates coincide. In the horizontal matrix, an object at the celestial pole ($\delta = 90^\circ$) comes out at $\sin a = \sin\phi$, altitude equal to latitude, and at $\cos a\cos A = \cos\phi > 0$, due north, as it must. At the north pole of Earth, $\phi = 90^\circ$, the bottom row gives $a = \delta$ for every hour angle: stars circle at constant altitude. A further check on any numerical implementation is to apply a matrix and then its transpose and recover the starting vector to rounding error.

## Common pitfalls

Mixing the senses of longitude is the most frequent mistake: hour angle and the usual azimuth run in opposite directions, and some fields measure azimuth from south rather than north, so a formula from one book can be off by $180^\circ$ in another's convention. A second is to forget the epoch. Equatorial and ecliptic coordinates refer to the equinox of a stated date, and over decades [precession](precession-of-the-equinoxes.md) moves it by arcminutes, so both input and matrix must refer to the same epoch. A third is to apply these rotations to apparent positions near the horizon without first removing [atmospheric refraction](atmospheric-refraction-and-extinction.md), which is not a rotation and raises low objects by up to a fraction of a degree.

## Connections

The rotations here formalise the spherical triangles of [spherical trigonometry](spherical-trigonometry-in-astronomy.md) and extend the hour-angle picture of [diurnal motion](diurnal-motion.md). The time-dependent link is [sidereal time](sidereal-time.md). The systems themselves are introduced in [celestial coordinates](../../astrophysics/observational-foundations/celestial-coordinates.md); the same machinery, with the equinox of date replaced by axes fixed to distant quasars, is the subject of the page on *astronomical reference frames*.
