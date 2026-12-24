---
id: analysis/variational-and-asymptotic-methods/asymptotic-expansions
title: "Asymptotic expansions"
summary: "Series that approximate a function increasingly well in a limit, even if divergent."
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes]
tags: [asymptotics, series, approximation]
aliases: [sviluppi asintotici]
references:
  - title: "Asymptotic expansion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Asymptotic_expansion"
    license: "CC-BY-SA-4.0"
    note: "Definition by truncation, unique coefficients for a given scale, functions sharing an expansion, optimal truncation at the smallest term."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Suppose you need a function only when some parameter is very large or very small: the field far from a charge, a gas at high temperature, a pendulum with small swings. The exact formula may be unknown or useless, but in the limit the function often looks like something simple, plus a smaller correction, plus a still smaller one. An asymptotic expansion is such a list of corrections, each negligible compared with the one before *in the limit*. The surprising part is that the list need not add up to anything. Many of the most useful expansions of physics diverge if all terms are summed, and still give excellent numbers from the first few. This page says what is being promised, and shows on one integral how a divergent series can beat a convergent one.

## Definition

Let $x\to x_0$ be the limit of interest, often $x\to\infty$ or a small parameter $\varepsilon\to0$. Two symbols compare sizes: $f=o(\varphi)$ means $f/\varphi\to0$, and $f=O(\varphi)$ means that $f/\varphi$ stays bounded.

An **asymptotic sequence** is a list of functions $\varphi_0,\varphi_1,\varphi_2,\dots$, each negligible compared with the previous one: $\varphi_{n+1}=o(\varphi_n)$. The usual choices are $x^{-n}$ for $x\to\infty$ and $\varepsilon^n$ for $\varepsilon\to0$. We write

$$
f(x)\sim\sum_{n=0}^\infty a_n\,\varphi_n(x)\qquad(x\to x_0)
$$

if for every fixed $N$

$$
f(x)-\sum_{n=0}^{N}a_n\,\varphi_n(x)=o\big(\varphi_N(x)\big)\qquad(x\to x_0).
$$

In words: stop wherever you like, and the error is small compared with the last term kept, provided $x$ is close enough to the limit. Nothing is said about $N\to\infty$ at fixed $x$. The sign $\sim$ is therefore not an equality, and the infinite sum on the right is a list, not a number.

## Basic properties

**The coefficients are unique** once the sequence is chosen. Divide the definition by $\varphi_N$ and take the limit:

$$
a_N=\lim_{x\to x_0}\frac{f(x)-\sum_{n=0}^{N-1}a_n\varphi_n(x)}{\varphi_N(x)},
$$

which fixes $a_0$, then $a_1$, and so on.

**The function is not unique.** Since $x^ne^{-x}\to0$ for every $n$, the function $e^{-x}$ has all its coefficients equal to zero in powers of $1/x$. So $f$ and $f+e^{-x}$ share the same expansion as $x\to+\infty$. Terms like this are said to be *beyond all orders*.

**Operations.** Expansions in powers of the same variable can be added and multiplied, and series in $1/x$ that start at $x^{-2}$ can be integrated term by term from $x$ to infinity. Differentiation is not always allowed: $f=e^{-x}\sin(e^x)$ has a zero expansion in $1/x$, but $f'=\cos(e^x)-e^{-x}\sin(e^x)$ does not even tend to a limit.

## Where an expansion comes from: integration by parts

The **exponential integral** is

$$
E_1(x)=\int_x^\infty\frac{e^{-t}}{t}\,\dd t ,\qquad x>0 .
$$

For large $x$, integrate by parts, integrating $e^{-t}$ and differentiating $1/t$:

$$
E_1(x)=\frac{e^{-x}}{x}-\int_x^\infty\frac{e^{-t}}{t^2}\,\dd t .
$$

Do the same with the new integral, and again, each time gaining a factor $-n/t$. After $N+1$ steps the formula is still exact:

$$
E_1(x)=\frac{e^{-x}}{x}\sum_{n=0}^{N}\frac{(-1)^n\,n!}{x^n}+R_N(x),\qquad
R_N(x)=(-1)^{N+1}(N+1)!\int_x^\infty\frac{e^{-t}}{t^{N+2}}\,\dd t .
$$

In the last integral $t\ge x$, so $t^{-N-2}\le x^{-N-2}$ and

$$
|R_N(x)|\le\frac{e^{-x}}{x}\,\frac{(N+1)!}{x^{N+1}} .
$$

The error is no larger than the first term left out. Compared with the last term kept it is smaller by a factor of at most $(N+1)/x$, which tends to zero as $x\to\infty$: this is what the definition asks for. Yet the series diverges for every $x$, because the ratio of successive terms, $(n+1)/x$, eventually exceeds one.

The reason for the divergence is instructive. Setting $t=x+s$ gives $E_1=\frac{e^{-x}}{x}\int_0^\infty\frac{e^{-s}}{1+s/x}\,\dd s$. The series follows from expanding $1/(1+s/x)$ in a geometric series, which is valid only for $s<x$, and integrating it over all $s$. For large $x$ the forbidden region $s>x$ carries only a weight of about $e^{-x}$, so the damage stays hidden until many terms are taken.

## Worked example: when to stop

At $x=10$ the prefactor is $e^{-10}/10=4.540\times10^{-6}$ and the exact value is $E_1(10)=4.157\times10^{-6}$. The partial sums give

| last term kept, $N$ | sum of the bracket | estimate of $E_1(10)$ | relative error |
|---|---|---|---|
| 0 | 1 | $4.540\times10^{-6}$ | $9\times10^{-2}$ |
| 1 | 0.9 | $4.086\times10^{-6}$ | $2\times10^{-2}$ |
| 2 | 0.92 | $4.177\times10^{-6}$ | $5\times10^{-3}$ |
| 4 | 0.9164 | $4.160\times10^{-6}$ | $8\times10^{-4}$ |
| 9 | 0.91545 | $4.156\times10^{-6}$ | $2\times10^{-4}$ |
| 20 | 0.93194 | $4.231\times10^{-6}$ | $2\times10^{-2}$ |

![Relative error of the truncated series of the exponential integral against the last term kept, on a logarithmic scale, for x = 3 (squares), x = 6 (triangles) and x = 10 (circles). Each error falls to a minimum, marked by an arrow, close to N = x, and then grows without limit. A larger x gives a lower minimum.](../../../figures/analysis/variational-and-asymptotic-methods/exponential-integral-truncation.svg)

The terms shrink as long as $n<x$ and grow afterwards, so the best place to stop is near the smallest term, $n\approx x$. Its size, relative to the prefactor, is $n!/x^n$ at $n=x$. With Stirling's formula this is about $\sqrt{2\pi x}\,e^{-x}$, which is $3.6\times10^{-4}$ at $x=10$. The best error is thus exponentially small in $x$, but it is not zero, and adding terms cannot improve it. At $x=100$ five terms already give an error of $10^{-8}$; at $x=3$ no truncation does better than $13\,\%$.

For comparison, $E_1(x)=-\gamma-\ln x-\sum_{k\ge1}\frac{(-x)^k}{k\,k!}$, with $\gamma=0.5772$ (Euler's constant), converges for every $x$. At $x=10$ it needs about $39$ terms to match the best asymptotic accuracy, and terms as large as $310$ must cancel to leave $4\times10^{-6}$, which is a severe test of [rounding errors](../../numerical-analysis/core-algorithms/rounding-errors.md). Convergent does not mean useful, and divergent does not mean useless.

## Other expansions to know

- **Stirling's formula** for the [gamma function](../../differential-equations/special-functions/gamma-and-beta-functions.md): $n!\sim\sqrt{2\pi n}\,(n/e)^n\big(1+\frac1{12n}+\cdots\big)$. For $n=5$ the leading term gives $118.02$ and the first correction $119.99$, against the exact $120$.
- **Integrals with a large parameter**, $\int e^{-x\phi(t)}g(t)\,\dd t$, are dominated by the neighbourhood of the minimum of $\phi$; see [saddle point and stationary phase methods](../complex-analysis/saddle-point-and-stationary-phase-methods.md).
- **Perturbation series** in a small coupling. That of quantum electrodynamics is believed to be asymptotic rather than convergent; its first terms nevertheless agree with experiment to many digits.

## Common mistakes and limits

- **Adding terms to improve a poor result.** Past the smallest term it gets worse. To gain accuracy, move $x$ closer to the limit or use another method.
- **Reading "$\sim$" as "$=$"**. Two different functions can have the same expansion.
- **Trusting a small last term without a bound.** The rule "error about the first omitted term" was proved above for one series. In general it is a guide, reliable mainly when the signs alternate.
- **Forgetting other variables.** An expansion in $\varepsilon$ with coefficients that depend on $t$ can fail when $t$ grows as $1/\varepsilon$. Such non-uniform expansions are the subject of [singular perturbation theory](singular-perturbation-theory.md).

## Connections

Asymptotic expansions are the language of the rest of this section: [singular perturbation theory](singular-perturbation-theory.md), [mathematical boundary layers](mathematical-boundary-layers.md), where two expansions are matched, and the [WKB approximation](wkb-approximation.md), an expansion in $\hbar$. They also describe the far behaviour of special functions such as the [Airy](../../differential-equations/special-functions/airy-functions.md) and [Bessel functions](../../differential-equations/special-functions/bessel-functions.md).
