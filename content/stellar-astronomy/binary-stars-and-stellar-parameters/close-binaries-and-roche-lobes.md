---
id: stellar-astronomy/binary-stars-and-stellar-parameters/close-binaries-and-roche-lobes
title: Close binaries and Roche lobes
summary: In a close binary each star can only hold gas inside a teardrop-shaped Roche lobe set by the combined gravity and the rotation of the orbit. Whether the stars fill their lobes divides binaries into detached, semi-detached and contact systems, and explains the Algol paradox.
prerequisites: [stellar-astronomy/binary-stars-and-stellar-parameters/eclipsing-binaries, mechanics/gravitation-and-central-forces/lagrange-points]
tags: [stellar-astronomy, binary-stars, roche-lobe, mass-transfer, gravitation]
aliases: [lobo di Roche, binarie strette, paradosso di Algol]
references:
  - title: "The Evolution of Binary Star Systems"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59936/index.cnxml
    license: CC-BY-4.0
    note: Checked that close companions exchange mass when one swells into a giant, lowering the donor's mass and raising the recipient's, and that the more massive star evolves first.
  - title: "Diameters of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59900/index.cnxml
    license: CC-BY-4.0
    note: Checked Algol's period of 2 d 20 h 49 min and that its fainter companion contributes little light.
  - title: "Properties of binary systems in a one-dimensional approximation"
    author: Pourmand and Ivanova
    url: https://arxiv.org/abs/2307.13589
    license: CC-BY-4.0
    note: Checked the Roche potential with synchronous rotation, volume-equivalent lobe radii and the Eggleton (1983) fitting formula as quoted on the page.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A single star is round because gravity pulls equally in every direction. In a close binary each star also feels the pull of its companion and, in the frame that turns with the orbit, a centrifugal push outwards. The surfaces on which a gas parcel has the same energy are then no longer spheres: near each star they are slightly squashed, and further out they stretch towards the companion until, at one critical surface, the two stars' regions touch at a single point. Each half of that figure-of-eight is a Roche lobe. A star smaller than its lobe keeps its gas; a star that grows to fill its lobe spills gas through the contact point onto its companion. This simple picture classifies close binaries and explains why stars in some of them seem to have evolved in the wrong order.

## The Roche potential

Consider two stars of masses $M_1$ and $M_2$ on a circular orbit of separation $a$, with angular velocity $\Omega$ given by Kepler's third law, $\Omega^2 = G(M_1+M_2)/a^3$. Treat each star as a point mass, which is a good approximation because stars are strongly centrally condensed, and assume that the gas rotates with the orbit. In the frame rotating at $\Omega$ about the centre of mass, a parcel of gas at rest feels gravity from both stars and the centrifugal force. Both are conservative, so they derive from one effective potential,

$$
\Phi(\vec r) = -\frac{GM_1}{|\vec r-\vec r_1|} - \frac{GM_2}{|\vec r-\vec r_2|} - \frac{1}{2}\Omega^2\left(x^2+y^2\right),
$$

with $x$ and $y$ in the orbital plane measured from the centre of mass, and $\vec r_1$, $\vec r_2$ the positions of the stars. The Coriolis force does no work and does not appear. This is the Roche potential, the same function whose stationary points are the five [Lagrange points](../../mechanics/gravitation-and-central-forces/lagrange-points.md).

In hydrostatic equilibrium the pressure gradient balances $-\nabla\Phi$, so surfaces of constant pressure and density coincide with equipotentials of $\Phi$: the surface of a star in a synchronous orbit is an equipotential. Measured in units of $a$, the shape of every equipotential depends only on the mass ratio $q = M_2/M_1$; the scale is set by $a$.

Close to each star the first term dominates and the equipotentials are nearly spheres. Further out they are drawn towards the companion. The inner Lagrange point L1 lies on the line between the stars where the forces cancel; the equipotential through L1 is the critical surface. Its two closed halves are the Roche lobes. Outside them the equipotentials enclose both stars together, and beyond the outer points L2 and L3 the surfaces are no longer closed around the binary at all.

![Equipotentials of the Roche potential in the orbital plane for a mass ratio of 0.5, computed numerically. The thick figure-of-eight through L1 is the critical surface whose two halves are the Roche lobes of the heavier star M1 and the lighter star M2; thinner lines are equipotentials inside, through L2 and through L3. The outer thick arcs belong to the same potential value far from both stars. Crosses mark the Lagrange points and the plus sign the centre of mass.](../../../figures/stellar-astronomy/binary-stars-and-stellar-parameters/roche-potential-contours.svg)

## The size of a Roche lobe

A lobe is not a sphere, so its size is quoted as the radius $R_L$ of a sphere with the same volume. It is a function of $q$ alone, times $a$. Solving numerically for L1 and integrating the volume inside the critical surface gives, for the lobe of a star whose mass is $q_\text{d}$ times its companion's:

| $q_\text{d}$ | L1 distance from that star, $/a$ | $R_L/a$ |
|---|---|---|
| 0.25 | 0.362 | 0.267 |
| 0.5 | 0.429 | 0.321 |
| 1 | 0.500 | 0.380 |
| 2 | 0.571 | 0.442 |
| 4 | 0.638 | 0.504 |

The heavier star has the larger lobe, but the dependence is weak: a factor of 16 in mass ratio changes $R_L/a$ by less than a factor of two. A widely used fitting formula,

$$
\frac{R_L}{a} = \frac{0.49\,q_\text{d}^{2/3}}{0.6\,q_\text{d}^{2/3} + \ln\!\left(1+q_\text{d}^{1/3}\right)},
$$

reproduces the table to better than one per cent. For a light star, $q_\text{d} \lesssim 0.5$, a simpler approximation $R_L/a \approx 0.462\,[q_\text{d}/(1+q_\text{d})]^{1/3}$ does nearly as well, and it gives a useful result. Writing the star's mean density as $\bar\rho = 3M_\text{d}/4\pi R_L^3$ and eliminating $a$ with Kepler's third law, the masses cancel:

$$
P = \sqrt{\frac{3\pi}{0.462^3\,G\,\bar\rho}}.
$$

The orbital period of a lobe-filling star depends only on its mean density.

```python
import numpy as np
G = 6.674e-11
for name, rho in [("Sun-like dwarf", 1410.0), ("subgiant", 30.0)]:
    P = np.sqrt(3 * np.pi / (0.462**3 * G * rho))
    print(f"{name}: P = {P / 3600:.1f} h")
```

```output
Sun-like dwarf: P = 8.9 h
subgiant: P = 60.7 h
```

A main-sequence star of the Sun's mean density, $1410\unit{kg/m^3}$, fills its lobe at a period of about 9 hours. The second density is an illustrative value for a subgiant.

## Detached, semi-detached and contact binaries

Comparing each star with its lobe gives the standard classification. In a detached binary both stars lie well inside their lobes; they evolve almost as single stars, apart from tides, and they are the systems used for precise masses and radii. In a semi-detached binary one star fills its lobe and the other does not. Gas near L1 on the lobe-filling star is pushed over the saddle of the potential and falls towards the companion. Because the falling gas carries the orbital angular momentum of L1, it does not drop straight onto the companion: it forms a stream that hits the star directly when the companion is large, or a disc around it when the companion is compact. In a contact binary both stars overfill their lobes and share a common envelope that lies between the critical surface and the one through L2. Their light curves vary continuously because the stars are strongly distorted, with no flat stretches between eclipses.

## A worked example: an Algol-like system

Take an illustrative semi-detached binary with Algol's period, $P = 2\unit{d}\,20\unit{h}\,49\unit{min} = 2.477\times10^5\unit{s}$, and assumed masses $M_1 = 3.0\,M_\odot$ and $M_2 = 0.75\,M_\odot$. Kepler's third law gives

$$
a = \left[\frac{G(M_1+M_2)P^2}{4\pi^2}\right]^{1/3} = 9.18\times10^{9}\unit{m} = 13.2\,R_\odot.
$$

For the light star, $q_\text{d} = 0.25$ and $R_L/a = 0.268$, so its lobe has an equivalent radius of $3.5\,R_\odot$. For the heavy star, $q_\text{d} = 4$ and $R_L = 0.501a = 6.6\,R_\odot$. A $0.75\,M_\odot$ star on the main sequence is smaller than the Sun, nowhere near $3.5\,R_\odot$. If the light star fills its lobe, as the classification requires, it must be an evolved subgiant. The heavy star, if it is still on the main sequence, has room to spare inside its much larger lobe.

## The Algol paradox

That is the paradox. Two stars of a binary formed together and have the same age. The more massive star should evolve first, since its lifetime is shorter. Yet in Algol-type systems the evolved, lobe-filling subgiant is the less massive star, while the more massive companion is still on the main sequence.

Mass transfer resolves it. The star that is now the lighter one began as the heavier. It evolved first, expanded, filled its Roche lobe and passed gas through L1 until the mass ratio reversed. What we see today is the late, slow stage of that exchange. A conservative transfer, with total mass and angular momentum fixed, also changes the orbit: writing $J = M_1M_2\sqrt{Ga/(M_1+M_2)}$ and holding $J$ and $M_1+M_2$ fixed, $a \propto (M_1M_2)^{-2}$. The separation shrinks while mass flows from the heavier to the lighter star and grows once the donor has become the lighter one, which is why the late stage is stable and long lived.

## Checks and limits

If $M_2 \to 0$, the L1 point approaches the light star, at a distance $a(M_2/3M_1)^{1/3}$, the Hill radius that also sets the tidal limit of a moon around a planet, and the fit gives $R_L/a \to 0.49\,(M_2/M_1)^{1/3}$: the lobe's equivalent radius is about 0.7 of the L1 distance, because the lobe is narrower sideways than towards L1. For equal masses the table gives $R_L = 0.38a$, less than half the separation, as it must be since the L1 point lies at $a/2$ and the lobe is narrower sideways than along the axis. Dimensionally, the period formula has $(G\bar\rho)^{-1/2}$, the free-fall time scale, in seconds.

## Common misconceptions

The Roche lobe is not the star's surface; it is the largest closed equipotential a star can have, and most stars are much smaller. It is also not a sphere of radius $R_L$, which is only a convenient measure of its volume. The heavier star does not always transfer mass to the lighter: transfer goes from whichever star fills its lobe. Finally, the picture assumes circular, synchronised orbits and point masses; in eccentric orbits or fast-rotating stars the lobe changes along the orbit and the simple potential is only approximate.

## Connections

The geometry builds on the [Lagrange points](../../mechanics/gravitation-and-central-forces/lagrange-points.md) of the restricted three-body problem and on the radii obtained from [eclipsing binaries](eclipsing-binaries.md); the masses come from [spectroscopic binaries](spectroscopic-binaries.md). Later pages follow the consequences: mass transfer and binary evolution, cataclysmic variables in which a white dwarf accretes from a lobe-filling dwarf, and X-ray binaries with neutron-star or black-hole accretors.
