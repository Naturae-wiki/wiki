---
id: discrete-mathematics/graph-theory/planar-graphs
title: Planar graphs
summary: Graphs that can be drawn without crossings, Euler's formula and the limit it puts on the number of edges.
prerequisites: [discrete-mathematics/graph-theory/trees]
tags: [graph-theory, planarity, discrete-mathematics]
aliases: [grafi planari, formula di Eulero per i grafi planari]
references:
  - title: "Planar graph"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Planar_graph
    license: CC-BY-SA-4.0
    note: Checked the edge bounds and their conditions, the theorems of Kuratowski and Fáry, linear-time testing and the four colour theorem.
  - title: "Finding faces of a planar graph"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/planar.md
    license: CC-BY-SA-4.0
    note: Checked Euler's formula for connected and disconnected graphs, the vertex of degree at most 5 and the tracing of faces.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A circuit on a single layer of copper, a map of tram lines without bridges, a puzzle that asks to connect three houses to three utilities: in each case the lines may meet only at the points they connect. Some [graphs](graphs.md) can be drawn that way and some cannot, however cleverly the curves are bent. It looks like a question about pictures, but a count settles many cases. A drawing without crossings divides the plane into regions, for a connected graph the number of regions is fixed by the numbers of vertices and edges, and a graph with too many edges leaves no room for them.

## Planar graphs and their faces

Throughout, graphs are finite and undirected, with $n \ge 1$ vertices and $m$ edges. A graph is **planar** if it can be drawn in the plane with distinct points for the vertices and curves for the edges, so that no curve crosses itself or passes through a further vertex, and two edges meet only at a common endpoint. A particular drawing of this kind is a **plane drawing**.

Planarity belongs to the graph, not to a picture of it. The usual perspective sketch of a cube has two crossings, yet the graph is planar, because another drawing has none.

![The cube graph drawn twice with the same labels. The perspective sketch on the left has two crossings; on the right the square 5, 6, 7, 8 is placed inside the square 1, 2, 3, 4 and no edges cross, which leaves six faces, five bounded ones and the outer one.](../../../figures/discrete-mathematics/graph-theory/cube-plane-drawing.svg)

Remove the vertices and edges of a plane drawing from the plane. What remains falls into connected regions, the **faces**. One of them is unbounded, the outer face, and it counts like the others. We write $f$ for the number of faces.

## Euler's formula

**Theorem.** Every plane drawing of a connected graph satisfies

$$
n - m + f = 2 .
$$

*Proof.* Use induction on the number of edges, for a fixed number $n$ of vertices. A connected graph without cycles is a [tree](trees.md), so $m = n - 1$. A tree encloses nothing, so there is one face, and $n - (n-1) + 1 = 2$.

If the graph has a cycle, choose an edge $e$ on it. The cycle is a closed curve that does not cross itself, so it separates the plane into an inside and an outside (this is the Jordan curve theorem, which we take for granted). The two sides of $e$ therefore lie in different faces. Delete $e$. The two faces merge into one, the others are untouched, and the graph is still connected, because a walk can use the rest of the cycle instead of $e$. By the induction hypothesis $n - (m-1) + (f-1) = 2$, which is $n - m + f = 2$. $\square$

In the figure, $n = 8$, $m = 12$ and $f = 6$, and $8 - 12 + 6 = 2$. The six faces are the six faces of the solid cube, one of them spread out as the outer face. The formula was found for polyhedra, and it holds for every convex polyhedron for this reason: its edges can be projected onto a plane without crossings.

A consequence that is not visible beforehand is that $f = 2 - n + m$ is the same for all plane drawings of a connected graph. The shapes of the faces may change from one drawing to another, but not their number.

If the graph has $c$ components, joining them with $c - 1$ further edges, each drawn through a face that touches two components, gives a connected plane drawing with the same faces. So $n - (m + c - 1) + f = 2$, or $n - m + f = 1 + c$.

## Finding the faces by walking

The count can be checked mechanically. Walk along an edge to its end, take the next edge in clockwise order around the vertex reached, and continue until the starting edge returns in its original direction. Such a walk goes once round one face. For a connected drawing with at least one edge, every face is found exactly once if each edge is started in both directions. The program does this for the right-hand drawing, where the angles determine the order around each vertex.

```python
from math import atan2

P = {1: (0, 3), 2: (3, 3), 3: (3, 0), 4: (0, 0),
     5: (1, 2), 6: (2, 2), 7: (2, 1), 8: (1, 1)}
E = [(1, 2), (2, 3), (3, 4), (4, 1), (5, 6), (6, 7), (7, 8), (8, 5),
     (1, 5), (2, 6), (3, 7), (4, 8)]
around = {v: [b for a, b in E if a == v] + [a for a, b in E if b == v] for v in P}
for v in P:
    around[v].sort(key=lambda w: atan2(P[w][1] - P[v][1], P[w][0] - P[v][0]))

todo, faces = {(a, b) for a, b in E} | {(b, a) for a, b in E}, []
while todo:
    u, v = min(todo)
    face = []
    while (u, v) in todo:
        todo.remove((u, v))
        face.append(u)
        u, v = v, around[v][around[v].index(u) - 1]
    faces.append(face)
print(faces)
print(len(P) - len(E) + len(faces))
```

```output
[[1, 2, 3, 4], [1, 4, 8, 5], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 8, 4], [5, 8, 7, 6]]
2
```

The first walk, 1, 2, 3, 4, goes round the outer face. Every edge appears in two of the walks, once in each direction. The lengths of the walks therefore add up to $2m = 24$, here as six walks of length 4. This double count is the key to the next result.

## At most 3n − 6 edges

**Theorem.** A simple planar graph with $n \ge 3$ vertices has $m \le 3n - 6$ edges. If it contains no triangle, then $m \le 2n - 4$.

*Proof.* Suppose first that the graph is connected, and fix a plane drawing. Let the length of a face be the length of the closed walk around it, so that an edge with the same face on both sides counts twice. The lengths add up to $2m$. Each length is at least 3. Indeed, if there is only one face, its length is $2m \ge 2(n-1) \ge 4$. If there are several, the boundary of each contains a cycle, and a cycle in a simple graph has at least three edges. Hence $3f \le 2m$. Put $f = 2 - n + m$ from Euler's formula: $6 - 3n + 3m \le 2m$, so $m \le 3n - 6$.

Without triangles every cycle has length at least 4, so each face has length at least 4 and $4f \le 2m$. Then $8 - 4n + 4m \le 2m$, which gives $m \le 2n - 4$.

If the graph is not connected, add edges between components as before. This creates no cycle, so no triangle, and the larger graph obeys the bound. $\square$

The first bound is attained when every face is a triangle: a triangle has $3 = 3\cdot3 - 6$ edges, and the complete graph $K_4$, drawn as a triangle with a joined point inside, has $6 = 3\cdot 4 - 6$. The cube has no triangle and attains the second: $12 = 2\cdot 8 - 4$.

One more consequence: **every simple planar graph has a vertex of degree at most 5.** For $n \le 2$ this is clear. Otherwise, if all degrees were at least 6, their sum $2m$ would be at least $6n$, but $2m \le 6n - 12$.

## Two graphs that are not planar

The complete graph $K_5$ joins every two of five vertices. It has $m = 10$ edges, while $3n - 6 = 9$. So $K_5$ is not planar.

The puzzle of three houses and three utilities is the graph $K_{3,3}$: six vertices in two groups of three, with all $9$ edges between the groups. Here $3n - 6 = 12$, and the first bound says nothing. But every edge goes from one group to the other, so a cycle alternates between them and has even length. There is no triangle, and the second bound applies: $2n - 4 = 8 < 9$. The puzzle has no solution.

Replacing edges by paths, that is, placing extra vertices on them, changes nothing about how a graph can be drawn. Such a graph is called a **subdivision** of the original. So a graph that contains a subdivision of $K_5$ or $K_{3,3}$ as a subgraph is not planar. Kuratowski's theorem, whose proof is much harder, states the converse: a finite graph is planar if and only if it contains no subdivision of either.

## Common mistakes

**Using the bound backwards.** The inequality $m \le 3n - 6$ is necessary, not sufficient. Put one extra vertex on each edge of $K_{3,3}$: now $n = 15$, $m = 18$ and there is no triangle, so even $2n - 4 = 26$ is respected, but the graph is not planar.

**Judging by one drawing.** A picture with crossings proves nothing. Non-planarity needs an argument that covers all drawings, such as a count or a Kuratowski subgraph.

**Forgetting a hypothesis.** Leaving out the outer face makes the formula fail by one, and so does applying it to a graph with two components. The edge bounds need a simple graph with $n \ge 3$: a single edge has $m = 1$, but $3\cdot 2 - 6 = 0$.

## Where this leads

The bound means that planar graphs are sparse: $m$ grows at most linearly with $n$, which makes algorithms whose cost depends on the number of edges faster on them. Whether a graph is planar can itself be decided in time proportional to $n$. Every simple planar graph can even be drawn with straight edges, a result known as Fáry's theorem.

The vertex of degree at most 5 is the start of a [colouring](graph-colouring.md) argument. Remove such a vertex, colour the rest with six colours by induction, and put it back: its at most five neighbours leave one colour free. So six colours always suffice. The four colour theorem lowers the number to four, with a far longer proof.
