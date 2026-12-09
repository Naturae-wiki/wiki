---
id: differential-equations/partial-differential-equations/laplace-and-poisson-equations
title: Laplace and Poisson equations
summary: The elliptic equations for potentials in electrostatics, gravity and steady flow, with harmonic functions, the mean-value property and uniqueness.
prerequisites: [geometry/vector-and-tensor-calculus/laplacian, differential-equations/partial-differential-equations/boundary-and-initial-conditions]
tags: [pde, elliptic, potential-theory]
aliases: [equazioni di Laplace e di Poisson, equazione di Laplace, equazione di Poisson]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Poisson equation relates a scalar potential to the sources that produce it, and its source-free form, the Laplace equation, governs equilibrium situations in which nothing changes in time.

## The equations

With the Laplacian $\nabla^2 = \partial_x^2 + \partial_y^2 + \partial_z^2$, the **Poisson equation** is

$$
\nabla^2 \phi = -\frac{\rho}{\varepsilon_0} \quad\text{(electrostatics)},\qquad \nabla^2\Phi = 4\pi G\rho_m \quad\text{(gravity)},
$$

where $\phi$ is the electric potential, $\rho$ the charge density, $\varepsilon_0$ the vacuum permittivity, $\Phi$ the gravitational potential, $G$ Newton's constant and $\rho_m$ the mass density. Where the source vanishes we get the **Laplace equation** $\nabla^2\phi = 0$. Steady-state temperature and incompressible irrotational flow obey the same equation. Both are elliptic, so they are posed with [boundary conditions](boundary-and-initial-conditions.md) on a closed surface.

## Harmonic functions

A solution of the Laplace equation is called **harmonic**. Three properties follow from the equation:

- **Mean-value property**: the value at a point equals the average over any sphere (circle in 2D) centred there that lies in the region of validity.
- **Maximum principle**: a harmonic function on a bounded region takes its maximum and minimum on the boundary, never strictly inside. In electrostatics this means that a charge-free region has no potential maximum or minimum, so no stable electrostatic trapping is possible (Earnshaw's theorem).
- **Uniqueness**: a Dirichlet problem has at most one solution, because the difference of two solutions is harmonic and vanishes on the boundary, hence vanishes everywhere. For Neumann data the solution is unique up to a constant.

**Example (2D).** The function $\phi = x^2 - y^2$ has $\phi_{xx} + \phi_{yy} = 2 - 2 = 0$. On a circle of radius $R$ about the origin, $\phi = R^2(\cos^2\theta - \sin^2\theta) = R^2\cos 2\theta$, whose average over $\theta$ is $0$, which equals $\phi(0,0) = 0$, as the mean-value property requires.

## Radial solutions

In spherical symmetry $\nabla^2\phi = \frac{1}{r^2}\frac{\dd}{\dd r}\!\left(r^2\frac{\dd\phi}{\dd r}\right) = 0$, with general solution $\phi = a + b/r$.

**Example.** Two concentric spheres at radii $1\unit{m}$ and $2\unit{m}$ are held at potentials $10\unit{V}$ and $0\unit{V}$. Then $a + b = 10$ and $a + b/2 = 0$, so $b = 20\unit{V\,m}$, $a = -10\unit{V}$, and $\phi(r) = -10\unit{V} + 20\unit{V\,m}/r$. At $r = 1.5\unit{m}$, $\phi = 3.33\unit{V}$, between the two boundary values, as the maximum principle demands. The term $b/r$ is the potential of a point source, and $a$ is a constant offset.

**Use in physics.** Electrostatics, Newtonian gravity, steady heat flow, and ideal fluid flow all reduce to this one equation. Its general solution technique for particular geometries uses [separation of variables](separation-of-variables.md), and the time-dependent partner is the [heat equation](heat-equation.md).
