---
id: differential-equations/greens-functions/method-of-images
title: "Method of images"
summary: "Satisfying boundary conditions by adding fictitious sources outside the domain."
prerequisites: [differential-equations/partial-differential-equations/laplace-and-poisson-equations, differential-equations/greens-functions/greens-functions-for-boundary-value-problems]
tags: [green-functions, electrostatics, boundary-conditions]
aliases: [metodo delle immagini, metodo delle cariche immagine]
references:
  - title: "Method of image charges"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Method_of_image_charges"
    license: "CC-BY-SA-4.0"
    note: "Magnitude qR/p of the image charge for a grounded sphere and its place on the line to the centre; image for a dielectric half-space need not be opposite."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Stand in front of a mirror and you see a second room behind the glass. There is no such room, yet the light on your side is exactly what it would send. The **method of images** uses this trick to solve equations. A wall changes the field of a source in a complicated way, because the wall itself responds. Sometimes the response looks, on our side, as if it came from a second, fictitious source behind the wall. Then the wall can be thrown away, and the field is a sum of two simple free-space fields. This page explains why the trick is legitimate, applies it to a plane and a sphere, and shows how the sign of the image depends on the kind of wall.

## Why fictitious sources are allowed

Let $V$ be a region with boundary $S$. The electric potential $\phi$, in volts, obeys the [Poisson equation](../partial-differential-equations/laplace-and-poisson-equations.md) $\nabla^2\phi=-\rho/\varepsilon_0$ in $V$, with $\rho$ the charge density and $\varepsilon_0$ the vacuum permittivity, and takes given values on $S$. A point charge $q$ at $\vec r_0$ in empty space has potential

$$
\frac{q}{4\pi\varepsilon_0\,|\vec r-\vec r_0|},
$$

which satisfies Laplace's equation everywhere except at $\vec r_0$. Two facts make the method work.

- **Images do not disturb the equation.** A charge placed *outside* $V$ adds a term with zero Laplacian inside $V$. The Poisson equation with the real charges still holds there.
- **The solution is unique.** By the [uniqueness theorem](../../electromagnetism/boundary-value-problems/uniqueness-theorems.md), only one potential satisfies the equation in $V$ and the values on $S$; if $V$ extends to infinity, as in the examples below, the potential must also vanish there. If the images produce the right boundary values, the potential found is the true one, however it was guessed.

In the language of [Green's functions](greens-functions-for-boundary-value-problems.md), $G=G_0+G_\text{image}$, here with the sign convention $-\nabla^2G=\delta^3(\vec r-\vec r')$. The first term is the free-space function $1/(4\pi|\vec r-\vec r'|)$. The second has zero Laplacian in $V$ and corrects the boundary values.

## Grounded plane

A charge $q$ sits at height $d$ above the grounded conducting plane $z=0$. Put an image $-q$ at $z=-d$. For $z\ge0$, with $s^2=x^2+y^2$,

$$
\phi=\frac{q}{4\pi\varepsilon_0}\left[\frac{1}{\sqrt{s^2+(z-d)^2}}-\frac{1}{\sqrt{s^2+(z+d)^2}}\right].
$$

At $z=0$ the two distances are equal and $\phi=0$. The conductor's real charge lies on its surface, with density

$$
\sigma=-\varepsilon_0\left.\frac{\partial\phi}{\partial z}\right|_{z=0}=-\frac{q\,d}{2\pi\,(s^2+d^2)^{3/2}} .
$$

Its integral over the plane is $-qd\int_0^\infty s\,(s^2+d^2)^{-3/2}\,\dd s=-q$, equal to the image charge.

**Force and energy.** The field that acts on $q$ is that of the surface charge, which above the plane equals the field of the image at distance $2d$. So $F=q^2/[4\pi\varepsilon_0(2d)^2]$, towards the plane. For $q=1\unit{nC}$ and $d=2\unit{cm}$ this is $5.6\times10^{-6}\unit{N}$. The energy is the work done to bring the charge in from infinity:

$$
U=-\int_d^\infty\frac{q^2}{16\pi\varepsilon_0z^2}\,\dd z=-\frac{q^2}{16\pi\varepsilon_0d}=-1.1\times10^{-7}\unit{J}.
$$

This is *half* the energy $-q^2/(8\pi\varepsilon_0d)$ of two real charges $\pm q$ at distance $2d$. As the charge approaches, its image moves too, and nobody does work on the image. Equivalently, the real field fills only half of space.

## Grounded sphere

Now let the conductor be a sphere of radius $R$ centred at the origin, with $q$ outside at distance $a>R$ from the centre. By symmetry an image must lie on the line from the centre to $q$. Let it have charge $q'$ and distance $b<R$ from the centre. For a point of the sphere at angle $\theta$ from that line, the squared distances to the charge and to the image are

$$
d^2=R^2+a^2-2Ra\cos\theta,\qquad d'^2=R^2+b^2-2Rb\cos\theta .
$$

The potential vanishes if $q'/d'=-q/d$ for every $\theta$, which needs a constant ratio $d'/d$. Try $b=R^2/a$:

$$
d'^2=R^2+\frac{R^4}{a^2}-\frac{2R^3}{a}\cos\theta=\frac{R^2}{a^2}\left(a^2+R^2-2Ra\cos\theta\right)=\frac{R^2}{a^2}\,d^2 .
$$

The ratio is $R/a$ on the whole sphere, so

$$
b=\frac{R^2}{a},\qquad q'=-\frac{R}{a}\,q .
$$

![Left: a charge q at distance 3R from the centre of a grounded sphere, and its image −q/3 at distance R/3. A point P of the sphere at distance d from the charge is at d/3 from the image, so the two potentials cancel. Right: heat released at distance d from a wall. An image of opposite sign keeps the wall at zero temperature rise; an equal image makes the curve flat at the wall, as insulation requires. The dashed parts behind the wall are fictitious.](../../../figures/differential-equations/greens-functions/image-sources-sphere-and-wall.svg)

**Worked example.** Let $R=10\unit{cm}$, $a=30\unit{cm}$ and $q=1\unit{nC}$, the proportions of the figure. Then $q'=-0.333\unit{nC}$ and $b=3.33\unit{cm}$. At the nearest point of the sphere the charge is $20\unit{cm}$ away and contributes $+44.9\unit{V}$; the image is $6.67\unit{cm}$ away and contributes $-44.9\unit{V}$. At the farthest point the distances are $40$ and $13.3\unit{cm}$, and the contributions are $\pm22.5\unit{V}$. The force on $q$ is an attraction,

$$
F=\frac{|q\,q'|}{4\pi\varepsilon_0\,(a-b)^2}=4.2\times10^{-8}\unit{N}.
$$

**Limits.** As $a\to\infty$, $q'\to0$: a distant charge induces little. Close to the surface, put $a=R+\epsilon$ with $\epsilon\ll R$. Then $q'\approx-q$ and $b\approx R-\epsilon$, the mirror image of the plane.

**A neutral, isolated sphere** has zero total charge, so one adds a second image $+qR/a$ at the centre. It raises the potential of the surface uniformly and keeps it an equipotential.

## The sign of the image

The method is not limited to electrostatics. Let a unit amount of heat be released at distance $d$ from a wall at $x=0$, and let $K(x,t)$ be the spreading Gaussian of the [heat equation](../partial-differential-equations/heat-equation.md), an even function of $x$. For $x>0$ the solution is

$$
u(x,t)=K(x-d,t)\mp K(x+d,t).
$$

- **Minus sign.** At $x=0$ the terms are $K(-d,t)-K(d,t)=0$: a wall held at fixed temperature.
- **Plus sign.** The slope at $x=0$ is $K'(-d,t)+K'(d,t)=0$, because $K'$ is odd: an insulated wall, with no heat flow.

An *opposite* image imposes zero value (Dirichlet); an *equal* image imposes zero slope (Neumann). Waves behave the same way: a pulse on a rope returns inverted from a fixed end and upright from a free one, as described in [reflection and transmission of waves](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md).

## Several walls, and dielectrics

Images must themselves be reflected in every other wall. Two grounded planes at a right angle need three images, with charges $-q$, $-q$ and $+q$ across the corner. An angle $\pi/n$, with $n$ a whole number, needs $2n-1$. Two parallel plates need infinitely many, like facing mirrors.

A flat boundary between dielectrics also works, with one image for each side. Let $q$ be in the medium of permittivity $\varepsilon_1$, facing a medium $\varepsilon_2$. In medium 1 the field is that of $q$ and of a mirror charge $q'$; in medium 2 it is that of a single charge $q''$ placed where $q$ is:

$$
q'=\frac{\varepsilon_1-\varepsilon_2}{\varepsilon_1+\varepsilon_2}\,q,\qquad q''=\frac{2\varepsilon_2}{\varepsilon_1+\varepsilon_2}\,q .
$$

Each potential is computed with the permittivity of its own medium. Continuity of $\phi$ requires $(q+q')/\varepsilon_1=q''/\varepsilon_2$, and continuity of the normal displacement field requires $q-q'=q''$; both hold. As $\varepsilon_2\to\infty$, $q'\to-q$, the conductor.

## Common mistakes and limits

- **Putting an image inside the region of interest.** That would add a real source there. Images always lie outside.
- **Using the solution behind the wall.** Inside the grounded conductor the field is zero, not that of the images.
- **Taking the image to be $-q$ for every shape.** For the sphere it is smaller. The total induced charge equals the image charge, by Gauss's law.
- **Expecting images for any shape.** Planes, spheres, cylinders and some corners work. For a general surface no finite set of point images exists, and one uses eigenfunction expansions or numerical methods.

## Connections

The method produces explicit [Green's functions for boundary value problems](greens-functions-for-boundary-value-problems.md) in more than one dimension. [Green's functions in electrostatics](../../electromagnetism/boundary-value-problems/greens-functions-in-electrostatics.md) uses the half-space result to find the potential of electrodes held at given voltages, and [uniqueness theorems](../../electromagnetism/boundary-value-problems/uniqueness-theorems.md) gives the justification in full.
