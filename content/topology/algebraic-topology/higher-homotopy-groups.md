---
id: topology/algebraic-topology/higher-homotopy-groups
title: "Higher homotopy groups"
summary: "Maps of spheres up to deformation, the Hopf fibration and why these groups are hard to compute."
prerequisites: [topology/algebraic-topology/covering-spaces, topology/algebraic-topology/degree-of-a-map]
tags: [algebraic-topology, homotopy-groups, spheres]
aliases: [gruppi di omotopia superiori, fibrazione di Hopf]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Fundamental groups, section Higher homotopy groups: definition, commutativity, table for spheres. It does not treat the Hopf fibration."
---

A loop is a circle drawn in a space, and the fundamental group records which loops can be deformed into which. Replace the circle by a sphere of higher dimension and the same question makes sense: in how many different ways can an $n$-dimensional sphere be wrapped inside a space? The answers form groups, and these groups are commutative as soon as $n$ is at least two. They are easy to define and very hard to compute. Even for a space as simple as the ordinary sphere, three-dimensional spheres can be wrapped around it in infinitely many different ways.

## Definition with cubes

Let $X$ be a topological space with a base point $x_0$, let $n\ge1$, and let $I^n=[0,1]^n$ be the cube with boundary $\partial I^n$. Consider the continuous maps $f:I^n\to X$ that send all of $\partial I^n$ to $x_0$. Two of them are equivalent if there is a [homotopy](homotopy.md) between them that keeps $\partial I^n$ at $x_0$ at every instant. The set of classes is $\pi_n(X,x_0)$.

Collapsing $\partial I^n$ to one point turns the cube into the sphere $S^n$, so an element of $\pi_n(X,x_0)$ is also a class of maps $S^n\to X$ that send a marked point to $x_0$. For $n=1$ this is the [fundamental group](fundamental-group.md).

Two maps are added by placing them side by side along the first coordinate:
$$
(f+g)(t_1,t_2,\dots,t_n)=\begin{cases}f(2t_1,t_2,\dots,t_n)&0\le t_1\le\tfrac12,\\ g(2t_1-1,t_2,\dots,t_n)&\tfrac12\le t_1\le1.\end{cases}
$$
Both formulas give $x_0$ at $t_1=\frac12$, so the sum is continuous. The group axioms hold for the same reason as for loops, because the reparametrisations used there touch the coordinate $t_1$ alone: the constant map $c$ is neutral, and the opposite of $f$ is $f(1-t_1,t_2,\dots,t_n)$.

## Why the groups are commutative

**Proposition.** If $n\ge2$, then $\pi_n(X,x_0)$ is abelian.

*Proof.* With two coordinates available there is a second way of joining maps: let $f\ast g$ be $f$ in the half $t_2\ge\frac12$ and $g$ in the half $t_2\le\frac12$, each squeezed by a factor two. As before, $f\ast c\simeq f\simeq c\ast f$. Moreover
$$
(f+g)\ast(h+k)=(f\ast h)+(g\ast k),
$$
because both sides are the same map: the four functions fill the same four blocks of the cube. Therefore
$$
\begin{aligned}
f+g&\simeq(f\ast c)+(c\ast g)=(f+c)\ast(c+g)\simeq f\ast g\\
&\simeq(c+f)\ast(g+c)=(c\ast g)+(f\ast c)\simeq g+f.
\end{aligned}
$$
All the homotopies keep the boundary at $x_0$. $\blacksquare$

![The proof in pictures, for $n=2$. White regions are sent to the base point. There is room for $f$ and $g$ to pass around each other.](../../../figures/topology/algebraic-topology/commuting-squares.svg)

In dimension one the two intervals cannot pass each other, and the argument breaks down. The fundamental group of a figure eight is indeed not commutative.

## Covering spaces do not change them

**Proposition.** Let $p:E\to X$ be a [covering map](covering-spaces.md) with $p(e_0)=x_0$. For $n\ge2$ the map $p_*:\pi_n(E,e_0)\to\pi_n(X,x_0)$, $[f]\mapsto[p\circ f]$, is an isomorphism.

*Proof.* It is a homomorphism, since composing with $p$ respects the formula for the sum.

*Surjective.* Let $f:I^n\to X$ send $\partial I^n$ to $x_0$. The homotopy lifting property, applied one coordinate at a time, gives a lift $\tilde f:I^n\to E$ with $p\tilde f=f$ and $\tilde f(0)=e_0$. The boundary $\partial I^n$ is connected because $n\ge2$, and $\tilde f$ sends it into the fibre $p^{-1}(x_0)$, which is discrete. So $\tilde f$ is constant on the boundary, with value $e_0$, and $[f]=p_*[\tilde f]$.

*Injective.* Suppose $p\circ f$ is homotopic to the constant map through $H:I^n\times[0,1]\to X$. Lift $H$ to $\tilde H$ starting from $f$ at time $0$. On $\partial I^n\times[0,1]$, which is connected, the lift lands in the discrete fibre, so it stays at $e_0$. The final frame $\tilde H_1$ lifts a constant map from a connected cube, hence it is constant with value $e_0$. So $[f]=0$. $\blacksquare$

The line covers the circle and the plane covers the torus. Line and plane are contractible, so
$$
\pi_n(S^1)=0,\qquad \pi_n(S^1\times S^1)=0\qquad(n\ge2).
$$
The torus is an instructive case: its second [homology](homology.md) group is $\mathbb Z$, while its second homotopy group is zero. Homology sees the closed surface; homotopy asks for a *sphere*, and every sphere in a torus can be shrunk.

## The Hopf fibration

For spheres, two facts are used here without proof: $\pi_k(S^n)=0$ for $1\le k<n$, and $\pi_n(S^n)\cong\mathbb Z$, the integer being the *degree of a map*. One might guess that $\pi_k(S^n)$ also vanishes for $k>n$, since a larger sphere seems to have nothing to wrap around. The following map shows that this is false.

View $S^3$ as the pairs $(z,w)$ of complex numbers with $|z|^2+|w|^2=1$, and $S^2$ as the unit sphere of $\mathbb C\times\mathbb R$. Define
$$
h:S^3\to S^2,\qquad h(z,w)=\bigl(2z\bar w,\ |z|^2-|w|^2\bigr).
$$
The image lies on the sphere because $4|z|^2|w|^2+(|z|^2-|w|^2)^2=(|z|^2+|w|^2)^2=1$.

*The non-empty fibres are circles.* If $|\lambda|=1$, then $h(\lambda z,\lambda w)=h(z,w)$. Conversely, let $h(z',w')=h(z,w)$. From $|z|^2-|w|^2$ and $|z|^2+|w|^2=1$ we get $|z'|=|z|$ and $|w'|=|w|$. If $w\ne0$, put $\lambda=w'/w$, of modulus one; then $z'\bar w'=z\bar w$ gives $z'=z\bar w/\bar w'=\lambda z$, since $1/\bar\lambda=\lambda$. If $w=0$, take $\lambda=z'/z$. So each fibre is one orbit of the unit circle.

It can be shown that $h$ is onto and that, over small open sets of $S^2$, it looks like a product with a circle. For such a map there is a long exact sequence, which we quote:
$$
\cdots\to\pi_n(S^1)\to\pi_n(S^3)\xrightarrow{h_*}\pi_n(S^2)\to\pi_{n-1}(S^1)\to\cdots
$$
For $n\ge3$ both outer groups are zero, so $h_*$ is an isomorphism, and
$$
\pi_3(S^2)\cong\pi_3(S^3)\cong\mathbb Z,
$$
generated by the class of $h$ itself. As a check, $n=2$ gives $0\to\pi_2(S^2)\to\pi_1(S^1)\to0$, that is $\pi_2(S^2)\cong\mathbb Z$, in agreement with the degree.

## Worked example: a point and its fibre

Take $z=\frac35$ and $w=\frac45\uI$. Then $|z|^2+|w|^2=\frac{9}{25}+\frac{16}{25}=1$, and
$$
h(z,w)=\Bigl(2\cdot\tfrac35\cdot\bigl(-\tfrac45\uI\bigr),\ \tfrac9{25}-\tfrac{16}{25}\Bigr)=\Bigl(-\tfrac{24}{25}\uI,\ -\tfrac7{25}\Bigr).
$$
Indeed $24^2+7^2=625=25^2$. Multiplying by $\lambda=\uI$ gives $(z',w')=(\frac35\uI,-\frac45)$, another point of $S^3$, and $2z'\bar w'=-\frac{24}{25}\uI$ as before: the two points lie on the same fibre.

## Why they are hard, and common mistakes

Cutting a space into two pieces helps to compute homology, but no equally simple rule exists for homotopy groups. Already for the two-dimensional sphere the list is irregular:

| $k$ | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| $\pi_k(S^2)$ | $\mathbb Z$ | $\mathbb Z$ | $\mathbb Z/2$ | $\mathbb Z/2$ | $\mathbb Z/12$ |

No simple closed formula for all $\pi_k(S^n)$ is known.

- *Expecting zero above the dimension of the space.* This holds for homology of a manifold, and it fails for homotopy groups, as $\pi_3(S^2)$ shows.
- *Using the covering result for $n=1$.* The boundary of $I^1$ is two points, not connected, and the proof fails; for the line over the circle, $\pi_1$ goes from $0$ to $\mathbb Z$.
- *Concluding from equal groups that two spaces are equivalent.* An abstract list of isomorphisms is not enough. For connected spaces built from cells (CW complexes), one needs a single map that induces all the isomorphisms; this is *Whitehead's theorem*.

The next steps are *fibrations*, the comparison between homotopy and homology, and *stable homotopy theory*, where the groups of spheres settle into a pattern as the dimension grows.
