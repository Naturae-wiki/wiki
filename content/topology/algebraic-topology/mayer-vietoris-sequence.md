---
id: topology/algebraic-topology/mayer-vietoris-sequence
title: "Mayer-Vietoris sequence"
summary: "An exact sequence that computes the homology of a union, applied to spheres, tori and surfaces."
prerequisites: [topology/algebraic-topology/homology, abstract-algebra/modules-and-categories/exact-sequences]
tags: [algebraic-topology, homology]
aliases: ["Successione di Mayer-Vietoris"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter The long exact sequence, section The Mayer-Vietoris sequence: statement for open covers, spheres and torus."
---

To count the elements of a union of two finite sets, add the sizes and subtract the overlap. Homology obeys a rule of the same kind, with groups in place of numbers and with one new effect: a cycle in the union may be made of two halves, one in each piece, whose common boundary lies in the overlap. Neither piece sees that cycle alone. The Mayer-Vietoris sequence keeps track of all three contributions, the pieces, the overlap and the cycles made of halves.

## Statement

Let $X=U\cup V$ with $U,V$ open, and let $H_n$ denote singular [homology](homology.md) with integer coefficients.

**Theorem.** There is a long *exact sequence*
$$
\cdots\to H_n(U\cap V)\xrightarrow{\ \Phi\ }H_n(U)\oplus H_n(V)\xrightarrow{\ \Psi\ }H_n(X)\xrightarrow{\ \partial\ }H_{n-1}(U\cap V)\to\cdots\to H_0(X)\to0 ,
$$
with $\Phi[z]=([z],-[z])$ and $\Psi([x],[y])=[x+y]$. A class in $H_n(X)$ can be represented by a cycle $c=x+y$ with $x$ a chain in $U$ and $y$ a chain in $V$, and then $\partial[c]=[\dd x]$, where $\dd$ is the boundary of chains.

Exact means that at each place the image of the incoming map is the kernel of the outgoing one. The description of $\partial$ makes sense: from $\dd c=0$ we get $\dd x=-\dd y$, a chain in $U$ and in $V$ at once, hence in $U\cap V$.

If $U\cap V\neq\varnothing$, the same sequence holds for reduced homology $\tilde H_n$, which differs from $H_n$ in degree $0$ alone, where one copy of $\mathbb Z$ is removed. A contractible space has all reduced groups zero, and this shortens computations.

## Where it comes from

Let $C_n(U)$ be the group of singular $n$-chains in $U$, and let $C_n(U+V)\subseteq C_n(X)$ be the group of sums of a chain in $U$ and a chain in $V$. Consider
$$
0\to C_n(U\cap V)\xrightarrow{z\mapsto(z,-z)}C_n(U)\oplus C_n(V)\xrightarrow{(x,y)\mapsto x+y}C_n(U+V)\to0 .
$$

*It is exact.* The first map is injective. The second is surjective by definition of $C_n(U+V)$. The composite is $z-z=0$. If $x+y=0$, then $x=-y$ is a combination of simplices that lie in $U$ and in $V$, so $x\in C_n(U\cap V)$ and $(x,y)=(x,-x)$ comes from $x$.

Both maps commute with $\dd$. A short exact sequence of chain complexes yields a long exact sequence of homology groups. We check the step where something new happens, exactness at $H_n(U+V)$, the homology of the complex $C_\bullet(U+V)$.

- *$\partial$ is well defined.* If $c=x+y=x'+y'$, then $x-x'=y'-y$ is a chain $z$ in $U\cap V$, so $\dd x$ and $\dd x'$ differ by $\dd z$. If $c=\dd(p+q)$ with $p$ in $U$ and $q$ in $V$, choose $x=\dd p$; then $\dd x=0$.
- *Image of $\Psi$ in the kernel.* If $c=x+y$ with $x,y$ cycles, $\dd x=0$.
- *Kernel in the image.* If $\dd x=\dd z$ with $z$ a chain in $U\cap V$, then $x-z$ and $y+z$ are cycles, in $U$ and in $V$, and their sum is $c$.

Exactness at the other two places is a similar piece of bookkeeping, which we do not write out.

**What we do not prove.** The inclusion $C_\bullet(U+V)\to C_\bullet(X)$ induces isomorphisms in homology. The idea is to subdivide each simplex until its parts are small enough to lie in $U$ or in $V$; the openness of the two sets guarantees that this happens after finitely many steps. The details are long, and we take the fact as given.

## Spheres

Let $U$ and $V$ be the complements of the two poles in $S^m$, $m\ge1$. Each is homeomorphic to $\mathbb R^m$, hence contractible, and $U\cap V$ deforms onto the equator $S^{m-1}$. The reduced sequence contains
$$
0=\tilde H_n(U)\oplus\tilde H_n(V)\to\tilde H_n(S^m)\xrightarrow{\ \partial\ }\tilde H_{n-1}(S^{m-1})\to\tilde H_{n-1}(U)\oplus\tilde H_{n-1}(V)=0,
$$
so $\partial$ is an isomorphism. Start from $S^0$, two points, with $\tilde H_0=\mathbb Z$ and the rest zero. By induction $\tilde H_n(S^m)$ is $\mathbb Z$ for $n=m$ and $0$ otherwise. In particular spheres of different dimensions are not [homotopy equivalent](homotopy.md).

The induction reads well geometrically: the fundamental cycle of $S^m$ is the sum of two hemispheres, and $\partial$ sends it to the equator.

## Worked example: the torus

Cut the torus $T$ into two overlapping tubes $U$ and $V$. Each deforms onto a circle, and $U\cap V$ consists of two thinner tubes, around circles $z_1$ and $z_2$.

![The torus seen from above as a ring. The tubes $U$ (red) and $V$ (blue) overlap in two bands; $z_1$ and $z_2$ go once around the tube, so from above they look like short segments.](../../../figures/topology/algebraic-topology/torus-in-two-tubes.svg)

Orient $z_1,z_2$ in the same way around the tube, and use the class of this circle as generator of $H_1(U)\cong\mathbb Z$ and of $H_1(V)\cong\mathbb Z$. Then $\Phi(z_1)=\Phi(z_2)=(1,-1)$, so
$$
\Phi_1=\begin{pmatrix}1&1\\-1&-1\end{pmatrix},\qquad \ker\Phi_1=\langle(1,-1)\rangle\cong\mathbb Z,\qquad \operatorname{coker}\Phi_1=\mathbb Z^2/\langle(1,-1)\rangle\cong\mathbb Z .
$$
In degree $0$ the matrix is the same, because each of the two components of $U\cap V$ goes to the point class of $U$ and minus that of $V$.

- *Degree 2.* $H_2(U)\oplus H_2(V)=0$, so $H_2(T)\cong\ker\Phi_1\cong\mathbb Z$.
- *Degree 1.* Exactness gives $0\to\operatorname{coker}\Phi_1\to H_1(T)\to\ker\Phi_0\to0$, that is $0\to\mathbb Z\to H_1(T)\to\mathbb Z\to0$. The last group is free, so the sequence splits: $H_1(T)\cong\mathbb Z^2$.
- *Degree 0.* $H_0(T)\cong\operatorname{coker}\Phi_0\cong\mathbb Z$, as expected of a path-connected space.

*Check.* The alternating sum of the ranks is $1-2+1=0$. Exactness also forces $\chi(X)=\chi(U)+\chi(V)-\chi(U\cap V)$ for the [Euler characteristic](simplicial-complexes-and-euler-characteristic.md) when the groups have finite rank, and here it reads $0+0-0=0$.

## Other surfaces, and torsion

**Genus $g\ge1$.** Let $V$ be an open disc in the closed orientable surface $\Sigma_g$ and let $U$ be the surface minus a smaller closed disc inside $V$. Then $U$ deforms onto $2g$ circles joined at a point, so $H_1(U)=\mathbb Z^{2g}$, and $U\cap V$ deforms onto a circle $z$. In $U$, the circle $z$ runs along the word $\prod_k a_kb_ka_k^{-1}b_k^{-1}$ of the [polygon](classification-of-surfaces.md). In homology the letters commute, so its class is $0$ and $\Phi_1=0$. Hence $H_2(\Sigma_g)\cong\ker\Phi_1\cong\mathbb Z$. The map $\Phi_0$ is injective because the overlap is connected, so $H_1(\Sigma_g)\cong\operatorname{coker}\Phi_1=\mathbb Z^{2g}$. For $g=1$ we recover the torus.

**Klein bottle.** It is the union of two Möbius bands glued along their edges, thickened a little to be open. Each band deforms onto its central circle, and the overlap deforms onto the common edge, which runs twice around each centre. With suitable orientations $\Phi_1(1)=(2,-2)$. This is injective, so $H_2=0$. The cokernel $\mathbb Z^2/\langle(2,-2)\rangle$ has basis classes $(1,0)$, of infinite order, and $(1,-1)$, of order $2$; thus $H_1\cong\mathbb Z\oplus\mathbb Z/2$.

The example shows that the groups alone are not enough. In both cases $\Phi_1$ starts from $\mathbb Z$, yet the map $0$ and the map $(2,-2)$ lead to different surfaces.

## Common mistakes and where it leads

- *Ignoring the maps.* Knowing that the groups in the sequence are $\mathbb Z^2$ and $\mathbb Z^2$ does not make $\Phi$ an isomorphism; for the torus it has rank $1$.
- *Pieces that are not open.* Write the circle as one point $q$ and its complement, an open arc. Both are contractible and the overlap is empty, so the sequence would give $H_1(S^1)=0$ and $H_0(S^1)\cong\mathbb Z^2$, both wrong. The set $\{q\}$ is not open.
- *Splitting without a reason.* An extension $0\to A\to M\to C\to0$ splits when $C$ is free; in general it need not.

A similar cutting for loops, with a connected overlap, is the [Seifert-van Kampen theorem](seifert-van-kampen-theorem.md). The homology of spheres leads to the [Brouwer fixed point theorem](brouwer-fixed-point-theorem.md) and to the [degree of a map](degree-of-a-map.md). With arrows reversed, the same sequence computes [cohomology](cohomology.md).
