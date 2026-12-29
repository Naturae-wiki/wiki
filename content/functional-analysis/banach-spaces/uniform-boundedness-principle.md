---
id: functional-analysis/banach-spaces/uniform-boundedness-principle
title: "Uniform boundedness principle"
summary: "A family of operators bounded at each point is bounded in norm, with Fourier series that diverge as an application."
prerequisites: [functional-analysis/banach-spaces/bounded-linear-maps, analysis/fourier-analysis-and-transforms/fourier-series]
tags: [functional-analysis, operators, fourier-series]
aliases: [Principio di uniforme limitatezza, Teorema di Banach-Steinhaus]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-approximate.tex: Dirichlet kernel and partial sums as an integral; ch-several-vars-ders.tex: operator norm. The principle itself is proved in the page"
  - title: "Uniform boundedness principle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Uniform_boundedness_principle"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: the theorem (X Banach, Y normed), the corollary on pointwise limits, and Fourier series diverging at a point. The proof there uses Baire."
---

Take many continuous linear maps and look at what they do to one vector at a time. Suppose that for each vector the results stay within some bound, which may be different for each vector. Then, if the space is complete, one bound serves for all the maps on the whole unit ball. Read backwards, the principle produces examples: if the norms of the maps are not bounded, there must be a single vector on which they blow up. This proves that some continuous function has a Fourier series that diverges at a point, without writing the function down.

## The statement

Let $X$ be a [Banach space](normed-and-banach-spaces.md), $Y$ a normed space, and $(T_i)_{i\in I}$ a family of [bounded linear maps](bounded-linear-maps.md) $X\to Y$, with any nonempty index set $I$.

**Theorem.** If $\sup_{i}\|T_ix\|<\infty$ for every $x\in X$, then $\sup_i\|T_i\|<\infty$.

The hypothesis is pointwise boundedness: a constant $M_x$ for each $x$. The conclusion is a constant $M$ with $\|T_ix\|\le M\|x\|$ for all $i$ and all $x$ together. Completeness is required of $X$ and not of $Y$.

In finite dimension the result is elementary. If $e_1,\dots,e_n$ is a basis, the bounds at these $n$ vectors already control every map of the family on the unit ball, because the coordinates of a unit vector are bounded. In infinite dimension there are infinitely many directions, the bounds $M_x$ could grow from one direction to the next, and something else is needed to prevent it. That something is completeness: it allows us to add up small pieces of infinitely many bad directions and obtain one bad vector that still belongs to the space.

## A proof by sliding along one vector

The plan is to assume that the norms are unbounded and to build a vector at which the family is unbounded. We move in smaller and smaller steps, and at each step we make one more operator large without spoiling the ones already treated.

**Lemma.** Let $T\colon X\to Y$ be bounded and linear, $x\in X$ and $r>0$. Then there is $z$ with $\|z\|\le r$ and $\|T(x+z)\|\ge\tfrac23r\|T\|$.

*Proof.* If $T=0$ take $z=0$. Otherwise choose $w$ with $\|w\|\le r$ and $\|Tw\|\ge\tfrac23r\|T\|$, which is possible by the definition of the operator norm. Since $2Tw=T(x+w)-T(x-w)$,

$$
2\|Tw\|\le\|T(x+w)\|+\|T(x-w)\| ,
$$

so at least one of the two terms on the right is not less than $\|Tw\|$. Take $z=w$ or $z=-w$ accordingly. $\square$

*Proof of the theorem.* Suppose $\sup_i\|T_i\|=\infty$. Choose maps $T_1,T_2,\dots$ in the family with $\|T_n\|\ge4^n$. Starting with $x_0=0$, use the lemma with $r=3^{-n}$ to choose $x_n$ with

$$
\|x_n-x_{n-1}\|\le3^{-n},\qquad \|T_nx_n\|\ge\tfrac23\,3^{-n}\|T_n\| .
$$

The sequence is Cauchy, and since $X$ is complete it has a limit $x$. The remaining distance is

$$
\|x-x_n\|\le\sum_{k=n+1}^{\infty}3^{-k}=\tfrac12\,3^{-n} .
$$

Therefore

$$
\|T_nx\|\ge\|T_nx_n\|-\|T_n\|\,\|x-x_n\|\ge\Bigl(\tfrac23-\tfrac12\Bigr)3^{-n}\|T_n\|\ge\tfrac16\Bigl(\tfrac43\Bigr)^n .
$$

The right side tends to infinity, so the family is not bounded at $x$. This contradicts the hypothesis. $\square$

Many books prove the theorem with Baire's theorem, the tool behind the [open mapping theorem](open-mapping-and-closed-graph-theorems.md). The proof above uses completeness directly.

## Limits of operators, and why completeness matters

**Corollary.** Let $X$ be a Banach space, $Y$ a normed space, and $T_n\colon X\to Y$ bounded linear maps such that $Tx=\lim T_nx$ exists for every $x$. Then $T$ is linear and bounded.

*Proof.* Linearity passes to the limit. A convergent sequence is bounded, so the theorem gives $M$ with $\|T_nx\|\le M\|x\|$ for all $n$. Let $n\to\infty$. $\square$

The corollary does not say that $\|T_n-T\|\to0$. On $\ell^2$ the functionals $T_nx=x_n$ converge to $0$ at each $x$, but each has norm $1$.

Now drop completeness. Let $c_{00}$ be the space of sequences with finitely many nonzero terms, with the maximum norm, and $T_nx=n\,x_n$. For a fixed $x$ the numbers $T_nx$ are zero from some point on, so the family is bounded at each $x$. But $\|T_n\|=n$. For $x=(5,2,7,0,0,\dots)$ the values are $5,4,21,0,0,\dots$, with bound $21$; no bound is common to all unit vectors.

## Fourier series that diverge at a point

Let $X$ be the space of continuous $2\pi$-periodic functions with the uniform norm, a Banach space. The value at $0$ of the $N$-th partial sum of the [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) of $f$ is

$$
S_Nf=\frac1{2\pi}\int_{-\pi}^{\pi}f(t)D_N(t)\,\dd t,\qquad
D_N(t)=\sum_{k=-N}^{N}e^{\uI kt}=\frac{\sin\bigl((N+\frac12)t\bigr)}{\sin(t/2)} .
$$

Each $S_N$ is a bounded functional, and its norm is the **Lebesgue constant**

$$
\|S_N\|=L_N=\frac1{2\pi}\int_{-\pi}^{\pi}|D_N(t)|\,\dd t .
$$

The inequality $\|S_N\|\le L_N$ follows by taking absolute values. For the converse, the function $\operatorname{sign}D_N$ would give $L_N$ exactly, but it jumps at the finitely many zeros of $D_N$. Replace each jump by a steep linear piece on an interval of width $\eta$: the result is continuous, has absolute value at most $1$, and changes the integral by an amount that tends to $0$ with $\eta$.

**The constants are unbounded.** Since $|\sin(t/2)|\le t/2$ on $[0,\pi]$ and $D_N$ is even, the substitution $s=(N+\frac12)t$ gives

$$
L_N\ge\frac2\pi\int_0^\pi\frac{|\sin((N+\frac12)t)|}{t}\,\dd t
=\frac2\pi\int_0^{(N+\frac12)\pi}\frac{|\sin s|}{s}\,\dd s
\ge\frac2\pi\sum_{k=1}^{N}\frac1{k\pi}\int_{(k-1)\pi}^{k\pi}|\sin s|\,\dd s
=\frac4{\pi^2}\sum_{k=1}^N\frac1k .
$$

The harmonic sums diverge, so $\sup_N\|S_N\|=\infty$. By the theorem the numbers $S_Nf$ cannot be bounded for every $f\in X$: there is a continuous periodic function whose Fourier series diverges at $0$.

![Lebesgue constants $L_N$ (dots, computed numerically) and the lower bound $\frac{4}{\pi^2}\sum_{k\le N}1/k$ (line). The bound grows like a logarithm.](../../../figures/functional-analysis/banach-spaces/lebesgue-constants.svg)

As a numerical check, $L_1\approx1.436$ against the bound $4/\pi^2\approx0.405$, and $L_{10}\approx2.223$ against $1.187$. The first value can be found by hand: $D_1(t)=1+2\cos t$ changes sign at $2\pi/3$, and integrating gives $L_1=\tfrac13+\tfrac{2\sqrt3}\pi$.

The growth of the bound is slow: at $N=30$ it is still only about $1.62$. There is no conflict with the usual convergence theorems: for a periodic function with a continuous derivative the series does converge, a standard result that we quote without proof. The argument says that continuity alone is not enough.

## Common mistakes

- Reading the conclusion as a statement about nonlinear functions. The functions $g_n(t)=\min(n,1/t)$ for $t>0$, $g_n(0)=0$, are bounded at each point of $[0,1]$, but not uniformly. Linearity is what the lemma uses.
- Claiming that the principle exhibits the divergent function. It proves that one exists.
- Concluding that $S_Nf$ tends to infinity in absolute value. Unbounded means that some subsequence does.

The principle is used to show that weakly convergent sequences are bounded, together with the [Hahn-Banach theorem](hahn-banach-theorem.md), and in the study of *semigroups of operators*.
