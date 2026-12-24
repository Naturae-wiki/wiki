---
id: geometry/vector-and-tensor-calculus/stokes-theorem
title: Stokes' theorem
summary: The circulation of a vector field around a closed curve equals the flux of its curl through a bounded surface.
prerequisites: [geometry/vector-and-tensor-calculus/curl]
tags: [vector-calculus, integral-theorems, circulation]
aliases: [teorema di Stokes, teorema del rotore]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Imagine a table covered with small coins, side by side, all spinning in the same sense. Where two coins touch, their rims move in opposite directions, so inside the sheet nothing is left over on average; only along the outer edge is there a net motion. **Stokes' theorem** says the same of a vector field. The [curl](curl.md) measures the circulation around each tiny loop of a surface. Added over the whole surface, the inner contributions cancel, and the total equals the circulation around the edge. A line integral around a curve can therefore be traded for a surface integral, and the surface can be any one that has the curve as its edge.

## Statement

Let $S$ be a bounded, piecewise smooth surface with two distinguishable sides, and let $C=\partial S$ be its boundary curve. Let $\vec A$ be a vector field with continuous first derivatives on and near $S$. Then

$$
\oint_C\vec A\cdot\dd\vec\ell=\int_S(\nabla\times\vec A)\cdot\dd\vec S .
$$

Here $\dd\vec\ell$ is the line element along $C$, and $\dd\vec S=\vers n\,\dd S$ is the area element along the unit normal $\vers n$. The left-hand side is the **circulation** of $\vec A$ around $C$; the right-hand side is the flux of its curl through $S$. Both have the units of $\vec A$ times a length.

The normal and the direction of travel must match, by the **right-hand rule**: if the fingers of the right hand curl along the direction of travel, the thumb points along $\vers n$. Equivalently, walking along $C$ with your head along $\vers n$, the surface is on your left.

## The idea: shared edges cancel

Cover $S$ with small tiles. The curl is the circulation per unit area, so the circulation around a tile of area $\Delta S$ is about $\vers n\cdot(\nabla\times\vec A)\,\Delta S$, and the sum over the tiles becomes the flux of the curl. But an edge shared by two tiles is travelled once in each direction, and its two contributions cancel. Only the edges along $C$ are travelled once, as panel (a) shows.

![(a) Nine tiles, each travelled counterclockwise. On every inner edge two opposite arrows (thin, in pairs) cancel; what remains is the circulation around the rim (thick). (b) A flat disc and a dome with the same rim, travelled in the same direction, with matching normals: Stokes' theorem gives the same flux of the curl through both.](../../../figures/geometry/vector-and-tensor-calculus/stokes-tiles-and-surfaces.svg)

## Proof with a parametrization

Describe $S$ by a smooth function $\vec r(u,v)$, where the parameters $(u,v)$ range over a flat region $D$ whose boundary is mapped to $C$. A piecewise smooth surface is treated one patch at a time. Write subscripts for partial derivatives, $\vec r_u=\partial\vec r/\partial u$ and $\vec r_v=\partial\vec r/\partial v$. Along $C$ we have $\dd\vec\ell=\vec r_u\,\dd u+\vec r_v\,\dd v$, so

$$
\oint_C\vec A\cdot\dd\vec\ell=\oint_{\partial D}\big(\vec A\cdot\vec r_u\big)\,\dd u+\big(\vec A\cdot\vec r_v\big)\,\dd v .
$$

This is a line integral in the flat $uv$ plane, where [Green's theorem](greens-theorem.md) applies; that theorem has its own direct proof, so the argument is not circular. It gives

$$
\iint_D\left[\frac{\partial}{\partial u}\big(\vec A\cdot\vec r_v\big)-\frac{\partial}{\partial v}\big(\vec A\cdot\vec r_u\big)\right]\dd u\,\dd v=\iint_D\big[\vec A_u\cdot\vec r_v-\vec A_v\cdot\vec r_u\big]\,\dd u\,\dd v ,
$$

because the terms $\vec A\cdot\vec r_{uv}$ and $\vec A\cdot\vec r_{vu}$ are equal and cancel (this step asks for continuous second derivatives of $\vec r$).

It remains to recognise the curl. Number the coordinates $x_1,x_2,x_3$ and let $u_j$, $v_j$ stand for the components of $\vec r_u$ and $\vec r_v$. By the chain rule the $i$-th component of $\vec A_u$ is $\sum_j(\partial_jA_i)\,u_j$, and similarly for $v$, so

$$
\vec A_u\cdot\vec r_v-\vec A_v\cdot\vec r_u=\sum_{i,j}\partial_jA_i\,(u_jv_i-v_ju_i) .
$$

The bracket is a component of the [cross product](../vector-algebra/cross-product.md) $\vec r_u\times\vec r_v$. For $j=1$, $i=2$ it is $u_1v_2-u_2v_1$, the third component; exchanging $i$ and $j$ changes its sign. That pair of terms thus contributes $(\partial_1A_2-\partial_2A_1)(\vec r_u\times\vec r_v)_3$, which is the third component of the curl times the third component of $\vec r_u\times\vec r_v$. The other two pairs give the other components, and the integrand is $(\nabla\times\vec A)\cdot(\vec r_u\times\vec r_v)$. Since $\dd\vec S=(\vec r_u\times\vec r_v)\,\dd u\,\dd v$ is the area element of a parametrized surface, the theorem is proved.

## Worked example: one rim, two surfaces

Let $\vec A=-y\,\uI+x\,\uJ$, with lengths in metres, and let $C$ be the circle of radius $R=3\unit{m}$ in the $xy$ plane, travelled counterclockwise.

- **Circulation.** On the circle $\vec A$ is tangent and has magnitude $R$, so the circulation is $R\cdot2\pi R=2\pi R^2=18\pi\approx56.5\unit{m^2}$.
- **Flux through the disc.** The curl is $\nabla\times\vec A=2\,\uK$ and the normal is $\uK$. The flux is $2\cdot\pi R^2=18\pi\unit{m^2}$.
- **Flux through the upper hemisphere.** The normal is radial, at an angle $\theta$ from the vertical, so $(\nabla\times\vec A)\cdot\vers n=2\cos\theta$. With $\dd S=R^2\sin\theta\,\dd\theta\,\dd\varphi$,

$$
\int_0^{2\pi}\!\!\int_0^{\pi/2}2\cos\theta\;R^2\sin\theta\,\dd\theta\,\dd\varphi=2\pi R^2\int_0^{\pi/2}2\sin\theta\cos\theta\,\dd\theta=2\pi R^2 .
$$

All three agree. The hemisphere has twice the area of the disc, but its surface is mostly tilted with respect to the curl.

## A magnetic field from its current

For steady currents, the magnetic field obeys $\nabla\times\vec B=\mu_0\vec J$, where $\vec J$ is the current density and $\mu_0=1.257\times10^{-6}\unit{T\,m/A}$ the vacuum permeability. Stokes' theorem turns this into $\oint_C\vec B\cdot\dd\vec\ell=\mu_0I$, with $I$ the current through any surface bounded by $C$.

A long straight wire of radius $a=1.0\unit{mm}$ carries $I=10\unit{A}$, spread uniformly. By symmetry $\vec B$ runs in circles around the axis with the same size $B$ all along each circle. At the surface of the wire, $2\pi a\,B=\mu_0I$, so

$$
B=\frac{\mu_0I}{2\pi a}=\frac{1.257\times10^{-5}}{6.283\times10^{-3}}=2.0\times10^{-3}\unit{T} .
$$

At half that radius the loop encloses a quarter of the area, hence a quarter of the current, and half the length: the field there is half as strong, $1.0\times10^{-3}\unit{T}$.

## Consequences and limits

**Any surface will do.** Two surfaces with the same rim and matching normals give the same flux of the curl. Glued together they form a closed surface, through which the net flux of a curl is therefore zero. This agrees with the [divergence theorem](divergence-theorem.md), because $\nabla\cdot(\nabla\times\vec A)=0$.

**Fields with zero curl.** If $\nabla\times\vec F=\vec0$ on a simply connected region, one in which every loop can be shrunk to a point without leaving it, every loop bounds a surface inside the region and the circulation vanishes. The line integral of $\vec F$ then depends only on the end points, which is what makes a [force conservative](../../mechanics/work-and-energy/conservative-forces.md).

**When it fails.** The field $(-y\,\uI+x\,\uJ)/(x^2+y^2)$ has zero curl away from the $z$ axis, but its circulation around the unit circle is $2\pi$. Every surface with that rim is pierced by the axis, where the field is not defined, so the theorem does not apply. Bulging the surface upwards does not help: the axis is infinitely long.

**Small loops.** If $C$ shrinks to a point, dividing both sides by the area gives back the definition of the curl as circulation per unit area.

## Common mistakes

- **Mismatched orientation.** Reversing either the normal or the direction of travel, but not both, changes the sign.
- **Confusing the two fluxes.** Stokes' theorem concerns the flux of $\nabla\times\vec A$, not of $\vec A$. The flux of $\vec A$ itself generally depends on the surface chosen.
- **One-sided surfaces.** A Möbius strip has no consistent normal, so its flux is not defined and the theorem cannot be used on it.

## Connections

Stokes' theorem extends the [curl](curl.md) from a point to a finite surface. For a flat surface it becomes [Green's theorem](greens-theorem.md). In the language of [differential forms](../differential-geometry/differential-forms.md) it merges with the divergence theorem and the fundamental theorem of calculus into one statement: the integral of a derivative over a region equals the integral of the original quantity over the boundary.
