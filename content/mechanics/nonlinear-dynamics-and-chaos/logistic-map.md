---
id: mechanics/nonlinear-dynamics-and-chaos/logistic-map
title: Logistic map
summary: The quadratic iterated map x -> r x (1 - x), which passes through a cascade of period doublings to chaos with universal Feigenbaum scaling.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/bifurcations]
tags: [dynamical-systems, chaos, iterated-maps, period-doubling]
aliases: [mappa logistica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The logistic map is the iteration

$$
x_{n+1} = f_r(x_n) = r\,x_n(1 - x_n), \qquad x_n\in[0,1],\quad 0\le r\le 4,
$$

where $r$ is a control parameter. Despite its simplicity it displays, as $r$ grows, stable equilibria, periodic cycles, a cascade of [bifurcations](bifurcations.md) and fully developed chaos. Iterated maps of this kind arise as Poincaré maps of dissipative flows, where a continuous trajectory is sampled once per cycle; the map itself was popularised as a model of population growth with limited resources.

## Fixed points and the first bifurcations

A fixed point satisfies $x^* = f_r(x^*)$, giving $x^* = 0$ and, for $r > 1$, $x^* = 1 - 1/r$. A fixed point of a one-dimensional map is stable when $|f_r'(x^*)| < 1$, because a small deviation is multiplied by $f_r'(x^*)$ at each step. With $f_r'(x) = r(1 - 2x)$:

- $x^* = 0$ has $f_r' = r$, stable for $r < 1$;
- $x^* = 1 - 1/r$ has $f_r' = 2 - r$, stable for $1 < r < 3$, approached monotonically for $r < 2$ and with alternating overshoots for $2 < r < 3$.

At $r = 1$ the two fixed points exchange stability (a transcritical bifurcation). At $r = 3$ the derivative passes through $-1$ and the fixed point gives way to a stable **2-cycle**, a pair of points visited alternately, with

$$
x_\pm = \frac{(r + 1)\pm\sqrt{(r + 1)(r - 3)}}{2r},
$$

found by solving $f_r(f_r(x)) = x$ and discarding the fixed points. The 2-cycle is stable up to $r = 1 + \sqrt6\approx 3.449$, where it doubles into a 4-cycle.

## Period doubling and Feigenbaum universality

The doublings continue: cycles of period $2, 4, 8, 16,\dots$ appear at parameter values $r_1 = 3$, $r_2\approx 3.449$, $r_3\approx 3.544$, $r_4\approx 3.564$, which accumulate at $r_\infty\approx 3.569946$. The spacings shrink geometrically,

$$
\lim_{k\to\infty}\frac{r_k - r_{k-1}}{r_{k+1} - r_k} = \delta = 4.669201\ldots,
$$

and the cycles shrink in $x$ by a second constant $\alpha\approx 2.5029$. Feigenbaum found, and later work proved with computer assistance, that $\delta$ and $\alpha$ are the same for every smooth one-humped map with a quadratic maximum: they are fixed by a renormalisation argument, not by the details of $f$. The proofs are not given here. Experiments on convection cells, driven nonlinear circuits and dripping taps have measured period-doubling cascades with ratios consistent with $\delta$ within experimental error, which shows that the universality reaches real dissipative systems through their Poincaré maps.

## Chaos beyond the accumulation point

For $r_\infty < r\le 4$ most parameter values give chaotic motion, with a positive [Lyapunov exponent](lyapunov-exponents.md) $\lambda = \lim_{N\to\infty}\frac1N\sum_{n=0}^{N-1}\ln|f_r'(x_n)|$, interleaved with **periodic windows**. The largest window opens at $r = 1 + \sqrt8\approx 3.828$ with a stable 3-cycle, which then period-doubles in its turn. By the Li–Yorke theorem (also contained in Sharkovskii's theorem), a continuous map of an interval with a point of period 3 has points of every period; the result is stated here without proof. At $r = 4$ the substitution $x = \sin^2(\pi y/2)$ turns the map into the tent map $y\mapsto 1 - |1 - 2y|$, which doubles distances at every step; hence $\lambda = \ln 2$ for almost every initial condition, and a numerical average over $10^6$ iterations gives $0.6931$.

## Worked example

At $r = 2.5$ the non-zero fixed point is $x^* = 1 - 1/2.5 = 0.6$, with $f_r'(x^*) = 2 - 2.5 = -0.5$, so deviations halve and change sign each step. Starting from $x_0 = 0.2$: $x_1 = 2.5\cdot 0.2\cdot 0.8 = 0.4$ and $x_2 = 2.5\cdot 0.4\cdot 0.6 = 0.6$, which lands exactly on the fixed point. At $r = 3.2$ the 2-cycle formula gives $x_\pm = (4.2\pm\sqrt{4.2\cdot 0.2})/6.4$, that is $x_+ = 0.7995$ and $x_- = 0.5130$; indeed $3.2\cdot 0.7995\cdot 0.2005 = 0.5130$. **Limiting case:** at $r = 3$ the square root vanishes and $x_\pm = 4/6 = 2/3$, the fixed point $1 - 1/3$ from which the cycle is born.
