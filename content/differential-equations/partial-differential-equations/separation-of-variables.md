---
id: differential-equations/partial-differential-equations/separation-of-variables
title: Separation of variables
summary: Seeking product solutions that split a PDE into ODEs, leading to eigenfunction expansions fitted to initial and boundary data.
prerequisites: [differential-equations/ordinary-differential-equations/sturm-liouville-problems, differential-equations/partial-differential-equations/boundary-and-initial-conditions]
tags: [pde, separation-of-variables, eigenfunctions]
aliases: [separazione delle variabili]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Separation of variables replaces a linear PDE in several variables by several ordinary differential equations, one per variable, linked by constants. Superposing the product solutions then matches the initial and boundary data.

## The idea

Suppose the PDE is linear and homogeneous with homogeneous boundary conditions. Look for solutions of the form $u(x,t) = X(x)\,T(t)$. Substituting and dividing by $XT$ puts everything depending on $x$ on one side and everything depending on $t$ on the other. Since the two sides depend on independent variables, both must equal one constant, the **separation constant**. Each side then becomes an ODE, and the spatial one together with the [boundary conditions](boundary-and-initial-conditions.md) is a Sturm-Liouville eigenvalue problem. Its eigenfunctions $X_n$ are orthogonal, which allows the coefficients of the final superposition to be computed.

## Worked case: heat in a rod

Solve $u_t = D\,u_{xx}$ on $0 < x < L$ with $u(0,t) = u(L,t) = 0$ and $u(x,0) = f(x)$. Put $u = XT$:

$$
\frac{T'}{DT} = \frac{X''}{X} = -\lambda .
$$

The spatial problem $X'' + \lambda X = 0$, $X(0) = X(L) = 0$ has eigenvalues $\lambda_n = (n\pi/L)^2$ and eigenfunctions $X_n = \sin(n\pi x/L)$, $n = 1, 2, \dots$. The time equation gives $T_n = e^{-D\lambda_n t}$. The general solution is

$$
u(x,t) = \sum_{n=1}^\infty b_n\,\sin\frac{n\pi x}{L}\,e^{-D n^2\pi^2 t/L^2},\qquad b_n = \frac{2}{L}\int_0^L f(x)\sin\frac{n\pi x}{L}\,\dd x ,
$$

where $b_n$ follow from orthogonality of the sines on $[0, L]$ (a Fourier sine series). Higher modes decay faster, as $n^2$, so at late times only $n = 1$ survives.

**Example.** Take $L = 1\unit{m}$, $D = 10^{-4}\unit{m^2/s}$ and $f(x) = 100\unit{K}\,\sin(\pi x/L)$, so only $b_1 = 100\unit{K}$ is non-zero. The decay time of the mode is $L^2/(D\pi^2) = 1/(9.87\times 10^{-4})\unit{s} = 1013\unit{s}$. At $t = 500\unit{s}$ the amplitude is $100\,e^{-500\times 9.87\times 10^{-4}}\unit{K} = 100\,e^{-0.4935}\unit{K} = 61.0\unit{K}$. Limiting case: at $t = 0$ the exponential is $1$ and $f$ is recovered; as $t\to\infty$, $u\to 0$, the boundary temperature.

## Other geometries

The same method applies to the [Laplace equation](laplace-and-poisson-equations.md) and [wave equation](wave-equation.md). In plane polar coordinates it gives $\cos n\theta$ and powers $r^{\pm n}$; in spherical coordinates, Legendre polynomials and spherical harmonics; in cylindrical coordinates, Bessel functions. For the [Helmholtz equation](helmholtz-equation.md) it produces the normal modes of a cavity.

**Use in physics.** Standing waves on strings, temperature in finite bodies, potentials in boxes and spheres, and the bound states of the hydrogen atom are all found this way. The method works only when the equation and boundaries are compatible with a coordinate system in which the variables separate.
