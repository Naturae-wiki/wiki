---
id: topology/algebraic-topology/brouwer-fixed-point-theorem
title: "Brouwer fixed point theorem"
summary: "Every continuous map of a ball to itself leaves a point fixed, proved with homology and with Sperner's lemma."
prerequisites: [topology/algebraic-topology/homology]
tags: [topology, fixed-points, homology]
aliases: ["Teorema del punto fisso di Brouwer", "Lemma di Sperner"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Singular homology chapter, problems: Brouwer theorem from the absence of a retraction, with a ray through x and f(x) as hint. Sperner's lemma is not in this source."
---

Lay a sheet of rubber on a disc-shaped table, exactly covering it. Stretch, fold and crumple the sheet without tearing it, and put it back so that no part hangs over the edge. At least one point of the sheet is then exactly above the place where it started. The statement gives no hint about where that point is, and there may be many. What it says is that a continuous rearrangement of a full ball cannot move everything.

There are two classical ways to see why. One uses the hole in a sphere, measured by homology. The other colours the corners of a triangulation and counts.

## Statement

Let $D^n=\{x\in\mathbb R^n:|x|\le1\}$ be the closed unit ball, with $n\ge1$, and let $S^{n-1}$ be its boundary sphere.

**Theorem (Brouwer).** Every continuous map $f:D^n\to D^n$ has a fixed point, that is, a point $x$ with $f(x)=x$.

The property passes to every space homeomorphic to $D^n$. If $h:X\to D^n$ is a homeomorphism and $g:X\to X$ is continuous, then $h\circ g\circ h^{-1}$ has a fixed point $y$, and $h^{-1}(y)$ is fixed by $g$. So the theorem also holds for a full triangle, a cube or a simplex.

For $n=1$ the ball is the interval $[-1,1]$. The function $f(x)-x$ is at least $0$ at $-1$ and at most $0$ at $1$, so it vanishes somewhere by the [intermediate value theorem](../../calculus/limits-and-continuity/intermediate-and-extreme-value-theorems.md). In higher dimension this argument is no longer available, and something must replace it.

## Proof with homology

A *retraction* of $D^n$ onto its boundary is a continuous map $r:D^n\to S^{n-1}$ with $r(x)=x$ for every $x\in S^{n-1}$.

**Lemma.** For $n\ge2$ there is no retraction of $D^n$ onto $S^{n-1}$.

*Proof.* Let $i:S^{n-1}\to D^n$ be the inclusion. If $r$ were a retraction, $r\circ i$ would be the identity of $S^{n-1}$. [Homology](homology.md) turns maps into homomorphisms and respects composition, so the composite

$$
H_{n-1}(S^{n-1})\xrightarrow{\;i_*\;}H_{n-1}(D^n)\xrightarrow{\;r_*\;}H_{n-1}(S^{n-1})
$$

would be the identity of $H_{n-1}(S^{n-1})\cong\mathbb Z$. The ball is contractible and $n-1\ge1$, so the middle group is $0$. Then the composite is zero, and the identity of $\mathbb Z$ is not zero. This is a contradiction. $\square$

*Proof of the theorem for $n\ge2$.* Suppose $f(x)\ne x$ for all $x$. Put $u=x-f(x)\neq0$ and follow the ray that starts at $f(x)$, passes through $x$ and goes on until it meets the sphere. The points beyond $x$ are $x+tu$ with $t\ge0$, and $|x+tu|=1$ is the quadratic equation $|u|^2t^2+2(x\cdot u)t+|x|^2-1=0$. Its larger root is

$$
t(x)=\frac{-x\cdot u+\sqrt{(x\cdot u)^2+|u|^2(1-|x|^2)}}{|u|^2}.
$$

The quantity under the root is at least $(x\cdot u)^2$, so $t(x)\ge0$, and $t$ is continuous because $u$ never vanishes. Define $r(x)=x+t(x)u$, a point of the sphere. If $|x|=1$, then $x\cdot u=1-x\cdot f(x)\ge0$ by the Cauchy-Schwarz inequality, so the root equals $x\cdot u$ and $t(x)=0$. Hence $r(x)=x$ on the sphere, and $r$ is a retraction, which the lemma forbids. $\square$

## Proof with Sperner's lemma

For $n=2$ there is a proof that needs no homology. Divide a triangle with corners $e_1,e_2,e_3$ into small triangles meeting along whole edges. Label each vertex of the subdivision $1$, $2$ or $3$ so that $e_i$ has label $i$, and a vertex on the side $e_ie_j$ has label $i$ or $j$.

**Lemma (Sperner).** The number of small triangles carrying all three labels is odd. In particular there is at least one.

*Proof.* Call an edge *marked* if its ends have labels $1$ and $2$. A small triangle with labels $1,2,3$ has one marked edge. One with labels $1,1,2$ or $1,2,2$ has two, and any other has none. So the sum over small triangles of the number of marked edges has the same parity as the number of complete triangles. In that sum an inner edge is counted twice and a boundary edge once, so the parity is that of the number of marked boundary edges. These lie on the side $e_1e_2$, since the other two sides do not carry both labels. Walking from $e_1$ to $e_2$, the label starts at $1$, ends at $2$ and changes at each marked edge, so it changes an odd number of times. $\square$

![A Sperner labelling computed from a continuous map of the triangle. Red marks label 1, blue 2, green 3. The shaded small triangle has all three labels; the black cross is the fixed point, which is close to it but need not lie inside it.](../../../figures/topology/algebraic-topology/sperner-labelling.svg)

*Proof of Brouwer's theorem for the triangle.* Write a point as $x=(x_1,x_2,x_3)$ with $x_i\ge0$ and $x_1+x_2+x_3=1$, and let $f=(f_1,f_2,f_3)$. Label $x$ with an index $i$ such that $x_i>0$ and $f_i(x)\le x_i$. Such an index exists: otherwise the sum of $f_i(x)$ over the indices with $x_i>0$ would exceed the sum of those $x_i$, which is $1$. The corner $e_i$ gets label $i$. On a side $e_ie_j$ the third coordinate is zero, so the label is $i$ or $j$, as the lemma requires.

Take subdivisions whose triangles have diameters tending to $0$. Each contains a complete triangle. By [compactness](../general-topology/compactness.md) a subsequence of these triangles shrinks to a point $x$. For each $i$, points with label $i$ converge to $x$, so continuity gives $f_i(x)\le x_i$. Both sides sum to $1$ over $i$, so all three inequalities are equalities and $f(x)=x$. $\square$

## Worked example

Take the disc and $f(x,y)=\left(\tfrac12-\tfrac y2,\ \tfrac x2\right)$: a quarter turn, a shrinking by one half, then a shift. Since $|f(x,y)|\le\tfrac12+\tfrac12=1$, the disc goes into itself. A fixed point satisfies $y=x/2$ and $x=\tfrac12-\tfrac x4$, so $x=\tfrac25$ and $y=\tfrac15$. Check: $f\left(\tfrac25,\tfrac15\right)=\left(\tfrac12-\tfrac1{10},\tfrac15\right)=\left(\tfrac25,\tfrac15\right)$.

The retraction formula can also be tried where $f(x)\neq x$. At the origin $f=(\tfrac12,0)$, so $u=(-\tfrac12,0)$, $t=2$ and $r=(-1,0)$, which lies on the circle as it should. At the fixed point $u=0$ and the formula breaks down, which is just where the contradiction in the proof is hiding.

## What fails without the hypotheses

- **Not closed.** On the open disc in the complex plane, $z\mapsto(z+1)/2$ has no fixed point. Its one candidate, $z=1$, is on the missing boundary.
- **Not bounded.** On $\mathbb R^n$ a translation by a nonzero vector moves every point.
- **With a hole.** An annulus turned about its centre by a quarter turn has no fixed point.
- **Not continuous.** On $[0,1]$ send $x\le\tfrac12$ to $1$ and $x>\tfrac12$ to $0$.

## Common mistakes and where it leads

Brouwer's theorem does not say that the fixed point is unique: the identity fixes everything. It also does not say that iterating $f$ approaches a fixed point. A rotation of the disc has the centre fixed, but every other orbit stays on its circle. Uniqueness and convergence come from the [contraction mapping theorem](../../real-analysis/metric-spaces/contraction-mapping-theorem.md), which asks much more of the map and much less of the space.

The same homological idea, refined from "zero or not" to an integer, gives the [degree of a map](degree-of-a-map.md). In game theory, Brouwer's theorem is one route to the existence of a *Nash equilibrium*.
