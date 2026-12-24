---
id: numerical-analysis/core-algorithms/interpolation
title: Interpolation
summary: Constructing functions that pass through given data points, using polynomials and splines.
prerequisites: [numerical-analysis/core-algorithms/rounding-errors]
tags: [numerical-methods, interpolation, polynomials]
aliases: [interpolazione, interpolazione polinomiale, spline cubiche]
references:
  - title: "Runge's phenomenon"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Runge%27s_phenomenon"
    license: "CC-BY-SA-4.0"
    note: "Runge (1901), divergence with equispaced nodes, convergence with Chebyshev nodes for the Runge function."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Interpolation constructs a function $p(x)$ that passes exactly through tabulated points $(x_i, y_i)$ and can be evaluated between them. The picture is a flexible curve threaded through fixed pins: the pins are the data, and the question is how the curve behaves in the gaps. Interpolation underlies the use of tables of data, numerical differentiation and integration, and the rules of [numerical quadrature](numerical-quadrature.md). It is also a lesson in humility: more data points and a higher degree do not automatically give a better curve, and where the points are placed matters as much as how many there are.

## Polynomial interpolation

Given $n+1$ points with distinct $x_0, \dots, x_n$ there is exactly one polynomial of degree at most $n$ through them. Uniqueness is quick to prove: if $p$ and $q$ both pass through the points, $p-q$ has degree at most $n$ and vanishes at $n+1$ distinct places, so it is the zero polynomial. Existence follows from the explicit Lagrange form

$$
p(x) = \sum_{i=0}^{n} y_i\,L_i(x), \qquad L_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}
$$

where $L_i(x_k) = 1$ if $k = i$ and $0$ otherwise, so $p(x_k)=y_k$. An equivalent Newton form uses divided differences, $f[x_i] = y_i$ and $f[x_i, \dots, x_{i+k}] = \big(f[x_{i+1}, \dots, x_{i+k}] - f[x_i, \dots, x_{i+k-1}]\big)/(x_{i+k} - x_i)$, with the advantage that adding a point only appends a term:

$$
p(x) = f[x_0] + f[x_0,x_1](x - x_0) + f[x_0,x_1,x_2](x - x_0)(x - x_1) + \dots
$$

Both forms give the same polynomial, by uniqueness. Writing $p(x)=\sum_k c_kx^k$ and solving for the coefficients $c_k$ also works in principle, but the matrix of that linear system (the Vandermonde matrix) is badly conditioned: for $11$ equally spaced points on $[0,1]$ its condition number is about $10^8$, so [rounding errors](rounding-errors.md) are amplified a hundred million times.

**Example.** Take $(0,1)$, $(1,3)$, $(2,2)$. Then $f[0,1] = 2$, $f[1,2] = -1$, $f[0,1,2] = (-1-2)/2 = -1.5$, so $p(x) = 1 + 2x - 1.5\,x(x-1)$. Check: $p(0)=1$, $p(1)=3$, $p(2) = 1 + 4 - 3 = 2$. At $x = 1.5$, $p = 1 + 3 - 1.5\cdot 1.5\cdot 0.5 = 2.875$.

## Error formula

If the points come from a function $f$ with $n+1$ continuous derivatives, the interpolation error at $x$ is

$$
f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\,\omega(x), \qquad \omega(x)=\prod_{i=0}^{n}(x - x_i),
$$

for some $\xi$ in the interval spanned by the points and $x$.

*Derivation.* Fix $x$ different from all nodes and choose the constant $K$ so that $g(t)=f(t)-p(t)-K\,\omega(t)$ vanishes at $t=x$. Then $g$ vanishes at $n+2$ distinct points: the $n+1$ nodes and $x$. By Rolle's theorem $g'$ vanishes at $n+1$ points between them, $g''$ at $n$ points, and so on, until $g^{(n+1)}$ vanishes at some $\xi$. Since $p$ has degree at most $n$, $p^{(n+1)}=0$, and since $\omega$ is a monic polynomial of degree $n+1$, $\omega^{(n+1)}=(n+1)!$. So $0=f^{(n+1)}(\xi)-K\,(n+1)!$, which gives $K$, and $g(x)=0$ is the formula. $\square$

For linear interpolation between two points a distance $h$ apart, $|\omega|$ is largest at the midpoint, where it equals $h^2/4$, so $|f - p| \le \tfrac{h^2}{8}\max|f''|$.

**Example.** Interpolate $\sin x$ at $x = 0.5$ linearly between $\sin 0 = 0$ and $\sin 1 = 0.8415$: $p(0.5) = 0.4207$ versus $\sin 0.5 = 0.4794$, an error of $0.059$. The bound with $\max|f''|=\sin 1$ is $0.105$; with the cruder $\max|f''|\le 1$ it is $0.125$. Adding the node $0.5$ and interpolating quadratically through $0$, $0.5$, $1$, the value at $x=0.25$ is $0.25439$ against $\sin0.25=0.24740$, an error of $0.0070$. Here $|\omega(0.25)|=0.25\cdot0.25\cdot0.75=0.046875$ and $|f'''|=|\cos\xi|\le1$, so the bound is $0.046875/6=0.0078$, and the actual error sits just inside it.

**Check.** For $f$ a polynomial of degree at most $n$, $f^{(n+1)}=0$ and the formula says the interpolant is exact, as uniqueness requires. Dimensions also agree: $f^{(n+1)}$ has the units of $f$ divided by $x^{n+1}$, and $\omega$ has the units of $x^{n+1}$.

## The Runge phenomenon and Chebyshev points

The error formula has two factors, and raising the degree only helps if $f^{(n+1)}/(n+1)!$ does not grow faster than $\omega$ shrinks. With equally spaced points this can fail. For $f(x) = 1/(1 + 25x^2)$ on $[-1,1]$, studied by Carl Runge in 1901, the maximum error of the equispaced interpolant is $0.43$ for $n=5$, $1.92$ for $n=10$ and about $60$ for $n=20$: the curve oscillates more and more wildly near the endpoints.

The cure is to move the nodes. The Chebyshev points $x_k=\cos\!\big(\tfrac{(2k+1)\pi}{2n+2}\big)$, $k=0,\dots,n$, cluster near the ends of the interval, and they make $\max|\omega|$ on $[-1,1]$ as small as it can be for $n+1$ nodes, namely $2^{-n}$. For $n=10$ that is $0.00098$, against $0.0085$ for equal spacing, and the gap widens with $n$. For the Runge function the Chebyshev interpolant's maximum error is $0.109$ at $n=10$ and $0.015$ at $n=20$, and it keeps shrinking.

![The Runge function 1/(1 + 25x²) on −1 to 1, with its degree-10 interpolants through 11 equally spaced points, which overshoots to almost 2 near the ends, and through 11 Chebyshev points, which stays close to the function](../../../figures/numerical-analysis/core-algorithms/interpolation-runge.svg)

The figure compares the two choices of $11$ nodes for the same function. Both interpolants pass through their nodes, marked on the curve, but the equispaced one swings far off between the outermost nodes, while the Chebyshev one, with more nodes near the ends, stays within about $0.11$ everywhere.

## Splines

A piecewise approach is often safer than one high-degree polynomial. A cubic spline uses a different cubic on each interval $[x_i, x_{i+1}]$, with $p$, $p'$ and $p''$ continuous at the nodes. For $n$ intervals there are $4n$ coefficients; interpolation gives $2n$ conditions and continuity of $p'$ and $p''$ at the $n-1$ interior nodes gives $2n-2$ more, which leaves two conditions to choose. The natural spline sets $p'' = 0$ at both ends; the clamped spline prescribes $p'$ there. The coefficients follow from a tridiagonal linear system, solved in $O(n)$ operations. For smooth $f$ and a clamped spline with the correct end slopes, the error scales as $h^4$. For the Runge function the natural spline on $11$, $21$ and $41$ equally spaced points has maximum errors $0.022$, $0.0032$ and $0.00028$: no instability, just steady convergence.

The end conditions matter. Interpolating $e^x$ on $[0,1]$ with $10$, $20$ and $40$ intervals, the natural spline's maximum error is $1.3\times10^{-3}$, $3.3\times10^{-4}$ and $8.3\times10^{-5}$, falling by $4$ at each halving ($h^2$), because $p''=0$ is wrong at the ends where $f''=e^x\neq0$. The clamped spline gives $7.0\times10^{-7}$, $4.4\times10^{-8}$ and $2.8\times10^{-9}$, falling by $16$ ($h^4$).

**Limiting case.** When all points lie on one line, every method returns that line; when $h \to 0$ the clamped spline error vanishes as $h^4$.

## Common mistakes

- **Extrapolating.** The error formula still holds outside the nodes, but there $\omega$ grows like $|x|^{n+1}$ and the interpolant quickly becomes meaningless.
- **Raising the degree on equal spacing.** As the Runge example shows, this can make things worse. Use Chebyshev points or splines.
- **Interpolating noisy data.** Measurements with errors should be fitted, for example by least squares, not interpolated: an interpolant reproduces the noise exactly and amplifies it between points.
- **Solving the Vandermonde system** for the monomial coefficients instead of using the Lagrange or Newton form.

## Use in physics

Interpolation is used to evaluate measured or tabulated quantities such as potential curves, equations of state and cross sections between data points. Integrating an interpolant term by term gives the Newton–Cotes and Gaussian rules of [numerical quadrature](numerical-quadrature.md), differentiating one gives the stencils of [finite-difference methods](../differential-equations/finite-difference-methods.md), and piecewise polynomials are the basis functions of [finite-element methods](../differential-equations/finite-element-methods.md). The Chebyshev points are the zeros of a member of the [orthogonal polynomials](../../differential-equations/special-functions/orthogonal-polynomials.md), the same family whose zeros give Gaussian quadrature nodes.
