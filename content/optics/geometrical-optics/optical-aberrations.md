---
id: optics/geometrical-optics/optical-aberrations
title: Optical aberrations
summary: 'Departures from ideal imaging: spherical aberration, coma, astigmatism, field curvature and chromatic aberration.'
prerequisites: [optics/geometrical-optics/mirrors-and-lenses]
tags: [optics, geometrical-optics, aberrations, spherical-aberration, coma, achromatic-doublet]
aliases: [aberrazioni ottiche, aberrazione sferica, aberrazione cromatica]
references:
  - title: Optical aberration
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Optical_aberration
    license: CC-BY-SA-4.0
    note: Checked the monochromatic and chromatic classes, the third-order (Seidel) types, the comet shape of coma, the two focal lines of astigmatism, and barrel and pincushion distortion.
  - title: Achromatic lens
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Achromatic_lens
    license: CC-BY-SA-4.0
    note: Checked the doublet of positive crown and negative flint, the glasses BK7 and F2, the two wavelengths brought to one focus, and the history (Hall, Dollond's patent of 1758).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On a sunny day, look at the bottom of an empty white cup. The light reflected by its curved wall does not gather at a point. It draws a bright curve with a sharp cusp. The simple theory of [mirrors and lenses](mirrors-and-lenses.md) promises that all rays from a point meet again at a point, but that promise holds only for rays close to the axis, and for one colour. Real instruments need wide openings to collect light, wide fields to show more than one point, and all the colours. **Aberrations** are the ways in which the image then departs from the ideal one. They are not faults of manufacture: a perfectly polished spherical lens in general has them all.

The picture to keep in mind is a set of rings. Divide the lens into concentric rings, like a target. Each ring, taken alone, forms a fairly good image, but different rings place it at different depths, or at different heights, or with different sizes. The superposition is a blur with a characteristic shape, and the shape tells which aberration is at work.

## A classification by symmetry

In an ideal image, the wavefronts converging on the image point are spheres. In a real one they deviate from a sphere by a small distance $W$, in metres, which varies across the aperture. Rays are perpendicular to wavefronts, so a slope of $W$ tilts a ray, and at the image, a distance $s'$ away, the ray misses the ideal point by

$$
|\vec\varepsilon| = s'\,|\nabla W| ,
$$

where the gradient is taken over the aperture. Let a ray cross the aperture at distance $h$ from the axis, at an angle $\varphi$ from the direction in which the image point lies, and let the ideal image be at distance $y'$ from the axis.

The system is symmetric about its axis. So $W$ cannot depend on the orientation of the whole figure, only on the combinations that do not change when everything is rotated together: $h^2$, $y'^2$ and $hy'\cos\varphi$. For small $h$ and $y'$, expand in powers of these. Products of the first degree, such as $h^2$, describe only a shift of focus or a change of scale, which vanish if the image is compared with the ideal one. The first real errors are products of two of them. There are six, and $y'^4$ does not depend on the ray, so it has no effect. Five remain:

$$
W = a_1h^4 + a_2h^3y'\cos\varphi + a_3h^2y'^2\cos^2\varphi + a_4h^2y'^2 + a_5hy'^3\cos\varphi .
$$

The coefficients, in $\mathrm{m^{-3}}$, depend on the system. Since taking the gradient lowers the power of $h$ by one, the blurs are:

| Term | Name | Blur grows as |
|---|---|---|
| $a_1$ | spherical aberration | $h^3$ |
| $a_2$ | coma | $h^2y'$ |
| $a_3$ | astigmatism | $hy'^2$ |
| $a_4$ | field curvature | $hy'^2$ |
| $a_5$ | distortion | $y'^3$ (no blur, only a displacement) |

These are the **third-order** or **Seidel aberrations**, after Ludwig von Seidel. The table already contains practical advice. Closing the aperture to half its diameter reduces spherical aberration eight times, coma four times, and distortion not at all.

![Top left: parallel rays on a concave spherical mirror, traced exactly. Top right: the boxed region magnified. Rays near the axis meet at the paraxial focus, the outermost ones (dashed) cross the axis closer to the mirror, and the narrowest section of the bundle lies in between. Bottom: how a point is blurred by single aberrations, with each curve produced by one ring of the aperture and the outermost ring dashed. In coma the rings give circles that are displaced as well as enlarged. In astigmatism the point becomes a line, then a disc, then a perpendicular line as the focus is changed. Distortion leaves points sharp but bends a square grid (dotted).](../../../figures/optics/geometrical-optics/aberration-rays-and-spots.svg)

## Spherical aberration

This is the only one of the five present for a point on the axis. For a concave spherical mirror of radius $R$ it can be calculated exactly. A ray parallel to the axis at height $h$ meets the mirror where the normal makes an angle $\varphi_h$ with the axis, $\sin\varphi_h = h/R$. The normal passes through the centre $C$. The incident and reflected rays make equal angles $\varphi_h$ with it, so the triangle formed by $C$, the mirror point and the crossing point with the axis is isosceles, with base $R$. Its equal sides are $R/(2\cos\varphi_h)$, and the ray crosses the axis at a distance from the vertex

$$
x(h) = R - \frac{R}{2\cos\varphi_h} \approx R - \frac R2\left(1 + \frac{h^2}{2R^2}\right) = f - \frac{h^2}{8f} ,
$$

with $f = R/2$ and $1/\cos\varphi_h \approx 1 + h^2/(2R^2)$. The outer rays focus too short, by $h^2/(8f)$. Their slope is about $h/f$, so in the paraxial focal plane they miss the axis by

$$
\varepsilon(h) = \frac{h^3}{8f^2} ,
$$

proportional to $h^3$ as the table says.

**The best focus.** If the screen is moved toward the mirror by $z$, a ray lands at $\varepsilon = h^3/(8f^2) - zh/f$. Let $H$ be the largest height and write $h = Hq$ with $0 \le q \le 1$. Choosing $z = \tfrac34\,H^2/(8f)$ gives

$$
\varepsilon = \frac{H^3}{8f^2}\left(q^3 - \tfrac34q\right) = \frac{H^3}{32f^2}\left(4q^3 - 3q\right) .
$$

The last bracket never exceeds 1 in modulus: it equals $-1$ at $q = \tfrac12$ and $+1$ at $q = 1$. No other $z$ does better, because it would increase one of these two extremes. The **circle of least confusion** thus has a radius four times smaller than the blur in the paraxial plane.

**Cures.** A mirror can be shaped to avoid the defect. A paraboloid $x = h^2/(4f)$ sends every parallel ray exactly to its focus: the distance from the surface to the focus is $\sqrt{h^2 + (f-x)^2} = \sqrt{4fx + (f-x)^2} = f + x$, which compensates exactly for the distance $x$ that the ray did not travel, so all optical paths are equal. For a single thin glass lens with spherical faces, in parallel light, the defect cannot be zero, but it depends strongly on how the bending is shared between the faces.

## Off-axis defects

**Coma.** Use Cartesian coordinates $X = h\sin\varphi$, $Y = h\cos\varphi$ in the aperture, so $W = a_2y'(X^2+Y^2)Y$. Differentiating,

$$
\frac{\partial W}{\partial X} = 2a_2y'XY = a_2y'h^2\sin2\varphi, \qquad \frac{\partial W}{\partial Y} = a_2y'(X^2 + 3Y^2) = a_2y'h^2(2 + \cos2\varphi) .
$$

As $\varphi$ varies, this describes a circle of radius $a_2y'h^2$ whose centre is displaced by twice its radius. Circles from larger rings are bigger and farther away. All of them touch two lines at $\pm\arcsin\tfrac12 = \pm30^\circ$, so a star becomes a small comet with a bright head and a tail. A parabolic mirror, perfect on the axis, has coma as soon as the star leaves it.

**Astigmatism and field curvature.** With the $a_3$ and $a_4$ terms, $W$ is quadratic in $X$ and $Y$. That is a simple error of focus, but a different one for the two directions. Rays in the plane containing the axis and the object meet at one depth, and rays in the perpendicular plane at another. At each depth the image of a point is a short line, and the two lines are perpendicular. Since both errors of focus grow as $y'^2$, the sharp images lie on two bowl-shaped surfaces. If the astigmatism is removed, they coincide, but the common surface is still curved. For thin lenses of index $n_i$ and focal length $f_i$ in air, its curvature is the **Petzval sum** $\sum_i 1/(n_if_i)$ (stated here without proof). Unless the sum is zero, a flat detector cannot be in focus everywhere.

**Distortion.** Rays from each point meet, but at the wrong height, so the magnification changes across the field. If it decreases outward, squares look like barrels; if it increases, like pincushions.

## Chromatic aberration

The index of glass is greater for blue than for red, so a converging lens focuses blue closer to itself. For a thin lens $1/f = (n-1)K$, with $K = 1/R_1 - 1/R_2$. A small change $\delta n$ gives $\delta(1/f) = K\,\delta n = \delta n/[(n-1)f]$. Between a blue wavelength F ($486\unit{nm}$) and a red one C ($656\unit{nm}$),

$$
\frac1{f_F} - \frac1{f_C} = \frac{1}{Vf}, \qquad V = \frac{n_d-1}{n_F-n_C} ,
$$

where $n_d$ is the index in the yellow ($588\unit{nm}$) and $V$, the *Abbe number*, is a property of the glass. So $f_C - f_F \approx f/V$.

**The achromatic doublet.** Put two thin lenses of different glasses in contact. Their powers add, and so do their colour errors. Require a total power $1/f$ and no difference between F and C:

$$
\frac1{f_1} + \frac1{f_2} = \frac1f, \qquad \frac{1}{V_1f_1} + \frac1{V_2f_2} = 0 .
$$

The second gives $1/f_2 = -(V_2/V_1)/f_1$. Substituting in the first,

$$
f_1 = f\,\frac{V_1-V_2}{V_1}, \qquad f_2 = -f\,\frac{V_1-V_2}{V_2} .
$$

One lens converges and the other diverges. For a converging doublet the converging one must be of the glass with the *larger* $V$ (crown), the other of the glass with the smaller $V$ (flint). Chester Moore Hall is usually credited with the invention; John Dollond patented it in 1758.

## Worked examples

**A small telescope mirror.** A spherical mirror has diameter $150\unit{mm}$ and $f = 1200\unit{mm}$. With $H = 75\unit{mm}$, the marginal focus is short by $H^2/(8f) = 0.59\unit{mm}$. The blur has a radius $H^3/(8f^2) = 36.6\unit{\mu m}$ in the paraxial plane and $9.2\unit{\mu m}$ at the best focus. The diffraction of light alone gives a spot of radius about $1.22\,\lambda f/(2H) = 5.4\unit{\mu m}$ at $550\unit{nm}$, so this mirror should be made parabolic. With diameter $114\unit{mm}$ and $f = 1140\unit{mm}$, the geometrical blur is $4.5\unit{\mu m}$, less than the $6.7\unit{\mu m}$ of diffraction, and a sphere is good enough.

**Turning a lens round.** A thin plano-convex lens with $n = 1.5$ and $f = 100\unit{mm}$ receives parallel light. Exact ray tracing at $h = 10\unit{mm}$ puts the focus $1.2\unit{mm}$ short if the curved face is toward the light, but $4.6\unit{mm}$ short if the flat face is. The first arrangement shares the bending between two faces. The second leaves it all to one, at larger angles.

**A doublet with $f = 500\unit{mm}$.** For the glasses BK7, $V_1 = 64.2$, and F2, $V_2 = 36.4$. Then $f_1 = 217\unit{mm}$ and $f_2 = -382\unit{mm}$. A single BK7 lens would have $f_C - f_F \approx 500/64.2 = 7.8\unit{mm}$. In the doublet F and C coincide, and the yellow focus differs from them by only $0.25\unit{mm}$. This remainder is the *secondary spectrum*.

## Checks

- **Dimensions.** $h^3/f^2$ is a length. Every term of $W$ is $\mathrm{m^{-3}}\cdot\mathrm{m^4}$.
- **Paraxial limit.** As $h$ and $y'$ tend to zero, each of the five errors vanishes faster than $h$ and $y'$ themselves. Chromatic aberration does not: its blur falls only in proportion to $h$.
- **Symmetric mirror.** If a stop is placed at the centre of curvature of a spherical mirror, every direction is equivalent to every other. There is no special axis, so coma and astigmatism vanish. The images lie on a sphere of radius $R/2$ about $C$: field curvature remains, and so does spherical aberration.
- **One glass.** If $V_1 = V_2$, the doublet formulas give $f_1 = f_2 = 0$, lenses of infinite power: an achromat in contact needs two glasses.

## Common mistakes and limits

- **Blaming the polish.** These errors follow from the shape of ideal surfaces.
- **Expecting one cure for everything.** The five terms are independent. A parabola cures spherical aberration, not coma. Closing the aperture does not affect distortion.
- **Closing the aperture without limit.** Below a certain size, diffraction makes the image worse again.
- **Giving mirrors chromatic aberration.** The law of reflection does not contain $n$.
- **Trusting third-order formulas at wide apertures.** For the mirror in the figure, with $h = 80\unit{mm}$ and $f = 100\unit{mm}$, the formula gives a shift of $8.0\unit{mm}$, and exactly it is $9.1\unit{mm}$.

## Connections

The page takes up what the paraxial theory of [mirrors and lenses](mirrors-and-lenses.md) left out. The equality of optical paths used for the paraboloid is [Fermat's principle](fermats-principle.md). *Optical instruments* shows how much each instrument can tolerate, *optical dispersion* explains the numbers $n_F$, $n_d$, $n_C$, and *resolving power* gives the limit that remains when all aberrations are gone.
