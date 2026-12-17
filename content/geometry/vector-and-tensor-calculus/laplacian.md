---
id: geometry/vector-and-tensor-calculus/laplacian
title: Laplacian
summary: The divergence of the gradient, a second-order operator measuring how a field differs from its local average.
prerequisites: [geometry/vector-and-tensor-calculus/divergence]
tags: [vector-calculus, differential-operators, pde]
aliases: [laplaciano, operatore di Laplace]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Laplacian of a scalar field is the divergence of its gradient. It appears in the equations of electrostatics, heat conduction, wave propagation and quantum mechanics, wherever a quantity is compared with its surroundings.

## Definition

For a twice-differentiable scalar field $f(x,y,z)$, using the [gradient](gradient.md) and the [divergence](divergence.md),

$$
\nabla^2 f=\nabla\cdot(\nabla f)=\frac{\partial^2 f}{\partial x^2}+\frac{\partial^2 f}{\partial y^2}+\frac{\partial^2 f}{\partial z^2}
$$

The operator is also written $\Delta$ or $\nabla^2$. If $f$ has dimensions $[F]$, the Laplacian has dimensions $[F][L]^{-2}$. Applied to a vector field in Cartesian coordinates, it acts component by component: $\nabla^2\vec A=(\nabla^2A_x)\,\uI+(\nabla^2A_y)\,\uJ+(\nabla^2A_z)\,\uK$.

## Meaning: deviation from the average

Let $\bar f_R$ be the average of $f$ over a small sphere of radius $R$ centred at a point $\vec r$. A Taylor expansion shows

$$
\bar f_R=f(\vec r)+\frac{R^2}{6}\,\nabla^2 f(\vec r)+O(R^4)
$$

So $\nabla^2f>0$ means the field is smaller at the point than the average of its neighbours (a local dip), and $\nabla^2f<0$ means it is larger (a local bump). A function with $\nabla^2f=0$, called harmonic, equals its spherical average everywhere and has no local maximum or minimum inside a region.

## Equations built on the Laplacian

- Poisson: $\nabla^2V=-\rho/\varepsilon_0$, which reduces to Laplace's equation $\nabla^2V=0$ in empty space.
- Heat: $\partial_tT=\kappa\,\nabla^2T$, with diffusivity $\kappa$ in $\mathrm{m^2/s}$.
- Wave: $\partial_t^2u=c^2\nabla^2u$.
- Schrödinger: $-\frac{\hbar^2}{2m}\nabla^2\psi+V\psi=E\psi$.

A useful identity for vector fields is $\nabla\times(\nabla\times\vec A)=\nabla(\nabla\cdot\vec A)-\nabla^2\vec A$, used to derive the wave equation for light from Maxwell's equations.

**Example.** For $f=x^2+y^2+z^2=r^2$, $\nabla^2f=2+2+2=6$ everywhere. For $f=1/r$ with $r\neq0$, a direct calculation gives $\nabla^2(1/r)=0$, which is why the Coulomb potential satisfies Laplace's equation away from the charge.

**Check.** For $f=x^3$ the Laplacian is $6x$, which at $x=2$ is $12$; if $x$ is in metres and $f$ in $\mathrm{m^3}$ the result has units $\mathrm{m}$, i.e. $[F][L]^{-2}$ as stated.

Expressions for $\nabla^2$ in non-Cartesian systems are given under [curvilinear coordinates](curvilinear-coordinates.md).
