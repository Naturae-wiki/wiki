---
id: real-analysis/metric-spaces/complete-metric-spaces
title: "Complete metric spaces"
summary: "Spaces in which every Cauchy sequence converges, completion, and Baire's category theorem."
prerequisites: [real-analysis/metric-spaces/metric-spaces]
tags: [metric-spaces, completeness, cauchy-sequences, baire-theorem]
aliases: [Spazi metrici completi, Completamento di uno spazio metrico, Teorema di Baire]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-metric.tex, section Completeness and compactness: Cauchy sequences, completeness of Euclidean space and of C([a,b]), closed subspaces"
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/topology/metric-prop.tex: existence of the completion and its construction by Cauchy sequences"
  - title: "Baire category theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Baire_category_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement for complete metric spaces, proof by nested balls, uncountability of complete spaces without isolated points"
---

The decimals $1,\ 1.4,\ 1.41,\ 1.414,\dots$ get closer and closer to one another, and each is a rational number. Yet no rational number is their limit, because the candidate, the square root of two, is not rational. The sequence does everything a convergent sequence should do, and the space fails to supply the point. A complete space is one without such holes: whenever the terms of a sequence crowd together, there is a point of the space that they approach. This lets us prove that something exists by building approximations, without knowing the limit in advance.

## Cauchy sequences and completeness

Let $(X,d)$ be a [metric space](metric-spaces.md). A sequence $(x_n)$ in $X$ is a **Cauchy sequence** if for every $\varepsilon>0$ there is $N$ such that $d(x_n,x_m)<\varepsilon$ for all $n,m\ge N$. The space is **complete** if every Cauchy sequence in $X$ converges to a point of $X$.

Two facts hold in any metric space.

- *A convergent sequence is Cauchy.* If $x_n\to p$ and $d(x_n,p)<\varepsilon/2$ for $n\ge N$, then $d(x_n,x_m)\le d(x_n,p)+d(p,x_m)<\varepsilon$ for $n,m\ge N$.
- *A Cauchy sequence with a subsequence converging to $p$ converges to $p$.* Choose $N$ for $\varepsilon/2$ in the Cauchy condition, and an index $m\ge N$ of the subsequence with $d(x_m,p)<\varepsilon/2$. Then $d(x_n,p)\le d(x_n,x_m)+d(x_m,p)<\varepsilon$ for $n\ge N$.

The completeness of $\mathbb R$ is a basic property of the [real numbers](../../calculus/functions-and-numbers/real-numbers.md), and we take it as known. It gives the completeness of $\mathbb R^k$ with the Euclidean distance: each coordinate of a Cauchy sequence is Cauchy, because $|x_{n,i}-x_{m,i}|\le d(x_n,x_m)$, so it has a limit $y_i$, and $d(x_n,y)^2=\sum_i|x_{n,i}-y_i|^2\to0$.

**Closed subspaces.** *Let $X$ be complete and $F\subset X$. Then $F$, with the same distance, is complete if and only if it is closed in $X$.* If $F$ is closed, a Cauchy sequence in $F$ has a limit in $X$, which lies in $F$ since $F$ is closed. If $F$ is complete and $x_n\in F$ converges to $p\in X$, then $(x_n)$ is Cauchy, so it has a limit in $F$; by uniqueness of limits this is $p$.

## Spaces of functions

Let $S$ be a nonempty set and let $B(S)$ be the set of bounded functions $f\colon S\to\mathbb R$, with $d_\infty(f,g)=\sup_{s\in S}|f(s)-g(s)|$.

**Theorem.** *$B(S)$ is complete. So is $C([a,b])$, the space of continuous real functions on $[a,b]$, with the distance $d_\infty$.*

*Proof.* Let $(f_n)$ be Cauchy in $B(S)$. For each $s$, $|f_n(s)-f_m(s)|\le d_\infty(f_n,f_m)$, so $(f_n(s))$ is a Cauchy sequence of real numbers; call its limit $f(s)$. Given $\varepsilon>0$ take $N$ with $|f_n(s)-f_m(s)|<\varepsilon$ for all $n,m\ge N$ and all $s$. Let $m\to\infty$ with $n$ and $s$ fixed:

$$
|f_n(s)-f(s)|\le\varepsilon\qquad\text{for all } n\ge N,\ s\in S .
$$

Hence $f$ is bounded, by $\sup|f_N|+\varepsilon$, and $d_\infty(f_n,f)\le\varepsilon$ for $n\ge N$. So $f_n\to f$.

For $C([a,b])\subset B([a,b])$ it is enough to show that the subset is closed. Let $f_n$ be continuous, $d_\infty(f_n,f)\to0$, and $p\in[a,b]$. Choose $n$ with $d_\infty(f_n,f)<\varepsilon/3$ and then $\delta$ with $|f_n(t)-f_n(p)|<\varepsilon/3$ for $|t-p|<\delta$. For those $t$,

$$
|f(t)-f(p)|\le|f(t)-f_n(t)|+|f_n(t)-f_n(p)|+|f_n(p)-f(p)|<\varepsilon .
$$

So $f$ is continuous. $\square$

## Worked example: the same functions, another distance

Change the distance on $C([0,1])$ to $d_1(f,g)=\int_0^1|f-g|\,\dd t$ and the space is no longer complete. For $n\ge2$ let $f_n(t)$ be $0$ for $t\le\frac12$, $n(t-\frac12)$ for $\frac12\le t\le\frac12+\frac1n$, and $1$ afterwards.

![The ramps $f_2,f_4,f_8,f_{16}$. The area between two of them becomes small, but the graphs become steeper and steeper at $t=1/2$ and approach a function with a jump.](../../../figures/real-analysis/metric-spaces/ramps-cauchy-in-the-area-distance.svg)

The area under $f_n$ is $\frac12-\frac1{2n}$, and $f_n\le f_m$ for $n<m$. Therefore

$$
d_1(f_n,f_m)=\frac1{2n}-\frac1{2m}<\frac1{2n},
$$

and the sequence is Cauchy. For instance $d_1(f_4,f_8)=\frac18-\frac1{16}=\frac1{16}$.

Suppose $f_n\to g$ for $d_1$ with $g$ continuous. On $[0,\frac12]$ every $f_n$ is $0$, so $\int_0^{1/2}|g|\,\dd t\le d_1(f_n,g)\to0$ and $g=0$ there. For any $\eta\in(0,\frac12)$, $f_n=1$ on $[\frac12+\eta,1]$ as soon as $1/n<\eta$, so in the same way $g=1$ on that interval. As $\eta$ is arbitrary, $g=1$ on $(\frac12,1]$ while $g(\frac12)=0$: $g$ is not continuous, a contradiction.

There is no conflict with the theorem. For $d_\infty$ the sequence is not Cauchy: at $t=\frac12+\frac1{2n}$ we have $f_{2n}(t)-f_n(t)=1-\frac12=\frac12$ for every $n$.

## Completion

**Theorem.** *Every nonempty metric space $(X,d)$ is isometric to a dense subset of a complete metric space, its **completion**.*

*Dense* means that every nonempty open set contains a point of the subset; *isometric* means in bijection with distances preserved.

*Proof.* Fix $a\in X$, and to each $x\in X$ associate the function $\varphi_x(z)=d(x,z)-d(a,z)$ on $X$. By the triangle inequality $|\varphi_x(z)|\le d(x,a)$, so $\varphi_x\in B(X)$. Moreover

$$
|\varphi_x(z)-\varphi_y(z)|=|d(x,z)-d(y,z)|\le d(x,y),
$$

with equality at $z=y$. So $d_\infty(\varphi_x,\varphi_y)=d(x,y)$, and $x\mapsto\varphi_x$ is an isometry onto its image. Let $\widehat X$ be the closure of the image, that is, the set of all limits in $B(X)$ of sequences of functions $\varphi_x$. It is closed in the complete space $B(X)$, hence complete, and the image is dense in it. $\square$

The completion is unique up to isometry. If $X$ sits densely in two complete spaces $Y$ and $Z$, send $y=\lim x_n$ (limit in $Y$, $x_n\in X$) to the limit of $(x_n)$ in $Z$. This limit exists because $(x_n)$ is Cauchy. The map preserves distances, since both distances are limits of $d(x_n,x_n')$, so in particular it does not depend on the sequence chosen; exchanging $Y$ and $Z$ gives its inverse. The completion of $\mathbb Q$ is $\mathbb R$. The completion of $C([0,1])$ for $d_1$ leads to the [Lebesgue integral](../measure-theory/lebesgue-integral.md).

## Baire's category theorem

**Theorem (Baire).** *Let $X$ be a complete metric space and $U_1,U_2,\dots$ open dense subsets. Then $\bigcap_nU_n$ is dense in $X$.*

*Proof.* Let $W$ be a nonempty open set; we look for a point of $W$ in every $U_n$. Since $U_1$ is dense and open, $W\cap U_1$ is open and nonempty, so it contains a closed ball $\overline B(x_1,r_1)=\{x:d(x,x_1)\le r_1\}$ with $0<r_1<1$. Given $x_n,r_n$, the open set $B(x_n,r_n)\cap U_{n+1}$ is nonempty, and we choose in it a closed ball $\overline B(x_{n+1},r_{n+1})$ with $0<r_{n+1}<\frac1{n+1}$. For $m,k\ge n$ both $x_m$ and $x_k$ lie in $\overline B(x_n,r_n)$, so $d(x_m,x_k)\le 2r_n<2/n$: the centres form a Cauchy sequence. Let $x$ be its limit. Each closed ball is a closed set containing all later centres, so $x\in\overline B(x_n,r_n)$ for every $n$. Hence $x\in W$ and $x\in U_n$ for every $n$. $\square$

**Consequence.** *A nonempty complete metric space without isolated points is uncountable.* If $X=\{x_1,x_2,\dots\}$, each $U_n=X\setminus\{x_n\}$ would be open, and dense because $\{x_n\}$ is not open. Their intersection would be dense, but it is empty.

Completeness is needed: $\mathbb Q$ is countable and has no isolated points, and there the sets $\mathbb Q\setminus\{q\}$ are open and dense with empty intersection.

## Common mistakes and where this leads

- **Testing consecutive terms only.** The condition $d(x_{n+1},x_n)\to0$ does not make a sequence Cauchy: for $x_n=\sqrt n$ in $\mathbb R$ the gaps tend to $0$ and the sequence diverges.
- **Confusing complete with closed.** Closed refers to a larger space; every space is closed in itself, $\mathbb Q$ included.
- **Thinking that the open sets decide completeness.** On $\mathbb R$ the distance $|\arctan x-\arctan y|$ has the same open sets as the usual one, but $x_n=n$ becomes a Cauchy sequence without a limit.

Completeness is the hypothesis behind the [contraction mapping theorem](contraction-mapping-theorem.md), and one half of the description of [compact metric spaces](compact-metric-spaces.md). A complete space whose distance comes from a scalar product is a [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md).
