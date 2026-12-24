---
id: topology/general-topology/connectedness
title: "Connectedness"
summary: "Spaces in one piece, connected by paths or not, and using this to tell spaces apart."
prerequisites: [topology/general-topology/continuous-maps-and-homeomorphisms]
tags: [topology, connectedness, paths]
aliases: [connessione, spazi connessi, connessione per archi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Topological spaces (topology/top-more.tex): clopen sets, connected and path-connected spaces, path-connected implies connected."
  - title: "Topologist's sine curve"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Topologist%27s_sine_curve"
    license: "CC-BY-SA-4.0"
    note: "The curve with the origin added is connected but not path-connected."
---
Some spaces are in one piece and some are not. An interval is in one piece; two separate discs are in two. There are two ways to make this precise. We can say that the space cannot be split into two parts that do not touch, or that one can walk from any point to any other without leaving the space. The two ideas agree on familiar examples but not always, and the first turns out to be the more flexible. Since a homeomorphism preserves both, counting pieces is one of the simplest tools for proving that two spaces are different.

## The definition

A [topological space](topological-spaces.md) $X$ is **disconnected** if $X=U\cup V$ with $U$ and $V$ open, nonempty and disjoint. A nonempty space that is not disconnected is **connected**. A subset of a space is connected if it is so with the subspace topology.

In such a splitting $U=X\setminus V$ is also closed. So a nonempty $X$ is connected exactly when $\varnothing$ and $X$ are its only subsets that are both open and closed.

The space $[0,1]\cup[2,3]$ is disconnected: each interval is open in the union, as its intersection with $(-1,\frac32)$ or $(\frac32,4)$. The rationals are disconnected too, being split by $\sqrt2$ into $\{x\in\mathbb Q:x<\sqrt2\}$ and $\{x\in\mathbb Q:x>\sqrt2\}$.

**Theorem.** The interval $[0,1]$ is connected.

*Proof.* Suppose $[0,1]=U\cup V$ with $U,V$ open in $[0,1]$, disjoint and nonempty, and name them so that $0\in U$. Let $s$ be the infimum of $V$, which exists because $V$ is nonempty and bounded below. If $s\in U$, then $U$ contains all points of $[0,1]$ within some $\varepsilon>0$ of $s$. No point of $V$ is less than $s$, so all points of $V$ are at least $s+\varepsilon$, and $s$ would not be the greatest lower bound. If $s\in V$, then $s>0$, since $0\in U$. As $V$ is open it contains points smaller than $s$, against the definition of $s$. Both cases are impossible. $\square$

The proof uses the [completeness of the real numbers](../../calculus/functions-and-numbers/real-numbers.md), and has to: with rational numbers the statement is false.

## Continuous images and paths

**Proposition.** If $f:X\to Y$ is [continuous](continuous-maps-and-homeomorphisms.md) and $X$ is connected, then $f(X)$ is connected.

*Proof.* If $f(X)=U\cup V$ with $U,V$ open in $f(X)$, disjoint and nonempty, then $f^{-1}(U)$ and $f^{-1}(V)$ are open, disjoint, nonempty and cover $X$, which is impossible. $\square$

This contains the [intermediate value theorem](../../calculus/limits-and-continuity/intermediate-and-extreme-value-theorems.md). If $f:[0,1]\to\mathbb R$ is continuous with $f(0)<c<f(1)$ and the value $c$ were not taken, the image would split into its parts below and above $c$.

A **path** from $x$ to $y$ in $X$ is a continuous map $\gamma:[0,1]\to X$ with $\gamma(0)=x$ and $\gamma(1)=y$. A nonempty space is **path-connected** if any two of its points are joined by a path.

**Proposition.** A path-connected space is connected.

*Proof.* Suppose $X=U\cup V$ is a splitting, with $x\in U$ and $y\in V$, and let $\gamma$ be a path from $x$ to $y$. Then $\gamma^{-1}(U)$ and $\gamma^{-1}(V)$ split $[0,1]$ into two disjoint nonempty open sets, against the theorem. $\square$

This makes many examples easy. Nonempty convex subsets of $\mathbb R^n$ are path-connected by segments, and the circle by arcs.

## Connected but not path-connected

**Lemma.** If $A\subseteq X$ is connected and $A\subseteq B\subseteq\overline A$, then $B$ is connected.

*Proof.* Let $B=U\cup V$ with $U,V$ open in $B$, disjoint and nonempty. Write $U=B\cap U'$ with $U'$ open in $X$. A point of $U$ lies in $\overline A$, so its neighbourhood $U'$ meets $A$; thus $U\cap A\ne\varnothing$. In the same way $V\cap A\neq\varnothing$, and these two sets split $A$. Contradiction. $\square$

The **topologist's sine curve** is

$$
T=\{(0,0)\}\cup G,\qquad G=\left\{\left(x,\sin\tfrac1x\right):0<x\le1\right\}.
$$

The graph $G$ is the continuous image of the interval $(0,1]$, so it is connected. The points $(\frac1{n\pi},0)$ belong to $G$ and tend to the origin, so $T\subseteq\overline G$, and by the lemma $T$ is connected.

It is not path-connected. Suppose $\gamma=(x,y):[0,1]\to T$ is a path from $(0,0)$ to $(1,\sin1)$. Let $t_0$ be the largest $t$ with $x(t)=0$; it exists because the set of such $t$ is closed, nonempty and bounded. The only point of $T$ with first coordinate zero is the origin, so $y(t_0)=0$. For every $\delta>0$ with $t_0+\delta\le1$ the function $x$ takes, between $t_0$ and $t_0+\delta$, all values from $0$ to $x(t_0+\delta)>0$. Among them is one of the numbers

$$
x_k=\frac{1}{\pi/2+2\pi k},\qquad \sin\frac1{x_k}=1 .
$$

So there are times arbitrarily close to $t_0$ at which $y=1$, and $y$ is not continuous at $t_0$. The first crests are at $x_0\approx0.637$, $x_1\approx0.127$ and $x_2\approx0.071$: they crowd towards the vertical axis without getting lower.

![The topologist's sine curve near the origin. The red dots are crests, all at height 1 while their first coordinate tends to 0. The origin, in blue, is in the closure of the curve, but no path in the space reaches it from the curve.](../../../figures/topology/general-topology/topologists-sine-curve.svg)

## Telling spaces apart by removing points

If $h:X\to Y$ is a homeomorphism, then for each $p\in X$ it restricts to a homeomorphism $X\setminus\{p\}\to Y\setminus\{h(p)\}$. Hence the two remainders are both connected or both disconnected.

**The line is not the plane.** Removing any point $p$ from $\mathbb R$ leaves two open half-lines, a disconnected space. Removing a point $p$ from $\mathbb R^2$ leaves a path-connected space: if the segment from $x$ to $y$ avoids $p$, follow it; otherwise pick a point $z$ outside the line through $x$ and $y$, and follow the segments from $x$ to $z$ and from $z$ to $y$. These meet that line only at $x$ and $y$, so they avoid $p$. Therefore $\mathbb R\not\cong\mathbb R^2$. The same argument separates $\mathbb R$ from $\mathbb R^n$ for $n\ge2$, but it does not separate $\mathbb R^2$ from $\mathbb R^3$; for that finer tools are needed, such as the [fundamental group](../algebraic-topology/fundamental-group.md).

**Counting pieces.** The **connected component** of a point is the union of all connected subsets containing it. This union is itself connected, since a splitting of it would split one of the sets that share the point. Now count the components left after removing one point:

| Space | Components left, over all choices of the point |
|---|---|
| closed interval | 1 (an end) or 2 |
| circle | 1 |
| letter T | 1 (an end), 2, or 3 (the junction) |

The three lists are different, so no two of the three spaces are homeomorphic.

## Common mistakes

- **Assuming that pieces must be far apart.** The set $(0,1)\cup(1,2)$ is disconnected although its parts are at distance zero.
- **Taking connected and path-connected as synonyms.** The curve $T$ is a counterexample. For nonempty *open* subsets of $\mathbb R^n$ the two properties do agree.
- **Reversing the statement on images.** The connected set $\{0\}$ has under $x\mapsto x^2-1$ the preimage $\{-1,1\}$, which is disconnected.
- **Believing that components are open.** They are closed, by the lemma, but in $\mathbb Q$ they are single points, which are not open.

## Where it leads

The set of path components is the first step in describing the shape of a space; the next is to study loops up to deformation, with [homotopy](../algebraic-topology/homotopy.md). The companion global property is [compactness](compactness.md): together they say that a continuous real function on a compact connected space has a closed bounded interval, possibly a single point, as its image.
