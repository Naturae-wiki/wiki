---
id: functional-analysis/banach-spaces/dual-spaces-and-weak-convergence
title: "Dual spaces and weak convergence"
summary: "Continuous functionals, reflexive spaces, weak topologies and the compactness recovered with them."
prerequisites: [functional-analysis/banach-spaces/hahn-banach-theorem, algebra/linear-algebra/dual-spaces, topology/general-topology/compactness]
tags: [functional-analysis, duality, compactness]
aliases: [Spazio duale topologico, Convergenza debole, Teorema di Banach-Alaoglu]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: 'Background only, ch-several-vars-ders.tex: definition of the operator norm and the inequality |Ax| <= |A||x|. Weak convergence and Banach-Alaoglu are not covered.'
  - title: "Banach–Alaoglu theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Banach%E2%80%93Alaoglu_theorem"
    license: "CC-BY-SA-4.0"
    note: "Banach-Alaoglu for normed spaces, sequential version for separable ones, weakly convergent subsequences in reflexive spaces. Read as text without formulas."
  - title: "Weak convergence (Hilbert space)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Weak_convergence_(Hilbert_space)"
    license: "CC-BY-SA-4.0"
    note: "Hilbert case only: weak limits are bounded, norm at most the liminf, orthonormal sequences tend weakly to zero. Read as text without formulas."
---

In a finite-dimensional space a bounded sequence always has a convergent subsequence. In infinite dimensions this fails: the vectors can keep turning into new directions and never settle down. The remedy is to look at a vector through measurements. A continuous linear functional is a device that reads one number off a vector, and a sequence converges *weakly* when every such reading converges. Weak convergence asks for less than convergence in norm, and so more sequences have it; in many spaces enough do that bounded sequences again have convergent subsequences.

## The dual of a normed space

Let $X$ be a normed space over $\mathbb{K}=\mathbb{R}$ or $\mathbb{C}$. Its **dual** $X^*$ is the space of continuous linear maps $f:X\to\mathbb{K}$, with the norm
$$
\|f\|=\sup_{\|x\|\le 1}|f(x)| .
$$
It is complete even when $X$ is not. The [algebraic dual](../../algebra/linear-algebra/dual-spaces.md) contains all linear functionals; in infinite dimensions it is strictly larger, because some functionals are discontinuous.

The [Hahn-Banach theorem](hahn-banach-theorem.md) guarantees that $X^*$ is rich: for each $x\neq 0$ there is $f\in X^*$ with $\|f\|=1$ and $f(x)=\|x\|$. In particular, functionals separate points.

**Example: the dual of $\ell^p$.** Let $1<p<\infty$ and $1/p+1/q=1$. Each $y\in\ell^q$ defines $f_y(x)=\sum_k x_ky_k$, and Hölder's inequality gives $\|f_y\|\le\|y\|_q$. Conversely, let $f\in(\ell^p)^*$ and put $y_k=f(e_k)$, where $e_k$ is the $k$-th unit sequence. For a fixed $N$ choose $x_k=|y_k|^{q-2}\overline{y_k}$ for $k\le N$ with $y_k\ne 0$, and $x_k=0$ otherwise. Since $(q-1)p=q$,
$$
\sum_{k\le N}|y_k|^q=f(x)\le\|f\|\Big(\sum_{k\le N}|y_k|^{q}\Big)^{1/p},
\qquad\text{so}\qquad \Big(\sum_{k\le N}|y_k|^q\Big)^{1/q}\le\|f\| .
$$
Letting $N\to\infty$ shows that $y\in\ell^q$ and $\|y\|_q\le\|f\|$. The functionals $f$ and $f_y$ agree on finite sequences, which are dense in $\ell^p$, so $f=f_y$. Hence $(\ell^p)^*=\ell^q$ isometrically. The same reasoning, with small changes, gives $(\ell^1)^*=\ell^\infty$. It breaks down for $p=\infty$, where finite sequences are not dense.

## Weak convergence

A sequence $(x_n)$ in $X$ **converges weakly** to $x$, written $x_n\rightharpoonup x$, if $f(x_n)\to f(x)$ for every $f\in X^*$. Convergence in norm implies weak convergence, since $|f(x_n)-f(x)|\le\|f\|\,\|x_n-x\|$.

**Proposition.** Let $x_n\rightharpoonup x$. Then

1. the weak limit is unique;
2. $\|x\|\le\liminf_n\|x_n\|$;
3. $(x_n)$ is bounded in norm.

*Proof.* If also $x_n\rightharpoonup x'$, then $f(x-x')=0$ for all $f\in X^*$, so $x=x'$ because functionals separate points. For the second claim take $f$ with $\|f\|=1$ and $f(x)=\|x\|$ (if $x=0$ there is nothing to prove). Then $\|x\|=\lim|f(x_n)|\le\liminf\|x_n\|$. For the third, view each $x_n$ as the functional $f\mapsto f(x_n)$ on the Banach space $X^*$. For each $f$ these numbers converge, so they are bounded, and the [uniform boundedness principle](uniform-boundedness-principle.md) bounds the norms of these functionals. By Hahn-Banach the norm of the functional $f\mapsto f(x_n)$ is exactly $\|x_n\|$. $\blacksquare$

## A worked example: mass that escapes

In $\ell^2$ take $x_n=a+e_n$ with $a=(3,4,0,0,\dots)$. A functional is given by some $y\in\ell^2$, and $f_y(x_n)-f_y(a)=y_n\to 0$, because the terms of a convergent series tend to zero. So $x_n\rightharpoonup a$. For $n\ge3$ the norms are $\|x_n\|=\sqrt{9+16+1}=\sqrt{26}\approx5.099$, while $\|a\|=5$: the inequality in the proposition is strict. No subsequence converges in norm, since $\|x_n-x_m\|=\sqrt2$ for $n\ne m$.

![Readings of the vectors $e_n$ by the functional with coefficients $y_k=1/k$ (dots) tend to zero, while the norm of $e_n$ (squares) stays equal to one.](../../../figures/functional-analysis/banach-spaces/weak-convergence-readings.svg)

The lost length is the whole difference between the two kinds of convergence in a Hilbert space: *if $x_n\rightharpoonup x$ and $\|x_n\|\to\|x\|$, then $x_n\to x$ in norm*. Indeed
$$
\|x_n-x\|^2=\|x_n\|^2-2\,\mathrm{Re}\,\langle x_n,x\rangle+\|x\|^2\;\longrightarrow\;\|x\|^2-2\|x\|^2+\|x\|^2=0 .
$$

## Compactness recovered

On the dual $X^*$ there is a notion that asks for no more, and in general for less: $f_n\to f$ **weakly-star** if $f_n(x)\to f(x)$ for every $x\in X$. The corresponding topology is the coarsest one making all evaluations $f\mapsto f(x)$ continuous.

**Theorem (Banach-Alaoglu).** For every normed space $X$ the closed unit ball of $X^*$ is [compact](../../topology/general-topology/compactness.md) in the weak-star topology.

We prove the sequential version for separable $X$; the general case uses Tychonoff's theorem on products of compact spaces and is not proved here.

*Proof for separable $X$.* Let $\|f_n\|\le1$ and let $\{d_1,d_2,\dots\}$ be dense in $X$. The numbers $f_n(d_1)$ are bounded by $\|d_1\|$, so along a subsequence they converge. From it extract a further subsequence along which $f_n(d_2)$ converges, and so on. The diagonal sequence, call it $(g_n)$, converges at every $d_j$. Now take any $x\in X$ and $\varepsilon>0$, and choose $d_j$ with $\|x-d_j\|<\varepsilon$. Then
$$
|g_n(x)-g_m(x)|\le|g_n(x-d_j)|+|g_n(d_j)-g_m(d_j)|+|g_m(d_j-x)|\le 2\varepsilon+|g_n(d_j)-g_m(d_j)| ,
$$
which is below $3\varepsilon$ for $n,m$ large. So $g_n(x)$ is a Cauchy sequence of numbers; call its limit $g(x)$. Limits preserve linearity and the bound $|g(x)|\le\|x\|$, so $g$ lies in the unit ball. $\blacksquare$

## Reflexive spaces

Every $x\in X$ acts on $X^*$ by $f\mapsto f(x)$, which embeds $X$ isometrically into the bidual $X^{**}$. The space is **reflexive** if this embedding is onto. Then weak and weak-star convergence on $X=(X^*)^*$ coincide, and bounded sequences have weakly convergent subsequences. For a sequence in $X$ this follows from the theorem above, applied to the closed span $Y$ of the sequence: $Y$ is separable and reflexive, and so $Y^*$ is separable. We quote these last two facts (closed subspaces of reflexive spaces are reflexive; a space with separable dual is separable, used here for $Y^{**}=Y$) without proof. By the example above, $\ell^p$ is reflexive for $1<p<\infty$; Hilbert spaces are reflexive by the [Riesz representation theorem](../operators/riesz-representation-theorem.md).

Reflexivity cannot be dropped. In $\ell^1$ the sequence $(e_n)$ is bounded, yet none of its subsequences converges weakly. Given a subsequence $(e_{n_j})$, let $y\in\ell^\infty$ have $y_{n_j}=(-1)^j$ and zeros elsewhere. The readings $f_y(e_{n_j})=(-1)^j$ oscillate forever.

This is the pattern to remember: in an infinite-dimensional space the closed unit ball is not compact for the norm, but in a reflexive space it is weakly sequentially compact. The price is that norms may drop in the limit, as the worked example showed, so an argument based on weak limits has to control that loss separately.

## Common mistakes

- Reading weak convergence as "convergence of coordinates". In $\ell^2$ the sequence $n\,e_n$ tends to zero in each coordinate, but it is unbounded, so it does not converge weakly. For bounded sequences in $\ell^2$ the two notions do agree.
- Applying nonlinear maps to weak limits. We have $e_n\rightharpoonup0$ in $\ell^2$, but $\|e_n\|^2=1$ does not tend to $0$.
- Mixing up weak and weak-star convergence on a dual space. The first tests with all of $X^{**}$, the second with $X$ alone; they may differ when $X$ is not reflexive.

## Where it leads

Weak compactness is the engine of existence proofs in the calculus of variations: in a reflexive space, if the functional is large on vectors of large norm, a minimizing sequence is bounded and a subsequence converges weakly; if the functional is also lower semicontinuous for weak convergence, as the norm is by point 2 above, the limit is a minimizer. [Compact operators](../operators/compact-operators.md) turn weak convergence into norm convergence. The weak-star topology also gives a compact space of characters to every commutative [Banach algebra](../operators/banach-algebras.md) with a unit.
