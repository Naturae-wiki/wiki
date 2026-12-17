---
id: numerical-analysis/core-algorithms/interpolation
title: Interpolation
summary: Constructing functions that pass through given data points, using polynomials and splines.
prerequisites: [numerical-analysis/core-algorithms/rounding-errors]
tags: [numerical-methods, interpolation, polynomials]
aliases: [interpolazione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Interpolation constructs a function $p(x)$ that passes exactly through tabulated points $(x_i, y_i)$ and can be evaluated between them. It underlies the use of tables of data, numerical differentiation and integration, and the rules of [numerical quadrature](numerical-quadrature.md).

## Polynomial interpolation

Given $n+1$ points with distinct $x_0, \dots, x_n$ there is exactly one polynomial of degree at most $n$ through them. The Lagrange form is

$$
p(x) = \sum_{i=0}^{n} y_i\,L_i(x), \qquad L_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}
$$

where $L_i(x_k) = 1$ if $k = i$ and $0$ otherwise. An equivalent Newton form uses divided differences, $f[x_i] = y_i$ and $f[x_i, \dots, x_{i+k}] = \big(f[x_{i+1}, \dots, x_{i+k}] - f[x_i, \dots, x_{i+k-1}]\big)/(x_{i+k} - x_i)$, with the advantage that adding a point only appends a term:

$$
p(x) = f[x_0] + f[x_0,x_1](x - x_0) + f[x_0,x_1,x_2](x - x_0)(x - x_1) + \dots
$$

**Example.** Take $(0,1)$, $(1,3)$, $(2,2)$. Then $f[0,1] = 2$, $f[1,2] = -1$, $f[0,1,2] = (-1-2)/2 = -1.5$, so $p(x) = 1 + 2x - 1.5\,x(x-1)$. Check: $p(0)=1$, $p(1)=3$, $p(2) = 1 + 4 - 3 = 2$. At $x = 1.5$, $p = 1 + 3 - 1.5\cdot 1.5\cdot 0.5 = 2.875$.

## Error and the Runge phenomenon

If the points come from a function $f$ with $n+1$ continuous derivatives, the interpolation error at $x$ is

$$
f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\prod_{i=0}^{n}(x - x_i)
$$

for some $\xi$ in the interval spanned by the points and $x$. For linear interpolation between two points a distance $h$ apart this gives $|f - p| \le \tfrac{h^2}{8}\max|f''|$.

**Example.** Interpolate $\sin x$ at $x = 0.5$ linearly between $\sin 0 = 0$ and $\sin 1 = 0.8415$: $p(0.5) = 0.4207$ versus $\sin 0.5 = 0.4794$, an error of $0.059$, within the bound $\tfrac18 \cdot 1 = 0.125$.

Raising the degree with equally spaced points does not guarantee improvement: for $f = 1/(1 + 25x^2)$ on $[-1,1]$ the error near the endpoints grows with $n$ (Runge phenomenon). Using Chebyshev points, which cluster near the ends, avoids this.

## Splines

A piecewise approach is safer. A cubic spline uses a different cubic on each interval $[x_i, x_{i+1}]$, with $p$, $p'$ and $p''$ continuous at the nodes. This leaves two conditions to choose, for instance $p'' = 0$ at both ends (natural spline). The coefficients follow from a tridiagonal linear system, solved in $O(n)$ operations, and the error scales as $h^4$ for smooth $f$.

**Limiting case.** When all points lie on one line, every method returns that line; when $h \to 0$ the spline error vanishes as $h^4$.

## Use in physics

Interpolation is used to evaluate measured or tabulated quantities such as potential curves, equations of state and cross sections between data points, and to derive finite-difference and quadrature formulas.
