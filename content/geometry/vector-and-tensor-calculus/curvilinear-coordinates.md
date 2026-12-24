---
id: geometry/vector-and-tensor-calculus/curvilinear-coordinates
title: Curvilinear coordinates
summary: Coordinate systems such as cylindrical and spherical, with scale factors and local orthogonal basis vectors.
prerequisites: [geometry/vector-and-tensor-calculus/laplacian]
tags: [vector-calculus, coordinates, scale-factors]
aliases: [coordinate curvilinee]
references:
  - title: "Orthogonal coordinates"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Orthogonal_coordinates"
    license: "CC-BY-SA-4.0"
    note: "Scale factors, gradient, divergence, curl and Laplacian; scale factors of cylindrical and spherical coordinates."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Longitude and latitude locate a ship far better than three Cartesian coordinates measured from the centre of the Earth. But one degree of longitude is about $111\unit{km}$ at the equator and shrinks to nothing at the poles, so a difference in degrees is not yet a distance. That is the bargain of **curvilinear coordinates**: the coordinates fit the shape of the problem, and in exchange each one needs a conversion factor, varying from point to point, that turns a change of coordinate into a length. Once these **scale factors** are known, lengths, areas, volumes and all the operators built from $\nabla$ follow from them.

## Scale factors and unit vectors

Let the position be a function of three coordinates, $\vec r(q_1,q_2,q_3)$. Changing only $q_i$ moves the point along a *coordinate curve*, and the derivative $\partial\vec r/\partial q_i$ is tangent to it. Its length and direction are the scale factor and the local unit vector:

$$
h_i=\left|\frac{\partial\vec r}{\partial q_i}\right|, \qquad \vers e_i=\frac{1}{h_i}\,\frac{\partial\vec r}{\partial q_i} .
$$

The units of $h_i$ are metres per unit of $q_i$: for a coordinate that is already a length $h_i$ is a pure number, and for an angle it is a length per radian. The system is **orthogonal** when the three $\vers e_i$ are perpendicular to each other at every point. This page assumes that, with the coordinates ordered so that $\vers e_1\times\vers e_2=\vers e_3$.

Take spherical coordinates, with $r$ the distance from the origin, $\theta$ the polar angle measured from the $z$ axis and $\varphi$ the azimuth:

$$
\vec r=(r\sin\theta\cos\varphi,\;r\sin\theta\sin\varphi,\;r\cos\theta) .
$$

The three derivatives are

$$
\begin{aligned}
\partial_r\vec r&=(\sin\theta\cos\varphi,\;\sin\theta\sin\varphi,\;\cos\theta),\\
\partial_\theta\vec r&=(r\cos\theta\cos\varphi,\;r\cos\theta\sin\varphi,\;-r\sin\theta),\\
\partial_\varphi\vec r&=(-r\sin\theta\sin\varphi,\;r\sin\theta\cos\varphi,\;0).
\end{aligned}
$$

Squaring and adding the components, with $\sin^2+\cos^2=1$, gives lengths $1$, $r$ and $r\sin\theta$. The dot product of any two of them is zero, so the system is orthogonal. The same calculation for cylindrical coordinates, $\vec r=(\rho\cos\varphi,\rho\sin\varphi,z)$, gives the other row of the table.

| System | Coordinates | Scale factors | Volume element |
|---|---|---|---|
| Cylindrical | $\rho,\ \varphi,\ z$ | $1,\ \rho,\ 1$ | $\rho\,\dd\rho\,\dd\varphi\,\dd z$ |
| Spherical | $r,\ \theta,\ \varphi$ | $1,\ r,\ r\sin\theta$ | $r^2\sin\theta\,\dd r\,\dd\theta\,\dd\varphi$ |

The scale factors can also be read from a picture. Changing $\theta$ swings the point along a circle of radius $r$, so an angle $\dd\theta$ covers an arc $r\,\dd\theta$. Changing $\varphi$ carries it around the $z$ axis, on a circle whose radius is only the distance from that axis, $r\sin\theta$. This is the quickest way to recover the table when it has been forgotten. The unit vectors themselves turn as the point moves: $\vers e_r$ points up at the north pole and sideways at the equator.

## Lengths, areas and volumes

A small displacement is the sum of the steps along the three curves,

$$
\dd\vec r=\sum_i\frac{\partial\vec r}{\partial q_i}\,\dd q_i=\sum_i h_i\,\dd q_i\,\vers e_i, \qquad \dd s^2=\sum_i h_i^2\,\dd q_i^2 .
$$

A small cell of the grid is therefore a box with perpendicular sides $h_1\dd q_1$, $h_2\dd q_2$, $h_3\dd q_3$. Its faces have areas such as $h_2h_3\,\dd q_2\,\dd q_3$, and its volume is $\dd V=h_1h_2h_3\,\dd q_1\,\dd q_2\,\dd q_3$.

![(a) Two cells of a polar grid with the same coordinate steps: the outer one is wider, because its curved side is $\rho\,\dd\varphi$. The unit vectors (solid: radial, dashed: angular) turn from point to point. (b) A cell in spherical coordinates, with sides $\dd r$ (at the edges joining the inner and outer faces), $r\,\dd\theta$ (dashed) and $r\sin\theta\,\dd\varphi$ (solid arcs). The distance from the $z$ axis is $r\sin\theta$, and that is the radius of the arc in $\varphi$.](../../../figures/geometry/vector-and-tensor-calculus/curvilinear-cells.svg)

**Worked example: a one-degree cell on the Earth.** Take a sphere of radius $r=6371\unit{km}$ and a cell of one degree by one degree centred at latitude $60^\circ$, so $\theta=30^\circ$. One degree is $0.01745\unit{rad}$. The north–south side is $r\,\dd\theta=111.2\unit{km}$. The east–west side is $r\sin\theta\,\dd\varphi=55.6\unit{km}$, half as long. The area is $111.2\times55.6\approx6182\unit{km^2}$, against $12\,364\unit{km^2}$ for the same step at the equator. Integrating exactly over the cell gives $6182.1\unit{km^2}$, so one degree is small enough here for the box formula.

## The gradient

The [gradient](gradient.md) is defined by $\dd f=\nabla f\cdot\dd\vec r$ for every small displacement. Write $\nabla f=\sum_iG_i\vers e_i$ and compare two expressions for the same change:

$$
\dd f=\sum_i\frac{\partial f}{\partial q_i}\,\dd q_i=\sum_iG_i\,h_i\,\dd q_i .
$$

The $\dd q_i$ are independent, so the coefficients must match:

$$
\nabla f=\sum_i\frac{1}{h_i}\,\frac{\partial f}{\partial q_i}\,\vers e_i .
$$

This is still a change of $f$ per metre. The factor $1/h_i$ converts "per unit of coordinate" into "per unit of length".

## Divergence, Laplacian and curl

The [divergence](divergence.md) is the outward flux per unit volume, so compute the flux of $\vec A=\sum_iA_i\vers e_i$ out of one cell. Through a face of constant $q_1$ the flux is $A_1h_2h_3\,\dd q_2\,\dd q_3$. The opposite face, at $q_1+\dd q_1$, has a different $A_1$ *and* a different area, so the net outflow through the pair is

$$
\frac{\partial}{\partial q_1}\big(h_2h_3A_1\big)\,\dd q_1\,\dd q_2\,\dd q_3 .
$$

Add the other two pairs and divide by $\dd V$:

$$
\nabla\cdot\vec A=\frac{1}{h_1h_2h_3}\left[\frac{\partial(h_2h_3A_1)}{\partial q_1}+\frac{\partial(h_3h_1A_2)}{\partial q_2}+\frac{\partial(h_1h_2A_3)}{\partial q_3}\right].
$$

The [Laplacian](laplacian.md) is the divergence of the gradient, so put $A_i=h_i^{-1}\partial f/\partial q_i$. In spherical coordinates this gives

$$
\nabla^2f=\frac1{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial f}{\partial r}\right)+\frac1{r^2\sin\theta}\frac{\partial}{\partial\theta}\!\left(\sin\theta\frac{\partial f}{\partial\theta}\right)+\frac1{r^2\sin^2\theta}\frac{\partial^2f}{\partial\varphi^2},
$$

and in cylindrical coordinates

$$
\nabla^2f=\frac1\rho\frac{\partial}{\partial\rho}\!\left(\rho\frac{\partial f}{\partial\rho}\right)+\frac1{\rho^2}\frac{\partial^2f}{\partial\varphi^2}+\frac{\partial^2f}{\partial z^2} .
$$

The [curl](curl.md) comes from the circulation around one face in the same way. The sides have lengths $h_i\,\dd q_i$, so the factors now multiply the components along the sides:

$$
(\nabla\times\vec A)_1=\frac{1}{h_2h_3}\left[\frac{\partial(h_3A_3)}{\partial q_2}-\frac{\partial(h_2A_2)}{\partial q_3}\right],
$$

and the other two components follow by the cyclic change $1\to2\to3\to1$.

## Checks

- **A uniform field.** The constant field $\uK$ has spherical components $A_r=\cos\theta$, $A_\theta=-\sin\theta$, $A_\varphi=0$. The radial term of the divergence is $\frac{1}{r^2}\partial_r(r^2\cos\theta)=\frac{2\cos\theta}{r}$ and the polar term is $\frac{1}{r\sin\theta}\partial_\theta(-\sin^2\theta)=-\frac{2\cos\theta}{r}$. They cancel, as they must for a field that is the same everywhere.
- **A known Laplacian.** For $f=r^2$, $\nabla^2f=\frac{1}{r^2}\partial_r(2r^3)=6$, the same as for $x^2+y^2+z^2$.
- **A known volume.** Integrating $r^2\sin\theta$ over a ball of radius $R$ gives $\frac{R^3}{3}\cdot2\cdot2\pi=\frac43\pi R^3$.
- **Dimensions.** Every term of $\nabla^2f$ carries two inverse lengths. A derivative with respect to a length brings its own; where the derivatives are with respect to an angle, the scale factors supply them, as in $1/r^2$.

## Common mistakes

- **Forgetting the scale factor in an integral.** $\dd r\,\dd\theta\,\dd\varphi$ is not a volume, and does not even have the right units.
- **Differentiating components as if the unit vectors were constant.** The field $\vers e_r$ has constant components $(1,0,0)$, yet its divergence is $2/r$, because the arrows spread out.
- **Mixing conventions.** Many mathematics texts exchange the names $\theta$ and $\varphi$. Check which angle is measured from the axis before copying a formula.
- **Trusting the coordinates where they fail.** On the $z$ axis $h_\varphi=0$: the azimuth is undefined there, and terms with $1/\sin\theta$ blow up even for perfectly smooth fields. The fault lies in the coordinates, not in the field.

## Connections

This page builds on the [Laplacian](laplacian.md) and the operators behind it. Motion described with turning unit vectors is worked out in [kinematics in polar coordinates](../../mechanics/kinematics/kinematics-in-polar-coordinates.md). The Laplacians above are the starting point for [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md), which leads to [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) and [Bessel functions](../../differential-equations/special-functions/bessel-functions.md). For coordinates that are not orthogonal, the scale factors are replaced by a full metric, introduced under [covariance and contravariance](covariance-and-contravariance.md).
