---
id: functional-analysis/operators/sobolev-spaces
title: "Sobolev spaces"
summary: "Functions whose weak derivatives are integrable, embedding theorems and the Poincaré inequality."
prerequisites: [real-analysis/measure-theory/lp-spaces, analysis/distributions-and-function-spaces/tempered-distributions]
tags: [functional-analysis, function-spaces, partial-differential-equations]
aliases: ["Spazi di Sobolev", "Derivata debole", "Disuguaglianza di Poincaré"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-approximate.tex, Arzelà-Ascoli section: only the compactness step for Hölder-bounded functions. It does not cover Sobolev spaces."
  - title: "Sobolev Spaces and Their Applications to Partial Differential Equations"
    author: "S. Kanungo"
    url: "https://arxiv.org/abs/2606.14994"
    license: "CC-BY-4.0"
    note: 'Section 2: weak derivatives, the spaces W^{m,p} and H^m, their norms, the example |x|, and the Fourier description of H^m on the whole space.'
  - title: "Formalising Linear Elliptic PDE Theory in Lean 4"
    author: "A. J. Soto Franco, K. Marshall-Stevens"
    url: "https://arxiv.org/abs/2609.32561"
    license: "CC-BY-4.0"
    note: 'Thm 1 and Lemma 2 (Poincaré, constant 1/2 on [0,1]), Thm 10 (embeddings, for C^1 boundary and n>1), Sec. 3.1 (completeness for p=2). Lipschitz boundary not covered.'
---

A tent-shaped function has a corner, so it has no derivative at the tip. Yet its slope is known everywhere else, and one missing point should not matter to an integral. Sobolev spaces make this precise: a function is accepted if it has a slope in an averaged sense, and if both the function and the slope have finite size when integrated. The reward is completeness. A sequence of approximate solutions whose mutual distances shrink to zero converges to something inside the space, which fails for differentiable functions in the classical sense.

## Weak derivatives

Let $\Omega\subset\mathbb R^n$ be open. A test function is an infinitely differentiable $\varphi$ that vanishes outside a compact subset of $\Omega$. A locally integrable function $g$ is the **weak derivative** $\partial_iu$ of a locally integrable $u$ if

$$
\int_\Omega u\,\partial_i\varphi\,\dd x=-\int_\Omega g\,\varphi\,\dd x\qquad\text{for every test function }\varphi .
$$

This is integration by parts without boundary terms, taken as a definition. It is the derivative used for [distributions](../../analysis/distributions-and-function-spaces/tempered-distributions.md), with the extra demand that the result be a function. A weak derivative is unique up to sets of measure zero.

Take $u(x)=|x|$ on $(-1,1)$. Integrating by parts on each half, where $u$ is smooth,

$$
\int_{-1}^1|x|\varphi'\,\dd x=\int_{-1}^0\varphi\,\dd x-\int_0^1\varphi\,\dd x ,
$$

because the boundary terms at zero vanish. So the weak derivative is $-1$ on the left and $+1$ on the right. For the step function equal to 0 on the left and 1 on the right, the same computation gives $-\varphi(0)$: the derivative is a [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md), not a function. A corner is allowed, a jump is not.

![Left: a tent function and its weak derivative, a bounded step. Right: a ramp of width 0.2 and one of width 0.05 approaching a jump; the integral of the squared slope is 5 and then 20, so it diverges in the limit.](../../../figures/functional-analysis/operators/corner-and-jump.svg)

## The spaces and their completeness

For an integer $k\ge0$ and $1\le p<\infty$, the space $W^{k,p}(\Omega)$ contains the functions in [$L^p(\Omega)$](../../real-analysis/measure-theory/lp-spaces.md) whose weak derivatives up to order $k$ are in $L^p(\Omega)$. For $k=1$ the norm is

$$
\|u\|_{W^{1,p}}^p=\|u\|_{L^p}^p+\sum_{i=1}^n\|\partial_iu\|_{L^p}^p .
$$

For $p=2$ one writes $H^k=W^{k,2}$; its norm comes from an inner product. The space $H^1_0(\Omega)$ is the closure of the test functions in $H^1(\Omega)$ and plays the role of functions that vanish on the boundary.

**Theorem.** $W^{1,p}(\Omega)$ is complete. In particular $H^1(\Omega)$ is a [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md).

*Proof.* If $(u_j)$ is Cauchy, then $u_j$ and $\partial_iu_j$ are Cauchy in $L^p$, which is complete; let $u$ and $g_i$ be the limits. For a test function $\varphi$, Hölder's inequality lets us pass to the limit in both sides of

$$
\int_\Omega u_j\,\partial_i\varphi\,\dd x=-\int_\Omega\partial_iu_j\,\varphi\,\dd x ,
$$

since $\varphi$ and $\partial_i\varphi$ are bounded with compact support. So $g_i$ is the weak derivative of $u$, and $u_j\to u$ in the norm of $W^{1,p}$. $\blacksquare$

On the whole space, the Fourier transform turns derivatives into multiplications. So $u\in H^k(\mathbb R^n)$ exactly when $(1+|\xi|^2)^{k/2}\,\hat u(\xi)$ is square-integrable, a condition that makes sense for real $k$ as well.

## One dimension: embedding and Poincaré

An embedding theorem converts integrability of derivatives into a better property of the function. On an interval the argument is short.

**Theorem.** Let $u\in H^1_0(0,1)$ be real-valued. Then $u$ has a continuous representative that vanishes at both ends, with

$$
|u(x)-u(y)|\le|x-y|^{1/2}\,\|u'\|_{L^2},\qquad \int_0^1u^2\,\dd x\le\frac12\int_0^1(u')^2\,\dd x .
$$

*Proof.* Let $u$ first be a test function. By the fundamental theorem of calculus and Cauchy-Schwarz, for $y<x$,

$$
|u(x)-u(y)|=\Big|\int_y^xu'\,\dd t\Big|\le|x-y|^{1/2}\Big(\int_0^1(u')^2\,\dd t\Big)^{1/2} .
$$

With $y=0$ this gives $u(x)^2\le x\int_0^1(u')^2\,\dd t$, and integrating over $x$ produces the factor $1/2$. For a general $u$, take test functions $u_j\to u$ in $H^1$. The first inequality applied to $u_j-u_k$ with $y=0$ shows that they converge uniformly, so the limit is continuous and zero at the ends, and both inequalities survive the limit. $\blacksquare$

The second is the **Poincaré inequality**: a function pinned at the boundary cannot be large unless its slope is. The constant $1/2$ is not the best one. Expanding in the functions $\sin n\pi x$, each derivative brings a factor $n\pi\ge\pi$, so the best constant is $1/\pi^2\approx0.1013$, reached by $\sin\pi x$.

**Worked check.** Let $u=x(1-x)$. Then $\int_0^1u^2\,\dd x=\tfrac13-\tfrac12+\tfrac15=\tfrac1{30}$ and $\int_0^1(1-2x)^2\,\dd x=\tfrac13$. The ratio is $1/10$, just below $1/\pi^2$, as it must be. The constant function 1 has zero slope and positive size, so the inequality fails without the boundary condition; on $H^1(0,1)$ one must first subtract the average.

The Hölder bound also gives compactness: by the [Arzelà-Ascoli theorem](../../real-analysis/metric-spaces/arzela-ascoli-theorem.md), a bounded sequence in $H^1_0(0,1)$ has a uniformly convergent subsequence.

## Several dimensions

Dimension competes with integrability. We state the general result without proof. Let $\Omega\subset\mathbb R^n$ be bounded with Lipschitz boundary.

- If $p<n$, then $W^{1,p}(\Omega)\subset L^q(\Omega)$ for $1\le q\le p^*$, where $1/p^*=1/p-1/n$. The inclusion is compact for $q<p^*$.
- If $p>n$, functions in $W^{1,p}(\Omega)$ have a Hölder continuous representative, with exponent $1-n/p$.

For $n=1$, $p=2$ the exponent is $1/2$, as proved above. For $n=3$, $p=2$ one finds $p^*=6$. The exponent $p^*$ can be recovered by scaling: replacing $u(x)$ by $u(x/s)$ multiplies the $L^q$ norm by $s^{n/q}$ and the $L^p$ norm of the gradient by $s^{n/p-1}$, and an inequality between the two on the whole space can hold for all $s$ only if the powers agree.

The case $p=n$ is delicate. In the unit disc of the plane let $u=\ln(1+\ln(1/r))$. With $L=\ln(1/r)$ the energy is

$$
\int|\nabla u|^2\,\dd x=2\pi\int_0^1\frac{\dd r}{r\,(1+\ln(1/r))^2}=2\pi\int_0^\infty\frac{\dd L}{(1+L)^2}=2\pi ,
$$

finite, although $u$ is unbounded at the origin. The function $u$ is also square-integrable, and this gradient is its weak gradient on the whole disc: integrating by parts outside a circle of radius $\varepsilon$ leaves a boundary term of size at most a constant times $\varepsilon\,u(\varepsilon)$, which tends to zero. So in two dimensions functions in $H^1$ need not be continuous.

## Common mistakes and where it leads

- **Confusing weak and pointwise derivatives.** The step function has zero derivative at almost every point, but it is not in $W^{1,p}(-1,1)$.
- **Reading boundary values directly.** Elements are classes of functions defined up to measure zero, and a boundary has measure zero; its values are defined through a limiting procedure, the trace.
- **Using a one-dimensional intuition.** Continuity of $H^1$ functions is lost from dimension two on.

On a bounded domain, where the Poincaré inequality also holds (we do not prove it in several dimensions), the energy of a gradient controls the full norm of $H^1_0$, which is what the Lax-Milgram lemma in the page on the [Riesz representation theorem](riesz-representation-theorem.md) requires. This leads to [weak solutions of partial differential equations](weak-solutions-of-pdes.md).
