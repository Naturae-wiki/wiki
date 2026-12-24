---
id: numerical-analysis/core-algorithms/root-finding
title: Root finding
summary: Iterative methods such as bisection and Newton's method for solving nonlinear equations.
prerequisites: [numerical-analysis/core-algorithms/rounding-errors]
tags: [numerical-methods, iteration, nonlinear-equations]
aliases: [ricerca degli zeri, metodi per la ricerca delle radici]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Most equations $f(x) = 0$ that arise in physics, such as the quantisation condition of a finite potential well, have no closed-form solution. Root-finding methods build a sequence $x_0, x_1, x_2, \dots$ that converges to a root, and they differ in speed, reliability and the information about $f$ they need. Their accuracy is ultimately limited by [rounding errors](rounding-errors.md).

## Bisection

If $f$ is continuous and $f(a)$, $f(b)$ have opposite signs, a root lies in $[a, b]$. Evaluate $f$ at the midpoint and keep the half-interval where the sign changes. After $n$ steps the interval has length $(b-a)/2^n$, so the bound on the error halves at every step:

$$
|x_n - x^*| \le \frac{b-a}{2^{n+1}}
$$

This is linear convergence. It is slow but guaranteed. To shrink an interval of length $1$ below $10^{-6}$ one needs $n \ge \log_2 10^6 \approx 20$ steps.

## Newton's method

Approximate $f$ near the current guess $x_n$ by its tangent line, $f(x) \approx f(x_n) + f'(x_n)(x - x_n)$, and take the point where that line crosses zero:

$$
x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}
$$

Let $e_n = x_n - x^*$ be the error. Expanding about the root with $f(x^*) = 0$ and $f'(x^*) \ne 0$ gives

$$
e_{n+1} \approx \frac{f''(x^*)}{2 f'(x^*)}\,e_n^2
$$

so the number of correct digits roughly doubles per step: quadratic convergence. The price is that one needs $f'$, a starting guess close enough to the root, and $f' \ne 0$. Near a double root, where $f'(x^*) = 0$, convergence degrades to linear, and a poor start can cycle or diverge.

**Example.** Find $\sqrt 2$ as the root of $f(x) = x^2 - 2$, so $x_{n+1} = x_n - (x_n^2 - 2)/(2x_n) = \tfrac12 (x_n + 2/x_n)$. Starting from $x_0 = 1.5$:

$$
x_1 = 1.416667, \qquad x_2 = 1.414216, \qquad x_3 = 1.414214
$$

The exact value is $1.41421356\ldots$, so the error falls from $8.6\times 10^{-2}$ to $2.5\times 10^{-3}$ to $2.1\times 10^{-6}$: each error is about $e_n^2/(2\sqrt 2)$, as predicted.

## Secant method and practical advice

When $f'$ is unavailable or costly, replace it with the slope through the last two iterates:

$$
x_{n+1} = x_n - f(x_n)\,\frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}
$$

The order of convergence is the golden ratio $\approx 1.618$, between bisection and Newton. A robust strategy combines bracketing with fast steps, as in Brent's method: use the fast step when it stays inside the bracket, bisect otherwise.

Stop when the step $|x_{n+1} - x_n|$ or $|f(x_n)|$ falls below a tolerance chosen no smaller than a few times the machine epsilon times $|x_n|$.

**Dimensional check.** In $x_{n+1} = x_n - f/f'$ the ratio $f/f'$ has the dimension of $x$, so the update is consistent.

The figure compares the methods on $f(x)=x^2-2$. Panel (a) starts Newton's method further away, at $x_0=2.5$, so that the tangent construction is visible: the iterates are $1.65$, $1.431$ and $1.4143$. Panel (b) plots the error on a logarithmic scale. Bisection on $[1,2]$ stays below its bound, a straight line that halves each step, and still has an error of about $10^{-7}$ after 20 steps; the secant method from $1$ and $2$ reaches the limit of double precision after 7 steps, and Newton's method from $1.5$ reaches $1.6\times10^{-12}$ after 3.

![(a) Newton's method for f(x) = x² − 2 started at x₀ = 2.5: each tangent line crosses zero at the next iterate, 1.65 and then 1.431, closing in on the root at √2. (b) Error against step on a logarithmic scale for bisection on the interval from 1 to 2, the secant method and Newton's method from 1.5: bisection scatters below a straight line, the other two curve down ever faster](../../../figures/numerical-analysis/core-algorithms/root-finding-methods.svg)

## Use in physics

Root finding solves transcendental eigenvalue conditions (energy levels of a finite well, $\tan z = \sqrt{z_0^2/z^2 - 1}$), equilibrium positions, Kepler's equation $M = E - e\sin E$ and the implicit equations inside implicit ODE solvers.
