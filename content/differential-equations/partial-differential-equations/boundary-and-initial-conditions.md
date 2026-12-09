---
id: differential-equations/partial-differential-equations/boundary-and-initial-conditions
title: Boundary and initial conditions
summary: Dirichlet, Neumann and Robin boundary conditions and Cauchy initial data, and Hadamard's idea of a well-posed PDE problem.
prerequisites: [differential-equations/partial-differential-equations/classification-of-pdes]
tags: [pde, boundary-conditions, well-posedness]
aliases: [condizioni al contorno e condizioni iniziali, condizioni al contorno]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A PDE alone has a huge family of solutions. A physical problem becomes definite only when we add information at the edge of the region and, for time-dependent problems, at the starting time. Which information is appropriate depends on the [type of the equation](classification-of-pdes.md).

## Boundary conditions

Let $u$ be the unknown on a region $\Omega$ with boundary $\partial\Omega$, and let $\partial u/\partial n = \nabla u\cdot\hat n$ be the derivative along the outward unit normal $\hat n$. The three classical types are:

- **Dirichlet**: the value is prescribed, $u = g$ on $\partial\Omega$ (a fixed temperature, a conducting surface at fixed potential).
- **Neumann**: the normal derivative is prescribed, $\partial u/\partial n = h$ (a given heat flux, a given surface charge density, an insulated wall when $h = 0$).
- **Robin**: a linear mix, $\alpha u + \beta\,\partial u/\partial n = g$ (a surface that exchanges heat with the surroundings by Newton's law of cooling).

Different parts of the boundary may carry different types (mixed problems).

## Initial conditions and Cauchy data

For an equation that is first order in time (heat equation) we give $u(\vec x, 0)$. For one that is second order in time (wave equation) we give both $u(\vec x, 0)$ and $u_t(\vec x, 0)$. These are the **Cauchy data**: the function and its normal derivative on an initial surface. Hyperbolic equations are naturally posed this way, together with boundary conditions if the region is bounded.

## Well-posedness

Hadamard called a problem **well posed** if a solution exists, is unique, and depends continuously on the data. Typical well-posed pairings are: Dirichlet or Neumann or Robin data on a closed boundary for elliptic equations; initial data plus boundary data for parabolic and hyperbolic equations. Mismatched pairings fail. Laplace's equation with Cauchy data on a line is ill posed: tiny, rapidly oscillating changes in the data produce huge changes in the solution.

Pure Neumann problems have a subtlety. For $u'' = f$ on $[0, L]$ with $u'(0) = u'(L) = 0$, integrating gives $0 = \int_0^L f\,\dd x$, so a solution exists only if $f$ has zero integral, and then it is unique only up to an additive constant.

**Example.** Steady heat conduction in a rod of length $L = 1\unit{m}$ obeys $u'' = 0$, so $u = u_0 + m x$. Take $u(0) = 100\unit{^\circ C}$ and a Robin condition at $x = L$, $-k\,u'(L) = h\,(u(L) - T_\infty)$, with $k = 50\unit{W/(m\,K)}$, $h = 10\unit{W/(m^2\,K)}$ and surrounding temperature $T_\infty = 20\unit{^\circ C}$. Then $-50m = 10(80 + m)$, giving $m = -13.33\unit{K/m}$ and $u(L) = 86.67\unit{^\circ C}$. Check: heat flux $-k u' = 666.7\unit{W/m^2}$ and $h(u(L) - T_\infty) = 10\times 66.67 = 666.7\unit{W/m^2}$. In the limit $h \to \infty$ the Robin condition becomes Dirichlet ($u(L) \to T_\infty$), and for $h \to 0$ it becomes Neumann with an insulated end.

**Use in physics.** Conductors give Dirichlet conditions in electrostatics; insulating walls give Neumann; heat transfer and radiating boundaries give Robin; waves and diffusion are posed as initial-boundary value problems.
