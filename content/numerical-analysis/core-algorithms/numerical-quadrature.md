---
id: numerical-analysis/core-algorithms/numerical-quadrature
title: Numerical quadrature
summary: Approximating definite integrals by weighted sums, as in the trapezoid rule, Simpson's rule and Gaussian quadrature.
prerequisites: [numerical-analysis/core-algorithms/interpolation]
tags: [numerical-methods, integration, quadrature]
aliases: [quadratura numerica, integrazione numerica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Quadrature approximates a definite integral by a weighted sum of function values,

$$
\int_a^b f(x)\,\dd x \approx \sum_{i=0}^{n} w_i\,f(x_i)
$$

where $x_i$ are the nodes and $w_i$ the weights. Newton-Cotes rules integrate the [interpolating polynomial](interpolation.md) through equally spaced nodes; Gaussian quadrature chooses the nodes too.

## Trapezoid and Simpson rules

Divide $[a,b]$ into $N$ intervals of width $h = (b-a)/N$ with nodes $x_i = a + ih$. The composite trapezoid rule integrates the straight line through each pair of neighbours:

$$
T = h\left[\tfrac12 f(x_0) + f(x_1) + \dots + f(x_{N-1}) + \tfrac12 f(x_N)\right], \qquad \text{error} \sim -\frac{(b-a)h^2}{12}f''(\xi)
$$

Simpson's rule, for even $N$, uses a parabola through each three consecutive nodes:

$$
S = \frac{h}{3}\left[f_0 + 4f_1 + 2f_2 + 4f_3 + \dots + 4f_{N-1} + f_N\right], \qquad \text{error} \sim -\frac{(b-a)h^4}{180}f^{(4)}(\xi)
$$

Halving $h$ reduces the trapezoid error by $4$ and the Simpson error by $16$. Simpson's rule is exact for cubics, not just quadratics, because the cubic error term cancels by symmetry.

**Example.** For $\int_0^1 x^4\,\dd x = 0.2$ with $N = 2$ ($h = 0.5$): $T = 0.5\,[0/2 + 0.0625 + 1/2] = 0.28125$, while $S = \tfrac{0.5}{3}[0 + 4(0.0625) + 1] = 0.20833$. The errors are $0.081$ and $0.0083$. With $N = 4$ Simpson gives $0.20052$, an error reduced by a factor of about $16$.

## Gaussian quadrature

With $n$ nodes at free positions as well as free weights one has $2n$ parameters, enough to integrate all polynomials up to degree $2n - 1$ exactly. On $[-1, 1]$ the best nodes are the roots of the Legendre polynomial $P_n$. For $n = 2$ the nodes are $\pm 1/\sqrt 3$ with weights $1$:

$$
\int_{-1}^{1} f(x)\,\dd x \approx f\!\left(-\tfrac{1}{\sqrt3}\right) + f\!\left(\tfrac{1}{\sqrt3}\right)
$$

**Check.** For $f = x^2$ this gives $2 \cdot \tfrac13 = \tfrac23$, which equals $\int_{-1}^{1} x^2\,\dd x$; for $f = x^3$ both sides are $0$. It fails for $x^4$ (exact $0.4$, rule $2/9 = 0.222$), consistent with degree $3$ exactness. For other intervals, map $x \to$ the interval linearly. For smooth integrands Gaussian rules converge far faster than Newton-Cotes with the same number of evaluations. Weight functions such as $e^{-x^2}$ (Hermite) or $e^{-x}$ (Laguerre) give rules for infinite ranges.

## Practical points

Integrals with singularities or endpoint cusps degrade all these rules; a change of variable removing the singularity usually helps. Adaptive methods subdivide where the error estimate, the difference between two rules, is largest. Rounding errors are negligible for moderate $N$ since the sum is stable. For high-dimensional integrals the cost of grids grows exponentially, and [Monte Carlo methods](monte-carlo-methods.md) take over.

**Dimensional check.** $w_i$ has the dimension of $x$, so $\sum w_i f_i$ has the dimension of $x\,f$, as $\int f\,\dd x$ does.

## Use in physics

Quadrature evaluates partition functions, scattering amplitudes and moments of distributions, and the action or period integrals of classical mechanics when no antiderivative exists.
