---
id: geometry/vector-and-tensor-calculus/divergence
title: Divergence
summary: A scalar measure of how much a vector field spreads out from a point.
prerequisites: [geometry/vector-and-tensor-calculus/gradient]
tags: [vector-calculus, vector-fields, flux]
aliases: [divergenza]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The divergence of a vector field measures how strongly the field acts as a source or a sink at a point: positive where field lines spread out, negative where they converge. It uses the operator $\nabla$ introduced with the [gradient](gradient.md).

## Definition

For a differentiable vector field $\vec A = A_x\,\uI + A_y\,\uJ + A_z\,\uK$ the divergence is the scalar

$$
\nabla\cdot\vec A = \frac{\partial A_x}{\partial x}+\frac{\partial A_y}{\partial y}+\frac{\partial A_z}{\partial z}
$$

If $\vec A$ has dimensions $[A]$, then $\nabla\cdot\vec A$ has dimensions $[A][L]^{-1}$.

## Flux per unit volume

Consider a small box of volume $\Delta V=\Delta x\,\Delta y\,\Delta z$ centred at a point. The net flux of $\vec A$ out through the two faces perpendicular to $x$ is
$$
\big[A_x(x+\tfrac{\Delta x}{2})-A_x(x-\tfrac{\Delta x}{2})\big]\Delta y\,\Delta z \approx \frac{\partial A_x}{\partial x}\,\Delta V,
$$
and similarly for $y$ and $z$. Summing the three contributions and dividing by $\Delta V$ gives, in the limit of a vanishing box,

$$
\nabla\cdot\vec A=\lim_{\Delta V\to0}\frac{1}{\Delta V}\oint_{\partial(\Delta V)}\vec A\cdot\dd\vec S
$$

where $\dd\vec S$ is the outward-pointing area element of the surface enclosing $\Delta V$. This coordinate-free form is the true meaning of the divergence. Summed over a large region it becomes the [divergence theorem](divergence-theorem.md).

## Physical uses

If $\rho$ is a mass density and $\vec v$ a velocity field, the continuity equation $\partial_t\rho+\nabla\cdot(\rho\vec v)=0$ states that mass changes in a region only through flux across its boundary. Gauss's law in differential form is $\nabla\cdot\vec E=\rho_q/\varepsilon_0$, and the absence of magnetic monopoles is $\nabla\cdot\vec B=0$. An incompressible flow has $\nabla\cdot\vec v=0$.

**Example 1.** For $\vec A = x\,\uI+y\,\uJ+z\,\uK = \vec r$ we get $\nabla\cdot\vec r = 1+1+1 = 3$, everywhere.

**Example 2.** For $\vec A=x^2\,\uI+yz\,\uJ+\uK$, $\nabla\cdot\vec A = 2x+z$. At $(1,0,3)$ this equals $2+3=5$.

**Limiting case.** A uniform field $\vec A=\text{const}$ has zero divergence, because every derivative vanishes: whatever enters a region also leaves it.

The divergence of a gradient gives the [Laplacian](laplacian.md).
