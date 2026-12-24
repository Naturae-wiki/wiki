---
id: mechanics/nonlinear-dynamics-and-chaos/logistic-map
title: Logistic map
summary: The quadratic iterated map x -> r x (1 - x), which passes through a cascade of period doublings to chaos with universal Feigenbaum scaling.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/bifurcations]
tags: [dynamical-systems, chaos, iterated-maps, period-doubling]
aliases: [mappa logistica]
references:
  - title: "Logistic map"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Logistic_map"
    license: "CC-BY-SA-4.0"
    note: "Period-doubling values, onset of chaos near 3.56995, Feigenbaum's delta, period-3 window, exponent ln 2 at r = 4, May's 1976 review."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Imagine a population of insects counted once a year. When there are few, each year's number is a fixed multiple of the last; when there are many, food runs short and the next generation is smaller. The simplest rule with both effects is a parabola, and applying it over and over is the **logistic map**. Nothing in it is random, and a pocket calculator can run it. Yet as one parameter is raised, the long-run behaviour goes from extinction to a steady level, to a cycle of two years, four, eight, and then to **chaos**. Robert May's review in 1976 made the map famous, and it remains the clearest place to watch order turn into chaos.

## The map

$$
x_{n+1} = f(x_n) = r\,x_n(1 - x_n), \qquad 0\le x_n\le1, \quad 0\le r\le4 .
$$

Here $n = 0, 1, 2, \dots$ counts generations, $x_n$ is the population as a fraction of the largest possible one, and $r$ is the growth factor when $x_n$ is small. All three are pure numbers. The parabola peaks at $x = \tfrac12$ with height $r/4$, which is why $r\le4$ keeps $x$ between $0$ and $1$.

Time advances in jumps, so an orbit is a list of points rather than a curve. This is why a single variable can be chaotic here, while a continuous flow needs at least three. The orbit can be followed on paper with a **cobweb**: go vertically to the parabola to find the next value, horizontally to the diagonal to make it the current one, and repeat.

## Steady states

A fixed point satisfies $x^* = rx^*(1 - x^*)$, so $x^* = 0$ or, for $r > 1$, $x^* = 1 - 1/r$. To test stability, put $x_n = x^* + \epsilon_n$ with $\epsilon_n$ small. To first order

$$
\epsilon_{n+1} = f'(x^*)\,\epsilon_n, \qquad f'(x) = r(1 - 2x) .
$$

The deviation is multiplied by $f'(x^*)$ at each step, so the point is stable when $|f'(x^*)| < 1$.

- At $x^* = 0$ the factor is $r$: stable for $r < 1$, when the population dies out.
- At $x^* = 1 - 1/r$ it is $r(1 - 2 + 2/r) = 2 - r$: stable for $1 < r < 3$. For $r < 2$ the factor is positive and nearby orbits approach from one side; for $r > 2$ it is negative and they overshoot alternately.

At $r = 1$ the two points exchange stability in a transcritical [bifurcation](bifurcations.md). At $r = 3$ the factor reaches $-1$, and something new begins.

## The first period doubling

Beyond $r = 3$ the orbit alternates between two values. These solve $f(f(x)) = x$, a quartic equation that also contains the two fixed points. Dividing out the factors $x$ and $x - 1 + 1/r$ leaves

$$
r^2x^2 - r(r + 1)x + (r + 1) = 0, \qquad x_\pm = \frac{(r + 1)\pm\sqrt{(r + 1)(r - 3)}}{2r} .
$$

The roots are real only for $r\ge3$, exactly where the fixed point fails.

The stability of the **2-cycle** depends on the product of the slopes at its two points. The quadratic gives the sum $x_+ + x_- = (r + 1)/r$ and the product $x_+x_- = (r + 1)/r^2$, so

$$
f'(x_+)f'(x_-) = r^2\left[1 - 2(x_+ + x_-) + 4x_+x_-\right] = 4 + 2r - r^2 .
$$

This equals $1$ at $r = 3$ and falls to $-1$ when $r^2 - 2r - 5 = 0$, that is at $r = 1 + \sqrt6 = 3.449$. There each point of the 2-cycle splits in two, and a 4-cycle takes over.

![Left: long-run values of $x$ against $r$. The steady state (period 1) splits at $r = 3$ and again at 3.449, and the doublings pile up at 3.570; beyond that, orbits fill bands, interrupted by windows such as the one of period 3. The dashed line is the fixed point after it has become unstable. Right: cobweb at $r = 3.2$, where an orbit started at $x_0 = 0.15$ winds onto the square of the 2-cycle.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/logistic-map-orbits.svg)

## The cascade and its universal number

The doublings come faster and faster. Let $r_k$ be the value at which the cycle of period $2^k$ is born:

| $k$ | period | $r_k$ | $(r_k - r_{k-1})/(r_{k+1} - r_k)$ |
|---|---|---|---|
| $1$ | $2$ | $3$ | |
| $2$ | $4$ | $3.449490$ | $4.751$ |
| $3$ | $8$ | $3.544090$ | $4.656$ |
| $4$ | $16$ | $3.564407$ | $4.668$ |
| $5$ | $32$ | $3.568759$ | $4.669$ |

The ratios tend to **Feigenbaum's constant** $\delta = 4.669201\ldots$ The gaps shrink like a geometric series, so the end of the cascade can be predicted from two of its terms:

$$
r_\infty\approx r_4 + \frac{r_4 - r_3}{\delta - 1} = 3.564407 + \frac{0.020317}{3.669} = 3.56994 ,
$$

close to the accepted value $3.569946$.

Mitchell Feigenbaum found that $\delta$ is not special to this parabola. A broad class of smooth one-humped maps with a quadratic maximum gives the same number. The reason is self-similarity: near the maximum, the map applied twice looks like a shrunken, inverted copy of the original, and the shrinking factor, $\alpha = 2.5029\ldots$, is universal too. The renormalisation argument that makes this precise is not given here. Fluids and electronic circuits whose motion reduces to such a map on a [Poincaré section](poincare-sections.md) show cascades with ratios consistent with $\delta$.

## Chaos and windows

Above $r_\infty$, chaotic orbits appear. They never repeat, and nearby orbits separate exponentially, at an average rate given by the [Lyapunov exponent](lyapunov-exponents.md). Chaotic parameter values fill a set of positive length, but they are interleaved with infinitely many **periodic windows**. The widest opens at $r = 1 + \sqrt8 = 3.828$ with a stable 3-cycle, which then goes through a doubling cascade of its own.

At $r = 4$ the map can be solved. Put $x = \sin^2(\pi y/2)$ with $0\le y\le1$. Then

$$
4x(1 - x) = 4\sin^2\frac{\pi y}{2}\cos^2\frac{\pi y}{2} = \sin^2(\pi y) ,
$$

so $y\to2y$ if $y\le\tfrac12$ and $y\to2 - 2y$ if $y\ge\tfrac12$. Every step doubles small distances in $y$. The exponent is therefore $\ln2$ per step for almost every starting point.

The substitution also shows where the orbit spends its time. A typical orbit fills $y$ evenly, and $\dd x/\dd y = \pi\sqrt{x(1 - x)}$, so the density of visits in $x$ is

$$
\rho(x) = \frac{1}{\pi\sqrt{x(1 - x)}} .
$$

It is lowest in the middle and highest near $0$ and $1$. Single values are unpredictable, but their statistics are simple and exact.

## Worked example

**Steady state, $r = 2.5$.** The fixed point is $1 - 1/2.5 = 0.6$, with factor $2 - 2.5 = -0.5$. From $x_0 = 0.3$ the orbit is $0.525$, $0.6234$, $0.5869$, $0.6061$, $0.5968$: the error changes sign and roughly halves each time.

**Two-cycle, $r = 3.2$.** The formula gives $x_\pm = (4.2\pm\sqrt{0.84})/6.4$, so $x_+ = 0.7995$ and $x_- = 0.5130$. Check: $3.2\times0.7995\times0.2005 = 0.5130$. The product of slopes is $4 + 6.4 - 10.24 = 0.16$, so deviations shrink to $16\%$ every two steps.

**Chaos, $r = 4$.** Start two orbits at $0.300000$ and $0.300001$. After ten steps they are at $0.0434$ and $0.0430$; after twenty, at $0.942$ and $0.033$. This is as expected, since $2^{20}\times10^{-6}\approx1$.

**Limiting case.** At $r = 3$ the square root vanishes and $x_\pm = 4/6 = 2/3$, the fixed point $1 - 1/3$ from which the cycle is born.

## Common mistakes and connections

- **Calling chaos randomness.** The same $x_0$ always gives the same orbit; what is lost is long-range prediction from imperfect data.
- **Thinking that everything beyond $3.57$ is chaotic.** The windows are dense in the parameter.
- **Confusing the map with the logistic differential equation** $\dot x = rx(1 - x)$, which settles smoothly at $x = 1$ and is never chaotic.
- **Reading it as realistic ecology.** It is a model of a mechanism, not a fitted law.

The map builds on [bifurcations](bifurcations.md). Its two-dimensional relatives include the [standard map](standard-map.md) of Hamiltonian chaos, and the windows and bands of its diagram contain small copies of the whole, a first meeting with [fractals](fractals.md).
