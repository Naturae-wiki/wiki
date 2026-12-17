---
id: numerical-analysis/differential-equations/finite-difference-methods
title: Finite difference methods
summary: Discretizing PDEs on a grid by replacing derivatives with differences, with accuracy and stability conditions.
prerequisites: [numerical-analysis/differential-equations/numerical-integration-of-odes, differential-equations/partial-differential-equations/classification-of-pdes]
tags: [numerical-methods, pdes, discretization]
aliases: [metodo delle differenze finite, differenze finite]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A finite difference method replaces a field $u(x, t)$ by its values $u_i^n \approx u(x_i, t_n)$ on a grid with spacing $h$ in space and $\Delta t$ in time, and replaces derivatives by differences of neighbouring values. A PDE then becomes a set of algebraic update rules.

## Difference formulas

Taylor expansion of $u(x \pm h)$ about $x$ gives centred approximations:

$$
u'(x) \approx \frac{u(x+h) - u(x-h)}{2h}, \qquad u''(x) \approx \frac{u(x+h) - 2u(x) + u(x-h)}{h^2}
$$

The leading errors are $\tfrac{h^2}{6}u'''$ and $\tfrac{h^2}{12}u''''$ respectively, so both are second order in $h$. One-sided differences such as $(u(x+h) - u(x))/h$ are only first order. Higher-order stencils use more neighbours.

**Example.** For $u = \sin x$ at $x = 1$ with $h = 0.1$: $(\sin 1.1 - \sin 0.9)/0.2 = 0.539402$ versus $\cos 1 = 0.540302$. The error $9.0\times 10^{-4}$ matches $\tfrac{h^2}{6}|\cos 1| = 9.0\times 10^{-4}$. Making $h$ much smaller eventually increases the error as [rounding errors](../core-algorithms/rounding-errors.md) take over.

## Explicit scheme for the heat equation

Take $\partial_t u = D\,\partial_x^2 u$, where $D$ is a diffusion coefficient with dimension $[L]^2[T]^{-1}$. Using a forward difference in time and the centred second difference in space (the FTCS scheme),

$$
u_i^{n+1} = u_i^n + r\left(u_{i+1}^n - 2u_i^n + u_{i-1}^n\right), \qquad r = \frac{D\,\Delta t}{h^2}
$$

The parameter $r$ is dimensionless. The scheme is first order in time and second order in space, and its values are computed directly from the previous time level.

**Stability.** Insert a Fourier mode $u_i^n = \xi^n e^{iki h}$. The amplification factor is $\xi = 1 - 4r\sin^2(kh/2)$, and the mode grows unless $|\xi| \le 1$ for all $k$, that is

$$
r \le \tfrac12 \quad\Longleftrightarrow\quad \Delta t \le \frac{h^2}{2D}
$$

**Example.** Start with a spike $u = (0, 0, 1, 0, 0)$ and take $r = 0.4$. One step gives $(0, 0.4, 0.2, 0.4, 0)$: the total $1$ is conserved and the spike spreads. With $r = 0.6$ the central value becomes $1 - 1.2 = -0.2$, negative and unphysical, the start of a growing oscillation. With $h = 0.1\unit{m}$ and $D = 1\unit{m^2/s}$ the limit is $\Delta t \le 0.005\unit{s}$; halving the grid spacing forces $\Delta t$ down by four, so total work grows as $h^{-3}$ in one dimension.

## Implicit schemes, consistency and convergence

Evaluating the right side at the new time level (backward Euler, or averaged with the old level, Crank-Nicolson) requires solving a tridiagonal linear system at each step (see [numerical linear algebra](../core-algorithms/numerical-linear-algebra.md)). These schemes are unconditionally stable for the heat equation, so $\Delta t$ is chosen for accuracy only. Crank-Nicolson is second order in time.

The Lax equivalence theorem says that for a well-posed linear problem a consistent scheme (truncation error $\to 0$) converges exactly when it is stable. For hyperbolic equations such as the wave equation $u_{tt} = c^2 u_{xx}$ the stability condition is the Courant-Friedrichs-Lewy condition $c\,\Delta t/h \le 1$: the numerical domain of dependence must contain the physical one.

**Limiting case.** As $h, \Delta t \to 0$ with $r$ fixed, the scheme reproduces the exact PDE, and for $r = 1/2$ the centre value is $u_i^{n+1} = \tfrac12(u_{i+1}^n + u_{i-1}^n)$, a random-walk average.

## Use in physics

Finite differences solve diffusion, wave propagation, Poisson's equation in electrostatics and the time-dependent Schrödinger equation on a grid. Boundary conditions enter as fixed values (Dirichlet) or fixed differences (Neumann) at the edge nodes.
