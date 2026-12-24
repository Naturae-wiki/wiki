---
id: real-analysis/metric-spaces/uniform-convergence
title: "Uniform convergence"
summary: "Convergence of functions at the same rate everywhere, which allows limits to be exchanged with integrals and continuity."
prerequisites: [calculus/limits-and-continuity/continuity, calculus/integrals/riemann-integral, calculus/series/power-series]
tags: [sequences-of-functions, limits, weierstrass-m-test]
aliases: [Convergenza uniforme, Criterio di Weierstrass, Convergenza totale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-seq-funcs.tex: pointwise and uniform convergence, uniform norm, limits of continuous and of integrable functions; ch-approximate.tex: Weierstrass M-test"
---

A sequence of functions can approach a limit function in more than one sense. We may look at one point at a time and ask that the values there settle down. Or we may ask for more: that from some index on, the whole graph stays close to the limit graph, everywhere at once. The first requirement is weak, and it lets continuity and areas be lost in the limit. The second one, uniform convergence, keeps them. Whenever a limit is moved inside an integral, or a series is integrated term by term, some condition of this kind has to be checked.

## Two definitions

Let $S$ be a set and let $f_n:S\to\mathbb R$, $n=1,2,\dots$, and $f:S\to\mathbb R$ be functions.

- The sequence converges to $f$ **pointwise** if for every $x\in S$ and every $\varepsilon>0$ there is an $N$ such that $|f_n(x)-f(x)|<\varepsilon$ for all $n\ge N$. Here $N$ may depend on $x$.
- It converges to $f$ **uniformly on $S$** if for every $\varepsilon>0$ there is an $N$ such that $|f_n(x)-f(x)|<\varepsilon$ for all $n\ge N$ and all $x\in S$. The same $N$ serves every point.

Uniform convergence implies pointwise convergence to the same limit. It is convenient to measure the largest error,

$$
\|f_n-f\|_S=\sup_{x\in S}|f_n(x)-f(x)| .
$$

Convergence is uniform exactly when these numbers (finite from some $n$ on) tend to $0$. If all $|f_n(x)-f(x)|<\varepsilon$, the supremum is at most $\varepsilon$; conversely, a supremum below $\varepsilon$ bounds every single error. So the test is: find the pointwise limit, compute or bound the supremum, and see whether it goes to zero. For continuous functions on a closed bounded interval, this supremum is a distance, and uniform convergence is convergence in a [metric space](./metric-spaces.md).

## The standard example

On $[0,1]$ let $f_n(x)=x^n$. The pointwise limit is $f(x)=0$ for $0\le x<1$ and $f(1)=1$. The convergence is not uniform: at the point $x_n=2^{-1/n}<1$ the error is $x_n^n=\tfrac12$, whatever $n$ is. As $n$ grows the bad point slides towards $1$, but it never disappears.

On a smaller interval $[0,r]$ with $0<r<1$, the largest error is $r^n\to0$, so there the convergence is uniform. With $r=0.9$, an error below $0.01$ everywhere needs $0.9^n<0.01$, that is $n\ge44$. Uniformity therefore belongs to a sequence *together with a set*.

![Left: the powers $x^n$ leave the band of half-width $0.25$ around the limit $0$, for every $n$. Right: $x^2+\sin(nx)/n$ with $n=12$ lies inside the band of half-width $0.1$ around $x^2$ over the whole interval.](../../../figures/real-analysis/metric-spaces/uniform-band.svg)

## Continuity passes to the limit

**Theorem.** Let $S\subseteq\mathbb R$, and let $f_n:S\to\mathbb R$ be [continuous](../../calculus/limits-and-continuity/continuity.md) functions converging uniformly to $f$. Then $f$ is continuous.

*Proof.* Fix $x\in S$ and $\varepsilon>0$. By uniform convergence choose one index $k$ with $|f_k(y)-f(y)|<\varepsilon/3$ for all $y\in S$. Since $f_k$ is continuous at $x$, there is $\delta>0$ such that $|f_k(y)-f_k(x)|<\varepsilon/3$ for $y\in S$ with $|y-x|<\delta$. For those $y$

$$
|f(y)-f(x)|\le|f(y)-f_k(y)|+|f_k(y)-f_k(x)|+|f_k(x)-f(x)|<\varepsilon .
$$

So $f$ is continuous at $x$. $\blacksquare$

The first term is where uniformity matters: $y$ moves, and the same $k$ must work for all of its positions. The theorem gives a quick negative test. The limit of $x^n$ on $[0,1]$ jumps at $1$, so the convergence cannot be uniform. The converse is false: a sequence can converge non-uniformly to a continuous function, as the next section shows.

## Integrals pass to the limit

**Theorem.** Let $f_n:[a,b]\to\mathbb R$ be [Riemann integrable](../../calculus/integrals/riemann-integral.md) and converge uniformly to $f$. Then $f$ is Riemann integrable and

$$
\int_a^b f(x)\,\dd x=\lim_{n\to\infty}\int_a^b f_n(x)\,\dd x .
$$

*Proof.* Let $e_n=\|f_n-f\|_{[a,b]}$, which is finite for large $n$ and tends to $0$. Then

$$
f_n(x)-e_n\le f(x)\le f_n(x)+e_n\qquad\text{for all }x\in[a,b].
$$

In particular $f$ is bounded, because $f_n$ is. Lower and upper integrals respect inequalities, and for the integrable functions $f_n\pm e_n$ they equal the integral. Hence

$$
\int_a^b f_n-e_n(b-a)\le\underline{\int_a^b}f\le\overline{\int_a^b}f\le\int_a^b f_n+e_n(b-a).
$$

The upper and lower integrals of $f$ differ by at most $2e_n(b-a)$ for every large $n$, so they coincide and $f$ is integrable. The same chain gives $\left|\int_a^b f-\int_a^b f_n\right|\le e_n(b-a)\to0$. $\blacksquare$

Pointwise convergence is not enough. For $n\ge2$ let $f_n$ be the continuous "tent" on $[0,1]$ that rises linearly from $0$ at $x=0$ to $n$ at $x=1/n$, falls to $0$ at $x=2/n$, and vanishes afterwards. At each fixed $x>0$ we have $f_n(x)=0$ once $n\ge2/x$, and $f_n(0)=0$; the pointwise limit is $0$, a continuous function. Yet every triangle has area $\tfrac12\cdot\tfrac2n\cdot n=1$. The limit of the integrals is $1$ and the integral of the limit is $0$. The largest error is $n$, which does not tend to zero.

## Series and the Weierstrass test

A series $\sum f_n$ converges uniformly if its partial sums do.

**Weierstrass M-test.** If $|f_n(x)|\le M_n$ for all $x\in S$ and all $n$, and the numerical series $\sum M_n$ converges, then $\sum f_n$ converges uniformly on $S$.

*Proof.* At each $x$ the series converges absolutely, by comparison with $\sum M_n$; call the sum $s(x)$. For all $x\in S$

$$
\left|s(x)-\sum_{n=1}^{N}f_n(x)\right|\le\sum_{n=N+1}^\infty|f_n(x)|\le\sum_{n=N+1}^\infty M_n .
$$

The last quantity is the tail of a convergent series: it tends to $0$ and does not contain $x$. $\blacksquare$

For a [power series](../../calculus/series/power-series.md) $\sum c_nx^n$ with radius of convergence $\rho>0$, take $0<r<\rho$ and $M_n=|c_n|r^n$. The series converges uniformly on $[-r,r]$, so it can be integrated term by term there.

**Worked example.** The geometric series $\sum_{n\ge0}x^n=1/(1-x)$ converges uniformly on $[0,\tfrac12]$. Integrating both sides from $0$ to $\tfrac12$,

$$
\ln2=\int_0^{1/2}\frac{\dd x}{1-x}=\sum_{n=0}^\infty\frac1{(n+1)2^{n+1}}=\frac12+\frac18+\frac1{24}+\cdots
$$

After ten terms the sum is $0.693065$, against $\ln2=0.693147$. The theorem predicts how good this must be: the largest error of the partial sum of functions is $x^{10}/(1-x)$ at $x=\tfrac12$, which is $2^{-9}$, and the interval has length $\tfrac12$. So the error is at most $2^{-10}\approx0.00098$. The actual one is $0.00008$.

## Common mistakes and where it leads

- **Differentiating the limit.** Uniform convergence of $f_n$ says nothing about derivatives. The functions $\sin(nx)/\sqrt n$ converge uniformly to $0$, since the error is at most $1/\sqrt n$, but their derivatives at $0$ are $\sqrt n$. On a bounded interval, a sufficient condition is that the derivatives are continuous and converge uniformly, and that the functions converge at one point; one then integrates the derivatives.
- **Confusing "on every $[-r,r]$" with "on $(-1,1)$".** The geometric series converges uniformly on each $[-r,r]$ with $r<1$, but not on $(-1,1)$: its partial sums are bounded there and $1/(1-x)$ is not.
- **Using unbounded intervals.** The integral theorem needs $b-a$ finite. The constants $1/n$ on $[0,n]$, extended by zero, converge uniformly to $0$ on $[0,\infty)$ with integral $1$.

Uniform limits are the engine of the [Picard-Lindelöf theorem](./picard-lindelof-theorem.md) and of the [approximation of continuous functions by polynomials](./weierstrass-approximation-theorem.md). For integrals, the [convergence theorems of Lebesgue](../measure-theory/convergence-theorems-for-integrals.md) replace uniformity with weaker conditions.
