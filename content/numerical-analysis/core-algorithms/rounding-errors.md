---
id: numerical-analysis/core-algorithms/rounding-errors
title: Rounding errors
summary: Finite-precision arithmetic, error propagation, cancellation and numerical stability.
prerequisites: []
tags: [numerical-methods, floating-point, error-analysis]
aliases: [errori di arrotondamento]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A computer stores real numbers with a fixed number of significant digits, so almost every arithmetic result is slightly wrong. Whether a calculation can be trusted depends on how those small errors grow, which is a property of the algorithm as much as of the machine.

## Floating-point numbers and machine epsilon

A floating-point number is stored as a sign, a significand with $p$ binary digits and an exponent. In IEEE double precision $p = 53$. Rounding a real number $x$ to the nearest representable value $\mathrm{fl}(x)$ gives a relative error bounded by the unit roundoff $u$:

$$
\mathrm{fl}(x) = x(1 + \delta), \qquad |\delta| \le u = 2^{-53} \approx 1.1\times 10^{-16}
$$

The machine epsilon $\epsilon = 2^{-52} \approx 2.2\times 10^{-16}$ is the gap between $1$ and the next larger representable number. Double precision therefore carries about $15$ to $16$ reliable decimal digits. The error is relative: large numbers have large absolute errors. Moreover, familiar rules fail, since $0.1$ has no finite binary expansion and addition is not exactly associative.

## Error propagation and conditioning

If an input $x$ is known with absolute error $\delta x$, a differentiable function $f$ carries it to the output as $\delta f \approx |f'(x)|\,\delta x$. In relative terms,

$$
\left|\frac{\delta f}{f}\right| \approx \kappa\,\left|\frac{\delta x}{x}\right|, \qquad \kappa = \left|\frac{x f'(x)}{f(x)}\right|
$$

where $\kappa$ is the condition number of the problem: a large $\kappa$ means that even a perfect algorithm amplifies input errors. For $f = x^n$, $\kappa = n$, so a fifth power quintuples the relative error. For independent errors in a sum or difference, absolute errors add in quadrature; in a product or quotient, relative errors add in quadrature.

## Cancellation and stability

Subtracting two nearly equal numbers cancels the leading digits and leaves mostly rounding noise. The same quantity can often be rewritten in an algebraically equivalent but stable form.

**Example.** Compute $\sqrt{10001} - \sqrt{10000}$ keeping four significant digits. Then $\sqrt{10001} = 100.005 \to 100.0$, so the difference is $0$, a $100\%$ error. The equivalent form

$$
\sqrt{10001} - \sqrt{10000} = \frac{1}{\sqrt{10001} + \sqrt{10000}} = \frac{1}{200.0} = 0.005000
$$

has no subtraction and gives the correct value $0.00499988$ to four digits.

A similar failure occurs for $(1 - \cos x)/x^2$ with $x = 10^{-8}$ in double precision: $\cos x = 1 - 5\times10^{-17}$ rounds to exactly $1$, so the naive formula returns $0$, while the identity $1 - \cos x = 2\sin^2(x/2)$ gives the correct limit $0.5$ (the limiting case $x \to 0$).

An algorithm is called stable if its computed answer is the exact answer to a slightly perturbed problem. Unstable algorithms, such as forward recursion for quantities that decay, amplify rounding errors exponentially. Truncation error, from approximating a limit by a finite step, is a separate effect: the total error of a method like a finite difference has a minimum at an intermediate step size, where truncation error $\propto h$ equals rounding error $\propto \epsilon/h$.

## Use in physics

Rounding error limits long simulations of planetary orbits and chaotic systems, determines how finely one can resolve nearly degenerate energy levels, and motivates stable formulas for special functions and for the roots of quadratics when $b^2 \gg 4ac$.
