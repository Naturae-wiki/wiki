---
id: planetary-science/planetary-interiors/planetary-gravity-fields
title: Planetary gravity fields and the J2 coefficient
summary: How a planet's external gravity is written as a sum of spherical harmonics, what the zonal coefficients J2, J4 and beyond measure, how spacecraft tracking finds them, and what they reveal about the density inside.
prerequisites: [planetary-science/planetary-interiors/hydrostatic-shape-of-rotating-planets, differential-equations/special-functions/spherical-harmonics]
tags: [planetary-science, planetary-interiors, gravity, geodesy]
aliases: [campo gravitazionale dei pianeti, coefficiente J2, armoniche zonali]
references:
  - title: "Theory of Figures to the 7th order and the interiors of Jupiter and Saturn"
    author: Nettelmann, Movshovitz, Ni, Fortney, Galanti, Kaspi et al.
    url: https://arxiv.org/abs/2110.15452
    license: CC-BY-4.0
    note: Checked the integral definition of J_n, the reference equatorial radius, the rotational parameter and that the sensitivity of J_2n to deep layers fades with radius.
  - title: "Saturn's Interior After the Cassini Grand Finale"
    author: Fortney, Militzer, Mankovich, Helled, Wahl, Nettelmann et al.
    url: https://arxiv.org/abs/2304.09215
    license: CC-BY-4.0
    note: Took Saturn's measured J2 to J10, the X-band Doppler tracking of Cassini, the 10 h 33 min rotation and the failure of uniform rotation models for J6 to J10.
  - title: "Overview of Our Planetary System (Astronomy 2e)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59816/index.cnxml
    license: CC-BY-4.0
    note: Took Saturn's mass and equatorial diameter for the worked example.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Far from a planet its gravity is that of a point mass, $GM/r^2$, and tells us nothing but the total mass. Closer in, the pull carries the imprint of how that mass is arranged: a spinning planet has extra mass in its equatorial bulge, mountains and dense blocks sit at particular places, and a planet whose mass is piled towards the centre pulls differently from one of uniform density. The standard way to describe these departures is to expand the external gravitational potential in spherical harmonics, a set of patterns on the sphere ordered from coarse to fine. The coefficient of the coarsest non-trivial pattern, $J_2$, measures the equatorial bulge and is the single most useful number about a planet's interior after its mass and radius.

## The harmonic expansion

Outside the planet the gravitational potential $V$ satisfies Laplace's equation, $\nabla^2V = 0$. Its solutions that vanish at infinity are $r^{-(n+1)}$ times the [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) of degree $n$ and order $k$. Collecting them with a reference radius $a$, usually the equatorial radius, gives the conventional form

$$
V(r,\theta,\lambda) = -\frac{GM}{r}\left[1 - \sum_{n=2}^{\infty} J_n\left(\frac{a}{r}\right)^{n} P_n(\cos\theta) + \sum_{n=2}^{\infty}\sum_{k=1}^{n}\left(\frac{a}{r}\right)^{n} P_n^k(\cos\theta)\,(C_{nk}\cos k\lambda + S_{nk}\sin k\lambda)\right],
$$

with $\theta$ the colatitude, $\lambda$ the longitude, $P_n$ the Legendre polynomials and $P_n^k$ the associated Legendre functions. The $J_n$ are the **zonal** coefficients, describing patterns that depend only on latitude; the $C_{nk}$ and $S_{nk}$ are the **tesseral** coefficients, describing variations with longitude. All are dimensionless. The degree $n = 1$ term is absent because the origin is put at the centre of mass.

## Where the coefficients come from

The potential of a mass distribution $\rho(\vec r\,')$ at an outside point is $V = -G\int \rho(\vec r\,')\,|\vec r - \vec r\,'|^{-1}\,\dd^3r'$. For $r > r'$ the inverse distance expands as

$$
\frac{1}{|\vec r - \vec r\,'|} = \sum_{n=0}^{\infty}\frac{r'^{\,n}}{r^{n+1}}P_n(\cos\gamma),
$$

where $\gamma$ is the angle between $\vec r$ and $\vec r\,'$. For an axisymmetric body the averaging over longitude leaves $P_n(\cos\theta)P_n(\cos\theta')$, and comparing with the expansion above gives

$$
J_n = -\frac{1}{Ma^n}\int \rho(\vec r\,')\,r'^{\,n}P_n(\cos\theta')\,\dd^3r'.
$$

For $n = 2$, $r'^2P_2(\cos\theta') = z'^2 - \tfrac12(x'^2 + y'^2)$. With the moments of inertia $C = \int\rho(x^2+y^2)\,\dd^3r$ about the spin axis and $A = B = \int\rho(y^2+z^2)\,\dd^3r$ about equatorial axes, $\int\rho z^2\,\dd^3r = A - \tfrac12C$, and so

$$
J_2 = \frac{C - A}{Ma^2}.
$$

This is MacCullagh's result: $J_2$ is the difference between the polar and equatorial moments of inertia in units of $Ma^2$. It is positive for an oblate planet. It says nothing directly about $C$ itself, the quantity that measures central condensation; extracting $C$ needs a further assumption such as hydrostatic equilibrium.

The integral also shows which layers each coefficient sees. A thin shell at radius $r'$ enters $J_n$ with weight proportional to $r'^{\,n+2}$, so the higher the degree, the more the coefficient is dominated by the outer layers.

![Relative weight with which a shell at a given fraction of the equatorial radius contributes to the mass and to J2, J4 and J6, each normalised to one at the surface. The higher the degree, the more strongly the deep interior is suppressed.](../../../figures/planetary-science/planetary-interiors/gravity-moment-radial-weight.svg)

## Measuring a gravity field

Gravity fields are measured by following how a spacecraft or moon moves. Around Earth, the precession of satellite orbits caused by the equatorial bulge gives $J_2$, and dedicated missions map the fine tesseral structure. At other planets the method is radio tracking: a ground station sends a microwave signal, the spacecraft returns it coherently, and the Doppler shift of the returned signal gives the spacecraft's velocity along the line of sight, and its tiny changes reveal the pull of the planet. Cassini's final orbits around Saturn used an X-band link, $7.2\unit{GHz}$ up and $8.4\unit{GHz}$ down, on passes inside the rings. Close, low passes matter, because the potential term of degree $n$ falls off as $r^{-(n+1)}$, so fine detail is visible only near the planet.

## Interpreting J2 for a fluid planet

For a planet in hydrostatic equilibrium, the page on the [hydrostatic shape of rotating planets](hydrostatic-shape-of-rotating-planets.md) shows that the flattening $f$, the rotational parameter $m = \omega^2a^3/GM$ and $J_2$ are tied by Clairaut's relation, $f = \tfrac32J_2 + \tfrac12m$. Its two limits translate directly to $J_2$. A uniform fluid has $f = \tfrac54m$ and therefore $J_2 = \tfrac12m$; a body with all its mass at the centre has $J_2 = 0$. The ratio $J_2/m$ thus runs from $0$ to $\tfrac12$ and measures how far the body's response to its own spin is diluted by mass hidden near the centre. In the language of [tidal deformation and Love numbers](../magnetospheres-and-tides/tidal-deformation-and-love-numbers.md), $J_2 = k_2m/3$ with the fluid Love number $k_2$, which is $\tfrac32$ for a uniform body.

## Worked example: Saturn

Cassini measured $J_2 = 16\,290.573\times10^{-6}$ for Saturn. Take Saturn's mass $M = 5.686\times10^{26}\unit{kg}$, equatorial radius $a = 6.027\times10^{7}\unit{m}$ and rotation period $10\unit{h}\,33\unit{min} = 37\,980\unit{s}$, so $\omega = 2\pi/37\,980 = 1.654\times10^{-4}\unit{rad/s}$. Then

$$
m = \frac{(1.654\times10^{-4})^2\,(6.027\times10^{7})^3}{6.674\times10^{-11}\times5.686\times10^{26}} = \frac{5.99\times10^{15}}{3.795\times10^{16}} = 0.158 .
$$

The ratio is $J_2/m = 0.0163/0.158 = 0.10$, far below the uniform value $0.5$: Saturn's mass is strongly concentrated towards its centre, as expected for a hydrogen envelope compressed onto a dense interior. Clairaut's relation then predicts $f = \tfrac32(0.0163) + \tfrac12(0.158) = 0.103$, a flattening of about one tenth, large enough to see in any telescope image. Because $m$ is not small, the first-order theory is only approximate here, and interior modellers solve for shape and gravity together to high order.

## Checks and higher moments

In the limit of no rotation and spherical symmetry every $J_n$ vanishes, because $\int\rho\,r^nP_n\,\dd^3r$ is zero over a sphere for $n \ge 1$, and $V$ returns to $-GM/r$. For a uniformly rotating fluid planet symmetric about its equator only even $J_n$ appear, alternating in sign and shrinking roughly as $m^{n/2}$: Saturn's $J_4 = -935.314\times10^{-6}$ is about $0.06$ times $J_2$, of order $m J_2$ up to a numerical factor. Departures from these patterns carry information. Non-zero odd $J_n$ signal a north–south asymmetry, and Saturn's $J_6$, $J_8$ and $J_{10}$ were too large in magnitude to fit models with uniform rotation, pointing to deep differential rotation in its envelope.

## Common misconceptions

$J_2$ is not the flattening. The two are related, but the relation involves the spin and, through Clairaut's relation, the interior; a slowly rotating body can have a $J_2$ dominated by frozen-in or tectonic structure rather than by its spin. The coefficients also depend on the reference radius: $J_n$ scales as $a^{-n}$, so values quoted with different $a$ cannot be compared directly. Finally, gravity data are not unique: many density profiles give the same few moments, which is why $J_2$ is combined with the [bulk density](bulk-density-and-planetary-composition.md), equations of state and other data.

## Where this leads

This page combines the shape theory of the [hydrostatic shape of rotating planets](hydrostatic-shape-of-rotating-planets.md) with the mathematics of spherical harmonics. The *moment of inertia factor* page turns $J_2$ into $C/Ma^2$ under the hydrostatic assumption, the *interiors of giant planets* page uses the full set of zonal moments, and the effect of $J_2$ on satellite orbits is treated under *orbital perturbations*.
