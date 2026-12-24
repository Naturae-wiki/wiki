---
id: mechanics/rigid-body/moments-of-inertia-of-common-bodies
title: "Moments of inertia of common bodies"
summary: "Calculation of I for rods, rings, discs, cylinders, spheres and shells."
prerequisites: [mechanics/rigid-body/moment-of-inertia]
tags: [rigid-body, moment-of-inertia, integration]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Finding moments of inertia by integration\", \"Moment of inertia of a thin rod\", \"Moment of inertia of a disk\" and \"Moment of inertia of a cube\"."
  - title: "Moment of inertia factor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Moment_of_inertia_factor"
    license: "CC-BY-SA-4.0"
    note: "Coefficients of a uniform sphere (2/5) and of the Earth (0.3307)."
aliases: ["momenti d'inerzia di corpi notevoli"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Wheels, rods, balls and plates turn up in almost every problem on rotation, so it pays to compute their moments of inertia once and keep the results. All of them have the form $I = c\,MR^2$: the mass, times the square of a typical size, times a pure number $c$ that depends only on the shape. The number says how far out the mass sits. It is $1$ when all the mass is at the full distance $R$ from the axis, as in a ring, and it falls as more of the mass moves close to the axis. This page derives the standard coefficients one from another, building bodies out of simpler ones, and ends with a picture that explains their order.

## The method: build from simpler pieces

For a continuous body the [moment of inertia](moment-of-inertia.md) about an axis is

$$
I = \int r^2\,\dd m = \int\rho\,r^2\,\dd V ,
$$

where $r$ is the perpendicular distance of the mass element from the axis, in $\mathrm{m}$, and $\rho$ is the density, in $\mathrm{kg/m^3}$. The result is in $\mathrm{kg\,m^2}$. Below, every body is **uniform**, with total mass $M$.

A triple integral is rarely needed. Moments about the same axis add, so cut the body into pieces whose moment is already known and integrate over the pieces: a disc is a set of rings, a ball is a stack of discs. The recipe has three steps. Write the mass $\dd m$ of one piece, write its moment $\dd I$ about the common axis, and integrate.

## Rods and plates

**Thin rod**, length $\ell$, axis perpendicular to it through the centre. With $\lambda = M/\ell$ the mass per unit length and $x$ the position along the rod,

$$
I = \int_{-\ell/2}^{\ell/2}\lambda x^2\,\dd x = \frac{\lambda\ell^3}{12} = \frac{1}{12}M\ell^2 .
$$

About one end the integral is $\int_0^\ell\lambda x^2\,\dd x = \frac13M\ell^2$, in agreement with the [parallel axis theorem](parallel-axis-theorem.md): $\frac1{12}M\ell^2 + M(\ell/2)^2 = \frac13M\ell^2$.

**Rectangular plate**, sides $a$ and $b$. About the line through the centre parallel to the side $b$, the plate is a set of rods of length $a$, all crossed at their midpoints, so $I = \frac1{12}Ma^2$; the length $b$ plays no part. The [perpendicular axis theorem](perpendicular-axis-theorem.md) adds the two in-plane moments to give $\frac1{12}M(a^2 + b^2)$ about the axis perpendicular to the plate. Stacking plates along that axis changes nothing, so a rectangular box has the same formula.

## Rings, discs and cylinders

**Ring**, or thin-walled tube. About the symmetry axis all the mass is at distance $R$, so $I = MR^2$ with no integral.

**Disc.** The ring between $r$ and $r + \dd r$ has a share of the mass equal to its share of the area, $\dd m = M\,2\pi r\,\dd r/(\pi R^2)$. Hence

$$
I = \int_0^R r^2\,\frac{2Mr}{R^2}\,\dd r = \frac{2M}{R^2}\,\frac{R^4}{4} = \frac12MR^2 .
$$

A solid cylinder is a stack of such discs and has the same moment about its axis, whatever its length. About a *diameter*, a thin disc has half of this, $\frac14MR^2$, again by the perpendicular axis theorem.

**Cylinder about a transverse axis** through its centre, for a length $h$. A slice at height $z$ has mass $\dd m = M\,\dd z/h$. Its moment about its own diameter is $\frac14R^2\,\dd m$, and moving the axis by $z$ adds $z^2\,\dd m$:

$$
I = \int_{-h/2}^{h/2}\left(\frac{R^2}{4} + z^2\right)\frac Mh\,\dd z = \frac14MR^2 + \frac1{12}Mh^2 .
$$

## Shells and balls

**Thin spherical shell** about a diameter. Let $\theta$ be the angle from the axis. The band between $\theta$ and $\theta + \dd\theta$ is a ring of radius $R\sin\theta$ and width $R\,\dd\theta$. Its share of the area $4\pi R^2$ gives $\dd m = \frac12M\sin\theta\,\dd\theta$. As a ring, it contributes $(R\sin\theta)^2\,\dd m$:

$$
I = \frac12MR^2\int_0^\pi\sin^3\theta\,\dd\theta = \frac12MR^2\cdot\frac43 = \frac23MR^2 ,
$$

where $\int_0^\pi\sin^3\theta\,\dd\theta = \int_{-1}^1(1 - c^2)\,\dd c = \frac43$ with $c = \cos\theta$.

**Solid sphere.** The slice at height $z$, on the left of the figure, is a disc of radius $\sqrt{R^2 - z^2}$ and mass $\dd m = \rho\pi(R^2 - z^2)\,\dd z$. It contributes $\frac12(R^2 - z^2)\,\dd m$:

$$
I = \frac{\pi\rho}2\int_{-R}^{R}(R^2 - z^2)^2\,\dd z = \frac{\pi\rho}{2}\left(2 - \frac43 + \frac25\right)R^5 = \frac{8\pi\rho R^5}{15} .
$$

Since $M = \frac43\pi\rho R^3$, this is $\frac25MR^2$.

![Left: a solid sphere cut into discs perpendicular to the axis; the disc at height $z$ has radius $\sqrt{R^2 - z^2}$. Right: fraction of the mass within distance $r$ of the axis, against $(r/R)^2$. The area above each curve is the coefficient $c$ in $I = cMR^2$: $2/5$ for the solid sphere (shaded), $1/2$ for the disc, $2/3$ for the shell and $1$ for the ring.](../../../figures/mechanics/rigid-body/mass-within-distance.svg)

## Why the coefficients come in that order

Let $F$ be the fraction of the mass within distance $r$ of the axis, and $u = (r/R)^2$. Then $c = I/(MR^2)$ is the average of $u$ over the mass, and integrating by parts,

$$
c = \int_0^1u\,\dd F = 1 - \int_0^1F\,\dd u .
$$

This is the area above the curve $F(u)$. For the disc $F = u$, a straight line with area $\frac12$. For the shell $F = 1 - \sqrt{1 - u}$, and for the solid sphere $F = 1 - (1 - u)^{3/2}$; the areas are $\int_0^1(1-u)^{1/2}\,\dd u = \frac23$ and $\int_0^1(1-u)^{3/2}\,\dd u = \frac25$. The sphere has much of its mass near the poles, close to the axis, so its curve rises first and its coefficient is the smallest.

![Moments of inertia of common bodies, in units of $MR^2$ (or $M\ell^2$ for the rod): the further the mass from the axis, the larger $I$.](../../../figures/mechanics/rigid-body/moments-of-inertia.svg)

## Summary table

| Body | Axis | $I$ |
|---|---|---|
| thin rod, length $\ell$ | centre, perpendicular | $\frac1{12}M\ell^2$ |
| thin rod | end, perpendicular | $\frac13 M\ell^2$ |
| ring, thin-walled tube | symmetry axis | $MR^2$ |
| disc, solid cylinder | symmetry axis | $\frac12 MR^2$ |
| thin disc | diameter | $\frac14 MR^2$ |
| solid cylinder, length $h$ | centre, transverse | $\frac14MR^2 + \frac1{12}Mh^2$ |
| thin spherical shell | diameter | $\frac23 MR^2$ |
| solid sphere | diameter | $\frac25 MR^2$ |
| rectangular plate or box | centre, perpendicular to the face $a\times b$ | $\frac1{12}M(a^2 + b^2)$ |
| cube, side $a$ | through the centre (any axis) | $\frac16 Ma^2$ |

That a cube has the same moment about *every* axis through its centre follows from its [principal axes](principal-axes-of-inertia.md).

It is often convenient to write $I = Mk^2$. The length $k = \sqrt{I/M}$ is the **radius of gyration**, the distance at which the whole mass could be concentrated without changing $I$. For a solid sphere $k = \sqrt{2/5}\,R \approx 0.63R$.

## Worked examples

**A dumbbell.** A thin rod of mass $1.0\unit{kg}$ and length $0.30\unit{m}$ carries at each end a solid ball of mass $2.0\unit{kg}$ and radius $0.060\unit{m}$. The axis is perpendicular to the rod through its centre, so each ball's centre is at $0.15 + 0.06 = 0.21\unit{m}$. Then

- rod: $\frac1{12}(1.0)(0.30)^2 = 0.00750\unit{kg\,m^2}$;
- balls about their own centres: $2\times\frac25(2.0)(0.060)^2 = 0.00576\unit{kg\,m^2}$;
- shift of the balls: $2\times(2.0)(0.21)^2 = 0.17640\unit{kg\,m^2}$.

The total is $0.190\unit{kg\,m^2}$. Treating the balls as points and ignoring the rod gives $0.176$, only $7\%$ less. About the rod's own line only the second item survives, and $I$ is $33$ times smaller.

**The Earth.** If the Earth were uniform, with $M = 5.97\times10^{24}\unit{kg}$ and $R = 6.37\times10^6\unit{m}$, it would have $I = \frac25MR^2 = 9.7\times10^{37}\unit{kg\,m^2}$. The measured coefficient is $0.3307$, not $0.4$, so $I = 8.0\times10^{37}\unit{kg\,m^2}$. A value below $\frac25$ means that the mass is concentrated towards the centre: the moment of inertia reveals the dense core.

## Checks and common mistakes

- **Dimensions and bounds.** Every entry is a mass times a length squared, and every body that fits within $R$ of the axis has $c\le1$.
- **Limits.** The transverse formula gives the disc about a diameter for $h\to0$, and the rod for $R\to0$.
- **Using a formula with the wrong axis.** A disc about its symmetry axis and about a diameter differ by a factor of two.
- **Confusing solid and hollow.** A ball has $\frac25$, a thin shell $\frac23$.
- **Confusing radius with diameter, or half the length with the length.** The error is a factor of four.
- **Forgetting the assumption of uniform density**, which the Earth shows can fail.

These values enter [rotational kinetic energy](rotational-kinetic-energy.md), [rolling motion](rolling-motion.md), where $c$ decides which body wins a race down a slope, and the [physical pendulum](../oscillations/physical-pendulum.md).
