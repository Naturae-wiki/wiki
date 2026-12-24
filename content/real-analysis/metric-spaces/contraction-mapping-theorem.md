---
id: real-analysis/metric-spaces/contraction-mapping-theorem
title: "Contraction mapping theorem"
summary: "A map that shrinks distances has exactly one fixed point, reached by iteration, with an error estimate."
prerequisites: [real-analysis/metric-spaces/complete-metric-spaces]
tags: [metric-spaces, fixed-point, iteration, contraction]
aliases: [Teorema delle contrazioni, Teorema di Banach-Caccioppoli, Teorema del punto fisso di Banach]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-metric.tex, section on the fixed point theorem: definition of contraction, theorem and proof, error estimate and Newton iteration in the exercises"
---

Type any number into a calculator set to radians and press the cosine key again and again. The display settles on 0.739085..., whatever number you started from. The reason is that taking the cosine brings numbers closer together, so two different starting points are led to the same place, and that place is a number equal to its own cosine. The contraction mapping theorem turns this observation into a general tool: if a map of a space without holes into itself shrinks every distance by at least a fixed factor, then it leaves exactly one point where it is, and repeated application leads there from anywhere.

## Statement

Let $(X,d)$ be a metric space. A map $f\colon X\to X$ is a **contraction** if there is a constant $k$ with $0\le k<1$ such that

$$
d(f(x),f(y))\le k\,d(x,y)\qquad\text{for all }x,y\in X .
$$

A **fixed point** of $f$ is a point $x^*\in X$ with $f(x^*)=x^*$.

**Theorem (Banach).** *Let $(X,d)$ be a nonempty [complete metric space](complete-metric-spaces.md) and $f\colon X\to X$ a contraction with constant $k$. Then $f$ has exactly one fixed point $x^*$. For every $x_0\in X$ the sequence $x_{n+1}=f(x_n)$ converges to $x^*$, and for $n\ge1$*

$$
d(x_n,x^*)\le\frac{k^n}{1-k}\,d(x_1,x_0),\qquad d(x_n,x^*)\le\frac{k}{1-k}\,d(x_n,x_{n-1}).
$$

The first bound can be computed after a single step, and tells in advance how many iterations are enough. The second uses the last step made, and is never worse than the first, because $d(x_n,x_{n-1})\le k^{n-1}d(x_1,x_0)$.

## Proof

**Uniqueness.** If $x$ and $y$ are fixed points, $d(x,y)=d(f(x),f(y))\le k\,d(x,y)$, so $(1-k)\,d(x,y)\le0$. As $1-k>0$, $d(x,y)=0$ and $x=y$.

**The iterates form a Cauchy sequence.** For $n\ge1$, $d(x_{n+1},x_n)=d(f(x_n),f(x_{n-1}))\le k\,d(x_n,x_{n-1})$. Repeating this,

$$
d(x_{n+j+1},x_{n+j})\le k^{j+1}\,d(x_n,x_{n-1})\qquad(j\ge0).
$$

For $m>n$, the triangle inequality and the geometric [series](../../calculus/series/infinite-series.md) give

$$
d(x_m,x_n)\le\sum_{j=0}^{m-n-1}d(x_{n+j+1},x_{n+j})\le\sum_{j=0}^{\infty}k^{j+1}\,d(x_n,x_{n-1})=\frac{k}{1-k}\,d(x_n,x_{n-1}).
$$

Since $d(x_n,x_{n-1})\le k^{n-1}d(x_1,x_0)$, we also have

$$
d(x_m,x_n)\le\frac{k^n}{1-k}\,d(x_1,x_0).
$$

The right-hand side tends to $0$ as $n\to\infty$ and does not depend on $m$, so $(x_n)$ is Cauchy.

**Existence.** By completeness $x_n\to x^*$ for some $x^*\in X$. Then

$$
d(f(x^*),x^*)\le d(f(x^*),f(x_n))+d(x_{n+1},x^*)\le k\,d(x^*,x_n)+d(x_{n+1},x^*)\to0 ,
$$

so $f(x^*)=x^*$.

**Error bounds.** From $d(x^*,x_n)\le d(x^*,x_m)+d(x_m,x_n)$, let $m\to\infty$ in the two estimates for $d(x_m,x_n)$. The term $d(x^*,x_m)$ tends to $0$ and the two bounds of the theorem remain. $\square$

## Worked example: a number equal to its cosine

Let $X=[0,1]$ and $f(x)=\cos x$. We check the hypotheses.

- $X$ is closed in $\mathbb R$, so it is complete.
- On $[0,1]$ the cosine decreases from $1$ to $\cos1\approx0.540$, so $f$ maps $X$ into $X$.
- By the [mean value theorem](../../calculus/derivatives/mean-value-theorem.md) $|\cos x-\cos y|=|\sin c|\,|x-y|$ for some $c$ between $x$ and $y$, so we can take $k=\sin1\approx0.8415$.

So the equation $x=\cos x$ has exactly one solution in $[0,1]$. Starting from $x_0=1$:

| $n$ | $x_n$ | true error | first bound | second bound |
|---|---|---|---|---|
| 1 | 0.540302 | 0.199 | 2.44 | 2.44 |
| 5 | 0.701369 | 0.0377 | 1.22 | 0.489 |
| 10 | 0.744237 | 0.00515 | 0.516 | 0.0681 |
| 20 | 0.739184 | 0.0000993 | 0.0919 | 0.00131 |

The errors are measured from $x^*=0.7390851\ldots$, and both bounds hold in each row. They are pessimistic, because near the solution the shrinking factor is $\sin x^*\approx0.674$, better than $0.8415$. To guarantee an error below $10^{-6}$ the first bound asks for $87$ steps; in fact $32$ are enough.

![Iteration of the cosine from $x_0=1$. Each vertical segment goes to the curve $y=\cos x$ and each horizontal one to the line $y=x$; the path winds towards the crossing point, whose abscissa is about 0.739.](../../../figures/real-analysis/metric-spaces/cosine-cobweb.svg)

## A second example: a linear system

The theorem also works in several dimensions, where the choice of distance matters. In $\mathbb R^2$ with $d_\infty(x,y)=\max_i|x_i-y_i|$, which is complete, consider

$$
f(x_1,x_2)=(0.2x_1+0.3x_2+1,\ 0.4x_1+0.1x_2+2).
$$

If two points differ by at most $\delta$ in each coordinate, their images differ by at most $0.2\delta+0.3\delta=0.5\delta$ in the first and $0.4\delta+0.1\delta=0.5\delta$ in the second. So $f$ is a contraction with $k=\frac12$, and the system $x=f(x)$ has exactly one solution. Starting from $(0,0)$, the first iterates are $(1,2)$, $(1.8,2.6)$, $(2.14,2.98)$, and the sixth is about $(2.455,3.289)$. The last step had length $0.0448$, and since $\frac k{1-k}=1$ the error is at most $0.0448$. Solving by hand gives $\left(\frac52,\frac{10}3\right)$, so the true error is about $0.0447$: here the second bound is almost exact.

## What happens without the hypotheses

**Shrinking without a fixed factor.** On $X=[1,\infty)$, which is complete, let $f(x)=x+\frac1x$. For $x\neq y$ in $X$,

$$
|f(x)-f(y)|=|x-y|\left(1-\frac1{xy}\right)<|x-y| ,
$$

because $0<\frac1{xy}<1$ for two different points of $[1,\infty)$. Every distance decreases, but the factor comes as close to $1$ as we like for large $x$ and $y$. There is no fixed point, since $f(x)-x=\frac1x>0$.

**A space with a hole.** On $X=(0,1]$ the map $f(x)=\frac x2$ is a contraction with $k=\frac12$. The iterates tend to $0$, which is not in $X$, and there is no fixed point.

**A map that leaves the space.** On $X=[0,1]$ the map $f(x)=\frac x2+2$ shrinks distances by one half but takes values in $[2,2.5]$. Its fixed point as a map of $\mathbb R$ is $4$, outside $X$.

These are sufficient conditions, not necessary ones: $f(x)=2x$ on $\mathbb R$ has exactly one fixed point, $0$, and is not a contraction.

## When only an iterate is a contraction

Write $f^m$ for $f$ applied $m$ times.

**Corollary.** *Let $X$ be a nonempty complete metric space and $f\colon X\to X$ a map such that $f^m$ is a contraction for some $m\ge1$. Then $f$ has exactly one fixed point.*

*Proof.* Let $x^*$ be the unique fixed point of $f^m$. Then $f^m(f(x^*))=f(f^m(x^*))=f(x^*)$, so $f(x^*)$ is also a fixed point of $f^m$, and by uniqueness $f(x^*)=x^*$. Conversely, a fixed point of $f$ is a fixed point of $f^m$, so there is no other. $\square$

This settles the calculator experiment for an arbitrary starting number. On the whole of $\mathbb R$ the cosine is not a contraction, because its slope reaches $1$ in absolute value. But $g(x)=\cos(\cos x)$ has $|g'(x)|=|\sin(\cos x)|\,|\sin x|\le\sin1<1$, so $g$ is a contraction of $\mathbb R$. The iterates with even index and those with odd index both converge to the fixed point of $g$, so the whole sequence does.

## Common mistakes and where this leads

- **Checking the factor and forgetting that $f$ must map $X$ into itself.** Both have to be verified, usually on a closed interval or closed ball.
- **Reading a small step as a small error.** The error can be as large as $\frac{k}{1-k}$ times the last step; with $k=0.99$ that factor is $99$.
- **Giving up when $f$ is not a contraction.** The same equation can often be rewritten. For $x^2=2$ the map $\frac2x$ just swaps $x_0$ and $\frac2{x_0}$, while $\frac12\left(x+\frac2x\right)$ has slope $\frac12-\frac1{x^2}$, of absolute value at most $\frac12$ on $[1,\infty)$, and maps this interval into itself. From $x_0=1$ it gives $\frac32,\ \frac{17}{12},\ \frac{577}{408}\approx1.414216$.

The last map is Newton's method, one of the techniques of [root finding](../../numerical-analysis/core-algorithms/root-finding.md). When the points of $X$ are functions and $f$ is an integral operator, the theorem proves that many differential equations have solutions: this is the [Picard-Lindelöf theorem](picard-lindelof-theorem.md). It is also a common route to the [inverse function theorem](../../calculus/multivariable-calculus/implicit-and-inverse-function-theorems.md).
