---
id: extragalactic-astronomy/distances-and-scaling-relations/faber-jackson-relation-and-fundamental-plane
title: The Faber-Jackson relation and the fundamental plane
summary: Scaling relations of elliptical galaxies between velocity dispersion, size and surface brightness, and their link to the virial theorem.
prerequisites: [extragalactic-astronomy/galaxy-types/elliptical-galaxies, extragalactic-astronomy/distances-and-scaling-relations/extragalactic-distance-ladder]
tags: [extragalactic-astronomy, scaling-relations, distances, virial-theorem]
aliases: [relazione di Faber-Jackson, piano fondamentale delle galassie ellittiche]
references:
  - title: "Early-Type Galaxies: Elliptical and S0 Galaxies, or Fast and Slow Rotators"
    author: Michele Cappellari
    url: https://arxiv.org/abs/2503.02746
    license: CC-BY-4.0
    note: Checked the history of the relations, the virial prediction, the tilt and its cause, the MaNGA fundamental and mass planes with their scatter, and the virial factor 5.
  - title: "The DESI DR1 Peculiar Velocity Survey: Fundamental Plane Catalogue"
    author: C. E. Ross, C. Howlett, J. R. Lucey et al.
    url: https://arxiv.org/abs/2512.03226
    license: CC-BY-4.0
    note: Source of the plane coefficients, mean values, widths, units, sample size and the 26 percent distance error; checked the size of peculiar velocities.
  - title: Faber–Jackson relation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Faber%E2%80%93Jackson_relation
    license: CC-BY-SA-4.0
    note: Checked the 1976 discovery, Minkowski's earlier attempt and the different exponents for faint and luminous ellipticals.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The stars of a more luminous elliptical galaxy move faster. That is no surprise, since more light means more mass and stronger gravity. What is surprising is how orderly the connection is. If we know how fast the stars move and how bright the galaxy's surface is, we can predict its true size to about 25 percent, for galaxies that formed in very different ways. Such regularities are called **scaling relations**. They test ideas about the make-up of galaxies, and they measure distances, because they turn quantities that do not depend on distance into one that does.

## The Faber-Jackson relation

In 1976 Sandra Faber and Robert Jackson compared the luminosities of elliptical galaxies with their central velocity dispersion $\sigma$, the spread of stellar velocities along the line of sight, measured from the Doppler broadening of absorption lines. They found

$$
L\propto\sigma^\gamma,\qquad\gamma\approx4 .
$$

Rudolph Minkowski had looked for this correlation in 1962, but with too few galaxies to establish it. The exponent is not universal: values near 2 have been found for faint ellipticals and near 5 for the most luminous. The scatter is also larger than measurement errors explain, which suggests that a third quantity is involved.

## What the virial theorem predicts

An elliptical in a steady state obeys the virial theorem: twice its kinetic energy equals the magnitude of its gravitational energy. The first is proportional to $M\sigma^2$, the second to $GM^2/R$, where $R$ is the radius containing half of the projected light. Therefore

$$
M = \frac{k\,\sigma^2R}{G},
$$

where the pure number $k$ absorbs the details of the density profile and the orbits; calibration with detailed models gives $k\approx5$. Two definitions connect mass to light. The mass-to-light ratio is $\Upsilon = M/L$, and the mean surface brightness inside $R$ is

$$
I = \frac{L/2}{\pi R^2},\qquad\text{so that}\qquad L = 2\pi IR^2 .
$$

Put $M = \Upsilon L = 2\pi\Upsilon IR^2$ in the virial equation, cancel one $R$ and solve:

$$
R = \frac{k}{2\pi G}\,\frac{\sigma^2}{\Upsilon I} .
$$

Squaring this and multiplying by $2\pi I$ gives the luminosity:

$$
L = \frac{k^2}{2\pi G^2}\,\frac{\sigma^4}{\Upsilon^2I} .
$$

Here is the fourth power of Faber and Jackson, and also its weakness. It is exact only if $\Upsilon^2I$, like $k$, is the same in all ellipticals. It is not: large ellipticals have a lower mean surface brightness than smaller luminous ones, a trend named after John Kormendy, and $\Upsilon$ varies too. Those variations move galaxies off the line and change its slope.

## The fundamental plane

The remedy is to keep all three quantities. In 1987 two teams showed that ellipticals, plotted in the space of $\log R$, $\log\sigma$ and $\log I$, lie close to a tilted plane:

$$
\log_{10}R = a\log_{10}\sigma+b\log_{10}I+c .
$$

This is the **fundamental plane**. The Faber-Jackson relation is what we see when the plane is projected at an angle, so that its extent appears as scatter.

A fit published by the DESI survey, based on about $97\,000$ nearby early-type galaxies in red light, gives $a = 1.17$ and $b = -0.803$. The mean galaxy of the fit has $\log\sigma = 2.132$, $\log I = 2.458$ and $\log R = 0.257$, so $c = 0.257-1.17\times2.132+0.803\times2.458 = -0.264$. The units are $\mathrm{km/s}$ for $\sigma$, $L_\odot/\mathrm{pc^2}$ for $I$ and $h^{-1}\,\mathrm{kpc}$ for $R$, where $h$ is the Hubble constant in units of $100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$.

The survey models the galaxies as a three-dimensional Gaussian cloud, thin across the plane and wide within it. That model lets us compute what each projection shows.

```python
import numpy as np

a, b = 1.17, -0.803                  # DESI plane: r = a s + b i + c
sig = np.array([0.0582, 0.456, 0.227])  # spread normal to the plane, then within it
V = np.array([[1, -a, -b],
              [1, 0, 1 / b],
              [-1 / b, -(1 + b * b) / (a * b), 1]])
V /= np.linalg.norm(V, axis=1)[:, None]
C = V.T @ np.diag(sig**2) @ V        # covariance of (r, s, i)

g = np.array([2, 0, 1])              # log L = 2r + i + constant
slope = g @ C[:, 1] / C[1, 1]
rest = np.sqrt(g @ C @ g - slope**2 * C[1, 1])
n = np.array([1, -a, -b])            # offset from the plane at fixed s and i
print(f"mean log L rises as {slope:.1f} log sigma")
print(f"scatter in log L at fixed sigma: {rest:.2f} dex, distance {rest / 2:.2f} dex")
print(f"scatter in log R from the plane: {np.sqrt(n @ C @ n):.2f} dex")
```

```output
mean log L rises as 1.8 log sigma
scatter in log L at fixed sigma: 0.27 dex, distance 0.14 dex
scatter in log R from the plane: 0.10 dex
```

A *dex* is a factor of ten, so 0.10 dex is 26 percent and 0.14 dex about 37 percent. A distance goes as the square root of a luminosity, hence the division by two. The third quantity makes the distances clearly better. The slope of 1.8 is also instructive. Many galaxies in this sample are of modest luminosity, and with so much scatter a fit of $L$ at given $\sigma$ is shallower than a fit of $\sigma$ at given $L$, which here would give 3.2. Exponents from different samples and methods should be compared with care.

![Two views of 110 artificial galaxies drawn from the DESI model. Left: in luminosity against velocity dispersion they form a broad band; the solid line is the mean luminosity at given dispersion and the dashed line has the classical slope of 4. Right: the same galaxies seen edge-on to the fundamental plane lie much closer to a single line, along which the predicted radius equals the true one.](../../../figures/extragalactic-astronomy/distances-and-scaling-relations/faber-jackson-and-fundamental-plane.svg)

## The tilt

If all ellipticals had the same $\Upsilon$ and the same structure, the virial formula would give $a = 2$ and $b = -1$. The observed plane is tilted with respect to this. Assume that $k$ is constant and ask how $\Upsilon$ must vary. From the virial formula $\Upsilon\propto\sigma^2/(IR)$, and from the observed plane $R\propto\sigma^aI^b$, so

$$
\Upsilon\propto\sigma^{2-a}I^{-1-b} = \sigma^{0.83}I^{-0.20} .
$$

At equal surface brightness, doubling $\sigma$ raises the mass-to-light ratio by $2^{0.83} = 1.8$. Ellipticals whose stars move faster carry more mass per unit of light.

The alternative is that $k$ varies because galaxies differ in structure. Detailed dynamical models and gravitational lenses can measure $\Upsilon$ directly and decide. When luminosity is replaced by the measured mass, the MaNGA survey finds $M\propto\sigma^{1.96}R^{0.98}$, close to the virial $\sigma^2R$, and the scatter falls from 0.12 to 0.06 dex. So most of the tilt is a real change in $\Upsilon$. Since dark matter is a minor part of the mass inside $R$, the change is attributed mainly to the stars: galaxies with higher $\sigma$ are older and richer in metals, and may contain relatively more low-mass stars.

## Worked example: a distance

An elliptical has $\sigma = 220\,\mathrm{km/s}$, $I = 250\,L_\odot/\mathrm{pc^2}$ and an angular half-light radius of $8.0''$. The values are illustrative.

1. **Logarithms.** $\log\sigma = 2.342$ and $\log I = 2.398$.
2. **True radius.** $\log R = 1.17\times2.342-0.803\times2.398-0.264 = 0.551$, so $R = 3.56\,h^{-1}\,\mathrm{kpc}$.
3. **Distance.** The angle is $8.0/206\,265 = 3.88\times10^{-5}$ radians, so $D = 3.56/(3.88\times10^{-5}) = 9.18\times10^4\,h^{-1}\,\mathrm{kpc}$. With $h = 0.7$ this is $131\,\mathrm{Mpc}$. This is an angular-diameter distance; at this redshift, about 0.03, the angular-diameter and luminosity distances differ by about 6 percent.
4. **Error.** An uncertainty of 26 percent is $34\,\mathrm{Mpc}$.

As a check, $R = 5.09\,\mathrm{kpc}$ gives $M = 5\sigma^2R/G = 2.9\times10^{11}\,M_\odot$, while $L = 2\pi IR^2 = 4.1\times10^{10}\,L_\odot$. The ratio is $\Upsilon\approx7$ in solar units, plausible for an old population with some dark matter. The mean DESI galaxy gives 4.6 in the same way, and the tilt predicts a ratio of $(220/135.5)^{0.83}(250/287)^{-0.20} = 1.54$ between the two, as found.

## Using the plane

Neither $\sigma$ nor $I$ depends on distance for nearby galaxies: flux and angular area both fall as $1/D^2$, and their ratio stays fixed. At larger redshift $I$ dims as $(1+z)^{-4}$ and must be corrected. The radius carries the distance. The plane gives relative distances; the constant $c$ must be anchored to galaxies of known distance, for example those with [Type Ia supernovae](supernovae-as-standard-candles.md), like other secondary steps of the [distance ladder](extragalactic-distance-ladder.md).

Its main use today is to find *peculiar velocities*, the motions left after subtracting the cosmic expansion. A single galaxy is of little use: at a recession velocity of $9200\,\mathrm{km/s}$ an error of 26 percent is $2400\,\mathrm{km/s}$, against true motions of a few hundred. Averaging 100 galaxies in one region reduces the random part to $240\,\mathrm{km/s}$, which is why surveys collect tens of thousands.

## Common misconceptions

- **"The virial theorem explains the fundamental plane."** It explains why some relation exists between $M$, $\sigma$ and $R$. That the plane is thin in *light* also requires $\Upsilon$ and $k$ to vary smoothly.
- **"$\sigma$ is a rotation speed."** It measures the spread of velocities, although an observed value may include some unresolved rotation. It also depends on the aperture, so data must be brought to a common one.
- **"The plane applies to every galaxy."** It is calibrated on early-type galaxies. A spiral contaminating the sample gets a wrong distance.

## Connections

The page applies the dynamics of [elliptical galaxies](../galaxy-types/elliptical-galaxies.md). The [Tully-Fisher relation](tully-fisher-relation.md) is the counterpart for spirals, with rotation speed in place of $\sigma$. The same dispersion also predicts the mass of the central black hole, in [the black hole relations](../supermassive-black-holes-and-active-galaxies/m-sigma-relation.md).
