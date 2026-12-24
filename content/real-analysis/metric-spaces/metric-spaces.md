---
id: real-analysis/metric-spaces/metric-spaces
title: "Metric spaces"
summary: "Sets with a distance, their open and closed sets, convergence and continuous maps."
prerequisites: [calculus/limits-and-continuity/continuity]
tags: [metric-spaces, distance, open-sets, convergence]
aliases: [Spazi metrici, Spazio metrico, Distanza]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Chapter on metric spaces (ch-metric.tex): definition of a metric, open and closed sets, sequences, continuity and preimages of open sets"
---

The definitions of limit and of [continuity](../../calculus/limits-and-continuity/continuity.md) on the real line use the numbers themselves very little. What they use is how far apart two numbers are: "for every tolerance there is a point after which the terms stay within that tolerance". If we can say how far apart two objects are, we can repeat the same sentences for points of the plane, for sequences, for functions. A metric space is a set in which such a distance has been chosen, with just the few properties that the proofs about limits need. One proof then serves for numbers, vectors and functions at the same time.

## Definition and first examples

A **metric** (or distance) on a set $X$ is a function $d\colon X\times X\to\mathbb R$ such that, for all $x,y,z\in X$:

1. $d(x,y)\ge 0$, and $d(x,y)=0$ if and only if $x=y$;
2. $d(x,y)=d(y,x)$ (symmetry);
3. $d(x,z)\le d(x,y)+d(y,z)$ (triangle inequality).

The pair $(X,d)$ is a **metric space**. The third property says that a detour through $y$ is never shorter than the direct distance. It does most of the work in what follows.

**The line.** On $\mathbb R$ take $d(x,y)=|x-y|$.

**Three distances on $\mathbb R^n$.** For $x,y\in\mathbb R^n$ put

$$
d_1(x,y)=\sum_{i=1}^n|x_i-y_i|,\qquad d_2(x,y)=\Big(\sum_{i=1}^n|x_i-y_i|^2\Big)^{1/2},\qquad d_\infty(x,y)=\max_i|x_i-y_i|.
$$

For $d_1$ and $d_\infty$ the triangle inequality follows from the one for real numbers, applied to each coordinate. For $d_2$, set $a=x-y$, $b=y-z$ and write $|a|$ for the Euclidean length. The identity

$$
|a|^2|b|^2-(a\cdot b)^2=\sum_{i<j}(a_ib_j-a_jb_i)^2\ge 0
$$

gives $a\cdot b\le|a||b|$, so $|a+b|^2=|a|^2+2\,a\cdot b+|b|^2\le(|a|+|b|)^2$, which is the claim.

**Discrete metric.** On any set, let $d(x,y)=1$ if $x\ne y$ and $d(x,x)=0$. All distinct points are equally far apart; the triangle inequality holds because $d(x,z)=1$ means $x\ne z$, so $y$ differs from at least one of them and the right-hand side is at least $1$. This metric is a good test for statements that sound obvious in the plane.

**Functions.** On the set $C([0,1])$ of continuous real functions on $[0,1]$, two useful distances are

$$
d_\infty(f,g)=\max_{t\in[0,1]}|f(t)-g(t)|,\qquad d_1(f,g)=\int_0^1|f(t)-g(t)|\,\dd t .
$$

The first measures the worst gap between the graphs, the second the area between them. For $d_1$, the property $d_1(f,g)=0\Rightarrow f=g$ uses continuity: if $|f-g|$ is positive at a point, it stays above a positive constant on a small interval, and the integral is positive.

## Balls, open sets and closed sets

The **open ball** with centre $p\in X$ and radius $r>0$ is $B(p,r)=\{x\in X: d(x,p)<r\}$. Its shape depends on the metric, as the figure shows for the plane.

![Boundaries of the balls of radius 1 centred at the origin of the plane: a diamond for the sum distance $d_1$, a circle for the Euclidean distance $d_2$, a square for the maximum distance $d_\infty$. The balls are nested, because $d_\infty\le d_2\le d_1$.](../../../figures/real-analysis/metric-spaces/unit-balls-three-metrics.svg)

A set $U\subset X$ is **open** if each $p\in U$ is the centre of some ball $B(p,r)$, $r>0$, contained in $U$. A set $F$ is **closed** if its complement $X\setminus F$ is open.

An open ball is open. Let $q\in B(p,r)$ and $s=r-d(p,q)>0$. If $d(x,q)<s$, then $d(x,p)\le d(x,q)+d(q,p)<s+d(p,q)=r$, so $B(q,s)\subset B(p,r)$.

Any union of open sets is open, directly from the definition. A finite intersection $U_1\cap\dots\cap U_m$ is open too: at a point $p$ of it choose radii $r_1,\dots,r_m$ with $B(p,r_i)\subset U_i$ and use the smallest. For infinitely many sets there may be no smallest positive radius: in $\mathbb R$, the intersection of all intervals $(-1/n,1/n)$ is $\{0\}$, which is not open. The sets $\varnothing$ and $X$ are open as well. These properties, taken as axioms, define the [topological spaces](../../topology/general-topology/topological-spaces.md).

## Convergence

A sequence $(x_n)$ in $X$ **converges** to $p\in X$ if $d(x_n,p)\to0$ as a sequence of real numbers. The limit is unique: if $x_n\to p$ and $x_n\to q$, then $0\le d(p,q)\le d(p,x_n)+d(x_n,q)\to0$, so $p=q$.

**Closed sets and sequences.** *A set $F\subset X$ is closed if and only if every sequence of points of $F$ that converges in $X$ has its limit in $F$.*

Suppose $F$ is closed, $x_n\in F$, $x_n\to p$. If $p\notin F$, some ball $B(p,r)$ misses $F$; but $x_n\in B(p,r)$ for large $n$, a contradiction. Conversely, suppose $F$ is not closed. Then some $p\notin F$ has no ball inside $X\setminus F$, so for each $n\ge1$ there is $x_n\in F$ with $d(x_n,p)<1/n$. This sequence in $F$ converges to $p\notin F$.

## Continuous maps

Let $(X,d_X)$ and $(Y,d_Y)$ be metric spaces and $f\colon X\to Y$.

**Theorem.** *The following are equivalent.*

- *(a) For every $p\in X$ and $\varepsilon>0$ there is $\delta>0$ such that $d_X(x,p)<\delta$ implies $d_Y(f(x),f(p))<\varepsilon$.*
- *(b) Whenever $x_n\to p$ in $X$, $f(x_n)\to f(p)$ in $Y$.*
- *(c) For every open $V\subset Y$, the preimage $f^{-1}(V)$ is open in $X$.*

A map with these properties is **continuous**.

*Proof.* (a)⇒(b): given $\varepsilon$, take $\delta$ from (a). For large $n$, $d_X(x_n,p)<\delta$, so $d_Y(f(x_n),f(p))<\varepsilon$.

(b)⇒(c): suppose $V$ is open but $f^{-1}(V)$ is not. Its complement $F$ is then not closed, so by the previous result there are $x_n\in F$ with $x_n\to p\in f^{-1}(V)$. By (b), $f(x_n)\to f(p)\in V$, and since $V$ contains a ball around $f(p)$, $f(x_n)\in V$ for large $n$. This contradicts $x_n\in F$.

(c)⇒(a): the ball $V=B(f(p),\varepsilon)$ is open, so $f^{-1}(V)$ is open and contains $p$. Hence it contains some $B(p,\delta)$, which is the statement (a). $\square$

## Worked example: one sequence, two distances

In the plane, let $p=(1,2)$ and $q=(4,6)$. The coordinate differences are $3$ and $4$, so $d_1=7$, $d_2=5$, $d_\infty=4$. The numbers differ, but in $\mathbb R^n$

$$
d_\infty\le d_2\le d_1\le n\,d_\infty ,
$$

and here $4\le5\le7\le8$. So a sequence that converges for one of the three distances converges for the others, and the open sets are the same.

For functions this breaks down. In $C([0,1])$ take $f_n(t)=t^n$ and let $0$ be the zero function. Then

$$
d_1(f_n,0)=\int_0^1t^n\,\dd t=\frac1{n+1}\to0,\qquad d_\infty(f_n,0)=\max_{[0,1]}t^n=1\ \text{ for every } n.
$$

With $n=9$ the area is $0.1$ and the largest gap is still $1$. The sequence tends to zero for one distance and not for the other. As a consequence the map $f\mapsto f(1)$ is continuous for $d_\infty$, since $|f(1)-g(1)|\le d_\infty(f,g)$, but not for $d_1$: $f_n\to0$ while $f_n(1)=1$.

## Common mistakes and where this leads

- **Thinking that "open" and "closed" are opposites.** In $\mathbb R$ the interval $[0,1)$ is neither. With the discrete metric every set is both, because $B(p,1)=\{p\}$.
- **Forgetting the ambient space.** The set $(0,1]$ is not closed in $\mathbb R$, but it is closed in the metric space $(0,\infty)$.
- **Speaking of convergence without naming the distance**, when the space is made of functions.
- **Using images instead of preimages.** A continuous map need not send open sets to open sets: $x\mapsto x^2$ sends $(-1,1)$ to $[0,1)$.

The next step is to ask which spaces contain the limits that their sequences seem to approach: these are the [complete metric spaces](complete-metric-spaces.md). A stronger property, the existence of convergent subsequences, gives the [compact metric spaces](compact-metric-spaces.md). Convergence for the distance $d_\infty$ on functions is [uniform convergence](uniform-convergence.md).
