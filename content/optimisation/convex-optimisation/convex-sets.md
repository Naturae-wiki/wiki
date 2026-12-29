---
id: optimisation/convex-optimisation/convex-sets
title: "Convex sets"
summary: "Sets that contain the segment between any two of their points, separating hyperplanes, hulls and extreme points."
prerequisites: [geometry/vector-algebra/dot-product, algebra/linear-algebra/bases-and-dimension]
tags: [convexity, optimisation, geometry]
aliases: [insiemi convessi, iperpiano separatore, punti estremi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "File ch-several-vars-ders.tex, subsection Convexity: definition, balls and subspaces, intersections, convex hull as the smallest convex set."
  - title: "Hyperplane separation theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hyperplane_separation_theorem"
    license: "CC-BY-SA-4.0"
    note: "Separation of disjoint convex sets, strict case with one set compact, supporting hyperplane, counterexample without compactness."
---

A disc has no dents: walk in a straight line from one of its points to another and you never leave it. A crescent moon fails the test, because the straight path between its two tips runs outside. Sets that pass the test are called convex. The condition is simple, yet it has a strong consequence for optimisation: a point outside a closed convex set can always be cut off from it by a flat wall. Much of the theory of optimal solutions rests on that wall.

## Definition and first examples

A set $C\subset\mathbb{R}^n$ is **convex** if for all $x,y\in C$ and all $t\in[0,1]$

$$
(1-t)x+ty\in C .
$$

As $t$ runs from $0$ to $1$ this point describes the segment from $x$ to $y$. The empty set, single points and the whole space are convex.

A **half-space** $\{x: n\cdot x\le\alpha\}$, with $n\neq0$ a fixed vector and $\alpha$ a real number, is convex. Indeed, if $n\cdot x\le\alpha$ and $n\cdot y\le\alpha$, the linearity of the [dot product](../../geometry/vector-algebra/dot-product.md) gives

$$
n\cdot\big((1-t)x+ty\big)=(1-t)\,n\cdot x+t\,n\cdot y\le(1-t)\alpha+t\alpha=\alpha .
$$

A ball of centre $a$ and radius $r$ is convex by the triangle inequality: $|(1-t)x+ty-a|\le(1-t)|x-a|+t|y-a|\le r$.

An intersection of convex sets, finitely or infinitely many, is convex: two points in the intersection lie in each set, and so does their segment. The solutions of a system of linear inequalities therefore form a convex set, the feasible region of [linear programming](../../algorithms-and-data-structures/design-techniques/linear-programming.md). Unions usually fail: $\{0\}\cup\{1\}$ does not contain $\tfrac12$.

## Convex hulls

The **convex hull** $\operatorname{co}(S)$ of a set $S$ is the intersection of all convex sets containing $S$, so it is the smallest one. It can also be built from inside. A **convex combination** of $x_1,\dots,x_m$ is a sum $\sum_i\lambda_ix_i$ with all $\lambda_i\ge0$ and $\sum_i\lambda_i=1$.

**Proposition.** For nonempty $S$, $\operatorname{co}(S)$ is the set $K$ of all convex combinations of finitely many points of $S$.

*Proof.* If $u=\sum_i\lambda_ix_i$ and $v=\sum_j\mu_jy_j$ are in $K$, then $(1-t)u+tv$ is a combination with coefficients $(1-t)\lambda_i$ and $t\mu_j$, which are nonnegative and add up to $1$. So $K$ is convex, and it contains $S$; hence $\operatorname{co}(S)\subset K$. Conversely, a convex set $C\supset S$ contains every convex combination of $m$ points of $S$, by induction on $m$. The case $m=1$ is clear. For $m\ge2$ we may assume $\lambda_m<1$, since otherwise the combination is just $x_m$. Then

$$
\sum_{i=1}^m\lambda_ix_i=(1-\lambda_m)\sum_{i=1}^{m-1}\frac{\lambda_i}{1-\lambda_m}\,x_i+\lambda_mx_m
$$

lies on a segment between two points of $C$. Thus $K\subset C$ for every such $C$. $\blacksquare$

For finitely many points of the plane, the [convex hull algorithm](../../algorithms-and-data-structures/computational-geometry/convex-hull.md) finds the corners efficiently.

## Nearest points and separating hyperplanes

**Theorem 1.** Let $C\subset\mathbb{R}^n$ be nonempty, closed and convex, and let $p\notin C$. There is exactly one point $q\in C$ nearest to $p$, and with $n=p-q\neq0$

$$
n\cdot y\le n\cdot q<n\cdot p\qquad\text{for all }y\in C .
$$

*Proof.* Take $c\in C$. The part of $C$ within distance $|c-p|$ of $p$ is closed and bounded, so the continuous function $|y-p|$ has a minimum on it, at some $q$. Let $y\in C$ and $0<t\le1$. The point $q+t(y-q)$ is in $C$, so its distance from $p$ is at least $|p-q|$:

$$
|n|^2\le|n-t(y-q)|^2=|n|^2-2t\,n\cdot(y-q)+t^2|y-q|^2 .
$$

Cancel $|n|^2$, divide by $t$ and let $t\to0$: this gives $n\cdot(y-q)\le0$. Moreover $n\cdot p-n\cdot q=|n|^2>0$. If $q'$ were another nearest point, the inequality for each would give $(p-q)\cdot(q'-q)\le0$ and $(p-q')\cdot(q-q')\le0$; their sum is $|q'-q|^2\le0$, so $q'=q$. $\blacksquare$

**Theorem 2.** If $A,B\subset\mathbb{R}^n$ are nonempty, convex and disjoint, there is $n\neq0$ with $n\cdot a\le n\cdot b$ for all $a\in A$, $b\in B$.

*Proof.* The set $D=\{a-b\}$ of all differences is convex and does not contain $0$. For $z\in D$ let $N_z$ be the set of unit vectors $n$ with $n\cdot z\le0$, a closed subset of the unit sphere. Given $z_1,\dots,z_k\in D$, their hull is convex and lies in $D$, so it misses $0$. It is also closed and bounded, as the continuous image of the compact set of coefficients $\lambda$. Theorem 1 with $p=0$ gives $n\neq0$ with $n\cdot z_i<0$ for each $i$, and $n/|n|$ belongs to all the $N_{z_i}$. The sphere is [compact](../../topology/general-topology/compactness.md), and closed subsets whose finite intersections are nonempty have a common point. That point is the required $n$. $\blacksquare$

The separation can be made strict, with a gap, when both sets are closed and one, say $B$, is also bounded. In that case $D$ is closed: if $a_k-b_k\to z$, a subsequence of the $b_k$ converges to some $b\in B$, the corresponding $a_k$ converge to $z+b$, which is in $A$, and so $z\in D$. Theorem 1 with $p=0$ and the set $D$ gives a nearest point $q$ and $n=-q\neq0$ with $n\cdot(a-b)\le n\cdot q=-|n|^2$, that is

$$
n\cdot a+|n|^2\le n\cdot b\qquad\text{for all }a\in A,\ b\in B .
$$

If neither set is bounded this can fail: $\{y\le0\}$ and $\{x>0,\ y\ge1/x\}$ are closed, convex and disjoint, but their distance is zero, so no gap is possible.

## A worked example

Let $C$ be the triangle with vertices $(0,0)$, $(4,0)$, $(0,2)$, and $p=(4,3)$. The slanted side lies on $x+2y=4$. Moving from $p$ against the direction $(1,2)$ lowers $x+2y$ from $10$ to $4$ after the step $\tfrac65(1,2)$, so the candidate is

$$
q=(4,3)-(1.2,\;2.4)=(2.8,\;0.6)=0.7\,(4,0)+0.3\,(0,2),
$$

a convex combination of two vertices. With $n=(1.2,2.4)$ the products $n\cdot(v-q)$ at the three vertices are $-4.8$, $0$ and $0$. None is positive, so $n\cdot(y-q)\le0$ for every convex combination $y$ of the vertices. Then $|p-y|^2=|n|^2-2n\cdot(y-q)+|y-q|^2\ge|n|^2$, which confirms that $q$ is nearest. The distance is $|n|=6/\sqrt5\approx2.68$, and the line $x+2y=7$ separates $p$ from $C$.

![The triangle C, the outside point p and its nearest point q. The vector n from q to p is perpendicular to the side through q, and the dashed line x + 2y = 7 separates p from C.](../../../figures/optimisation/convex-optimisation/point-separated-from-triangle.svg)

## Extreme points

A point $e$ of a convex set $C$ is **extreme** if it is not strictly inside a segment of $C$: whenever $e=(1-t)a+tb$ with $a,b\in C$ and $0<t<1$, then $a=b=e$. The extreme points of a triangle are its three vertices; those of a closed disc fill the whole circle; a half-plane has none.

**Theorem 3 (Minkowski).** A nonempty compact convex set $C\subset\mathbb{R}^n$ is the convex hull of its extreme points.

We quote this without proof; the argument uses induction on dimension and the hyperplanes that touch $C$ at boundary points. It explains why vertices matter. If $x=\sum_i\lambda_ie_i$ with the $e_i$ extreme, then $c\cdot x=\sum_i\lambda_i\,c\cdot e_i\le\max_i c\cdot e_i$, so a linear function on $C$ reaches its maximum at an extreme point. On the triangle above, $x+y$ takes the values $0$, $4$, $2$ at the vertices, so its maximum is $4$, at $(4,0)$.

## Common mistakes and where it leads

- *Checking only midpoints.* The rational numbers contain the midpoint of any two of their points, but they are not a convex subset of $\mathbb{R}$. For closed sets the midpoint test is enough: repeated halving gives the points $(1-t)x+ty$ with $t=k/2^m$, and every other point of the segment is a limit of these.
- *Forgetting "closed" in Theorem 1.* The open disc has no point nearest to an outside point.
- *Expecting closed hulls.* The hull of a closed unbounded set may fail to be closed: for the line $y=0$ together with the point $(0,1)$ it is the strip $0\le y<1$ plus that one point.

The region above the graph of a function turns statements about sets into statements about [convex functions](convex-functions.md), and Theorem 2 is the key step in the proof of [duality](duality-in-optimisation.md). In spaces of infinite dimension its role is taken by the [Hahn-Banach theorem](../../functional-analysis/banach-spaces/hahn-banach-theorem.md).
