---
id: mechanics/rigid-body/parallel-axis-theorem
title: "Parallel axis theorem"
summary: "Steiner's theorem: I = I_cm + M d^2."
prerequisites: [mechanics/rigid-body/moment-of-inertia, mechanics/newtonian-dynamics/center-of-mass]
tags: [rigid-body, moment-of-inertia]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Parallel axis theorem\"."
aliases: [teorema di Huygens-Steiner, teorema degli assi paralleli, teorema di Steiner]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The moment of inertia of a body depends on the axis, and it would be tedious to do a new integral for every axis. The **parallel axis theorem**, also called Steiner's or the Huygens–Steiner theorem, makes one integral enough for each direction. Once the moment about the axis through the center of mass is known, the moment about any parallel axis follows by adding one simple term. The picture behind it is a body carried around a distant axis like a cabin fixed to a turning arm. Its center of mass goes round a circle, and the body also turns once about itself on each lap. Each of these costs inertia, and the two costs add.

## Statement

Let a body have total mass $M$, in kilograms, and moment of inertia $I_\text{cm}$, in $\mathrm{kg\,m^2}$, about an axis through its [center of mass](../newtonian-dynamics/center-of-mass.md). Its moment of inertia about a parallel axis at distance $d$, in meters, is

$$
I = I_\text{cm} + Md^2 .
$$

The body may have any shape and any distribution of mass, and the second axis may pass inside it or outside. Two conditions matter: the axes are **parallel**, and the first passes through the **center of mass**.

![Parallel axis theorem: the moment of inertia about an axis at distance $d$ from a parallel axis through the center of mass is larger by $Md^2$.](../../../figures/mechanics/rigid-body/parallel-axis.svg)

## Proof

Take the $z$ axis along the axis through the center of mass, and let the other axis cross the $xy$ plane at the point $(a, b)$, so that $d^2 = a^2 + b^2$. The [moment of inertia](moment-of-inertia.md) uses distances perpendicular to the axis. For a mass element $\dd m$ at $(x, y, z)$ the squared distance from the second axis is $(x - a)^2 + (y - b)^2$, whatever $z$ is. Hence

$$
I = \int\left[(x - a)^2 + (y - b)^2\right]\dd m .
$$

Expand the squares and separate the integrals:

$$
I = \int(x^2 + y^2)\,\dd m - 2a\int x\,\dd m - 2b\int y\,\dd m + (a^2 + b^2)\int\dd m .
$$

- The first integral is $I_\text{cm}$, because $x^2 + y^2$ is the squared distance from the $z$ axis.
- The second and third are $M x_\text{cm}$ and $M y_\text{cm}$, by the definition of the center of mass. Both vanish, because the center of mass lies on the $z$ axis.
- The last is $d^2M$.

What remains is $I = I_\text{cm} + Md^2$. $\blacksquare$

The same steps in vector form are shorter. In the plane perpendicular to the axes, let $\vec r\,'$ be the position of $\dd m$ from the center-of-mass axis and $\vec d$ the position of the second axis. Its position from the second axis is $\vec r = \vec r\,' - \vec d$, and $r^2 = r'^2 - 2\,\vec d\cdot\vec r\,' + d^2$. On integrating, the middle term is $-2\,\vec d\cdot\int\vec r\,'\,\dd m = 0$. This is the triangle drawn on the left of the figure further down.

## What it says

- **The center of mass gives the minimum.** Since $Md^2\ge0$, of all parallel axes the one through the center of mass has the smallest moment of inertia. Plotted against the position of the axis, $I$ is a parabola with its lowest point there.
- **The extra term is that of a point particle.** $Md^2$ is the moment of a mass $M$ concentrated at the center of mass. Multiply the theorem by $\frac12\omega^2$. The kinetic energy $\frac12I\omega^2$ splits into $\frac12M(\omega d)^2$, for the center of mass moving at speed $\omega d$, and $\frac12I_\text{cm}\omega^2$, for the rotation about it. This is the first of [Koenig's theorems](../angular-momentum/koenigs-theorems.md) for a body turning about a fixed axis.
- **Far away, shape stops mattering.** When $d$ is much larger than the body, $I\approx Md^2$. For a solid sphere of radius $R$, with $I_\text{cm} = \frac25MR^2$, the error of the point-mass formula at $d = 10R$ is only $0.4\%$.

## Quick applications

- **Rod about one end**, length $\ell$: $\frac1{12}M\ell^2 + M(\ell/2)^2 = \frac13 M\ell^2$, the same as the direct integral.
- **Disc about a point of its rim**, with the axis perpendicular to the disc: $\frac12 MR^2 + MR^2 = \frac32 MR^2$. This is the moment of a cylinder about its line of contact with the ground, useful in [rolling motion](rolling-motion.md).

## Worked example: a clock pendulum

A pendulum is made of a uniform rod of mass $0.50\unit{kg}$ and length $1.0\unit{m}$, hung from its upper end, and a uniform disc of mass $2.0\unit{kg}$ and radius $0.10\unit{m}$, centered $0.90\unit{m}$ below the pivot. The axis is horizontal and perpendicular to the disc.

**About the pivot.** Bring each part to the axis of the pivot, then add:

- rod: $\frac13(0.50)(1.0)^2 = 0.1667\unit{kg\,m^2}$;
- disc: $\frac12(2.0)(0.10)^2 + (2.0)(0.90)^2 = 0.010 + 1.620 = 1.630\unit{kg\,m^2}$.

The total is $I = 1.797\unit{kg\,m^2}$. The disc's own $0.010$ is less than one per cent of it, so here the disc is almost a point.

**About the center of mass.** The center of mass of the whole is at

$$
d = \frac{0.50\times0.50 + 2.0\times0.90}{2.5} = 0.82\unit{m}
$$

from the pivot. Using the theorem backwards, $I_\text{cm} = 1.7967 - 2.5\,(0.82)^2 = 0.1157\unit{kg\,m^2}$. The right-hand part of the figure shows the moment about every parallel axis along the pendulum.

![Left: a mass element seen from the center of mass ($\vec r\,'$) and from the other axis ($\vec r$), which differ by $\vec d$. Right: moment of inertia of the pendulum of the example against the position of the axis. It is a parabola with its minimum, $I_\text{cm} = 0.116$ kg m², at the center of mass; at any other axis it is larger by $Md^2$.](../../../figures/mechanics/rigid-body/parallel-axis-parabola.svg)

**Check.** Computing $I_\text{cm}$ directly, with the rod's center $0.32\unit{m}$ and the disc's center $0.08\unit{m}$ from the center of mass:

$$
\tfrac1{12}(0.50)(1.0)^2 + 0.50\,(0.32)^2 + 0.010 + 2.0\,(0.08)^2 = 0.0417 + 0.0512 + 0.0100 + 0.0128 = 0.1157\unit{kg\,m^2},
$$

the same value. The moment about the pivot also fixes the period of small swings, $2\pi\sqrt{I/(Mgd)} = 1.88\unit{s}$ with $g = 9.81\unit{m/s^2}$ ([physical pendulum](../oscillations/physical-pendulum.md)).

## Common mistakes

- **Starting from an axis that is not through the center of mass.** The moment of a rod about its end is $\frac13M\ell^2$. Moving the axis $\ell/4$ from the end towards the center does *not* give $\frac13M\ell^2 + M(\ell/4)^2 = \frac{19}{48}M\ell^2$. The right way passes through the center of mass: $\frac1{12}M\ell^2 + M(\ell/4)^2 = \frac{7}{48}M\ell^2$. In general, between two parallel axes at distances $d_1$ and $d_2$ from the center of mass,
$$
I_2 = I_1 - Md_1^2 + Md_2^2 .
$$
- **Using the distance between two points on the axes.** $d$ is the perpendicular distance between the lines.
- **Forgetting the parts' own moments.** In a composite body each part needs its own $I_\text{cm}$ as well as its $Md^2$.
- **Applying it to inclined axes.** The theorem moves an axis without turning it. To change direction, use the [inertia tensor](inertia-tensor.md).

## Connections

The theorem rests only on the definitions of [moment of inertia](moment-of-inertia.md) and center of mass, so it is a fact about how mass is spread, not a law of dynamics. Together with the [perpendicular axis theorem](perpendicular-axis-theorem.md) it extends the table of [common bodies](moments-of-inertia-of-common-bodies.md) to most axes met in practice.
