---
id: geometry/vector-and-tensor-calculus/divergence-theorem
title: Divergence theorem
summary: The flux of a vector field through a closed surface equals the integral of its divergence over the enclosed volume.
prerequisites: [geometry/vector-and-tensor-calculus/divergence]
tags: [vector-calculus, integral-theorems, flux]
aliases: [teorema della divergenza, teorema di Gauss]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The divergence theorem (Gauss's theorem) converts a surface integral over a closed surface into a volume integral of the [divergence](divergence.md), and back. It expresses the idea that the total amount of "source" inside a region equals what flows out through its boundary.

## Statement

Let $V$ be a bounded region with a piecewise smooth closed boundary surface $S=\partial V$, and let $\vec A$ be a vector field with continuous first derivatives on $V$ and $S$. Then

$$
\oint_S \vec A\cdot\dd\vec S=\int_V \nabla\cdot\vec A\;\dd V
$$

where $\dd\vec S=\vers n\,\dd S$ points along the outward unit normal $\vers n$. Both sides have the dimensions of $[A][L]^2$.

## Why it holds

Split $V$ into many small cells. For each cell, the outward flux equals $(\nabla\cdot\vec A)\,\Delta V$ to first order (this is the definition of divergence as flux per unit volume). When the cells are added, the flux through a face shared by two neighbours appears twice with opposite normals and cancels. Only the faces lying on $S$ survive, which gives the left-hand side. Taking the number of cells to infinity gives the equality.

## Consequences

- Gauss's law: from $\nabla\cdot\vec E=\rho_q/\varepsilon_0$ one gets $\oint\vec E\cdot\dd\vec S=Q_\text{enc}/\varepsilon_0$.
- Conservation laws: integrating $\partial_t\rho+\nabla\cdot\vec J=0$ over a fixed volume gives $\dd Q/\dd t=-\oint\vec J\cdot\dd\vec S$.
- Green's identities, obtained by applying the theorem to $f\nabla g$: $\int_V(f\nabla^2g+\nabla f\cdot\nabla g)\dd V=\oint_S f\,\nabla g\cdot\dd\vec S$.

**Example.** Take $\vec A=\vec r=(x,y,z)$ and a sphere of radius $R=2\unit{m}$. Volume side: $\nabla\cdot\vec r=3$, so the integral is $3\cdot\tfrac43\pi R^3=4\pi R^3=4\pi\cdot8\approx100.5\unit{m^3}$. Surface side: on the sphere $\vec r=R\,\vers n$, so $\vec A\cdot\vers n=R$, and the flux is $R\cdot4\pi R^2=4\pi R^3\approx100.5\unit{m^3}$. The two agree.

**Limiting case.** For a field with $\nabla\cdot\vec A=0$, such as $\vec A=\vec r/r^3$ away from the origin, the flux through any closed surface not enclosing the origin is zero. Enclosing the origin, the flux is $4\pi$ because of the singularity there, which is why the theorem requires smoothness inside $V$.

See the related theorem for circulation: [Stokes' theorem](stokes-theorem.md).
