---
id: optics/wave-optics/fresnel-diffraction
title: Fresnel diffraction
summary: Near-field diffraction patterns, described using Fresnel zones and the Fresnel integrals.
prerequisites: [optics/wave-optics/huygens-fresnel-principle]
tags: [optics, diffraction, near-field, fresnel-integrals, cornu-spiral, fresnel-zones]
aliases: [diffrazione di Fresnel, diffrazione in campo vicino, spirale di Cornu]
references:
  - title: "Fresnel diffraction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fresnel_diffraction"
    license: "CC-BY-SA-4.0"
    note: "Fresnel approximation (two terms of the distance in the phase, one in the denominator), condition on the next term, role of the Fresnel number, Grimaldi's early work."
  - title: "Fresnel integral"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fresnel_integral"
    license: "CC-BY-SA-4.0"
    note: "The two normalizations of S and C, limit 1/2 for the normalized ones, odd symmetry, Euler (Cornu) spiral with arc length equal to the parameter and curvature proportional to it."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look closely at the shadow of a razor blade lit by a laser. The edge of the shadow is not a line: light leaks a little way into the dark side, and on the bright side there is a set of stripes, closer and closer together, the first of them *brighter* than the light with no blade at all. Move the screen and the stripes change their spacing. This is **Fresnel** or **near-field** diffraction, the pattern seen when the screen is close enough for the curvature of the wavelets to matter.

The picture to keep in mind is a sum of small arrows. Each strip of the open wavefront contributes an arrow whose direction is its phase. Strips straight ahead of the observation point have almost the same phase, so their arrows line up; strips farther to the side are out of step by an amount that grows with the *square* of their distance, so their arrows turn faster and faster and curl up. The total is a line from one end of the resulting curve to the other. An obstacle removes part of the curve, and the ends move.

## The Fresnel approximation

Light of wavelength $\lambda$ and wavenumber $k = 2\pi/\lambda$ falls on an opening in the plane $z = 0$. Let $(\xi, \eta)$ be a point of the opening and $P = (x, y, z)$ the observation point, all in metres. With $\rho^2 = (x-\xi)^2 + (y-\eta)^2$, the distance between them is

$$
s = \sqrt{z^2 + \rho^2} = z + \frac{\rho^2}{2z} - \frac{\rho^4}{8z^3} + \dots
$$

In the denominator of the [Huygens-Fresnel integral](huygens-fresnel-principle.md) it is enough to put $s \approx z$. In the phase $ks$ the second term must be kept, while the third may be dropped if

$$
\frac{k\rho^4}{8z^3} \ll 1 .
$$

This is a mild condition: at $z = 1\unit{m}$, $\rho = 5\unit{mm}$ and $\lambda = 600\unit{nm}$ the neglected phase is $8\times10^{-4}\unit{rad}$. With the obliquity factor equal to 1, the amplitude is

$$
U(x,y,z) = -\frac{i\,e^{ikz}}{\lambda z}\int U(\xi,\eta)\,\exp\left\{\frac{i\pi}{\lambda z}\left[(x-\xi)^2 + (y-\eta)^2\right]\right\}\dd\xi\,\dd\eta .
$$

How much the quadratic phase matters for an opening of half-width (or radius) $b$ is measured by the **Fresnel number**

$$
N = \frac{b^2}{\lambda z},
$$

a pure number. Seen from the axis, the quadratic phase at the rim is $\pi N$. For a circular hole, $N$ is the number of Fresnel zones in the opening. If $N \gg 1$ the pattern is close to a geometrical shadow with fringes at its edges. If $N \ll 1$ the terms in $\xi^2 + \eta^2$ are negligible and what remains is *Fraunhofer diffraction*. Fresnel diffraction in the narrow sense is what happens between the two.

## The Fresnel integrals and the straight edge

Let a plane wave of amplitude $U_0$ and intensity $I_0$ meet an opaque half-plane that covers $\xi < 0$. The integral splits into a product. The $\eta$ part extends over all values and is a Gaussian integral with imaginary exponent,

$$
\int_{-\infty}^{\infty}e^{i\pi(y-\eta)^2/(\lambda z)}\,\dd\eta = \sqrt{\lambda z}\;e^{i\pi/4}.
$$

Since $-i\,e^{i\pi/4} = e^{-i\pi/4}$, there remains

$$
U(x) = U_0e^{ikz}\,\frac{e^{-i\pi/4}}{\sqrt{\lambda z}}\int_0^\infty e^{i\pi(\xi - x)^2/(\lambda z)}\,\dd\xi .
$$

Now measure lengths in a natural unit. Put $u = (\xi - x)\sqrt{2/(\lambda z)}$, so that $\pi(\xi-x)^2/(\lambda z) = \pi u^2/2$ and $\dd\xi = \sqrt{\lambda z/2}\,\dd u$. The lower limit $\xi = 0$ becomes $u = -v$, with

$$
v = x\sqrt{\frac{2}{\lambda z}} ,
$$

the distance of $P$ from the geometrical edge of the shadow in this unit, positive on the bright side. Then

$$
U = \frac{U_0e^{ikz}e^{-i\pi/4}}{\sqrt2}\int_{-v}^{\infty}e^{i\pi u^2/2}\,\dd u .
$$

The real and imaginary parts of this integral define the **Fresnel integrals**,

$$
C(v) = \int_0^v\cos\frac{\pi u^2}{2}\,\dd u,\qquad S(v) = \int_0^v\sin\frac{\pi u^2}{2}\,\dd u .
$$

Both are odd functions and both tend to $\tfrac12$ as $v \to \infty$. Splitting the range at zero, $\int_{-v}^\infty = \int_{-v}^0 + \int_0^\infty = \left[C(v) + \tfrac12\right] + i\left[S(v) + \tfrac12\right]$, and the squared modulus is

$$
\frac{I}{I_0} = \frac12\left\{\left[C(v) + \tfrac12\right]^2 + \left[S(v) + \tfrac12\right]^2\right\}.
$$

**The Cornu spiral.** Plot the point $(C(v), S(v))$ as $v$ varies. Its velocity, $(\cos\tfrac{\pi v^2}2, \sin\tfrac{\pi v^2}2)$, has length 1, so $v$ is the length of the curve measured from the origin. The direction of the tangent is $\tfrac\pi2v^2$, and its rate of turning, the curvature, is $\pi v$: the curve winds ever more tightly into the two points $\pm(\tfrac12, \tfrac12)$. This is the curve of little arrows from the introduction. For the straight edge, $I/I_0$ is half the squared distance from the lower eye of the spiral to the point $v$.

![Left, the Cornu spiral: the dashed chord runs from the lower eye to the point v = 1.22, where it is longest. Dots mark v = −1, 0 and 1. Right, the intensity near the shadow of a straight edge, equal to half the squared length of that chord. It is a quarter of the free intensity at the geometrical edge, v = 0, and peaks at 1.37 at the point marked in both panels](../../../figures/optics/wave-optics/cornu-spiral-straight-edge.svg)

Follow the point along the spiral as the observer moves from the dark side to the bright one:

- **Deep in the shadow** the point is winding out of the lower eye, the chord is short, and its length grows smoothly: no fringes. For large $|v|$ the intensity follows $I \approx I_0/(2\pi^2v^2)$.
- **At the edge**, $v = 0$, the amplitude is exactly half the free one, because half the wavefront is covered. The intensity is $I_0/4$.
- **On the bright side** the point winds around the upper eye, and the chord alternately lengthens and shortens. The first maximum is $1.370\,I_0$ at $v = 1.217$, the first minimum $0.778\,I_0$ at $v = 1.873$, the second maximum $1.199\,I_0$ at $v = 2.344$. Far from the edge $I \to I_0$.

## A point source instead of a plane wave

Often the light comes from a small source at a finite distance $z_0$ in front of the edge. Take the origin where the axis through the source meets the plane of the edge, and let the edge lie on this axis. The incident wave is now spherical. By the same expansion of the distance as above, it reaches the point $\xi$ of the plane with an extra phase $\pi\xi^2/(\lambda z_0)$, while its amplitude is almost constant near the axis. The total quadratic phase is $\pi/\lambda$ times

$$
\frac{\xi^2}{z_0} + \frac{(\xi - x)^2}{z} = \left(\frac1z + \frac1{z_0}\right)\left(\xi - \frac{x}{M}\right)^2 + \frac{x^2}{z + z_0},\qquad M = \frac{z + z_0}{z_0} .
$$

To check it, expand the right side: the terms in $\xi^2$ and $\xi x$ agree at once, and those in $x^2$ because $\frac{z_0}{z(z+z_0)} + \frac1{z+z_0} = \frac1z$. The last term does not contain $\xi$, so it does not affect the intensity. What remains is the plane-wave integral with two replacements: $1/z$ becomes $1/z + 1/z_0$, and $x$ becomes $x/M$. The formula for $I/I_0$ still holds, with $I_0$ the intensity without the edge, and

$$
v = \frac xM\sqrt{\frac2\lambda\left(\frac1z + \frac1{z_0}\right)} = x\sqrt{\frac{2z_0}{\lambda z(z + z_0)}} .
$$

The factor $M$ is the ordinary magnification of a shadow cast by a point source. For $z_0 \to \infty$ the earlier result returns.

## Worked examples

**A razor blade.** A blade is lit by a wide laser beam with $\lambda = 600\unit{nm}$ and the screen is $z = 1.0\unit{m}$ behind it. The unit of length is $\sqrt{\lambda z/2} = \sqrt{3.0\times10^{-7}\unit{m^2}} = 0.548\unit{mm}$. The first bright fringe is at $x = 1.217\times0.548\unit{mm} = 0.67\unit{mm}$ from the geometrical edge, the first dark one at $1.03\unit{mm}$ and the second bright one at $1.28\unit{mm}$. The spacing shrinks from fringe to fringe. At $0.548\unit{mm}$ *inside* the shadow, $v = -1$ and $I = 0.041\,I_0$. With the screen four times closer, at $25\unit{cm}$, all distances are halved.

**A slit from near to far.** For a slit of width $2b$ and a point on its axis, the limits are $\pm w$ with $w = b\sqrt{2/(\lambda z)} = \sqrt{2N}$, and the same steps give $I/I_0 = 2\left[C(w)^2 + S(w)^2\right]$. Take $2b = 1.0\unit{mm}$ and $600\unit{nm}$:

| Distance $z$ | Fresnel number $N$ | $I/I_0$ on the axis |
|---|---|---|
| $0.10\unit{m}$ | $4.17$ | $0.93$ |
| $1.0\unit{m}$ | $0.417$ | $1.43$ |
| $10\unit{m}$ | $0.0417$ | $0.17$ |

Close to the slit the centre is almost as bright as with no slit. As the screen moves away the light first gathers on the axis: the intensity there passes through a last and highest maximum, $1.80\,I_0$, at $N = 0.73$ ($z = 0.57\unit{m}$). Beyond that the beam spreads: for small $w$, $C(w) \approx w$ and $S(w) \approx 0$, so $I/I_0 \approx 2w^2 = 4N$, which gives $0.167$ at $10\unit{m}$ and falls as $1/z$.

**A zone plate.** Fresnel zones around the axis have outer radii $\sqrt{n\lambda z}$, and neighbouring zones contribute with opposite signs, each with twice the free amplitude. Paint alternate zones black, and all that remains adds up. For $\lambda = 600\unit{nm}$ and $z = 0.50\unit{m}$ the first radii are $0.55\unit{mm}$ and $0.77\unit{mm}$. With five open zones (the 1st, 3rd, 5th, 7th and 9th) the amplitude is $5\times2 = 10$ times the free one, and the intensity at that point is $100\,I_0$. The plate, only $1.6\unit{mm}$ in radius, focuses like a lens, with a focal length that depends on the wavelength: $f = \rho_1^2/\lambda$.

## Checks

- **Dimensions.** $\sqrt{\lambda z}$ is a length, so $v$ and $N$ are pure numbers.
- **No obstacle.** As $v \to \infty$ the braces become $1^2 + 1^2 = 2$ and $I = I_0$.
- **Short wavelength.** At fixed $x$, $|v| \to \infty$ as $\lambda \to 0$: $I \to I_0$ on one side and $0$ on the other, a sharp shadow.
- **Long distance.** The slit example goes over into the $1/z$ law expected of a wave spreading in one transverse direction.

## Common mistakes

- **Believing that the edge of the shadow is where the light drops to half.** The *amplitude* is halved there, the intensity is a quarter.
- **Mixing normalizations.** Some tables define the Fresnel integrals with $\cos t^2$ and $\sin t^2$. Their limits are then $\tfrac12\sqrt{\pi/2}$ rather than $\tfrac12$.
- **Judging near and far by distance alone.** What counts is $N = b^2/(\lambda z)$. One metre is far for a hole of $0.1\unit{mm}$ and near for one of $10\unit{mm}$.
- **Scaling the fringes linearly with distance.** Edge fringes move out as $\sqrt z$; far-field patterns grow as $z$.
- **Using a plane-wave formula for a nearby source.** If the source is as far before the edge as the screen is behind it, $z_0 = z$, the fringes are $\sqrt2$ times wider than the plane-wave formula says.

The model is scalar: it ignores polarization and the material and thickness of the edge, and fails within a few wavelengths of it.

## Connections

The page carries out the integral of the [Huygens-Fresnel principle](huygens-fresnel-principle.md) with the first correction for the curvature of the wavelets, and the Fresnel zones introduced there reappear in the zone plate. *Fraunhofer diffraction* is its limit for small $N$. *Scalar diffraction theory* reads the Fresnel integral as a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) with a quadratic phase factor.
