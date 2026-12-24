---
id: differential-equations/partial-differential-equations/laplace-and-poisson-equations
title: Laplace and Poisson equations
summary: The elliptic equations for potentials in electrostatics, gravity and steady flow, with harmonic functions, the mean-value property and uniqueness.
prerequisites: [geometry/vector-and-tensor-calculus/laplacian, differential-equations/partial-differential-equations/boundary-and-initial-conditions]
tags: [pde, elliptic, potential-theory]
aliases: [equazioni di Laplace e di Poisson, equazione di Laplace, equazione di Poisson]
references:
  - title: "Harmonic function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Harmonic_function"
    license: "CC-BY-SA-4.0"
    note: "Mean-value property on spheres contained in the region, and the maximum principle on compact subsets and connected regions."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Stretch a rubber sheet over a bent wire frame. The sheet settles into a shape with no bumps of its own: each point sits, to a good approximation for gentle slopes, at the average height of the points around it, because a point higher than its surroundings would be pulled down. That balance is the **Laplace equation**. Now press on the sheet with a finger. Where you press, the height differs from the local average, by an amount set by the pressure. That is the **Poisson equation**. The two describe equilibrium in many settings: the electric potential around charges, the gravitational potential around masses, the steady temperature in a solid. This page shows where they come from, proves the averaging property that explains almost everything about their solutions, and works two examples.

## The equations

Let $\phi(\vec x)$ be a scalar field and $\nabla^2 = \partial_x^2 + \partial_y^2 + \partial_z^2$ the [Laplacian](../../geometry/vector-and-tensor-calculus/laplacian.md). With a given source $s(\vec x)$, whose units are those of $\phi$ divided by $\mathrm{m^2}$,

$$
\nabla^2\phi = s \quad\text{(Poisson)}, \qquad \nabla^2\phi = 0 \quad\text{(Laplace)}.
$$

The main physical cases are

$$
\nabla^2\phi = -\frac{\rho}{\varepsilon_0} \quad\text{(electrostatics)}, \qquad \nabla^2\Phi = 4\pi G\rho_m \quad\text{(gravity)}.
$$

Here $\phi$ is the electric potential in volts, $\rho$ the charge density in $\mathrm{C/m^3}$ and $\varepsilon_0 = 8.854\times10^{-12}\unit{F/m}$ the vacuum permittivity; $\Phi$ is the gravitational potential in $\mathrm{J/kg}$, $G$ Newton's constant and $\rho_m$ the mass density. The signs differ because like charges repel while masses attract.

**Derivation.** Both equations combine two facts: the field is a gradient, and its flux out of any closed surface is proportional to the source inside. In electrostatics $\vec E = -\nabla\phi$, and Gauss's law in local form is $\nabla\cdot\vec E = \rho/\varepsilon_0$. Substituting the first into the second gives $-\nabla\cdot\nabla\phi = \rho/\varepsilon_0$, which is Poisson's equation. For steady heat flow the flux is $\vec q = -k\nabla u$ and energy balance is $\nabla\cdot\vec q = 0$ where no heat is generated, so with constant conductivity $k$ the temperature obeys $\nabla^2u = 0$.

## The mean-value property

A solution of Laplace's equation is called **harmonic**. Its central property is this: *the value of a harmonic function at a point equals its average over any sphere centred there, provided the closed ball lies in the region where the function is harmonic.*

**Proof.** Let $M(r)$ be the average of $\phi$ over the sphere $S_r$ of radius $r$ about $\vec x_0$. Write points of the sphere as $\vec x_0 + r\,\vers n$, where $\vers n$ runs over all directions and $\dd\Omega$ is the element of solid angle:

$$
M(r) = \frac{1}{4\pi}\int\phi(\vec x_0 + r\,\vers n)\,\dd\Omega .
$$

Differentiating under the integral, $\partial\phi/\partial r = \vers n\cdot\nabla\phi$. The area element is $\dd A = r^2\dd\Omega$, so the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) applies to the ball $B_r$ inside the sphere:

$$
\frac{\dd M}{\dd r} = \frac{1}{4\pi r^2}\oint_{S_r}\nabla\phi\cdot\vers n\,\dd A = \frac{1}{4\pi r^2}\int_{B_r}\nabla^2\phi\,\dd V .
$$

If $\nabla^2\phi = 0$ the right side vanishes and $M$ does not depend on $r$. As $r \to 0$ the sphere shrinks to its centre and $M \to \phi(\vec x_0)$, so $M(r) = \phi(\vec x_0)$ for every $r$.

The same formula shows what a source does. If $\nabla^2\phi = s$ is constant, the volume integral is $\tfrac43\pi r^3s$, so $\dd M/\dd r = s\,r/3$ and

$$
M(r) = \phi(\vec x_0) + \frac{s\,r^2}{6}.
$$

The source measures how far the average around a point exceeds the value at the point. In two dimensions the same steps with circles give $s\,r^2/4$.

![Left: level lines of the harmonic function x² − y², positive on the solid lines and negative on the dashed ones, with a circle of radius R about the origin. Right: the values met going round the circle. For x² − y² they rise and fall equally about the centre value 0. For x² + y², which has Laplacian 4, they are all R² (dashed line), above the centre value 0.](../../../figures/differential-equations/partial-differential-equations/harmonic-mean-value.svg)

The figure shows both cases in the plane. On the circle $x = R\cos\theta$, $y = R\sin\theta$, the harmonic function $x^2 - y^2$ equals $R^2\cos2\theta$, which averages to zero, its value at the centre. The function $x^2 + y^2$ has Laplacian $4$, and its average $R^2$ exceeds the centre value by $s R^2/4 = R^2$, as predicted.

## Maximum principle and uniqueness

A point where $\phi$ is strictly larger than at all its neighbours is larger than their average, which the mean-value property forbids. More precisely, suppose a harmonic function on a connected region reaches its maximum at an interior point. The average over every small sphere about that point equals the maximum, which is possible only if $\phi$ has the maximum value on the whole sphere. Repeating the argument from point to point, $\phi$ is constant. So on a bounded region a non-constant harmonic function, continuous up to the edge, takes its largest and smallest values **only on the boundary**.

Two consequences follow.

- **Uniqueness.** Let two solutions of Poisson's equation on a bounded region have the same source and the same boundary values. Their difference is harmonic and zero on the boundary, so its maximum and minimum are both zero: the solutions coincide. The [uniqueness theorems](../../electromagnetism/boundary-value-problems/uniqueness-theorems.md) page treats other boundary data, including Neumann data, which fix the solution only up to a constant.
- **Earnshaw's theorem.** In a region free of charge the electrostatic potential has no strict minimum or maximum, so a charged particle cannot be held in stable equilibrium by static electric forces alone.

## Worked example: between two spheres

For a potential that depends only on the distance $r$ from a centre, Laplace's equation reads

$$
\frac{1}{r^2}\frac{\dd}{\dd r}\!\left(r^2\frac{\dd\phi}{\dd r}\right) = 0 .
$$

So $r^2\,\dd\phi/\dd r$ is a constant, which we call $-b$; integrating $\dd\phi/\dd r = -b/r^2$ gives $\phi = a + b/r$.

Let concentric metal spheres of radii $1\unit{m}$ and $2\unit{m}$ be held at $10\unit{V}$ and $0\unit{V}$. In volts and metres, $a + b = 10$ and $a + b/2 = 0$, so $b = 20\unit{V\,m}$ and $a = -10\unit{V}$. Halfway, at $r = 1.5\unit{m}$, $\phi = -10 + 13.33 = 3.33\unit{V}$. This lies between the two boundary values, as the maximum principle demands, but below their mean of $5\unit{V}$: the potential falls faster near the inner sphere, where the field lines are crowded. The field is $b/r^2$, or $20\unit{V/m}$ at the inner sphere and $5\unit{V/m}$ at the outer one.

## Worked example: a charged ball

A ball of radius $a = 0.10\unit{m}$ carries a uniform charge density $\rho = 1.0\times10^{-6}\unit{C/m^3}$. Inside, $\frac{1}{r^2}(r^2\phi')' = -\rho/\varepsilon_0$. Integrating once, $r^2\phi' = -\rho r^3/(3\varepsilon_0)$; the constant is zero because $\phi'$ must stay finite at the centre. Integrating again, $\phi = \phi(0) - \rho r^2/(6\varepsilon_0)$. Outside there is no charge, so $\phi = B/r$, taking $\phi \to 0$ far away.

Both $\phi$ and $\phi'$ must be continuous at $r = a$. The slopes give $-\rho a/(3\varepsilon_0) = -B/a^2$, so $B = \rho a^3/(3\varepsilon_0)$. The values then give $\phi(0) = \rho a^2/(3\varepsilon_0) + \rho a^2/(6\varepsilon_0) = \rho a^2/(2\varepsilon_0)$. In numbers, the centre is at $564.7\unit{V}$ and the surface at $376.5\unit{V}$.

**Check.** The average over the surface should differ from the centre value by $s\,a^2/6$ with $s = -\rho/\varepsilon_0$, that is by $-188.2\unit{V}$. Indeed $564.7 - 188.2 = 376.5\unit{V}$. The dimensions also agree: $\rho a^2/\varepsilon_0$ is $\mathrm{(C/m^3)\,m^2/(F/m)} = \mathrm{C/F} = \mathrm{V}$.

## Common mistakes

- **"No charge here, so no field here."** Laplace's equation in a region means no *sources* there. The field is set by charges elsewhere, through the boundary values.
- **"Each second derivative must vanish."** Only their sum does. In $x^2 - y^2$ the upward curvature in $x$ cancels the downward curvature in $y$.
- **Averaging across a source.** The mean-value property fails if the ball contains a charge: $1/r$ is harmonic only away from $r = 0$.
- **Using the equation with varying material properties.** If the conductivity $k$ depends on position, the steady heat equation is $\nabla\cdot(k\nabla u) = 0$, not $\nabla^2u = 0$.

## Connections

The equations are elliptic, so they are posed with [boundary conditions](boundary-and-initial-conditions.md) on a closed surface. For boxes, cylinders and spheres they are solved by [separation of variables](separation-of-variables.md); for a general source, by superposing point sources with [Green's functions](../greens-functions/greens-functions-for-differential-operators.md). Laplace's equation is the steady state of the [heat equation](heat-equation.md) and the zero-frequency limit of the [Helmholtz equation](helmholtz-equation.md). In the plane, the real and imaginary parts of any [holomorphic function](../../analysis/complex-analysis/holomorphic-functions.md) are harmonic.
