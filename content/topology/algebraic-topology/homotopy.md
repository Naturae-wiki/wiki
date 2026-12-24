---
id: topology/algebraic-topology/homotopy
title: "Homotopy"
summary: "Deforming one map into another, homotopy equivalence and contractible spaces."
prerequisites: [topology/general-topology/subspaces-products-and-quotients]
tags: [algebraic-topology, homotopy, deformation]
aliases: [omotopia, equivalenza omotopica, spazio contraibile]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Fundamental groups, section Homotopy equivalent spaces: definitions, contractible plane, punctured plane and circle, annulus."
---

Two maps are homotopic when one can be turned into the other by a continuous film: at every instant there is a map, and the maps change without jumps. Two spaces are homotopy equivalent when each can be sent into the other so that going there and back is, up to such a film, the same as staying put. This is a coarser comparison than homeomorphism. It lets a disc shrink to a point and a thick ring shrink to a circle, but it does not let the hole of the ring disappear.

## Homotopic maps

Let $X$ and $Y$ be topological spaces and let $f,g:X\to Y$ be continuous. A **homotopy** from $f$ to $g$ is a continuous map
$$
H:X\times[0,1]\to Y,\qquad H(x,0)=f(x),\quad H(x,1)=g(x)\quad\text{for all }x\in X,
$$
where $X\times[0,1]$ carries the [product topology](../general-topology/subspaces-products-and-quotients.md). If one exists, $f$ and $g$ are **homotopic**, written $f\simeq g$. The parameter $s\in[0,1]$ is the time of the film, and $H_s(x)=H(x,s)$ is the frame at time $s$. If $A\subseteq X$ and $H(a,s)=f(a)$ for all $a\in A$ and all $s$, the homotopy is *relative to* $A$: the points of $A$ do not move.

The basic example is the straight line. If $Y\subseteq\mathbb R^n$ is convex, any two continuous maps $f,g:X\to Y$ are homotopic through
$$
H(x,s)=(1-s)f(x)+s\,g(x).
$$
Convexity guarantees that $H(x,s)$ stays in $Y$, and $H$ is continuous because sums and products of continuous functions are.

## An equivalence relation

**Proposition.** Homotopy is an equivalence relation on the continuous maps $X\to Y$. Moreover, if $f\simeq g:X\to Y$ and $h\simeq k:Y\to Z$, then $h\circ f\simeq k\circ g$.

*Proof.* Reflexive: take $H(x,s)=f(x)$. Symmetric: if $H$ goes from $f$ to $g$, then $H(x,1-s)$ goes from $g$ to $f$. Transitive: if $H$ goes from $f$ to $g$ and $K$ from $g$ to $h$, run both at double speed,
$$
L(x,s)=\begin{cases}H(x,2s) & 0\le s\le\tfrac12,\\ K(x,2s-1) & \tfrac12\le s\le1.\end{cases}
$$
At $s=\tfrac12$ both formulas give $g(x)$, so $L$ is well defined. It is continuous because its restrictions to the closed sets $X\times[0,\frac12]$ and $X\times[\frac12,1]$ are continuous: the preimage under $L$ of a closed set is the union of two closed sets, hence closed.

For the last claim, let $H$ go from $f$ to $g$ and $K$ from $h$ to $k$. The map $(x,s)\mapsto K(H(x,s),s)$ is a composition of continuous maps, it equals $h(f(x))$ at $s=0$ and $k(g(x))$ at $s=1$. $\blacksquare$

So maps can be sorted into homotopy classes, and composition is defined on classes.

## Homotopy equivalence and contractible spaces

A continuous map $f:X\to Y$ is a **homotopy equivalence** if there is a continuous $g:Y\to X$ with
$$
g\circ f\simeq\mathrm{id}_X,\qquad f\circ g\simeq\mathrm{id}_Y .
$$
Then $X$ and $Y$ are homotopy equivalent, $X\simeq Y$. A [homeomorphism](../general-topology/continuous-maps-and-homeomorphisms.md) is a homotopy equivalence, with equalities in place of $\simeq$. The relation is transitive: if $f':Y\to Z$ has homotopy inverse $g'$, the proposition gives $(g g')(f'f)=g(g'f')f\simeq g f\simeq\mathrm{id}_X$, and in the same way for the other order.

A space is **contractible** if it is homotopy equivalent to a point. Explicitly, there are a point $x_0\in X$ and a homotopy from $\mathrm{id}_X$ to the constant map with value $x_0$. A convex non-empty subset of $\mathbb R^n$ is contractible, by the straight-line homotopy towards one of its points.

*A contractible space is path connected.* Let $H$ be a homotopy from the identity to the constant map $x_0$. For each $x$, the map $s\mapsto H(x,s)$ is a path from $x$ to $x_0$. Any two points are therefore joined through $x_0$. In particular a space made of two isolated points is not contractible: here [connectedness](../general-topology/connectedness.md) already detects the difference.

The punctured space $\mathbb R^n\setminus\{0\}$ and the sphere $S^{n-1}$ are homotopy equivalent for $n\ge1$. Let $i$ be the inclusion of the sphere and $r(x)=x/|x|$. Then $r\circ i$ is the identity of the sphere, and
$$
H(x,s)=(1-s)\,x+s\,\frac{x}{|x|}=\Big(1-s+\frac{s}{|x|}\Big)x
$$
goes from the identity to $i\circ r$. The bracket is positive, so $H$ never hits the origin. This homotopy also keeps each point of the sphere fixed, since $|x|=1$ makes the bracket equal to $1$; such a map is called a *deformation retraction*. For $n\ge 1$ the two spaces are not homeomorphic, because the sphere is [compact](../general-topology/compactness.md) and the punctured space is not.

## Worked example: moving a loop past a hole

Work in the punctured plane $\mathbb C\setminus\{0\}$. Is the circle $f(\theta)=1+3e^{\mathrm i\theta}$, with centre $1$ and radius $3$, homotopic to the unit circle $g(\theta)=e^{\mathrm i\theta}$? Try the straight line:
$$
H(\theta,s)=(1-s)(1+3e^{\mathrm i\theta})+s\,e^{\mathrm i\theta}=(1-s)+(3-2s)e^{\mathrm i\theta}.
$$
Each frame is a circle of centre $1-s$ and radius $3-2s$. By the reverse triangle inequality
$$
|H(\theta,s)|\ge(3-2s)-(1-s)=2-s\ge1,
$$
so the origin is never touched and $f\simeq g$. At $s=\frac12$, for instance, the circle has centre $0.5$ and radius $2$, and its closest point to the origin is at distance $1.5=2-\frac12$.

![Frames of the homotopy from the circle of centre 1 and radius 3 (red) to the unit circle (blue). The removed origin, marked by a cross, stays inside every frame and is never crossed.](../../../figures/topology/algebraic-topology/homotopy-past-a-hole.svg)

Now change the centre from $1$ to $5$. The new circle does not surround the origin. The same recipe gives circles of centre $5(1-s)$ and radius $3-2s$, and these pass through the origin when $5-5s=3-2s$, that is at $s=\frac23$, where both numbers equal $\frac53$. The straight-line homotopy leaves the space, so it proves nothing. This failure alone does not show that no other homotopy exists. That needs an invariant, the winding number of the [fundamental group](fundamental-group.md) page: it equals $1$ for the unit circle and $0$ for the circle centred at $5$, which can be shrunk to its centre inside the punctured plane.

## Common mistakes

- *Forgetting the target.* Two maps may be homotopic in $\mathbb C$ and not in $\mathbb C\setminus\{0\}$. The film must stay in $Y$ at all times.
- *Checking continuity in one variable at a time.* A homotopy must be continuous on the product $X\times[0,1]$, jointly in $x$ and $s$.
- *Confusing equivalence with homeomorphism.* A disc is contractible, but it has infinitely many points while a point has one. Compactness and dimension are not preserved by homotopy equivalence: $\mathbb R^n$ is contractible for every $n$.
- *Assuming the base point stays fixed.* The definition of contractible allows $x_0$ to move during the film and come back. For loops one asks for more, namely homotopies that fix the end points.

## Where it leads

Homotopy is the equality of algebraic topology. The [fundamental group](fundamental-group.md) classifies loops up to homotopy, and [homology](homology.md) counts holes in a way that homotopic maps cannot tell apart. Physicists meet the same idea in the classification of defects, treated in [topology for physicists](../../geometry/differential-geometry/topology-for-physicists.md). The *degree of a map* extends the winding number to spheres of higher dimension.
