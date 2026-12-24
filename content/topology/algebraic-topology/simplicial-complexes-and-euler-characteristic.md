---
id: topology/algebraic-topology/simplicial-complexes-and-euler-characteristic
title: "Simplicial complexes and Euler characteristic"
summary: "Spaces built from triangles, and an alternating count that does not depend on the triangulation."
prerequisites: [topology/general-topology/subspaces-products-and-quotients]
tags: [algebraic-topology, simplicial-complex, euler-characteristic]
aliases: [complessi simpliciali, caratteristica di Eulero, triangolazione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Euler characteristic"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Euler_characteristic"
    license: "CC-BY-SA-4.0"
    note: "Alternating sum over simplices, homotopy invariance through homology, values for spheres, torus and projective plane, inclusion-exclusion."
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on cellular homology, section Euler characteristic via Betti numbers: independence of the decomposition."
---

Many spaces can be built from points, segments, triangles, tetrahedra and their higher cousins, glued along whole faces. Such a description is finite, so one can count. Vertices minus edges plus triangles, continued with alternating signs, is the remarkable count: refining the pieces changes the separate numbers but not the alternating sum. A cube, a tetrahedron and a football all give two.

## Simplices and complexes

Points $v_0,\dots,v_n\in\mathbb R^N$ are *affinely independent* if the vectors $v_1-v_0,\dots,v_n-v_0$ are linearly independent. Their convex hull
$$
\sigma=\Big\{\sum_{i=0}^nt_iv_i:\ t_i\ge0,\ \sum_{i=0}^nt_i=1\Big\}
$$
is an **$n$-simplex**, of dimension $n$: a point, a segment, a triangle, a tetrahedron for $n=0,1,2,3$. The simplex spanned by a non-empty subset of the vertices is a **face** of $\sigma$.

A finite **simplicial complex** is a finite set $K$ of simplices in some $\mathbb R^N$ such that

1. every face of a simplex of $K$ belongs to $K$;
2. the intersection of two simplices of $K$ is either empty or a face of both.

Its *polyhedron* $|K|$ is the union of its simplices, with the [subspace topology](../general-topology/subspaces-products-and-quotients.md) of $\mathbb R^N$. A **triangulation** of a space $X$ is a complex $K$ with a [homeomorphism](../general-topology/continuous-maps-and-homeomorphisms.md) $|K|\to X$. Since $|K|$ is a finite union of compact sets, a space with a finite triangulation is [compact](../general-topology/compactness.md).

By condition 2 a simplex is determined by its set of vertices. So one can forget $\mathbb R^N$ and list the vertex sets: an *abstract* complex is a finite family of non-empty finite sets, closed under passing to non-empty subsets. Each abstract complex with $m$ vertices is realised inside a simplex with $m$ vertices, by taking the faces it lists.

## Euler characteristic

Let $c_n$ be the number of $n$-simplices of $K$. The **Euler characteristic** is
$$
\chi(K)=\sum_{n\ge0}(-1)^nc_n=c_0-c_1+c_2-\cdots
$$

**Theorem (invariance).** If $K$ and $L$ are finite complexes with homeomorphic polyhedra, or more generally polyhedra that are [homotopy equivalent](homotopy.md), then $\chi(K)=\chi(L)$.

Hence $\chi(X)$ makes sense for a space $X$ with a finite triangulation. We do not prove the theorem here. The [homology](homology.md) page proves that $\chi(K)$ is the alternating sum of the ranks of the homology groups, and quotes the invariance of those groups. What can be proved by counting is the behaviour of $\chi$ under elementary moves.

**Inclusion and exclusion.** If $K$ and $L$ are subcomplexes of one complex, then $\chi(K\cup L)=\chi(K)+\chi(L)-\chi(K\cap L)$. *Proof.* In each dimension the number of simplices in the union is the number in $K$ plus the number in $L$, minus those counted twice. Take the alternating sum. $\blacksquare$

**Collapse.** Suppose $\tau$ is a face of $\sigma$ with $\dim\tau=\dim\sigma-1$, and the simplices of $K$ containing $\tau$ are just $\tau$ and $\sigma$. Removing both leaves a complex with the same $\chi$. *Proof.* No remaining simplex has $\sigma$ as a face, since it would contain $\tau$. So the rest is still a complex. The count changes by $-(-1)^{n}-(-1)^{n-1}=0$, with $n=\dim\sigma$. $\blacksquare$

**Subdivision of a triangle.** Take a triangle of a complex of dimension two and join a new interior point to its corners. This adds one vertex and three edges, and replaces one triangle by three. The change is $1-3+2=0$.

## Spheres

A full $n$-simplex has $\binom{n+1}{k+1}$ faces of dimension $k$. From $(1-1)^{n+1}=0$,
$$
\chi(\Delta^n)=\sum_{k=0}^n(-1)^k\binom{n+1}{k+1}=1-(1-1)^{n+1}=1 .
$$
The same value holds for each polyhedron that is contractible, by the theorem. The boundary of $\Delta^{n+1}$ is homeomorphic to the sphere $S^n$, through radial projection from an interior point. It lacks just the simplex of dimension $n+1$, so
$$
\chi(S^n)=1-(-1)^{n+1}=1+(-1)^n ,
$$
which is $2$ for even $n$ and $0$ for odd $n$. For $n=2$ this is the tetrahedron, $4-6+4=2$. For a cube, whose faces are not triangles, one draws a diagonal in each of the six squares. This adds six edges and six faces, so the sum is unchanged: $8-12+6=2$ and $8-18+12=2$.

## Worked example: a torus with seven vertices

Take the integers modulo $7$ as vertices, and as triangles the sets
$$
\{i,\,i+1,\,i+3\},\qquad\{i,\,i+2,\,i+3\},\qquad i=0,\dots,6 \pmod 7 .
$$
That makes $14$ triangles. The figure lays them out in a strip. Its bottom edge reads $0,1,\dots,6,0$ and its top edge reads $3,4,5,6,0,1,2,3$. Edges with the same labels are glued: the two slanted ends $\{0,3\}$ together, and each bottom edge to the top edge with the same two numbers. The first gluing gives a cylinder; the second joins its two boundary circles, with a shift and the same direction of travel, and gives a torus.

![Fourteen triangles on seven vertices. Equal labels are the same vertex; gluing the ends gives a cylinder, gluing top to bottom gives a torus.](../../../figures/topology/algebraic-topology/seven-vertex-torus.svg)

Each pair $\{i,j\}$ of distinct vertices is an edge, because the differences $1$, $2$ and $3$ all occur, and up to sign these are all the non-zero differences modulo $7$. So there are $\binom72=21$ edges and
$$
\chi(T^2)=7-21+14=0 .
$$
*Check.* In a closed surface each edge lies on two triangles, so $3c_2=2c_1$. Here $42=42$.

This torus cannot be made with fewer vertices. From $3c_2=2c_1$ we get $\chi=c_0-\frac13c_1$, so $c_1=3(c_0-\chi)$. Two vertices span at most one edge, hence $c_1\le\frac12c_0(c_0-1)$. With $\chi=0$ this reads $6c_0\le c_0(c_0-1)$, that is $c_0\ge7$. With $\chi=2$ it reads $c_0^2-7c_0+12\ge0$, or $(c_0-3)(c_0-4)\ge0$. The tetrahedron meets the bound with equality.

## Common mistakes

- *Two triangles are not enough.* Cutting a square along a diagonal and then gluing opposite sides gives the count $1-3+2=0$, the right number. But all the vertices have become one point, so this is not a simplicial complex: a triangle is no longer determined by its vertices. More general decompositions into cells allow it, and the theorem extends to them.
- *Overlapping pieces.* If two triangles meet along half an edge, condition 2 fails and the count is meaningless.
- *Believing that $\chi$ decides everything.* The circle and the torus both have $\chi=0$. Even among closed surfaces the torus and the Klein bottle agree.
- *Adding instead of using the overlap.* Two segments that share an end have $\chi=1+1-1=1$, not $2$.

## Where it leads

Together with orientability, $\chi$ identifies a closed surface: this is the [classification of surfaces](classification-of-surfaces.md). The number is refined by [homology](homology.md), which replaces it by a list of groups. In geometry the *Gauss-Bonnet theorem* computes $\chi$ as an integral of curvature.
