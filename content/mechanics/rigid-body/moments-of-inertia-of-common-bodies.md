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
aliases: ["momenti d'inerzia di corpi notevoli"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For a continuous body the [moment of inertia](moment-of-inertia.md) about an axis is an integral over its mass:

$$
I = \int R^2\,\dd m = \int\rho\,R^2\,\dd V
$$

where $R$ is the distance of the mass element from the axis. These are the standard results for uniform bodies of mass $M$.

## Thin rod

Length $\ell$, axis perpendicular to the rod through its centre. With linear density $\lambda = M/\ell$ and $x$ along the rod:

$$
I_\text{cm} = \int_{-\ell/2}^{\ell/2}\lambda x^2\,\dd x = \frac{\lambda\ell^3}{12} = \frac{1}{12}M\ell^2
$$

About one end: $\int_0^\ell\lambda x^2\,\dd x = \frac13 M\ell^2$, in agreement with the [parallel axis theorem](parallel-axis-theorem.md).

## Ring and hoop

All the mass is at the same distance $R$ from the axis through the centre perpendicular to the ring: $I = MR^2$.

## Disc and solid cylinder

Divide into thin rings of radius $r$ and mass $\dd m = \frac{M}{\pi R^2}2\pi r\,\dd r$, about the symmetry axis:

$$
I = \int_0^R r^2\,\frac{2Mr}{R^2}\,\dd r = \frac12 MR^2
$$

The length of the cylinder does not matter. About a diameter, a thin disc has $I = \frac14 MR^2$ ([perpendicular axis theorem](perpendicular-axis-theorem.md)).

## Spheres

- **Thin spherical shell** about a diameter: $I = \frac23 MR^2$.
- **Solid sphere**: slicing into discs of radius $\sqrt{R^2 - z^2}$,

$$
I = \int_{-R}^{R}\tfrac12\,\rho\pi(R^2 - z^2)^2\,\dd z = \frac{8\pi\rho R^5}{15} = \frac25 MR^2
$$

## Summary

| Body | Axis | $I$ |
|---|---|---|
| thin rod, length $\ell$ | centre, perpendicular | $\frac1{12}M\ell^2$ |
| thin rod | end, perpendicular | $\frac13 M\ell^2$ |
| ring, hollow cylinder | symmetry axis | $MR^2$ |
| disc, solid cylinder | symmetry axis | $\frac12 MR^2$ |
| thin disc | diameter | $\frac14 MR^2$ |
| spherical shell | diameter | $\frac23 MR^2$ |
| solid sphere | diameter | $\frac25 MR^2$ |
| rectangular plate $a\times b$ | centre, perpendicular to the plate | $\frac1{12}M(a^2 + b^2)$ |
| cube, side $a$ | through the centre (any axis) | $\frac16 Ma^2$ |

![Moments of inertia of common bodies, in units of $MR^2$ (or $M\ell^2$ for the rod): the further the mass from the axis, the larger $I$.](../../../figures/mechanics/rigid-body/moments-of-inertia.svg)

## Radius of gyration

It is often convenient to write $I = Mk^2$, where $k$ is the **radius of gyration**: the distance at which all the mass would have to be concentrated to give the same moment of inertia. For a solid sphere $k = \sqrt{2/5}\,R \approx 0.63R$.
