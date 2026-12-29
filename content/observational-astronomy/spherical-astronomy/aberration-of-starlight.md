---
id: observational-astronomy/spherical-astronomy/aberration-of-starlight
title: Aberration of starlight
summary: The apparent shift of star positions caused by the observer's velocity, about 20.5 arcseconds for Earth's orbital motion, how it was discovered and its exact relativistic form.
prerequisites: [astrophysics/observational-foundations/celestial-coordinates, relativity/special-relativity/relativistic-velocity-addition]
tags: [astronomy, spherical-astronomy, aberration, special-relativity, astrometry]
aliases: [aberrazione della luce, aberrazione annua, aberrazione stellare]
references:
  - title: "Astronomical unit"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Astronomical_unit
    license: CC-BY-SA-4.0
    note: Checked the length of the au used to compute the Earth's orbital speed and the constant of aberration.
  - title: "Aberration (astronomy)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Aberration_(astronomy)
    license: CC-BY-SA-4.0
    note: Checked kappa = 20.49552 arcsec, diurnal 0.32 arcsec, secular part absorbed in positions, circle/line/ellipse paths, classical and relativistic formulas, Bradley 1725-1729.
  - title: "Surveying the Stars, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59905/index.cnxml
    license: CC-BY-4.0
    note: Checked that even the nearest stars have parallaxes of only a fraction of an arcsecond.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Walk through vertical rain and you have to tilt your umbrella forwards: in your own frame the drops arrive slanting towards you. Starlight behaves the same way. Because the Earth moves round the Sun at about $30\unit{km/s}$, a telescope must be tipped slightly in the direction of the Earth's motion to catch the light of a star, and every star appears displaced towards the point of the sky the Earth is heading for. The displacement is at most about $20.5$ arcseconds, small to the eye but many times the parallax of even the nearest stars, which is only a fraction of an arcsecond. As the direction of the Earth's velocity turns through the year, each star traces a small closed path on the sky. This effect is called the **aberration of starlight**.

## Definition and size

Let $\vec v$ be the velocity of the observer relative to a chosen frame, for example the barycentre of the Solar System, and let $\theta$ be the angle between $\vec v$ and the direction towards a star as it would be seen by an observer at rest in that frame. The moving observer sees the star at a smaller angle $\theta'$ from the direction of motion. To first order in $\beta = v/c$,

$$
\Delta\theta = \theta-\theta' \approx \beta\sin\theta .
$$

The shift is largest, equal to $\beta$ radians, for a star at right angles to the motion, and it vanishes for a star straight ahead or straight behind. For the Earth the speed is close to that of a circular orbit of radius $1\unit{au} = 1.496\times10^{8}\unit{km}$ covered in one year of $3.156\times10^7\unit{s}$, $v = 2\pi a/P = 29.79\unit{km/s}$, and the coefficient is the **constant of aberration**,

$$
\kappa = \frac{v}{c} = \frac{29.79\unit{km/s}}{299\,792.458\unit{km/s}} = 9.935\times10^{-5}\,\mathrm{rad} = 20.49'' .
$$

Three contributions are usually separated. *Annual aberration* comes from the orbital velocity and reaches $20.5''$. *Diurnal aberration* comes from the rotation of the Earth; the surface at the equator moves at $0.465\unit{km/s}$, giving at most $0.32''$, and less by a factor $\cos\phi$ at latitude $\phi$. *Secular aberration*, from the motion of the Solar System through the Galaxy, is nearly constant over centuries and so is absorbed into the catalogued positions themselves.

![Left, the velocity triangle: light falling at speed c and an observer moving at speed v combine so that the light seems to come from a direction tilted forwards by an angle alpha, exaggerated here. Right, the computed annual paths of three stars on the sky: a circle of radius 20.5 arcseconds at the ecliptic pole, and ellipses with the same long axis along the ecliptic but shorter minor axes at ecliptic latitudes 45 and 10 degrees.](../../../figures/observational-astronomy/spherical-astronomy/aberration-ellipses.svg)

## Derivation from velocity addition

Let frame $S$ be the barycentric frame and $S'$ the frame of the observer, moving with speed $v$ along the $x$ axis. In $S$ the star lies in the direction $(\cos\theta,\sin\theta)$ in the $xy$ plane, so a photon from it travels with velocity

$$
u_x = -c\cos\theta, \qquad u_y = -c\sin\theta .
$$

The [relativistic velocity addition](../../relativity/special-relativity/relativistic-velocity-addition.md) formulas give the photon's velocity in $S'$:

$$
u'_x = \frac{u_x - v}{1 - v u_x/c^2} = -c\,\frac{\cos\theta+\beta}{1+\beta\cos\theta}, \qquad
u'_y = \frac{u_y}{\gamma\,(1 - v u_x/c^2)} = -c\,\frac{\sin\theta}{\gamma\,(1+\beta\cos\theta)},
$$

with $\gamma = 1/\sqrt{1-\beta^2}$. One can check that $u_x'^2+u_y'^2 = c^2$, as it must be. The apparent direction of the star is minus the photon's velocity divided by $c$, so

$$
\cos\theta' = \frac{\cos\theta+\beta}{1+\beta\cos\theta}, \qquad
\sin\theta' = \frac{\sin\theta}{\gamma\,(1+\beta\cos\theta)} .
$$

This is the exact relativistic aberration formula. Expanding to first order in $\beta$, $\cos\theta' \approx \cos\theta + \beta\sin^2\theta$. Writing $\theta' = \theta-\Delta\theta$ and $\cos(\theta-\Delta\theta)\approx\cos\theta+\Delta\theta\sin\theta$ gives $\Delta\theta \approx \beta\sin\theta$, the result quoted above.

The pre-relativistic picture of light as particles adds velocities like vectors and gives $\tan\theta' = \sin\theta/(\cos\theta+\beta)$. This agrees with the exact formula to first order in $\beta$ and differs only at second order, by about $\tfrac14\beta^2\sin2\theta$. For the Earth that is at most about $0.5$ milliarcseconds, far below what eighteenth-century observers could see, but well above the precision of modern space astrometry, which therefore uses the full relativistic expression.

## The annual path of a star

Over a year the Earth's velocity turns once round the ecliptic plane, always roughly perpendicular to the direction of the Sun. A star at the ecliptic pole is always at right angles to $\vec v$, so it is always displaced by the full $\kappa$, and the direction of the displacement turns once a year: the star traces a circle of radius $20.5''$. A star on the ecliptic is displaced only along the ecliptic, back and forth by up to $\kappa$, and its path collapses to a line segment. In between, at ecliptic latitude $b$, the path is an ellipse with semi-major axis $\kappa$ parallel to the ecliptic and semi-minor axis $\kappa\sin b$. The figure shows these paths computed for three latitudes.

The parallax of a star also traces an ellipse with the same shape, but the two differ in two ways that let them be separated. Parallax depends on distance and is only a fraction of an arcsecond even for the nearest stars, whereas aberration is the same $20.5''$ for every star. And the phases differ by a quarter of a year: parallax shifts a star along the line from the Earth to the Sun, while aberration shifts it towards the Earth's velocity, which is perpendicular to that line in a nearly circular orbit.

## Discovery

The effect was found by James Bradley. From 1725 he and Samuel Molyneux measured the position of the bright star $\gamma$ Draconis in an attempt to detect its parallax. The observations showed an annual oscillation, but with the wrong timing for parallax: the extreme positions came three months away from those parallax predicts, and other stars showed the same constant regardless of distance. Bradley explained it in 1728 as the combination of the finite speed of light with the Earth's orbital motion, and presented the explanation to the Royal Society in January 1729. That explanation was direct evidence that the Earth moves round the Sun, and the measured size of the effect gave the ratio of the Earth's speed to the speed of light.

## Worked example: one star through the year

Take a star at ecliptic latitude $b = 51.5^\circ$, an illustrative value, and the orbital speed $v = 29.79\unit{km/s}$ found above.

The semi-major axis of its aberration ellipse is $\kappa = 20.49''$. The semi-minor axis is

$$
\kappa\sin b = 20.49''\times\sin51.5^\circ = 20.49''\times0.783 = 16.04'' .
$$

When the star is $45^\circ$ from the direction of motion, the first-order shift is $\Delta\theta = 20.49''\times\sin45^\circ = 14.49''$.

The diurnal aberration for an observer at latitude $45^\circ$ is at most $0.32''\times\cos45^\circ = 0.23''$, some sixty times smaller. Neither may be ignored in precise work: an error of $16''$ would put a star well outside the slit of a typical spectrograph.

```python
import numpy as np
c = 299792.458                           # km/s
v = 2 * np.pi * 149597870.7 / (365.25 * 86400)   # km/s
beta = v / c
arcsec = np.degrees(1) * 3600
th = np.radians(45.0)
exact = th - np.arccos((np.cos(th) + beta) / (1 + beta * np.cos(th)))
classical = th - np.arctan2(np.sin(th), np.cos(th) + beta)
print(f"kappa = {beta*arcsec:.2f} arcsec")
print(f"exact shift at 45 deg = {exact*arcsec:.4f} arcsec")
print(f"classical minus exact = {(classical-exact)*arcsec*1e3:.2f} mas")
```

```output
kappa = 20.49 arcsec
exact shift at 45 deg = 14.4902 arcsec
classical minus exact = -0.51 mas
```

The difference between the two formulas, half a milliarcsecond, matches the estimate $\tfrac14\beta^2$ at $\theta = 45^\circ$.

## Checks and limiting cases

For $\beta\to0$ the exact formula gives $\theta'=\theta$: no motion, no shift. For $\theta = 0$ or $\theta = \pi$ the star lies along the line of motion and $\theta' = \theta$ exactly, as symmetry requires. For $\beta\to1$, $\cos\theta'\to1$ for every $\theta$ other than $\pi$: a very fast observer sees nearly all the sky crowded into a small cap ahead, the *relativistic beaming* that also concentrates the radiation of fast-moving sources. The result is dimensionless, as an angle must be, since it depends only on the ratio $v/c$.

## Common misconceptions

Aberration is not parallax. It does not depend on the star's distance and tells nothing about it; it depends only on the observer's velocity at the moment of observation.

It is also not caused by the light travelling through the telescope tube while the tube moves, although that picture gives the right first-order answer. The effect is a property of directions in different frames and appears with any detector, including a bare lens or an interferometer.

The velocity that matters is the observer's velocity relative to the frame in which the reference directions are defined, not the velocity of the star. A uniformly moving star produces no aberration of its own; its motion shows up instead as *proper motion*.

## Connections

The page builds on [celestial coordinates](../../astrophysics/observational-foundations/celestial-coordinates.md), in which the displacements are expressed, and on relativistic velocity addition, which gives the exact formula. Catalogue positions are corrected for aberration together with *precession and nutation* and *atmospheric refraction* before they are compared with observations, and the correction is part of every modern astrometric reduction, from the ground-based *astrometry* of images to the space missions described in *space astrometry with Hipparcos and Gaia*. The same transformation of directions underlies the [relativistic Doppler effect](../../relativity/special-relativity/relativistic-doppler-effect.md), which changes the frequency of light where aberration changes its direction.
