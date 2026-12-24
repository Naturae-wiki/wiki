---
id: differential-equations/partial-differential-equations/separation-of-variables
title: Separation of variables
summary: Seeking product solutions that split a PDE into ODEs, leading to eigenfunction expansions fitted to initial and boundary data.
prerequisites: [differential-equations/ordinary-differential-equations/sturm-liouville-problems, differential-equations/partial-differential-equations/boundary-and-initial-conditions]
tags: [pde, separation-of-variables, eigenfunctions]
aliases: [separazione delle variabili]
references:
  - title: "Separation of variables"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Separation_of_variables"
    license: "CC-BY-SA-4.0"
    note: "Heat equation example, sign of the separation constant, sine-series coefficients, and subtraction of a function that meets inhomogeneous boundary conditions."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A hot rod with its ends in ice water cools in a complicated way: the corners of its temperature profile round off first, then the whole curve sinks. Yet some special profiles cool very simply. A single sine arch keeps its shape and only shrinks. **Separation of variables** is the method of finding these special shapes and building every other solution from them. For each one, the partial differential equation splits into ordinary differential equations, one per variable, which are much easier. The picture to keep in mind is a chord: a complicated sound is a sum of pure tones, each of which fades at its own rate.

The method has three steps: find the product solutions that respect the boundary conditions, add them with unknown coefficients, and fix the coefficients from the remaining data.

## Splitting the equation

Take the [heat equation](heat-equation.md) in a rod of length $L$ whose ends are held at temperature zero:

$$
u_t = D\,u_{xx}, \qquad u(0,t) = u(L,t) = 0, \qquad u(x,0) = f(x).
$$

Here $u$ is the temperature above that of the ends, in kelvin, and $D$ the thermal diffusivity in $\mathrm{m^2/s}$. Look for solutions of the form $u = X(x)\,T(t)$. Substituting gives $X\,T' = D\,X''\,T$, and dividing by $D\,X\,T$,

$$
\frac{T'(t)}{D\,T(t)} = \frac{X''(x)}{X(x)} = -\lambda .
$$

The left side depends only on $t$ and the right side only on $x$. Change $t$ while holding $x$ fixed: the right side cannot change, so neither can the left. Both sides therefore equal the same number, the **separation constant**, written $-\lambda$. Its units are $\mathrm{m^{-2}}$. We now have two ordinary differential equations, $T' = -\lambda D\,T$ and $X'' = -\lambda X$.

## The boundary conditions choose the constant

The ends require $X(0) = X(L) = 0$. This leaves few possibilities for $\lambda$. Its sign follows from multiplying $X'' = -\lambda X$ by $X$ and integrating by parts:

$$
\lambda\int_0^L X^2\,\dd x = -\int_0^L X\,X''\,\dd x = -\big[X\,X'\big]_0^L + \int_0^L X'^2\,\dd x = \int_0^L X'^2\,\dd x .
$$

The right side is positive, because $X' = 0$ everywhere would make $X$ constant and hence zero. So $\lambda > 0$, and $X = A\sin(\sqrt\lambda\,x) + B\cos(\sqrt\lambda\,x)$. The condition at $x = 0$ gives $B = 0$; the one at $x = L$ gives $\sin(\sqrt\lambda\,L) = 0$. Therefore

$$
\lambda_n = \left(\frac{n\pi}{L}\right)^2, \qquad X_n = \sin\frac{n\pi x}{L}, \qquad T_n = e^{-D\lambda_nt}, \qquad n = 1, 2, 3, \dots
$$

This is a [Sturm–Liouville problem](../ordinary-differential-equations/sturm-liouville-problems.md), the source of the eigenvalues $\lambda_n$ and eigenfunctions $X_n$. Different boundary conditions select different functions: insulated ends give cosines, including the constant $n = 0$.

## Fitting the initial data

Since the equation and the boundary conditions are linear and homogeneous, a sum of product solutions is again a solution:

$$
u(x,t) = \sum_{n=1}^\infty b_n\,\sin\frac{n\pi x}{L}\;e^{-n^2\pi^2Dt/L^2} .
$$

At $t = 0$ this must equal $f(x)$. The sines are orthogonal: from $\sin A\sin B = \tfrac12[\cos(A - B) - \cos(A + B)]$,

$$
\int_0^L\sin\frac{m\pi x}{L}\,\sin\frac{n\pi x}{L}\,\dd x = \begin{cases} L/2 & m = n \\ 0 & m \ne n . \end{cases}
$$

Multiply $f = \sum b_n X_n$ by $X_m$ and integrate. Only the term $n = m$ survives, so

$$
b_n = \frac2L\int_0^L f(x)\,\sin\frac{n\pi x}{L}\,\dd x .
$$

These are the coefficients of a [Fourier sine series](../../analysis/fourier-analysis-and-transforms/fourier-series.md). The completeness of the eigenfunctions guarantees that no reasonable $f$ is left out, which is why the product solutions, special as they are, are enough.

## Worked example: a uniformly hot rod

Let $L = 1\unit{m}$, $D = 1.0\times10^{-4}\unit{m^2/s}$, roughly the value for copper, and let the whole rod start at $f = 100\unit{K}$ above its ends. Then

$$
b_n = \frac{200\unit{K}}{L}\cdot\frac{L}{n\pi}\,(1 - \cos n\pi) = \begin{cases} \dfrac{400\unit{K}}{n\pi} & n \text{ odd} \\ 0 & n \text{ even.} \end{cases}
$$

The first coefficients are $127.3$, $42.4$ and $25.5\unit{K}$ for $n = 1, 3, 5$.

![Left: a uniform initial temperature of 100 K rebuilt from sines, with one mode (dashed), two modes (dotted) and the odd modes up to 15 (solid); the sum approaches the flat profile but overshoots near the ends. Right: the solution at four values of the dimensionless time Dt/L². The flat profile first rounds at the ends and then becomes a single shrinking sine arch.](../../../figures/differential-equations/partial-differential-equations/fourier-modes-cooling-rod.svg)

After $t = 1000\unit{s}$ the dimensionless time is $Dt/L^2 = 0.1$. At the midpoint:

- the mode $n = 1$ gives $127.3\,e^{-0.987}\unit{K} = 47.5\unit{K}$;
- the mode $n = 3$ gives $-42.4\,e^{-8.88}\unit{K} = -0.006\unit{K}$, negative because $\sin(3\pi/2) = -1$.

The midpoint is $47.4\unit{K}$ above the ends, and one mode is already enough. The mode $n$ decays with time constant $L^2/(n^2\pi^2D)$: $1013\unit{s}$ for $n = 1$, but only $113\unit{s}$ for $n = 3$. This explains the right half of the figure: whatever the initial shape, provided $b_1 \ne 0$, the late profile is a sine arch.

**Checks.** At $t = 0$ the first three terms at the midpoint are $127.3 - 42.4 + 25.5 = 110.3\unit{K}$, and further terms close in on $100\unit{K}$. As $t \to \infty$, $u \to 0$, the temperature of the ends. The exponent $n^2\pi^2Dt/L^2$ is a pure number.

## A second case: the potential in a square

The method also works without time. Solve the [Laplace equation](laplace-and-poisson-equations.md) in a square of side $a$, with three sides at potential $0$ and the top side, $y = a$, at $V_0$. Setting $\phi = X(x)\,Y(y)$ gives $X''/X = -Y''/Y = -\lambda$. The sides $x = 0$ and $x = a$ again select $X_n = \sin(n\pi x/a)$. Now $Y'' = +\lambda_nY$, so $Y$ does not oscillate, and $Y(0) = 0$ picks $\sinh(n\pi y/a)$. Fitting the top side as above,

$$
\phi(x,y) = \sum_{n\text{ odd}}\frac{4V_0}{n\pi}\,\sin\frac{n\pi x}{a}\;\frac{\sinh(n\pi y/a)}{\sinh n\pi} .
$$

At the centre the first two terms are $0.2537\,V_0$ and $-0.0038\,V_0$, adding up to $0.2499\,V_0$. The exact answer is $V_0/4$: if each of the four sides in turn were at $V_0$, the four solutions would add up to a square entirely at $V_0$, and by symmetry each contributes equally at the centre.

## When it works, and common mistakes

- **Homogeneous conditions are essential.** A sum of functions that are each $20$ at an end is not $20$ there. If the ends are at $100\unit{^\circ C}$ and $20\unit{^\circ C}$, first subtract the straight-line steady state; the remainder has zero ends and can be separated.
- **The boundary must follow the coordinates.** A disc calls for polar coordinates, a ball for spherical ones. For an irregular shape the method gives nothing, and one turns to numerical methods.
- **Not every equation separates.** If the diffusivity is proportional to $x + t$, so that $u_t = A\,(x + t)\,u_{xx}$ in dimensionless variables, no division puts $x$ and $t$ on opposite sides.
- **A product is not the general solution.** A single term $X_nT_n$ fits only an initial profile of exactly that shape. The sum is what solves the problem.
- **Overshoot near a jump.** Where $f$ does not match the boundary values, the partial sums overshoot however many terms are kept (the *Gibbs phenomenon*). The sine series continues $f$ as an odd function, so in the example it jumps from $-100$ to $+100\unit{K}$ at $x = 0$; the overshoot is about $9\%$ of that jump, the peaks near $118\unit{K}$ on the left of the figure. At any $t > 0$ the exponentials cure it.

## Connections

The method combines [boundary and initial conditions](boundary-and-initial-conditions.md) with Sturm–Liouville theory. Applied to the [wave equation](wave-equation.md), it replaces the decaying exponentials with oscillations and gives the [normal modes of a string](../../mechanics/mechanical-waves/normal-modes-of-a-string.md); applied to the [Helmholtz equation](helmholtz-equation.md), the modes of a room. In other coordinates the ordinary equations define new functions: [Bessel functions](../special-functions/bessel-functions.md) in cylindrical coordinates, [Legendre polynomials](../special-functions/legendre-polynomials.md) and [spherical harmonics](../special-functions/spherical-harmonics.md) in spherical ones. The stationary states of the hydrogen atom are found in the same way.
