---
id: topology/algebraic-topology/homology
title: "Homology"
summary: "Counting holes of each dimension with cycles that are not boundaries, computed for simple spaces."
prerequisites: [topology/algebraic-topology/simplicial-complexes-and-euler-characteristic, abstract-algebra/groups/finitely-generated-abelian-groups]
tags: [algebraic-topology, homology, betti-numbers]
aliases: [omologia, omologia simpliciale, numeri di Betti]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapters on singular and cellular homology: chains, boundary, cycles modulo boundaries, spheres, torus, Euler characteristic through Betti numbers."
---

How do you recognise a hole without standing outside the space? Look for something closed that ought to be the edge of a region, but is not, because the region is missing. A loop around a hole is closed and bounds nothing; the surface of a hollow ball is closed and bounds nothing. Homology takes closed objects of each dimension, declares those that are boundaries to be zero, and counts what is left.

## Chains and boundaries

Let $K$ be a finite [simplicial complex](simplicial-complexes-and-euler-characteristic.md) and choose an order of its vertices. Write $[v_0,\dots,v_n]$ for an $n$-simplex with its vertices in increasing order. The group of **$n$-chains** $C_n(K)$ consists of the formal sums $\sum_ja_j\sigma_j$ with $a_j\in\mathbb Z$ and $\sigma_j$ the $n$-simplices of $K$. It is a free abelian group whose rank is the number $c_n$ of $n$-simplices. The **boundary** is the homomorphism $\partial_n:C_n(K)\to C_{n-1}(K)$ with
$$
\partial_n[v_0,\dots,v_n]=\sum_{i=0}^n(-1)^i[v_0,\dots,\widehat{v_i},\dots,v_n],
$$
where the hat means that $v_i$ is omitted, and $\partial_0=0$. For example $\partial[a,b]=[b]-[a]$ and $\partial[a,b,c]=[b,c]-[a,c]+[a,b]$, the three sides walked in a circle.

**Theorem.** $\partial_{n-1}\circ\partial_n=0$.

*Proof.* In $\partial\partial[v_0,\dots,v_n]$ each term omits two vertices $v_i,v_j$ with $i<j$, and it arises in two ways. If $v_j$ goes first, with sign $(-1)^j$, then $v_i$ still has position $i$ and contributes $(-1)^i$: total $(-1)^{i+j}$. If $v_i$ goes first, with sign $(-1)^i$, then $v_j$ has moved to position $j-1$: total $(-1)^{i+j-1}$. The two terms cancel. $\blacksquare$

## The homology groups

A chain $z$ with $\partial z=0$ is a **cycle**, and a chain of the form $\partial c$ is a **boundary**. By the theorem the boundaries $B_n=\operatorname{im}\partial_{n+1}$ form a subgroup of the cycles $Z_n=\ker\partial_n$. The **$n$-th homology group** is the [quotient](../../abstract-algebra/groups/quotient-groups-and-homomorphisms.md)
$$
H_n(K)=Z_n/B_n .
$$
Two cycles are *homologous* if they differ by a boundary. Since $Z_n$ is a subgroup of a free abelian group of finite rank, $H_n(K)$ is a [finitely generated abelian group](../../abstract-algebra/groups/finitely-generated-abelian-groups.md), so
$$
H_n(K)\cong\mathbb Z^{b_n}\oplus(\text{finite group}).
$$
The rank $b_n$ is the $n$-th **Betti number**, and the finite part is called torsion.

We quote one result without proof: $H_n(K)$ depends, up to isomorphism, on the space $|K|$ alone, and in fact only on its [homotopy](homotopy.md) type. The usual proof introduces singular homology, where arbitrary continuous maps of simplices replace the simplices of $K$, and shows that the two theories agree.

*Dimension zero.* All vertices are cycles, and an edge $[a,b]$ makes $a$ and $b$ homologous. So vertices joined by a chain of edges have the same class. The sum of the coefficients over one connected component is unchanged by boundaries, so these classes are independent for different components. Therefore $H_0(K)\cong\mathbb Z^r$, where $r$ is the number of components.

## Cones and spheres

**Lemma.** Suppose $K$ is a cone: it has a vertex $v$ such that adding $v$ to the vertices of any simplex of $K$ gives a simplex of $K$. Then $H_n(K)=0$ for $n\ge1$.

*Proof.* Order the vertices with $v$ first. Define $P:C_n(K)\to C_{n+1}(K)$ by $P[v_0,\dots,v_n]=[v,v_0,\dots,v_n]$ if $v_0\ne v$, and $P=0$ on simplices containing $v$. For $n\ge1$ we claim
$$
\partial P\sigma+P\partial\sigma=\sigma .
$$
If $v$ is not in $\sigma$, omitting $v$ from $P\sigma$ gives $\sigma$, and omitting the other vertices gives $-P\partial\sigma$. If $\sigma=[v,w_1,\dots,w_n]$, then $P\sigma=0$, and in $\partial\sigma$ the one term without $v$ is $[w_1,\dots,w_n]$, so $P\partial\sigma=\sigma$. Now if $\partial z=0$, then $z=\partial(Pz)$ is a boundary. $\blacksquare$

**Theorem.** Let $S$ be the boundary of an $(m+1)$-simplex $\Delta$, a triangulated sphere of dimension $m\ge1$. Then $H_0(S)\cong\mathbb Z$, $H_m(S)\cong\mathbb Z$, and the other groups are zero.

*Proof.* $\Delta$ with its faces is a cone, and $S$ has the same simplices except the top one. For $1\le n<m$ the groups $C_{n+1},C_n,C_{n-1}$ of $S$ and $\Delta$ coincide, so $H_n(S)=H_n(\Delta)=0$. For $n=m$ there are no $(m+1)$-chains in $S$, so $H_m(S)=Z_m(S)=Z_m(\Delta)$, and by the lemma this equals $B_m(\Delta)$, the set of multiples of $\partial\Delta$. Since $\partial\Delta\ne0$ in a free group, this is a copy of $\mathbb Z$. Finally $S$ is connected. $\blacksquare$

So the spheres $S^m$ and $S^k$ with $m,k\ge1$ and $m\ne k$ are not homotopy equivalent, once the invariance quoted above is granted.

## Worked example: a ring of six triangles

Take an outer triangle with vertices $0,1,2$ and an inner one with vertices $3,4,5$, and fill the region between them by
$$
\{0,1,3\},\ \{1,3,4\},\ \{1,2,4\},\ \{2,4,5\},\ \{0,2,5\},\ \{0,3,5\}.
$$
The outer loop $z=[0,1]+[1,2]-[0,2]$ and the inner loop $z'=[3,4]+[4,5]-[3,5]$ are cycles. Orient all six triangles counterclockwise and add their boundaries. Each inner edge between two triangles is walked in both directions and cancels, and what remains is $z-z'$. So $z$ and $z'$ are homologous: they go around the same hole.

![A ring of six triangles, all oriented counterclockwise. Their total boundary is the outer cycle (red) minus the inner cycle (blue).](../../../figures/topology/algebraic-topology/homologous-cycles.svg)

Now the ranks. There are $6$ vertices, $12$ edges and $6$ triangles. The ring is connected, so $b_0=1$ and $\operatorname{rank}\partial_1=6-1=5$; the cycles $Z_1$ have rank $12-5=7$. If $\partial_2c=0$, a triangle with a boundary edge must have coefficient zero, since no other triangle can cancel that edge. Each of the six has one edge on the outer or inner loop, so $\partial_2$ is injective and has rank $6$. Hence $b_1=7-6=1$ and $b_2=0$: one hole. If the inner triangle is filled in, $z'$ becomes a boundary, the rank of $\partial_2$ rises to $7$ and $b_1$ drops to $0$.

## Betti numbers and Euler characteristic

**Theorem.** $\chi(K)=\sum_n(-1)^nb_n$.

*Proof.* Let $r_n=\operatorname{rank}\partial_n$. Then $Z_n$ has rank $c_n-r_n$ and $b_n=c_n-r_n-r_{n+1}$. In the alternating sum each $r_n$ with $n\ge1$ appears once with sign $-(-1)^n$, from $b_n$, and once with sign $-(-1)^{n-1}$, from $b_{n-1}$. These cancel, leaving $\sum_n(-1)^nc_n$. $\blacksquare$

*Check.* The ring has $6-12+6=0=1-1+0$. The torus with $7$ vertices, $21$ edges and $14$ triangles has boundary ranks $r_1=6$ and $r_2=13$, so $b_0,b_1,b_2=1,2,1$ and $\chi=0$.

## Common mistakes and where it leads

- *Confusing $H_1$ with $\pi_1$.* In the [fundamental group](fundamental-group.md) order matters; in $H_1$ chains are added and order is lost. For the figure eight one is free on two letters, the other is $\mathbb Z^2$.
- *Forgetting torsion.* For the projective plane $H_1\cong\mathbb Z/2$: a loop that bounds nothing although twice it does. Its Betti numbers $1,0,0$ do not show this.
- *Mixing signs.* Without the alternating signs $\partial\partial$ is not zero over $\mathbb Z$.

The [classification of surfaces](classification-of-surfaces.md) can be read from $H_1$ and $H_2$. The *Mayer-Vietoris sequence* computes the homology of a union, and the *Brouwer fixed point theorem* follows from the homology of spheres.
