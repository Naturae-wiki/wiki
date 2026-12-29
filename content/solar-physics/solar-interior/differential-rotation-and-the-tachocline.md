---
id: solar-physics/solar-interior/differential-rotation-and-the-tachocline
title: Differential rotation and the tachocline
summary: How the Sun's rotation varies with latitude and depth and the thin shear layer at the base of the convection zone.
prerequisites: [solar-physics/solar-interior/solar-convection-zone]
tags: [solar-physics, rotation, tachocline, helioseismology, thermal-wind]
aliases: [rotazione differenziale, tacoclino, rotazione solare]
references:
  - title: Dynamics of Large-Scale Solar Flows
    author: H. Hotta, Y. Bekki, L. Gizon, Q. Noraz and M. Rast
    url: https://doi.org/10.1007/s11214-023-01021-6
    license: CC-BY-4.0
    note: Checked the internal rotation profile, both shear layers, tilt of the contours, meridional flow, thermal wind balance, Rossby number and problems of simulations.
  - title: Dynamics of the Tachocline
    author: A. Strugarek, B. Belucz, A. S. Brun, M. Dikpati and G. Guerrero
    url: https://doi.org/10.1007/s11214-023-01027-0
    license: CC-BY-4.0
    note: Checked the 430 nHz interior, position, shape and thickness of the tachocline, radiative spreading and the confinement scenarios.
  - title: Astronomy 2e, The Solar Cycle
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Checked Galileo's observation of 1612 and the rotation periods at the equator and at latitudes 40 and 80 degrees.
  - title: Solar rotation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Solar_rotation
    license: CC-BY-SA-4.0
    note: Checked the equatorial periods of 24.47 and 25.67 days and the synodic period of 26.24 days.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Sun does not turn like a solid ball. Gas at the equator completes a turn in about 25 days, while gas near the poles needs more than a month. This **differential rotation** is possible because the Sun is a fluid. It continues all the way through the [convection zone](solar-convection-zone.md), and then something surprising happens. In a layer thinner than 5 percent of the Sun's radius the differences vanish, and everything below turns almost as one rigid body. The layer is the **tachocline**, from the Greek for "speed" and "slope". Two questions run through this page: what keeps the equator ahead, and why is the transition so thin?

## Rotation at the surface

Galileo showed in 1612, by following sunspots, that the Sun rotates in about a month. Today the speed is also measured directly, from the Doppler shift between the approaching and the receding edge. Typical periods relative to the stars (*sidereal* periods) are

| Latitude | Period (days) | Rate $\Omega/2\pi$ (nHz) |
|---|---|---|
| 0° | 25.7 | 451 |
| 40° | 28 | 413 |
| 80° | 36 | 322 |

A rate of one nanohertz is one turn in $10^9\unit s$, about 32 years. The equator moves at $2\pi R/P = 2.0\unit{km/s}$. Methods disagree slightly, because each follows gas or magnetic features at its own depth: published equatorial periods range from about 24.5 to 25.7 days.

An observer on Earth orbits in the same sense and sees slower rotation. The apparent (*synodic*) period satisfies $1/P_\text{syn} = 1/P-1/365.25\unit d$, so $24.47$ days becomes $26.2$ days.

The variation is smooth and is usually written with the latitude $\lambda$ as

$$
\frac{\Omega(\lambda)}{2\pi} = A+B\sin^2\lambda+C\sin^4\lambda .
$$

Even powers appear because the two hemispheres are nearly alike. Fitting the three rows of the table gives $A = 451$, $B = -59$ and $C = -77\unit{nHz}$. Extrapolated to the pole this is $315\unit{nHz}$, about 30 percent less than at the equator. Two spots that start on the same meridian, one at the equator and one at 40°, separate steadily, and the first laps the second after $1/(1/25.67-1/28) = 308$ days.

## Rotation inside, from sound waves

Below the surface we rely on [helioseismology](helioseismology.md). The Sun rings with sound waves, some running around it in the direction of rotation and some against it. Rotation carries both along, so one is seen at a slightly higher frequency than the other. For a pattern with $m$ wavelengths around the axis, the shift is roughly $m$ times the rotation rate, averaged over the region the wave visits: about $0.4\unit{\mu Hz}$ for $m = 1$, against wave frequencies near $3000\unit{\mu Hz}$. Different waves reach different depths and latitudes, and by comparing thousands of them the rate is reconstructed layer by layer, as described in [p-modes and helioseismic inversion](p-modes-and-helioseismic-inversion.md). The result has four parts:

- **Near-surface shear layer.** In the outer 4 percent of the radius, the rate rises inwards by about 5 percent at all latitudes.
- **Bulk of the convection zone.** The rate depends strongly on latitude and only weakly on depth. Surfaces of equal rate are roughly cones, whose sides lean about 25° from the rotation axis over a wide range of latitudes.
- **Tachocline.** Between about $0.68R$ and $0.73R$ the latitude differences disappear.
- **Radiative interior.** The rate is nearly uniform at about $430\unit{nHz}$, a period of 27 days. The innermost core is poorly known, since few observed waves are sensitive to it.

![Left: contours of the rotation rate in nanohertz over a quarter section of the Sun, nearly radial in the convection zone and crowded together in the shaded tachocline. Right: the rate against radius at three latitudes. The curves come from a smooth model built from the numbers on this page, not from an actual inversion.](../../../figures/solar-physics/solar-interior/solar-rotation-profile.svg)

## What keeps the equator ahead

Suppose rings of gas simply kept their angular momentum $\varpi^2\Omega$, with $\varpi$ the distance from the axis. Rings drifting towards the poles would speed up like a skater pulling in their arms, and mixing the gas would leave the *poles* fast. At the surface a slow **meridional flow** of 10 to 20 m/s does move gas polewards. Something must therefore carry angular momentum back to the equator, and that something is the convection.

Whether convection can do this depends on how strongly it feels the rotation, measured by the **Rossby number**

$$
\mathrm{Ro} = \frac{v}{2\Omega\ell},
$$

the ratio of the rotation time to the turnover time, up to a constant. For a *granule*, one of the small cells seen at the surface, $v = 2\unit{km/s}$ and $\ell = 240\unit{km}$, it is above 1000, and rotation is irrelevant. At the base of the convection zone the mixing-length estimates $v = 40\unit{m/s}$ and $\ell = 5.7\times10^7\unit m$ give $\mathrm{Ro}\approx0.13$. There the [Coriolis effect](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-effect.md) turns the flows. Gas that moves forwards, in the direction of rotation, is pushed away from the axis and so towards the equator, while gas that lags is pushed towards the pole. (Gas already moving towards the equator is turned backwards, so the shape of the cells matters: in simulations, long cells aligned north to south favour the first effect.) Fast gas going one way and slow gas the other transport angular momentum to the equator, even if no net mass moves. Simulations confirm the pattern: a strong rotational influence gives a fast equator, a weak one gives fast poles. Many of them, run with solar values, wrongly produce fast poles, a sign that real convection at depth differs from the simulated kind.

## Why the contours are cones and not cylinders

For slow, steady flow the forces in a meridional plane balance:

$$
\frac1\rho\nabla P = \vec g+\varpi\Omega^2\,\hat\varpi .
$$

Take the curl. Gravity drops out, since it derives from a potential. If density depended on pressure alone, the left side would also vanish, leaving $\partial\Omega^2/\partial z = 0$, with $z$ measured along the axis. The rate would then be constant on cylinders around the axis, a form of the *Taylor–Proudman theorem*. The Sun's contours are not cylinders, so density must vary along surfaces of equal pressure, which are nearly spheres. For an ideal gas a density deficit at given pressure is a temperature excess, and with colatitude $\theta$ (zero at the pole) the curl becomes the **thermal wind** equation

$$
\varpi\frac{\partial\Omega^2}{\partial z} = \frac{g}{rT}\left(\frac{\partial T}{\partial\theta}\right)_{P} .
$$

**Worked example.** How large a temperature difference do the cones need? If $\Omega$ depends on latitude only, moving along $z$ at fixed $\varpi = r\cos\lambda$ changes the latitude by $\partial\lambda/\partial z = \cos\lambda/r$. The left side is therefore $\cos^2\!\lambda\,\dd\Omega^2/\dd\lambda$. With $\dd\theta = -\dd\lambda$, integrating from equator to pole gives

$$
\frac{T_\text{pole}-T_\text{eq}}{T} = -\frac rg\int_0^{\pi/2}\cos^2\!\lambda\,\frac{\dd\Omega^2}{\dd\lambda}\,\dd\lambda .
$$

The code evaluates it at $r = 0.85R$, where the adiabatic formula of the convection zone page gives $T = 9.7\times10^5\unit K$.

```python
import numpy as np
lam = np.linspace(0, np.pi / 2, 2001)
u = np.sin(lam) ** 2
omega = 2 * np.pi * 1e-9 * (451 - 59 * u - 77 * u**2)
r = 0.85 * 6.957e8
g = 6.674e-11 * 1.989e30 / r**2
f = np.cos(lam) ** 2 * np.gradient(omega**2, lam)
ratio = -r / g * np.sum((f[1:] + f[:-1]) / 2 * np.diff(lam))
print(f"dT/T = {ratio:.1e}, dT = {ratio * 9.7e5:.1f} K")
```

```output
dT/T = 2.8e-06, dT = 2.7 K
```

A pole less than three kelvin warmer than the equator, out of a million, is enough to turn cylinders into cones. With contours leaning 25° from the axis, as observed, and not exactly radial, the same integral gives about 2 K. The sign can be checked by hand: $\Omega^2$ falls towards the pole, so the integral is negative and the pole is warmer. Such a contrast is far too small to measure directly at that depth.

## The tachocline

The tachocline is centred near $0.693R$ at the equator and $0.717R$ at higher latitudes, so it is slightly elongated towards the poles. At low latitudes it lies mostly below the convection zone, in stably stratified gas. The convection zone rotates faster than the interior near the equator and slower near the poles. In between, close to 35°, the radial shear changes sign.

The shear is large. In the bulk of the convection zone the equatorial rate is about $1.05\times451 = 473\unit{nHz}$. The $43\unit{nHz}$ excess over the interior corresponds at $0.7R$ to a speed difference of $130\unit{m/s}$, spread over less than $35\,000\unit{km}$. Gas at the top gains a full turn on gas at the bottom every $1/43\unit{nHz}$, about nine months. A magnetic field line that crosses the layer is wound up at that pace.

Its thinness is a puzzle. Conical rotation at the top needs the temperature differences of the last section. Radiation smooths them out, a slow circulation follows, and the shear should burrow downwards. Edward Spiegel and Jean-Paul Zahn, who analysed this in 1992, showed that the layer cannot be left to itself: over the Sun's age it should have spread by at least $0.3R$. Something confines it. Candidates are strong horizontal turbulence, a weak fossil magnetic field trapped in the radiative interior, and the oscillating field of the dynamo leaking in from above. The question is open.

## Common misconceptions

- **"The poles lag because of friction."** Friction would remove the differences. They persist because convection keeps rebuilding them.
- **"The core spins much faster."** Older models predicted that. Helioseismology finds nearly uniform rotation down to the region where the data become uncertain.
- **"The tachocline is the bottom of the convection zone."** It is defined by a change in rotation, the convection zone by a change in stability. They are neighbours that overlap only in part.
- **"The solar dynamo must sit in the tachocline."** The shear there is attractive for a dynamo, but some fully convective stars, which have no tachocline, also show magnetic cycles.

## Connections

This page uses the speeds and temperatures of the [convection zone](solar-convection-zone.md). The balance of forces is the one behind winds in [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md). Its main application is the *solar dynamo*, in which differential rotation stretches north-south magnetic field into strong east-west field.
