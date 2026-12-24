---
id: optics/geometrical-optics/mirrors-and-lenses
title: Mirrors and lenses
summary: Image formation by spherical mirrors and thin lenses in the paraxial approximation.
prerequisites: [optics/geometrical-optics/reflection-and-refraction]
tags: [optics, geometrical-optics, lenses, mirrors, image-formation, paraxial-approximation]
aliases: [specchi e lenti, specchi sferici, lenti sottili]
references:
  - title: Lens
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Thin_lens
    license: CC-BY-SA-4.0
    note: Checked the definition of a thin lens, the signs of object and image distance and magnification, that inverse focal lengths add for thin lenses close together, and the three principal rays.
  - title: Curved mirror
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Curved_mirror
    license: CC-BY-SA-4.0
    note: Checked the table of images of concave and convex mirrors, the centre of curvature at twice the focal length, the signs, and the warning on car mirrors.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hold a magnifying glass between a window and a sheet of paper. At one particular distance a small, sharp, upside-down picture of the window appears on the paper. Every point of the window sends light in all directions; the lens catches the part of it that falls on its surface and bends it so that all the rays from one point meet again at one point. That meeting point is the **image**. A curved mirror does the same by reflection.

The laws needed are only those of [reflection and refraction](reflection-and-refraction.md), applied at each point of a curved surface. What makes them useful is an approximation. For rays that stay close to the axis and make small angles with it, all the rays from an object point meet at the same place, whatever part of the surface they strike. The picture to keep in mind is that a lens or mirror changes the *spread* of a bundle of rays. Light that diverges from a point at distance $s$ arrives as a diverging cone, and the element adds a fixed amount of convergence. If that is more than enough, the cone converges to a real image; if not, it still diverges, but as if it came from somewhere else.

## Definitions and signs

The line through the centres of the surfaces is the **optical axis**. An object at a distance $s$ from the element has its image at a distance $s'$. The **focal length** $f$ describes the element. All are lengths, in metres. The conventions used here are:

- $s > 0$ for a real object, on the side from which the light arrives.
- $s' > 0$ when the image is on the side to which the light goes: behind a lens, in *front* of a mirror. The rays really meet there and the image is **real**. If $s' < 0$ the rays only seem to come from the image, which is **virtual** and cannot be caught on a screen.
- The radius of curvature $R$ of a surface is positive when its centre is on the side to which the light goes. So a concave mirror has $R > 0$, and so does a refracting surface that bulges toward the incoming light.

A **thin** lens is one whose thickness is negligible compared with $s$, $s'$ and the radii. For thin lenses and for spherical mirrors, the same equation holds:

$$
\frac1s + \frac1{s'} = \frac1f ,
$$

with, for a mirror and for a lens of refractive index $n$ in air,

$$
f_\text{mirror} = \frac R2, \qquad \frac{1}{f_\text{lens}} = (n-1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) .
$$

The second formula is the **lensmaker's equation**; surface 1 is the one met first. The transverse **magnification**, the ratio of image height to object height, is

$$
M = \frac{y'}{y} = -\frac{s'}{s} ,
$$

negative when the image is inverted. An object at infinity, $1/s = 0$, has its image at $s' = f$, the **focal point**. If $f > 0$ the element is converging, if $f < 0$ diverging. The **power** $1/f$ is measured in dioptres, $1\unit{D} = 1\unit{m^{-1}}$.

## Deriving the mirror equation

Rays are **paraxial** when their angles $\alpha$ satisfy $\sin\alpha \approx \tan\alpha \approx \alpha$, with $\alpha$ in radians.

Consider a concave mirror with centre of curvature $C$. A ray from an axial point $O$ at distance $s$ strikes the mirror at height $h$, and after reflection crosses the axis at $I$, at distance $s'$. Let the incident ray, the radius from $C$ and the reflected ray make angles $\alpha$, $\varphi$ and $\beta$ with the axis. For small angles,

$$
\alpha = \frac hs, \qquad \varphi = \frac hR, \qquad \beta = \frac h{s'} .
$$

The radius is the normal to the mirror. The angle of incidence is $\varphi - \alpha$ and the angle of reflection is $\beta - \varphi$. The law of reflection makes them equal, so $\alpha + \beta = 2\varphi$. Dividing by $h$,

$$
\frac1s + \frac1{s'} = \frac2R .
$$

The height $h$ has cancelled. That is the whole point: every paraxial ray from $O$ passes through the same $I$. Letting $s \to \infty$ shows that $f = R/2$.

## Deriving the thin-lens equation

**One refracting surface.** Light passes from index $n_1$ to index $n_2$ through a spherical surface of radius $R > 0$. With the same notation, the angle of incidence is now $\theta_1 = \alpha + \varphi$, since the ray diverges from the axis while the normal leans the other way, and the angle of refraction is $\theta_2 = \varphi - \beta$. For small angles Snell's law is $n_1\theta_1 = n_2\theta_2$:

$$
n_1(\alpha + \varphi) = n_2(\varphi - \beta) \quad\Rightarrow\quad n_1\alpha + n_2\beta = (n_2 - n_1)\varphi .
$$

Dividing by $h$,

$$
\frac{n_1}{s} + \frac{n_2}{s'} = \frac{n_2 - n_1}{R} .
$$

**Two surfaces.** A lens of index $n$ in air has two of them. The first gives an image at $s_1'$:

$$
\frac1s + \frac n{s_1'} = \frac{n-1}{R_1} .
$$

This image is the object for the second surface. If $s_1' > 0$, the light arriving there is converging toward a point beyond the surface, so the object is virtual, and its distance is $-s_1'$ when the thickness is neglected. Now light goes from $n$ to $1$:

$$
-\frac{n}{s_1'} + \frac1{s'} = \frac{1-n}{R_2} .
$$

Adding the two equations, the intermediate image disappears:

$$
\frac1s + \frac1{s'} = (n-1)\left(\frac1{R_1} - \frac1{R_2}\right) ,
$$

which is the thin-lens equation together with the lensmaker's equation.

**Magnification.** At the centre of a thin lens the two faces are parallel, so a ray through the centre continues in a straight line. The object, at height $y$, and the image, at height $y'$, are then in two similar triangles with a common vertex at the centre, on opposite sides of the axis: $y'/s' = -y/s$. For a mirror, the ray that strikes the vertex is reflected at an equal angle on the other side of the axis, with the same result.

## Drawing the image

![Top: a thin converging lens. Bottom: a concave mirror, drawn flatter than its true curvature. In both, the object is 1.7 focal lengths away and three rays from its tip meet at the tip of a real, inverted, enlarged image: the ray parallel to the axis (solid) goes through a focal point, the ray through the centre of the lens or the vertex of the mirror (dashed) goes straight on or is reflected symmetrically, and the ray through the other focal point, or the only one of the mirror (dotted), leaves parallel to the axis.](../../../figures/optics/geometrical-optics/lens-and-mirror-images.svg)

Two of the three **principal rays** of the figure are enough to find the image; the third is a check. The equation gives the complete list of cases for a converging lens or a concave mirror:

| Object | Image | Magnification |
|---|---|---|
| $s > 2f$ | real, inverted, $f < s' < 2f$ | reduced |
| $s = 2f$ | real, inverted, $s' = 2f$ | $M = -1$ |
| $f < s < 2f$ | real, inverted, $s' > 2f$ | enlarged |
| $s = f$ | at infinity | not defined |
| $s < f$ | virtual, upright, $s' < 0$ | enlarged |

A diverging lens or a convex mirror always gives a virtual, upright and reduced image of a real object, because $1/s' = 1/f - 1/s$ is negative and larger in modulus than $1/s$.

## Worked examples

**A biconvex lens.** The glass has $n = 1.50$ and both faces have a radius of $200\unit{mm}$. The first bulges toward the light, $R_1 = +200\unit{mm}$; the second bulges the other way, $R_2 = -200\unit{mm}$. Then $1/f = 0.50\times(1/200 + 1/200)\unit{mm^{-1}}$, so $f = 200\unit{mm}$, a power of $5.0\unit{D}$.

- Object at $s = 600\unit{mm}$: $1/s' = 1/200 - 1/600 = 1/300$. The image is real, at $300\unit{mm}$, with $M = -0.50$. This is a camera.
- Object at $s = 300\unit{mm}$: $s' = 600\unit{mm}$ and $M = -2.0$. This is a projector. It is also the first case with the light running backwards: object and image distances have been exchanged.
- Object at $s = 100\unit{mm}$: $1/s' = 1/200 - 1/100 = -1/200$. The image is virtual, at $200\unit{mm}$ on the same side as the object, with $M = +2.0$. This is a magnifying glass.

**The same lens in water.** The bending depends on the ratio of the indices, so $n$ is replaced by $1.50/1.333 = 1.125$, and $f$ becomes $200\times0.50/0.125 \approx 800\unit{mm}$. The lens is four times weaker.

**A convex car mirror.** With $R = -2.0\unit{m}$, $f = -1.0\unit{m}$. A car $10\unit{m}$ away gives $1/s' = -1 - 0.1 = -1.1\unit{m^{-1}}$, so $s' = -0.91\unit{m}$ and $M = 0.091$. The image is upright and small. The driver judges distance by size and takes the car to be farther than it is, hence the printed warning that objects are closer than they appear.

**Two thin lenses in contact.** The image formed by the first is a virtual object for the second, exactly as with the two surfaces above, so the powers add: $1/f = 1/f_1 + 1/f_2$. A lens of $+100\unit{mm}$ against one of $-200\unit{mm}$ gives $10 - 5 = 5\unit{D}$, that is $f = 200\unit{mm}$.

## Checks

- **Dimensions.** Every term of the imaging equation is an inverse length; $n$ and $M$ are pure numbers.
- **Plane mirror.** $R \to \infty$ gives $1/f = 0$, so $s' = -s$ and $M = +1$: a virtual, upright image of the same size, as far behind the mirror as the object is in front.
- **No glass.** If $n = 1$, or if the two faces are parallel ($R_1 = R_2$), the power is zero and rays go straight on.
- **Reversibility.** Exchanging $s$ and $s'$ leaves the equation unchanged, so object and image can swap places.

## Common mistakes and limits

- **Forcing signs in advance.** Insert each known quantity with its sign, and let the sign of the result tell whether the image is real. Other books use other conventions; never mix formulas from two of them.
- **Believing that a virtual image is not visible.** The eye sees it perfectly well. It only cannot be projected on a screen.
- **Covering half of a lens.** This does not remove half of the image. Every part of the lens forms the whole image, which becomes dimmer.
- **Thinking that only the principal rays form the image.** They are convenient to draw. All the rays through the lens contribute.
- **Using the formula far from the axis.** For a concave mirror with $R = 400\unit{mm}$, the exact law of reflection sends a parallel ray at height $h$ across the axis at a distance $R - R/(2\cos\varphi)$ from the vertex, with $\sin\varphi = h/R$. At $h = 40\unit{mm}$ this is $199.0\unit{mm}$ instead of $200$, and at $80\unit{mm}$ it is $195.9\unit{mm}$. The rays no longer meet at one point. This is *spherical aberration*.
- **Forgetting the colour.** Since $n$ depends on wavelength, so does $f$ for a lens. A mirror has no such defect.

## Connections

This page applies the laws of [reflection and refraction](reflection-and-refraction.md) to spherical surfaces. In the language of [Fermat's principle](fermats-principle.md), all paths from an object point to its image have the same optical length. *Thick lenses and compound optical systems* drops the assumption of negligible thickness, *ray transfer matrices* writes the same linear relations as matrices, and *optical aberrations* studies what the paraxial approximation leaves out.
