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

Stokes' theorem relates a line integral around a closed loop to a surface integral of the [curl](curl.md) over any surface that has the loop as its edge. It is the circulation counterpart of the divergence theorem.

## Statement

Let $S$ be an oriented, piecewise smooth surface with boundary curve $C=\partial S$, and let $\vec A$ be a vector field with continuous first derivatives near $S$. Then

$$
\oint_C\vec A\cdot\dd\vec\ell=\int_S(\nabla\times\vec A)\cdot\dd\vec S
$$

The orientation of $C$ and the normal $\vers n$ of $S$ are linked by the right-hand rule: if the fingers of the right hand curl along the direction of travel on $C$, the thumb points along $\vers n$. Both sides have dimensions $[A][L]$.

## Sketch of the argument

Tile $S$ with small loops. For each small plaquette of area $\Delta S$ and normal $\vers n$, the circulation is $\vers n\cdot(\nabla\times\vec A)\,\Delta S$ to first order, which is the definition of the curl as circulation per unit area. Adding all the loops, each interior edge is traversed once in each direction and the contributions cancel. What remains is the circulation around the outer boundary $C$.

## Consequences

- Surface independence: the flux of $\nabla\times\vec A$ is the same for every surface sharing the boundary $C$. Equivalently, the flux of a curl through a closed surface vanishes.
- Conservative fields: if $\nabla\times\vec F=\vec0$ on a simply connected region, then $\oint\vec F\cdot\dd\vec\ell=0$ for every closed loop, and $\vec F=-\nabla U$.
- Electromagnetism: integrating Faraday's law gives the induced emf, $\oint\vec E\cdot\dd\vec\ell=-\dd\Phi_B/\dd t$, and Ampère's law gives $\oint\vec B\cdot\dd\vec\ell=\mu_0I_\text{enc}$ in the static case.

**Example.** Let $\vec A=-y\,\uI+x\,\uJ$ and let $C$ be the circle of radius $R=3\unit{m}$ in the $xy$ plane, counterclockwise. On $C$, $\vec A\cdot\dd\vec\ell=R\cdot R\,\dd\varphi$, so the circulation is $2\pi R^2=18\pi\approx56.5\unit{m^2}$. The curl is $\nabla\times\vec A=2\,\uK$; the flux through the flat disc (area $\pi R^2=9\pi\unit{m^2}$, normal $\uK$) is $2\cdot9\pi=18\pi$. They match.

**Limiting case.** If the surface shrinks to a point, the boundary circulation divided by the area tends to $\vers n\cdot\nabla\times\vec A$, recovering the definition of the curl. If $S$ lies in a plane, the theorem reduces to [Green's theorem](greens-theorem.md).
