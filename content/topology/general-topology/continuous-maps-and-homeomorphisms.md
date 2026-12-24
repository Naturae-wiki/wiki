---
id: topology/general-topology/continuous-maps-and-homeomorphisms
title: "Continuous maps and homeomorphisms"
summary: "Maps that pull open sets back to open sets, and when two spaces are the same for topology."
prerequisites: [topology/general-topology/topological-spaces]
tags: [topology, continuity, homeomorphism]
aliases: [funzioni continue tra spazi topologici, omeomorfismi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapters Metric spaces and Topological spaces: continuity by pre-images, homeomorphisms, half-open interval onto the circle, topological properties."
---
A map is continuous if it does not tear: points near $x$ go to points near $f(x)$. Topology says this without distances. Choose any target region around $f(x)$; the points that land in it must fill a region around $x$. If a continuous map can be undone by another continuous map, the two spaces have the same open sets under different names, and topology cannot tell them apart. A square and a circle are the same in this sense, while an interval and a circle are not.

## The definition

Let $X$ and $Y$ be [topological spaces](topological-spaces.md). A map $f:X\to Y$ is **continuous** if for every open $V\subseteq Y$ the preimage

$$
f^{-1}(V)=\{x\in X: f(x)\in V\}
$$

is open in $X$. It is **continuous at the point** $x$ if every open $V\ni f(x)$ admits an open $U\ni x$ with $f(U)\subseteq V$.

For metric spaces this is the familiar condition with $\varepsilon$ and $\delta$. Continuity at $x$ applied to $V=B(f(x),\varepsilon)$ gives an open $U\ni x$, which contains some ball $B(x,\delta)$; so $d(x,x')<\delta$ implies $d(f(x),f(x'))<\varepsilon$. Conversely, an open $V\ni f(x)$ contains some $B(f(x),\varepsilon)$, and $U=B(x,\delta)$ does the job.

Some maps are continuous for a trivial reason: a constant map, any map from a discrete space, any map into a space with the trivial topology.

## Equivalent forms

**Theorem.** For $f:X\to Y$ between topological spaces the following are equivalent:

1. $f$ is continuous;
2. $f$ is continuous at every point of $X$;
3. $f^{-1}(C)$ is closed for every closed $C\subseteq Y$;
4. $f(\overline A)\subseteq\overline{f(A)}$ for every $A\subseteq X$.

*Proof.* (1 ⇒ 2) Given an open $V\ni f(x)$, take $U=f^{-1}(V)$.

(2 ⇒ 1) Let $V$ be open. Each $x\in f^{-1}(V)$ has an open $U_x\ni x$ with $f(U_x)\subseteq V$, that is $U_x\subseteq f^{-1}(V)$. Then $f^{-1}(V)$ is the union of the $U_x$, hence open.

(1 ⇔ 3) This follows from $f^{-1}(Y\setminus C)=X\setminus f^{-1}(C)$, since closed sets are the complements of open ones.

(3 ⇒ 4) The set $f^{-1}(\overline{f(A)})$ is closed and contains $A$, so it contains $\overline A$. This says $f(\overline A)\subseteq\overline{f(A)}$.

(4 ⇒ 3) Let $C$ be closed and $A=f^{-1}(C)$. Then $f(\overline A)\subseteq\overline{f(A)}\subseteq\overline C=C$, so $\overline A\subseteq f^{-1}(C)=A$. Hence $A=\overline A$ is closed. $\square$

It is enough to test condition 1 on a basis $\mathcal B$ of $Y$. Indeed, if $V=\bigcup_i B_i$ then $f^{-1}(V)=\bigcup_i f^{-1}(B_i)$. For a real-valued function we only have to look at preimages of open intervals.

Continuity passes to compositions in one line: if $f:X\to Y$ and $g:Y\to Z$ are continuous and $W\subseteq Z$ is open, then $(g\circ f)^{-1}(W)=f^{-1}(g^{-1}(W))$ is open.

## Homeomorphisms

A **homeomorphism** is a bijection $f:X\to Y$ such that both $f$ and $f^{-1}$ are continuous. If one exists, $X$ and $Y$ are **homeomorphic**, written $X\cong Y$. Then $U\mapsto f(U)$ is a bijection between the open sets of $X$ and those of $Y$. Identities, inverses and composites of homeomorphisms are homeomorphisms, so $\cong$ behaves as an equivalence relation.

**Example: length is not topological.** The map $f:(-1,1)\to\mathbb R$, $f(x)=\tan(\pi x/2)$, is continuous and strictly increasing, with continuous inverse $f^{-1}(y)=\frac2\pi\arctan y$. For instance $f(1/2)=1$ and $f^{-1}(1)=\frac2\pi\cdot\frac\pi4=\frac12$. So a bounded interval is homeomorphic to the whole line. It follows that being bounded is not a topological property. Neither is [completeness](../../real-analysis/metric-spaces/complete-metric-spaces.md), since $\mathbb R$ is complete and $(-1,1)$ is not.

**Worked example: a circle minus a point is a line.** Let $S^1$ be the unit circle and $N=(0,1)$. The line through $N$ and a point $(x,y)\in S^1\setminus\{N\}$ meets the horizontal axis at

$$
p(x,y)=\frac{x}{1-y}.
$$

To invert, set $t=x/(1-y)$. Using $x^2=1-y^2=(1-y)(1+y)$ we get

$$
t^2=\frac{1+y}{1-y},\qquad y=\frac{t^2-1}{t^2+1},\qquad x=t(1-y)=\frac{2t}{t^2+1}.
$$

Both $p$ and its inverse are quotients of polynomials with nonzero denominators, so they are continuous and $S^1\setminus\{N\}\cong\mathbb R$. As a check, $(3/5,4/5)$ goes to $\frac{3/5}{1/5}=3$, and $t=3$ gives back $(6/10,8/10)=(3/5,4/5)$.

## A continuous bijection is not enough

The inverse of a continuous bijection may fail to be continuous. Wrap a half-open interval around the circle:

$$
g:[0,1)\to S^1,\qquad g(s)=(\cos2\pi s,\sin2\pi s).
$$

This map is continuous and bijective. The set $U=[0,\tfrac14)$ is open in $[0,1)$, because it equals $(-1,\tfrac14)\cap[0,1)$. Its image is the arc from $(1,0)$, included, to $(0,1)$, excluded. This arc is not open in $S^1$: the points $g(1-\frac1n)$ tend to $(1,0)$ from below, and none of them with $n\ge2$ lies in the arc. For $g^{-1}$, the preimage of the open set $U$ is $g(U)$, which is not open; so $g^{-1}$ is not continuous. In plain terms, $g$ glues two ends that were far apart, and undoing the glue is a tear.

![The map $g$ wraps the half-open interval from 0 to 1 onto the circle. The red piece, from 0 included to 1/4 excluded, is open in the interval. Its image is not open in the circle: the blue points, images of 0.9, 0.95 and 0.98, approach $g(0)$ from outside the red arc.](../../../figures/topology/general-topology/interval-wrapped-on-circle.svg)

This argument shows that the particular map $g$ is not a homeomorphism. To prove that no homeomorphism $[0,1)\to S^1$ exists, we need a property that distinguishes the spaces.

## Telling spaces apart

A **topological property** is one that is preserved by homeomorphisms; anything defined through open sets alone is of this kind. To prove $X\cong Y$ we exhibit a homeomorphism. To prove $X\not\cong Y$ we find a topological property that one space has and the other lacks.

For the example above, remove a point. If $h:[0,1)\to S^1$ were a homeomorphism, removing $\frac12$ would leave $[0,\frac12)\cup(\frac12,1)$, two separate pieces, homeomorphic to the circle without the point $h(\frac12)$, which is a line and is in one piece. The page on [connectedness](connectedness.md) makes "in one piece" precise. Another route is [compactness](compactness.md): the circle has it, the half-open interval does not.

## Common mistakes

- **Using images in place of preimages.** Continuous maps need not send open sets to open sets: $x\mapsto x^2$ sends $(-1,1)$ to $[0,1)$. Maps that do are called *open maps*, a separate notion.
- **Forgetting to check the inverse.** The map $g$ above is the standard warning.
- **Identifying homeomorphism with deformation inside a space.** A knotted closed curve in $\mathbb R^3$ is homeomorphic to a circle, whether or not it can be untied in $\mathbb R^3$.
- **Forgetting that continuity depends on the topologies.** The identity from $\mathbb R$ with the usual topology to $\mathbb R$ with the discrete one is not continuous, since $\{0\}$ is open only in the second.

## Where it leads

Requiring that certain maps be continuous is the way to define topologies on [subspaces, products and quotients](subspaces-products-and-quotients.md). A weaker notion of sameness, in which a disc and a point agree, is [homotopy](../algebraic-topology/homotopy.md). Homeomorphisms with open subsets of $\mathbb R^n$ are the charts of a [manifold](../../geometry/differential-geometry/manifolds.md).
