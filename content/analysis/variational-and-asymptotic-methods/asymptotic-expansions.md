---
id: analysis/variational-and-asymptotic-methods/asymptotic-expansions
title: "Asymptotic expansions"
summary: "Series that approximate a function increasingly well in a limit, even if divergent."
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes]
tags: [asymptotics, series, approximation]
aliases: [sviluppi asintotici]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

An asymptotic expansion approximates a function in a limit, such as $x\to\infty$ or $\varepsilon\to0$, by a sequence of simpler terms. It is useful even when the series diverges, and it underlies most approximations of physics: large-distance fields, high-temperature limits, semiclassical limits.

## Definition

We write $f(x)\sim\sum_{n=0}^\infty a_n\,\varphi_n(x)$ as $x\to x_0$ if $\{\varphi_n\}$ is an asymptotic sequence, meaning $\varphi_{n+1}/\varphi_n\to0$ as $x\to x_0$, and for every $N$

$$
f(x)-\sum_{n=0}^{N}a_n\varphi_n(x)=o\big(\varphi_N(x)\big)\qquad(x\to x_0).
$$

The error after $N+1$ terms is smaller than the last term kept, in the limit. The common sequences are $\varphi_n=x^{-n}$ for $x\to\infty$ and $\varphi_n=\varepsilon^n$ for $\varepsilon\to0$. The coefficients are unique, but different functions may share the same expansion (for example $e^{-x}$ is beyond all orders of $x^{-n}$). Asymptotic series can be added, multiplied and integrated term by term; differentiation is allowed under extra conditions.

## Convergent versus asymptotic

For fixed $x$, a convergent series gets better with more terms. An asymptotic series typically gets better with $x$ at fixed $N$: the terms first decrease, then grow, and the series diverges. The best accuracy is obtained by stopping at the smallest term, and the error is then about the size of that term.

**Worked example.** The exponential integral $E_1(x)=\int_x^\infty e^{-t}\,t^{-1}\,\dd t$ has, integrating by parts repeatedly,

$$
E_1(x)\sim\frac{e^{-x}}{x}\left(1-\frac1x+\frac{2!}{x^2}-\frac{3!}{x^3}+\cdots\right).
$$

At $x=10$ the prefactor is $e^{-10}/10=4.540\times10^{-6}$. The partial sums of the bracket are $1,\,0.9,\,0.92,\,0.914,\,0.9164,\,0.9152,\dots$, and the approximations to $E_1(10)$ are $4.540,\ 4.086,\ 4.177,\ 4.150,\ 4.160\ (\times10^{-6})$. The true value is $4.157\times10^{-6}$. The smallest term is at $n\approx x=10$, of size $10!/10^{10}=3.6\times10^{-4}$ relative to the prefactor, so no more than about four significant figures can be had at $x=10$, however many terms are added. At $x=100$ the same series gives far more digits.

## Techniques and uses

Integrals of the form $\int e^{-x\phi(t)}g(t)\,\dd t$ at large $x$ are approximated by Laplace's method (expand near the minimum of $\phi$), and oscillatory integrals by stationary phase. Stirling's formula $n!\sim\sqrt{2\pi n}\,(n/e)^n$ is an asymptotic expansion that is essential in statistical mechanics. Perturbation series in a small coupling, in quantum electrodynamics for example, are asymptotic, not convergent. When the small parameter multiplies a highest derivative, the straightforward expansion fails and one needs [singular perturbation theory](singular-perturbation-theory.md).
