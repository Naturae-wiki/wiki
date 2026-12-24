---
id: numerical-analysis/differential-equations/finite-difference-methods
title: Finite difference methods
summary: Discretizing PDEs on a grid by replacing derivatives with differences, with accuracy and stability conditions.
prerequisites: [numerical-analysis/differential-equations/numerical-integration-of-odes, differential-equations/partial-differential-equations/classification-of-pdes]
tags: [numerical-methods, pdes, discretization]
aliases: [metodo delle differenze finite, differenze finite]
references:
  - title: "FTCS scheme"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/FTCS_scheme"
    license: "CC-BY-SA-4.0"
    note: "FTCS for the heat equation: first order in time, second in space, conditionally stable; unstable for advection."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A field such as the temperature in a wall has a value at every point, infinitely many in all. A computer can hold only a list of numbers. The finite difference method makes the most direct bargain possible: keep the values at the points of a regular grid, forget the rest, and replace each derivative by a difference between neighbours. The picture to keep in mind is a spreadsheet: one row per instant, one column per position, and a simple formula that fills each new row from the one above. The method is easy to program, but it has a trap. A formula that looks perfectly reasonable can produce wild oscillations if the time step is too long. This page derives the difference formulas, applies them to the heat equation, and shows exactly where the trap lies.

## Derivatives as differences

Let $u(x)$ be a smooth function known at points a distance $h$ apart. Taylor's formula gives its values at the two neighbours of $x$:

$$
u(x \pm h) = u \pm h\,u' + \frac{h^2}{2}u'' \pm \frac{h^3}{6}u''' + \frac{h^4}{24}u'''' \pm \dots
$$

with all derivatives taken at $x$. Subtracting the two expansions cancels the even terms; adding them cancels the odd ones. Solving for $u'$ and $u''$,

$$
u'(x) = \frac{u(x+h) - u(x-h)}{2h} - \frac{h^2}{6}u''' + \dots, \qquad
u''(x) = \frac{u(x+h) - 2u(x) + u(x-h)}{h^2} - \frac{h^2}{12}u'''' + \dots
$$

Keeping only the fractions gives the **centred differences**. The first neglected term is proportional to $h^2$, so they are second-order accurate. The one-sided difference $[u(x+h) - u(x)]/h$ leaves an error $\tfrac h2u''$ and is only first order.

**Example.** For $u = \sin x$ at $x = 1$ with $h = 0.1$, the centred formula gives $(\sin1.1 - \sin0.9)/0.2 = 0.53940$, while $\cos1 = 0.54030$. The error, $9.0\times10^{-4}$, matches the prediction $\tfrac{h^2}{6}\cos1 = 9.0\times10^{-4}$. For the second derivative the formula gives $-0.84077$ against $-\sin1 = -0.84147$.

## An explicit scheme for the heat equation

Take the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) $\partial_tu = D\,\partial_x^2u$, where $u(x, t)$ is the temperature in kelvin and $D$ the diffusivity in $\mathrm{m^2/s}$. Write $u_i^n$ for the numerical value at position $x_i = ih$ and time $t_n = n\,\Delta t$; the upper index counts time steps and is not a power. A forward difference in time and a centred one in space give

$$
\frac{u_i^{n+1} - u_i^n}{\Delta t} = D\,\frac{u_{i+1}^n - 2u_i^n + u_{i-1}^n}{h^2}.
$$

Only one value belongs to the new time. Solving for it,

$$
u_i^{n+1} = r\,u_{i-1}^n + (1 - 2r)\,u_i^n + r\,u_{i+1}^n, \qquad r = \frac{D\,\Delta t}{h^2}.
$$

This is the **FTCS scheme** (forward time, centred space). It is *explicit*: each new value is computed directly from three old ones, as in the left panel of the figure. At the two ends of the grid the boundary conditions supply the missing values. The number $r$ is dimensionless, since $[L]^2[T]^{-1}\,[T]\,[L]^{-2} = 1$, and the whole behaviour of the scheme depends on it.

![Left: the stencil of the explicit scheme; the new value (square) is a sum of three old values (circles) with weights $r$, $1 - 2r$ and $r$. Right: a unit spike after 6 steps; with $r = 0.4$ (squares) it has spread into a smooth bump, with $r = 0.6$ (circles) it has turned into a growing zigzag.](../../../figures/numerical-analysis/differential-equations/ftcs-stencil-and-stability.svg)

## Stability: the trap

Start from a single spike, $u = (0, 0, 1, 0, 0)$. With $r = 0.4$ one step gives $(0, 0.4, 0.2, 0.4, 0)$: the spike spreads and the total stays $1$. With $r = 0.6$ the same step gives $(0, 0.6, -0.2, 0.6, 0)$. Starting from non-negative temperatures the scheme has produced a negative one, which heat flow can never do.

To find the limit in general, follow one wave (*von Neumann analysis*). Insert $u_i^n = \xi^n e^{ikx_i}$, where $k$ is the wavenumber, $i$ in the exponent is the imaginary unit, and $\xi$ is the factor gained per step. Since $u_{i\pm1}^n = e^{\pm ikh}u_i^n$,

$$
\xi = 1 + r\left(e^{ikh} - 2 + e^{-ikh}\right) = 1 - 2r(1 - \cos kh) = 1 - 4r\sin^2\frac{kh}{2}.
$$

A wave does not grow if $|\xi| \le 1$. The upper bound holds always; the lower one requires $4r\sin^2(kh/2) \le 2$. The worst case is $\sin^2 = 1$, the zigzag that changes sign from each point to the next, and it gives

$$
r \le \frac12, \qquad\text{that is}\qquad \Delta t \le \frac{h^2}{2D}.
$$

With $r = 0.6$ the zigzag is multiplied by $1 - 2.4 = -1.4$ at each step, a factor of more than $800$ after $20$ steps. Any trace of it, even from [rounding errors](../core-algorithms/rounding-errors.md), ends up dominating.

## Why it converges

When $r \le \tfrac12$ the three weights $r$, $1 - 2r$, $r$ are non-negative and add up to one, so each new value is an *average* of old ones. This gives a short proof of convergence. Let $E^n$ be the largest error on the grid after $n$ steps. Averaging cannot increase it, and each step adds at most $\Delta t\,\tau$, where $\tau$ bounds the **truncation error**, the amount by which the exact solution fails to satisfy the scheme. So $E^{n+1} \le E^n + \Delta t\,\tau$, and after a time $t$ the error is at most $t\,\tau$.

From the Taylor expansions the truncation error is $\tfrac{\Delta t}{2}\partial_t^2u - \tfrac{Dh^2}{12}\partial_x^4u$ to leading order: first order in time, second in space. It goes to zero with the grid, and so does the error. This is a case of the **Lax equivalence theorem**: for a well-posed linear initial value problem, a scheme with vanishing truncation error converges exactly when it is stable.

## Worked example: a cooling steel plate

A steel plate of thickness $L = 0.10\unit{m}$ and diffusivity $D = 1.2\times10^{-5}\unit{m^2/s}$ has its faces held at $0$, measuring temperature from that of the surroundings. Initially $u = 100\unit{K}\times\sin(\pi x/L)$. The exact solution keeps its shape and decays as $e^{-\pi^2Dt/L^2}$.

With $h = 1.0\unit{cm}$ the stability limit is $\Delta t \le 10^{-4}/(2.4\times10^{-5}) = 4.17\unit{s}$. Choose $r = 0.4$, so $\Delta t = 0.4\times10^{-4}/(1.2\times10^{-5}) = 3.33\unit{s}$. The initial sine is itself one of the waves above, with $kh = \pi/10$, so each step multiplies it by

$$
\xi = 1 - 1.6\,\sin^2\frac{\pi}{20} = 0.96085 .
$$

After $25$ steps, $t = 83.3\unit{s}$, the centre is at $100 \times 0.96085^{25} = 36.84\unit{K}$. The exact value is $100\,e^{-0.1\pi^2} = 37.27\unit{K}$: the error is $-1.15\%$. Halving $h$ at the same $r$ takes $100$ steps of $0.83\unit{s}$ and gives an error of $-0.29\%$, four times smaller, as a second-order method should. It costs eight times the work, twice the points and four times the steps.

## Implicit schemes and waves

Evaluating the space difference at the *new* time gives the backward Euler scheme. Its factor is $\xi = 1/(1 + 4r\sin^2(kh/2))$, never above $1$, so it is stable for every $\Delta t$. Averaging old and new times gives the **Crank–Nicolson** scheme, also stable for every $\Delta t$ and second order in time. The price of both is a tridiagonal system of equations at each step, solved cheaply by [numerical linear algebra](../core-algorithms/numerical-linear-algebra.md).

For the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) with speed $c$, the standard centred explicit scheme is stable when $c\,\Delta t/h \le 1$, the *Courant–Friedrichs–Lewy condition*. In one step a signal must not travel further than one cell, because the scheme passes information only between neighbours.

## Common mistakes and limits

- **Refining $h$ alone.** Halving $h$ without cutting $\Delta t$ by four multiplies $r$ by four and can turn a stable run into an unstable one.
- **Equating stable with accurate.** Crank–Nicolson with a huge step does not blow up, but its shortest waves flip sign with hardly any decay, and the answer rings.
- **Carrying a scheme to another equation.** Forward time with centred space is unstable for the pure advection equation $\partial_tu + c\,\partial_xu = 0$ if $\Delta t/h$ is kept fixed.
- **Curved boundaries.** A regular grid fits rectangles and boxes; other shapes need special formulas near the edge.
- **Non-smooth data.** The orders rest on Taylor's formula and drop near jumps and corners.

## Connections

The page builds on [numerical integration of ODEs](numerical-integration-of-odes.md), whose limit $h\lambda < 2$ is the same condition in another form, and on the [classification of PDEs](../../differential-equations/partial-differential-equations/classification-of-pdes.md). For $r = \tfrac12$ each new value is the average of its two neighbours, which is the [random walk](../../probability-and-statistics/stochastic-processes/stochastic-processes.md). For complicated shapes use [finite element methods](finite-element-methods.md); a comparison with spectral methods is in [numerical solution of PDEs](../../computational-physics/computational-methods/numerical-solution-of-pdes.md).
