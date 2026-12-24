---
id: real-analysis/metric-spaces/weierstrass-approximation-theorem
title: "Weierstrass approximation theorem"
summary: "Polynomials come uniformly close to any continuous function on an interval, with Bernstein's proof and Stone's generalisation."
prerequisites: [real-analysis/metric-spaces/uniform-convergence]
tags: [approximation, polynomials, bernstein-polynomials]
aliases: [Teorema di approssimazione di Weierstrass, Polinomi di Bernstein, Teorema di Stone-Weierstrass]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-approximate.tex: Weierstrass theorem (proved there by convolution), algebras, separation of points, real Stone-Weierstrass theorem and counterexamples"
  - title: "Bernstein polynomial"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bernstein_polynomial"
    license: "CC-BY-SA-4.0"
    note: "Uniform convergence of Bernstein polynomials and outline of the elementary proof: three moment identities and splitting of the sum"
---

A continuous function can be very irregular: it may have no derivative at any point, and no simple formula. Polynomials are the opposite, since they are smooth and determined by finitely many coefficients. The Weierstrass theorem says that on a closed bounded interval the two are never far apart: given any tolerance, some polynomial stays within that tolerance of the function along the whole interval. Bernstein's proof is explicit. It samples the function at equally spaced points and averages the samples with weights taken from coin tossing.

## Statement

**Theorem.** Let $f:[a,b]\to\mathbb R$ be continuous on a closed bounded interval. For every $\varepsilon>0$ there is a polynomial $p$ with real coefficients such that

$$
|f(x)-p(x)|<\varepsilon\qquad\text{for all }x\in[a,b].
$$

Equivalently, some sequence of polynomials converges to $f$ [uniformly](./uniform-convergence.md) on $[a,b]$.

It is enough to treat $[0,1]$. If $q$ is a polynomial within $\varepsilon$ of $g(t)=f(a+(b-a)t)$ on $[0,1]$, then $p(x)=q\!\left(\frac{x-a}{b-a}\right)$ is a polynomial within $\varepsilon$ of $f$ on $[a,b]$.

## Bernstein polynomials

For $f:[0,1]\to\mathbb R$ and $n\ge1$ define

$$
B_nf(x)=\sum_{k=0}^n f\!\left(\frac kn\right)w_k(x),\qquad w_k(x)=\binom nk x^k(1-x)^{n-k}.
$$

This is a polynomial of degree at most $n$. The weight $w_k(x)$ is the probability of $k$ heads in $n$ independent tosses of a coin that shows heads with probability $x$, that is, a [binomial distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md). The fraction of heads is likely to be near $x$, so $B_nf(x)$ is an average of values of $f$ taken mostly near $x$. The proof below needs three identities and no probability theory.

**Lemma.** For every $x\in[0,1]$

$$
\sum_k w_k=1,\qquad \sum_k k\,w_k=nx,\qquad \sum_k(k-nx)^2w_k=nx(1-x).
$$

*Proof.* The binomial theorem gives, for all real $u$ and $v$, $\sum_k\binom nk u^kv^{n-k}=(u+v)^n$. Apply $u\,\partial/\partial u$ once, and then a second time:

$$
\sum_k k\binom nk u^kv^{n-k}=nu(u+v)^{n-1},
$$

$$
\sum_k k^2\binom nk u^kv^{n-k}=nu(u+v)^{n-1}+n(n-1)u^2(u+v)^{n-2}.
$$

(For $n=1$ the last term is zero.) Set $u=x$ and $v=1-x$, so that $u+v=1$. The three sums become $1$, $nx$ and $nx+n(n-1)x^2$. Expanding the square,

$$
\sum_k(k-nx)^2w_k=nx+n(n-1)x^2-2nx\cdot nx+n^2x^2=nx-nx^2 .\qquad\blacksquare
$$

## Bernstein's proof

Let $f$ be continuous on $[0,1]$ and let $\varepsilon>0$. A continuous function on a closed bounded interval is bounded and uniformly continuous. So there are $M>0$ with $|f|\le M$, and $\delta>0$ such that $|f(s)-f(x)|<\varepsilon/2$ whenever $s,x\in[0,1]$ and $|s-x|<\delta$.

Since the weights are non-negative and add up to $1$,

$$
|B_nf(x)-f(x)|=\left|\sum_k\left(f\!\left(\tfrac kn\right)-f(x)\right)w_k(x)\right|\le\sum_k\left|f\!\left(\tfrac kn\right)-f(x)\right|w_k(x).
$$

Split the sum according to the distance of $k/n$ from $x$.

- **Near terms**, $|k/n-x|<\delta$. Each difference is below $\varepsilon/2$, and the weights add up to at most $1$: the contribution is at most $\varepsilon/2$.
- **Far terms**, $|k/n-x|\ge\delta$. Each difference is at most $2M$. Moreover $(k-nx)^2\ge n^2\delta^2$, so that $1\le(k-nx)^2/(n^2\delta^2)$. By the lemma, the contribution is at most

$$
2M\sum_k\frac{(k-nx)^2}{n^2\delta^2}w_k(x)=\frac{2M\,x(1-x)}{n\delta^2}\le\frac{M}{2n\delta^2},
$$

because $x(1-x)\le\tfrac14$.

Choose $n>M/(\varepsilon\delta^2)$. Then the second contribution is below $\varepsilon/2$ and $|B_nf(x)-f(x)|<\varepsilon$. Neither $\delta$, $M$ nor $n$ depends on $x$, so the estimate holds on the whole interval. $\blacksquare$

## Worked examples

**A parabola.** For $f(x)=x^2$ the lemma gives the exact answer:

$$
B_nf(x)=\frac1{n^2}\left(nx+n(n-1)x^2\right)=x^2+\frac{x(1-x)}n .
$$

The largest error is $\frac1{4n}$, at $x=\tfrac12$. So $B_n$ does not reproduce even a polynomial of degree two, and the convergence is slow: an error of $0.001$ takes $n=250$.

**A corner.** Let $f(x)=|x-\tfrac12|$. At $x=\tfrac12$ with $n=4$ the weights are $\frac1{16},\frac4{16},\frac6{16},\frac4{16},\frac1{16}$ and the samples are $\tfrac12,\tfrac14,0,\tfrac14,\tfrac12$, hence

$$
B_4f\!\left(\tfrac12\right)=\frac{2\cdot\tfrac12+8\cdot\tfrac14}{16}=\frac3{16}=0.1875,
$$

while $f(\tfrac12)=0$. Computing on a fine grid shows that this is also the largest error for $n=4$. For $n=16$ the largest error is $0.098$, for $n=64$ it is $0.050$: multiplying $n$ by four roughly halves the error. The corner is rounded off more and more tightly, but each approximation is smooth.

![The function $|x-1/2|$ and its Bernstein polynomials for $n=4,16,64$. The largest error, at the corner, is about $0.19$, $0.10$ and $0.05$.](../../../figures/real-analysis/metric-spaces/bernstein-corner.svg)

## Where the hypotheses matter

- **The interval must be bounded.** On $\mathbb R$ no polynomial stays within $\tfrac12$ of $\sin x$. A non-constant polynomial is unbounded, and a constant is at distance at least $1$ from one of the values $\pm1$.
- **The interval must be closed.** On $(0,1]$ the function $1/x$ is continuous and unbounded, whereas polynomials are bounded there.
- **The function must be continuous.** A uniform limit of polynomials is continuous, so a jump cannot be approximated uniformly.

A useful consequence: if $f$ is continuous on $[a,b]$ and $\int_a^b f(x)\,x^n\,\dd x=0$ for every $n=0,1,2,\dots$, then $f=0$. By linearity $\int_a^b fp\,\dd x=0$ for each polynomial $p$. Choose polynomials $p_j\to f$ uniformly; then $fp_j\to f^2$ uniformly, since $f$ is bounded, so $\int_a^b f^2\,\dd x=0$. As $f^2$ is continuous and non-negative, $f=0$.

## Stone's generalisation

Which properties of polynomials matter here? Sums, products and constant multiples of polynomials are polynomials: they form an **algebra**. Stone found that two further properties are enough on any [compact metric space](./compact-metric-spaces.md).

**Stone-Weierstrass theorem (real form).** Let $X$ be a compact metric space and let $\mathcal A$ be an algebra of continuous functions $X\to\mathbb R$ such that

1. $\mathcal A$ separates points: for $x\ne y$ in $X$ some $g\in\mathcal A$ has $g(x)\ne g(y)$;
2. $\mathcal A$ vanishes at no point: for each $x\in X$ some $g\in\mathcal A$ has $g(x)\ne0$.

Then every continuous function $X\to\mathbb R$ is a uniform limit of functions in $\mathcal A$.

We do not prove this here. The classical proof uses the Weierstrass theorem for $|t|$ to show that the closure of $\mathcal A$ contains maxima and minima of its members, and then glues local approximations together by compactness.

Both conditions are necessary. The even polynomials on $[-1,1]$ take equal values at $x$ and $-x$, and so do their limits. The polynomials without constant term vanish at $0$, and so do theirs. On the positive side, the theorem gives at once the density of polynomials in several variables on closed bounded sets of $\mathbb R^k$, and of the trigonometric polynomials among continuous $2\pi$-periodic functions, regarded as functions on a circle.

## Common mistakes and where it leads

- **Confusing the theorem with Taylor's.** A [Taylor series](../../calculus/series/taylor-series.md) requires infinitely many derivatives at one point, and adds terms to fixed coefficients. Here the function need not have any derivative, and all coefficients may change when $n$ changes.
- **Replacing averaging by interpolation.** Passing a polynomial exactly through the samples at equally spaced points does not in general converge uniformly, even for smooth functions.
- **Forgetting that the real form is real.** For complex-valued functions an extra hypothesis is needed, that $\mathcal A$ contains the complex conjugates of its members. On the unit circle, polynomials in $z$ cannot approximate $\bar z$.

The trigonometric version is one route to the completeness of the system used in [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md).
