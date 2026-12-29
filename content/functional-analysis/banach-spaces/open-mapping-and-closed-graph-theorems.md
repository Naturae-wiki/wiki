---
id: functional-analysis/banach-spaces/open-mapping-and-closed-graph-theorems
title: "Open mapping and closed graph theorems"
summary: "Consequences of completeness: surjective bounded maps are open, and a closed graph forces continuity."
prerequisites: [functional-analysis/banach-spaces/bounded-linear-maps]
tags: [functional-analysis, operators, completeness]
aliases: [Teorema dell'applicazione aperta, Teorema del grafico chiuso]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Supports only the background: completeness (metric spaces chapter), operator norm and the unbounded derivative (ch-several-vars-ders.tex); the theorems are proved in the page"
  - title: "Open mapping theorem (functional analysis)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Open_mapping_theorem_(functional_analysis)"
    license: "CC-BY-SA-4.0"
    note: "Open mapping, bounded inverse and closed graph theorems for Banach spaces, and the need for completeness, with the counterexample on finitely supported sequences."
---

If a linear equation can be solved for every right-hand side, can it be solved with control, so that a small right-hand side has a small solution? In finite dimension yes, because every linear map there is continuous. In infinite dimension the answer is still yes, provided the map is continuous and both spaces are complete. That is the open mapping theorem. From it follows a practical test for continuity, the closed graph theorem: to prove that a map is continuous it is enough to check that two limits, when both exist, are compatible.

## Statements

Let $X$ and $Y$ be [Banach spaces](normed-and-banach-spaces.md) and write $B_X(r)$ for the open ball of radius $r$ about $0$. A map is **open** if it sends open sets to open sets.

**Open mapping theorem.** If $T\colon X\to Y$ is a [bounded linear map](bounded-linear-maps.md) and is surjective, then $T$ is open.

**Quantitative form.** Under the same hypotheses there is a constant $K$ such that for every $y\in Y$ the equation $Tx=y$ has a solution with $\|x\|\le K\|y\|$.

**Bounded inverse theorem.** If $T$ is also injective, then $T^{-1}$ is bounded.

**Closed graph theorem.** Let $T\colon X\to Y$ be linear and defined on all of $X$. If its graph $\{(x,Tx):x\in X\}$ is closed in $X\times Y$, then $T$ is bounded.

The graph is closed when the following holds: if $x_n\to x$ and $Tx_n\to y$, then $y=Tx$. To prove continuity directly one must also show that $Tx_n$ converges; here its convergence may be assumed.

## The tool: Baire's theorem

The proof uses the Baire category theorem: if a nonempty [complete metric space](../../real-analysis/metric-spaces/complete-metric-spaces.md) is a countable union of closed sets, at least one of them contains a ball.

*Proof.* Suppose the closed sets $F_1,F_2,\dots$ contain no ball. The complement of $F_1$ is open and not empty, so it contains a closed ball of radius $r_1\le1$. The interior of this ball is not contained in $F_2$, and the complement of $F_2$ is open, so there is a closed ball inside the first, of radius $r_2\le\tfrac12$, disjoint from $F_2$. Continue, with $r_n\le1/n$. The centres form a Cauchy sequence, because all centres from the $n$-th on lie in the $n$-th ball. Their limit lies in every ball, since the balls are closed, hence in no $F_n$. So the $F_n$ do not cover the space. $\square$

## Proof of the open mapping theorem

**Step 1: the closure of an image contains a ball.** Since $T$ is surjective, $Y=\bigcup_n\overline{T(B_X(n))}$. By Baire one of these sets contains a ball, and after scaling $\overline{T(B_X(1))}$ contains some ball $y_0+B_Y(2\delta)$. This closure is convex and symmetric about $0$, so it also contains $-y_0+B_Y(2\delta)$. For $\|y\|<2\delta$ we can write

$$
y=\tfrac12(y_0+y)+\tfrac12(-y_0+y) ,
$$

so $y\in\overline{T(B_X(1))}$. In particular $B_Y(\delta)\subseteq\overline{T(B_X(1))}$, and by scaling $B_Y(\delta r)\subseteq\overline{T(B_X(r))}$ for every $r>0$.

**Step 2: remove the closure.** Let $\|y\|<\delta$. By step 1 there is $x_1$ with $\|x_1\|<1$ and $\|y-Tx_1\|<\delta/2$. The error lies in $B_Y(\delta/2)$, so there is $x_2$ with $\|x_2\|<\tfrac12$ and $\|y-Tx_1-Tx_2\|<\delta/4$. In general we get $\|x_k\|<2^{1-k}$ and

$$
\Bigl\|y-T(x_1+\dots+x_n)\Bigr\|<\frac{\delta}{2^n} .
$$

The series $\sum x_k$ converges absolutely, and $X$ is complete, so it has a sum $x$ with $\|x\|<2$. By continuity $Tx=y$. Hence $B_Y(\delta)\subseteq T(B_X(2))$.

**Step 3: conclusion.** Let $U\subseteq X$ be open and $x\in U$, with $x+B_X(2\varepsilon)\subseteq U$. Then $T(U)\supseteq Tx+T(B_X(2\varepsilon))\supseteq Tx+B_Y(\delta\varepsilon)$, so $T(U)$ is open. $\square$

For the quantitative form, given $y\ne0$, solve $Tx'=\delta y/(2\|y\|)$ with $\|x'\|<2$ and rescale: $x=2\|y\|x'/\delta$ satisfies $Tx=y$ and $\|x\|\le(4/\delta)\|y\|$. When $T$ is injective this $x$ is $T^{-1}y$, so $\|T^{-1}\|\le4/\delta$.

## Proof of the closed graph theorem

Give $X\times Y$ the norm $\|(x,y)\|=\|x\|+\|y\|$; it is a Banach space. The graph $G$ is a closed subspace, so it is a Banach space as well. The projection $P\colon G\to X$, $P(x,Tx)=x$, is linear and bijective, and it is bounded, with $\|P\|\le1$. By the bounded inverse theorem there is $K$ with

$$
\|x\|+\|Tx\|\le K\|x\|\qquad\text{for all }x\in X ,
$$

and so $\|Tx\|\le K\|x\|$. $\square$

## Examples with numbers

**Control in a surjective map.** Let $T\colon\mathbb R^2\to\mathbb R$, $T(x_1,x_2)=3x_1+4x_2$, with Euclidean norms. Every $y$ has infinitely many solutions; the shortest is $x=\tfrac{y}{25}(3,4)$, with length $|y|/5$. The best constant is $K=\tfrac15$. For $y=10$ the solution $(1.2,1.6)$ has length $2$.

**Completeness cannot be dropped.** Let $c_{00}$ be the space of sequences with finitely many nonzero terms, with the maximum norm, and $T(x_k)=(x_k/k)$. This map is linear and bijective, and $\|T\|=1$. Its inverse multiplies the $k$-th term by $k$, so $\|T^{-1}e_k\|=k$, and the inverse is unbounded. There is no contradiction: $c_{00}$ is not complete. For instance $(1,\tfrac12,\dots,\tfrac1n,0,\dots)$ is a Cauchy sequence whose limit would need infinitely many nonzero terms. The figure shows the image of the unit ball getting thinner along successive axes, so that it contains no ball.

![Half-width of $T(B)$ along the axis $e_k$, where $B$ is the unit ball of $c_{00}$ and $T$ divides the term $k$ by $k$. The widths $1/k$ go below every radius $\delta$ (dashed, $\delta=0.15$).](../../../figures/functional-analysis/banach-spaces/no-ball-in-image.svg)

**A closed graph without continuity.** Differentiation $D$ from $C^1[0,1]$ to $C[0,1]$, both with the uniform norm, has a closed graph: if $f_n\to f$ and $f_n'\to g$ uniformly, then passing to the limit in $f_n(t)=f_n(0)+\int_0^tf_n'(s)\,\dd s$ gives $f(t)=f(0)+\int_0^tg(s)\,\dd s$, so $f'=g$. Yet $D$ is unbounded, as $\sin(nt)$ shows. The hypothesis that fails is completeness of the domain: $C^1[0,1]$ is not complete for the uniform norm.

## Two norms on one space

Suppose $X$ is a Banach space for each of two norms, and $\|x\|\le C\|x\|'$ for all $x$. The identity from $(X,\|\cdot\|')$ to $(X,\|\cdot\|)$ is bounded and bijective, so its inverse is bounded: $\|x\|'\le K\|x\|$. One inequality gives the other. As a check, on $C[0,1]$ we have $\int_0^1|f|\,\dd t\le\|f\|_\infty$, but the reverse estimate fails for $t^n$; it follows that $C[0,1]$ is not complete for the integral norm.

## Common mistakes

- Confusing open with closed maps. The projection of the plane on the first axis is open and surjective, but it sends the closed hyperbola $xy=1$ to the set $x\ne0$, which is not closed.
- Using the closed graph theorem for a map defined on a dense subspace alone. The domain must itself be complete.
- Forgetting surjectivity. The inclusion of the line $\mathbb R$ in $\mathbb R^2$ is bounded and not open.

Baire's theorem also gives the [uniform boundedness principle](uniform-boundedness-principle.md). Maps with a closed graph on a smaller domain are the main objects in the theory of [unbounded operators](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md).
