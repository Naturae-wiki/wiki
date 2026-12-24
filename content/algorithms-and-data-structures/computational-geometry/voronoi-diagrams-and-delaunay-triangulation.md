---
id: algorithms-and-data-structures/computational-geometry/voronoi-diagrams-and-delaunay-triangulation
title: Voronoi diagrams and Delaunay triangulation
summary: Dividing the plane by nearest site, and the dual triangulation, whose circles are empty and which avoids thin triangles as far as possible.
prerequisites: [algorithms-and-data-structures/computational-geometry/convex-hull, discrete-mathematics/graph-theory/planar-graphs]
tags: [algorithms, computational-geometry]
aliases: [diagramma di Voronoi, triangolazione di Delaunay, tassellazione di Dirichlet]
references:
  - title: "Delaunay triangulation and Voronoi diagram"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/delaunay.md
    license: CC-BY-SA-4.0
    note: Checked the definitions, the duality and its degenerate cases, the max-min angle, the spanning tree property and the O(n log n) construction.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Mark the post offices of a city on a map and colour each place according to the office nearest to it. The map splits into regions, one for each office, with straight borders. This is a Voronoi diagram. Now join two offices with a segment whenever their regions share a border. The segments form a net of triangles, the Delaunay triangulation, and among all the ways to join the same points into triangles it is the one that best avoids thin slivers. The two drawings hold the same information: from either, the other can be read off.

## Definition of the Voronoi diagram

Let $p_1, \dots, p_n$ be distinct points of the plane, called **sites**. The **cell** of $p_i$ is the set of points at least as near to $p_i$ as to any other site:

$$
V_i = \{\, x : |x - p_i| \le |x - p_j| \text{ for every } j \,\}.
$$

For a single $j$, the condition describes the side of the perpendicular bisector of $p_ip_j$ that contains $p_i$: squaring, $|x-p_i|^2 \le |x-p_j|^2$ loses its term $|x|^2$ and becomes linear in $x$. So $V_i$ is an intersection of $n-1$ half-planes. It is therefore convex, bounded by straight pieces, and possibly unbounded.

A **Voronoi edge** consists of points with exactly two nearest sites. A **Voronoi vertex** has three or more nearest sites, all at the same distance, so it is the centre of a circle through them. No site lies inside this circle, since it would be nearer to the centre. In this page the sites are in **general position**: they are not all on one line, and no four lie on one circle. Then each Voronoi vertex has exactly three nearest sites.

The unbounded cells belong to the sites on the boundary of the [convex hull](convex-hull.md). From a site on the hull one can walk to infinity outwards, perpendicular to a supporting line, and that site remains a nearest one; from an interior site, any direction eventually brings some hull vertex nearer.

## The dual triangulation

Draw a segment between $p_i$ and $p_j$ whenever their cells share a Voronoi edge. A Voronoi vertex, where three cells meet, corresponds to a triangle. The result is the **Delaunay triangulation**, and it can be described without mentioning the cells.

**Empty circle property.** Three sites form a Delaunay triangle exactly when no other site lies inside or on the circle through them. Two sites are joined by a Delaunay edge exactly when some circle through both has no other site inside or on it.

Both statements only translate the definition. A circle through three sites with nothing else inside or on it has a centre whose nearest sites are exactly those three, that is, a Voronoi vertex. A circle through two sites with nothing else has a centre whose nearest sites are exactly those two, that is, a point of their common Voronoi edge. Each argument can be read backwards.

Two edges cannot cross. Suppose $ab$ and $cd$ crossed, each with its empty circle. Then $c$ and $d$ are outside the first circle and $a$ and $b$ outside the second. If the two discs do not overlap, neither do the segments. Neither disc contains the other, so if they overlap the circles meet in two points, on a line $\ell$. The part of the first disc outside the second is on one side of $\ell$, and the part of the second outside the first is on the other. So $a, b$ are on one side and $c, d$ on the other, and the segments do not cross.

The triangulation is thus a [planar graph](../../discrete-mathematics/graph-theory/planar-graphs.md) that fills the convex hull. If $h$ sites are on the boundary of the hull, let $t$ be the number of triangles and $e$ of edges. Each triangle has three sides and the outer face has $h$, and each edge is counted twice, so $3t + h = 2e$. Euler's formula $n - e + (t+1) = 2$ then gives

$$
t = 2n - 2 - h, \qquad e = 3n - 3 - h.
$$

The size is linear in $n$, although there are about $n^2/2$ bisectors.

## Why it avoids thin triangles

Take two triangles with a common side $ac$ that together form a convex quadrilateral $abcd$. The quadrilateral could also be divided by the other diagonal $bd$; replacing one with the other is a **flip**. By the inscribed angle theorem, $d$ lies inside the circle through $a$, $b$, $c$ exactly when the angles at $b$ and at $d$ add up to more than $180°$. In that case $ac$ is called illegal, and flipping it makes the edge legal, because the other two angles add up to less than $180°$.

Flipping an illegal edge increases the smallest of the six angles of the two triangles. To see why, look at the angles after the flip. Each of the four parts into which $bd$ cuts the corners at $b$ and $d$ sees one side of the quadrilateral. Before the flip that same side was seen, from another corner, under an angle at $a$ or at $c$. For the side $ab$, the old viewpoint $c$ is on the circle $abc$ and the new one $d$ is inside it, on the same side of $ab$, so the new angle is larger. The other three sides are alike, since $b$ is also inside the circle $acd$. The two remaining new angles are the whole corners at $a$ and $c$, each larger than the parts it was divided into. So each of the six new angles exceeds some old one.

A finite set of sites has finitely many triangulations, and no flip sequence can return to an earlier one because the list of all angles, sorted from the smallest and compared as in a dictionary, always increases. (An illegal edge can always be flipped: if $d$ is inside the circle $abc$, across $ac$ from $b$, the quadrilateral is convex.) So flipping illegal edges ends, with every edge legal. A triangulation in which every edge is legal is the Delaunay one (a classical theorem of Delaunay, not proved here: if the circle test holds across every edge, every circle is empty). Consequently the Delaunay triangulation maximises the smallest angle over all triangulations of the sites.

## A worked example

Take four sites $A(0,0)$, $B(4,-2)$, $C(8,0)$, $D(4,3)$, which form a convex quadrilateral. Which diagonal is Delaunay, $AC$ or $BD$?

Try $AC$, with the triangle $ACD$. The centre of its circle is $(4, y)$ with $16 + y^2 = (3-y)^2$, so $y = -\tfrac76$, and the radius is $3 + \tfrac76 = \tfrac{25}{6} \approx 4.17$. The distance from the centre to $B$ is $2 - \tfrac76 = \tfrac56$, so $B$ is well inside and $AC$ is illegal.

Try $BD$, with the triangle $ABD$. The points equidistant from $B$ and $D$ have $y = \tfrac12$. Equal distance from $A$ and $D$ gives $x^2 + \tfrac14 = (x-4)^2 + \tfrac{25}{4}$, so $x = \tfrac{22}{8} = 2.75$, and the squared radius is $7.8125$. The squared distance to $C$ is $5.25^2 + 0.25 = 27.8125$, so $C$ is outside. By symmetry the triangle $BCD$ has centre $(5.25, 0.5)$. The diagonal is $BD$, and the two centres are Voronoi vertices, joined by the edge between the cells of $B$ and $D$ on the line $y = \tfrac12$.

The angles confirm the choice. With $AC$ the smallest is the angle at $A$ of the triangle $ABC$, $\arctan\tfrac12 \approx 26.6°$. With $BD$ the triangle $ABD$ has angles $63.4°$, $63.4°$ and $53.1°$, so the smallest is $53.1°$.

The figure adds a fifth site $E(10,6)$. All five sites are on the hull, so the formulas give $t = 10 - 2 - 5 = 3$ and $e = 15 - 3 - 5 = 7$. The third triangle is $CED$, with centre $(7.5, 3.5)$.

![The Voronoi diagram, dashed, and the Delaunay triangulation, solid, of five sites. The three small squares are the Voronoi vertices (2.75, 0.5), (5.25, 0.5) and (7.5, 3.5); the dotted circle around the first passes through A, B, D and contains no other site.](../../../figures/algorithms-and-data-structures/computational-geometry/voronoi-delaunay.svg)

The definition gives at once a slow but reliable program, which tests every triple against every other site in $O(n^4)$ time. With integer coordinates it is exact: the sign of a determinant tells whether a point is inside the circle.

```python
from itertools import combinations

def in_circle(a, b, c, d):
    """> 0 if d is inside the circle through a, b, c (any orientation)."""
    rows = [(p[0]-d[0], p[1]-d[1], (p[0]-d[0])**2 + (p[1]-d[1])**2)
            for p in (a, b, c)]
    (p, q, r), (s, t, u), (v, w, z) = rows
    det = p*(t*z - u*w) - q*(s*z - u*v) + r*(s*w - t*v)
    turn = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    return det * turn

sites = {"A": (0, 0), "B": (4, -2), "C": (8, 0), "D": (4, 3), "E": (10, 6)}
for t in combinations(sites, 3):
    others = [s for s in sites if s not in t]
    if all(in_circle(*(sites[x] for x in t), sites[s]) < 0 for s in others):
        print("".join(t))
```

```output
ABD
BCD
CDE
```

## Faster constructions

Three methods are standard. The divide and conquer of Guibas and Stolfi sorts the sites by $x$, triangulates each half and stitches the halves from bottom to top, in $O(n \log n)$. Fortune's algorithm is a [sweep line](sweep-line-algorithms.md) that builds the Voronoi diagram, with the same bound. The incremental method inserts the sites one at a time and repairs the triangulation with flips; if the order is random, the expected time is $O(n \log n)$. Once one of the two structures is known, the other follows in $O(n)$.

## Uses and common mistakes

The Delaunay edges contain the answers to several proximity questions. If $q$ is the nearest site to $p$, the disc with diameter $pq$ lies inside the disc with centre $p$ and radius $|pq|$ and touches its boundary only at $q$, so it contains no other site, and $pq$ is a Delaunay edge. In particular the [closest pair](closest-pair-of-points.md) is one. A Euclidean [minimum spanning tree](../graph-algorithms/minimum-spanning-trees.md) is also contained in the triangulation, which reduces the candidates from about $n^2/2$ edges to fewer than $3n$.

A Delaunay edge need not cross the Voronoi edge it is dual to: the line of the second always passes through the midpoint of the first, but the Voronoi edge may be a piece of that line further away. In the same way the centre of a circle may lie outside its triangle, when the triangle is obtuse.

Maximising the smallest angle does not make that angle large. If the sites are nearly aligned, every triangulation has thin triangles, and mesh generators add new points for this reason. The property also does not mean that the total length of the edges is minimal; that is a different problem.

If four sites are on one circle, as the corners of a square, the Voronoi diagram is still unique, but four cells meet in a point and either diagonal is acceptable. Programs must accept such ties, and computing the determinant with rounded numbers can make them contradict themselves.
