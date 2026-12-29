---
id: geometry/euclidean-geometry/regular-polyhedra
title: "Regular polyhedra"
summary: "Why there are exactly five Platonic solids, their duality and their symmetry groups."
prerequisites: [geometry/euclidean-geometry/triangles, discrete-mathematics/graph-theory/planar-graphs]
tags: [polyhedra, platonic-solids, symmetry]
aliases: ["poliedri regolari", "solidi platonici"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Platonic solid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Platonic_solid"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition, the table of vertices, edges and faces, both classification arguments, duality and the orders of the symmetry groups"
---

In the plane there is a regular polygon with any number of sides from three upwards. One might expect the same freedom in space, with solids built from ever more equal faces. Instead the list stops after five: the tetrahedron, the cube, the octahedron, the dodecahedron and the icosahedron. The reason is that several flat faces must fit around each corner and still leave room to fold, and regular polygons with many sides are too wide for that. This page proves that nothing else can occur, builds the five solids, and describes how they pair up and how they can be turned onto themselves.

## Definition

A *regular polyhedron*, or *Platonic solid*, is a convex polyhedron whose faces are congruent regular polygons, with the same number of faces meeting at every vertex. Let $p$ be the number of sides of each face and $q$ the number of faces at each vertex. The pair $\{p,q\}$ is the *Schläfli symbol*. Here $p\ge3$, and $q\ge3$ because two faces alone cannot enclose a corner of a solid. Write $V$, $E$ and $F$ for the numbers of vertices, edges and faces.

![The five regular polyhedra with their Schläfli symbols. Hidden edges are dashed.](../../../figures/geometry/euclidean-geometry/five-regular-polyhedra.svg)

## At most five symbols

**Theorem.** The symbol of a regular polyhedron is one of $\{3,3\}$, $\{4,3\}$, $\{3,4\}$, $\{5,3\}$, $\{3,5\}$.

*Proof.* Count pairs formed by an edge and a face containing it. Each face has $p$ edges and each edge lies on two faces, so $pF=2E$. Count pairs formed by an edge and one of its ends. Each vertex has $q$ edges, as many as its faces, and each edge has two ends, so $qV=2E$.

Project the edges from an interior point onto a sphere around the solid, and then from a point of the sphere inside a face onto a plane. The result is a connected [planar graph](../../discrete-mathematics/graph-theory/planar-graphs.md) with the same $V$, $E$ and $F$, so Euler's formula $V-E+F=2$ holds. Substituting $V=2E/q$ and $F=2E/p$ and dividing by $2E$,
$$
\frac1p+\frac1q=\frac12+\frac1E .
$$
Since $E>0$, we need $\frac1p+\frac1q>\frac12$. Multiplying by $2pq$ and rearranging, this is the same as
$$
(p-2)(q-2)<4 .
$$
Both factors are positive integers. Their product is $1$, $2$ or $3$, so the pair $(p-2,\,q-2)$ is $(1,1)$, $(2,1)$, $(1,2)$, $(3,1)$ or $(1,3)$. These are the five symbols. $\blacksquare$

The proof also gives the numbers. Solving for $E$,
$$
E=\frac{2pq}{4-(p-2)(q-2)},\qquad V=\frac{2E}{q},\qquad F=\frac{2E}{p}.
$$

| Solid | $\{p,q\}$ | $V$ | $E$ | $F$ |
|---|---|---|---|---|
| Tetrahedron | $\{3,3\}$ | 4 | 6 | 4 |
| Cube | $\{4,3\}$ | 8 | 12 | 6 |
| Octahedron | $\{3,4\}$ | 6 | 12 | 8 |
| Dodecahedron | $\{5,3\}$ | 20 | 30 | 12 |
| Icosahedron | $\{3,5\}$ | 12 | 30 | 20 |

There is an older route through angles. At a vertex of a convex solid the face angles add up to less than $360^\circ$. The interior angle of a regular $p$-gon is $180^\circ(p-2)/p$, by cutting it into [triangles](triangles.md). Three hexagons already make $3\cdot120^\circ=360^\circ$, which is flat. So the faces are triangles, three, four or five to a vertex, or squares or pentagons, three to a vertex.

## All five exist

A symbol that passes the count need not come from a solid, so the solids must be exhibited.

**Cube, tetrahedron, octahedron.** The cube has vertices $(\pm1,\pm1,\pm1)$. Its vertices $(1,1,1)$, $(1,-1,-1)$, $(-1,1,-1)$, $(-1,-1,1)$ are at mutual distance $2\sqrt2$, so they form a regular tetrahedron. The centres of the six faces, $(\pm1,0,0)$, $(0,\pm1,0)$, $(0,0,\pm1)$, are the vertices of an octahedron. It has one equilateral face of side $\sqrt2$ in each of the eight octants.

**Icosahedron.** Let $\varphi=(1+\sqrt5)/2$, so that $\varphi^2=\varphi+1$. Take the twelve points
$$
(0,\pm1,\pm\varphi),\qquad(\pm1,\pm\varphi,0),\qquad(\pm\varphi,0,\pm1).
$$
A face of their convex hull is found by choosing a direction and seeing which points lie farthest along it. In the direction $(1,1,1)$ the largest value of $x+y+z$ is $1+\varphi$. It is attained at exactly three points, $(0,1,\varphi)$, $(1,\varphi,0)$ and $(\varphi,0,1)$. The squared distance between the first two is
$$
1+(\varphi-1)^2+\varphi^2=2+2\varphi^2-2\varphi=4,
$$
and the other two distances are equal to it, because a cyclic shift of the coordinates permutes the three points. So this face is an equilateral triangle of side $2$. Changing signs gives eight such faces.

In the direction $(\varphi,0,\varphi^3)$ the largest value is $\varphi^4$, attained at exactly $(0,1,\varphi)$, $(0,-1,\varphi)$ and $(\varphi,0,1)$, again at mutual distance $2$. Signs and cyclic shifts give twelve faces of this kind, for a total of twenty. Every point has exactly five others at distance $2$. We checked with a computer that these twenty directions each touch the hull in three points, and that there are thirty pairs at distance $2$. The twenty triangles have $60$ sides, and each of the thirty pairs can be a side of at most two faces. So every side is shared by two of the triangles, the surface closes up, and no face is missing. Five edges, and so five faces, meet at each vertex.

**Dodecahedron.** Join the centres of the faces of the icosahedron, as explained next. We checked with a computer that the five centres around each vertex lie in one plane, form a regular pentagon and span a face of the convex hull of all twenty centres.

We have shown that five symbols are possible and that each is realised. It is also true that two regular polyhedra with the same symbol are similar. That follows from two facts which we do not prove: the symbol determines how the faces are joined, and a rigidity theorem of Cauchy says that the joined faces then determine a convex polyhedron up to congruence.

## Duality

Mark the centre of each face of a regular polyhedron, and join the centres of faces that share an edge. The $q$ faces around a vertex give a regular $q$-gon, because a rotation about the axis through that vertex permutes them cyclically (a symmetry we use without proof), and there are $p$ of these around each marked centre. The result is a regular polyhedron with symbol $\{q,p\}$, the *dual*. Vertices and faces change places, and the number of edges stays the same.

The cube and the octahedron are dual, as the coordinates above show, and so are the dodecahedron and the icosahedron. The tetrahedron is its own dual. This explains the symmetry of the table, where the rows with $E=12$ and $E=30$ come in pairs with $V$ and $F$ exchanged. Taking the dual twice gives a smaller copy of the original solid, not the original itself.

## Symmetry groups

A rotation that carries the solid to itself fixes its centre. It is determined by the images of the two ends of one edge, because these ends and the centre do not lie on a line. An edge with a direction can go to at most $2E$ directed edges, so there are at most $2E$ rotations. This bound is reached for all five solids, a fact we check below only for the cube: $12$ for the tetrahedron, $24$ for the cube and octahedron, $60$ for the other two. Including reflections doubles the number.

We check the cube by listing axes. There is the identity. The three axes through opposite faces give $3\cdot3=9$ rotations. The four diagonals give $4\cdot2=8$, and the six axes through midpoints of opposite edges give $6$. The total is $1+9+8+6=24$. For the icosahedron the count agrees: it has six axes through vertices, ten through faces and fifteen through edges, so $1+6\cdot4+10\cdot2+15=60$.

**Proposition.** The rotation group of the cube is isomorphic to $S_4$, the group of permutations of four objects.

*Proof.* The group [acts](../../abstract-algebra/groups/group-actions.md) on the four diagonals, which gives a homomorphism to $S_4$. Suppose a rotation $R$ keeps every diagonal in place. Let $v_1,\dots,v_4$ be the four vertices of the tetrahedron above, one on each diagonal. Then $Rv_i=\varepsilon_iv_i$ with $\varepsilon_i=\pm1$. Since $v_1+v_2+v_3+v_4=0$, applying $R$ gives $\sum\varepsilon_iv_i=0$. Any three of the $v_i$ are linearly independent, so up to a factor this is their one linear relation, and all $\varepsilon_i$ are equal. Hence $R=\pm I$. The map $-I$ has determinant $-1$ and is not a rotation, so $R=I$. The homomorphism is injective, and both groups have $24$ elements. $\blacksquare$

A solid and its dual have the same symmetries, so the octahedron gives $S_4$ too. The rotations of the tetrahedron form $A_4$, the even permutations of its vertices. Those of the icosahedron form $A_5$, the simple group that appears in the [insolvability of the quintic](../../abstract-algebra/fields-and-galois-theory/insolvability-of-the-quintic.md); we state this without proof.

## Common mistakes and where it leads

**Dropping the condition on vertices.** Glue two regular tetrahedra along a face. The solid is convex, with six congruent equilateral faces, but it is not regular: three faces meet at two of its vertices and four at the other three. Here $V-E+F=5-9+6=2$, as Euler's formula requires.

**Forgetting convexity.** Star-shaped solids with regular faces that cross each other exist, and are not on the list.

**Reading too much into equality.** The symbols $\{4,4\}$, $\{3,6\}$ and $\{6,3\}$ have $(p-2)(q-2)=4$. They are not solids but the regular tilings of the plane. When the product exceeds $4$ the pattern lives in the [hyperbolic plane](hyperbolic-geometry.md), while the five solids, projected from their centre, are tilings of the [sphere](spherical-geometry.md).

The rotation groups are used in [counting up to symmetry](../../discrete-mathematics/combinatorics/counting-up-to-symmetry.md), for instance to count the colourings of a cube.
