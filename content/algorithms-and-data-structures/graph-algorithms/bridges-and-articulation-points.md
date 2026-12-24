---
id: algorithms-and-data-structures/graph-algorithms/bridges-and-articulation-points
title: Bridges and articulation points
summary: Finding the edges and vertices whose loss disconnects a graph, with one depth-first search.
prerequisites: [algorithms-and-data-structures/graph-algorithms/depth-first-search]
tags: [graphs, algorithms, connectivity]
aliases: [ponti e punti di articolazione, cut vertices]
references:
  - title: "Finding bridges in a graph in O(N+M)"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/bridge-searching.md
    license: CC-BY-SA-4.0
    note: Checked the definition of a bridge, the low values, the strict test and the handling of parallel edges.
  - title: "Finding articulation points in a graph in O(N+M)"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/cutpoints.md
    license: CC-BY-SA-4.0
    note: Checked the test low[to] >= tin[v] and the separate rule for the root.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A network may be connected and still fragile. Some cable, or some router, may be the sole link between two parts, so that its failure cuts them off from each other. One could test each edge by deleting it and searching the graph again, but that costs one search per edge. A single [depth-first search](depth-first-search.md) is enough. The idea is to ask, for each part of the search tree, whether it has an escape route: an edge, other than the one by which the search entered, that leads back above the point of entry. A part with no escape route hangs from the rest by one edge or one vertex.

## Definitions

Let $G$ be an undirected graph with $n$ vertices and $m$ edges. A **bridge** is an edge whose removal increases the number of connected components. An **articulation point**, or cut vertex, is a vertex whose removal, together with the edges that touch it, increases the number of connected components.

An edge is a bridge exactly when it lies on no cycle. If $uv$ lies on a cycle, the rest of the cycle still joins $u$ to $v$ after the edge is removed, so nothing is disconnected. If removing $uv$ leaves $u$ and $v$ joined by a path, that path and the edge form a cycle.

The two notions are related but neither reduces to the other. Two triangles that share one vertex have an articulation point and no bridge. A graph made of a single edge has a bridge and no articulation point, since removing either end leaves one vertex, which is one component.

## The low value

Run a depth-first search and give each vertex $v$ its entry time $\text{tin}[v]$. In an undirected graph every edge outside the search tree is a **back edge**: it joins a vertex to one of its ancestors. The reason is that when the first endpoint is entered, the other is still unvisited, and the search does not leave the first until all its neighbours have been visited, so the second becomes its descendant. In particular, no edge joins two separate subtrees.

For each vertex define

$$
\text{low}[v] = \min \begin{cases}
\text{tin}[v] \\
\text{tin}[u] & \text{for each back edge from } v \text{ to an ancestor } u \\
\text{low}[w] & \text{for each child } w \text{ of } v .
\end{cases}
$$

Unrolling the recursion, $\text{low}[v]$ is the smallest entry time among the vertices in the subtree of $v$ and the vertices reached from that subtree by one back edge. Since a vertex is entered before its descendants, a smaller entry time along the path to the root means a higher position. The children's values are ready when the search returns to $v$, so low is computed during the same search.

## The two tests

**Bridges.** *A tree edge from $v$ to its child $w$ is a bridge exactly when $\text{low}[w] > \text{tin}[v]$. An edge outside the tree is never a bridge.*

The second sentence holds because the tree path between the ends of a back edge closes a cycle. For the first, let $T_w$ be the subtree of $w$. Apart from the edge $vw$, an edge that leaves $T_w$ must be a back edge to a proper ancestor of $w$, that is, to $v$ or to a vertex above $v$, and all of these have entry time at most $\text{tin}[v]$. If $\text{low}[w] > \text{tin}[v]$, no such edge exists and removing $vw$ isolates $T_w$. If $\text{low}[w] \le \text{tin}[v]$, one exists, and it reconnects $T_w$ to the rest once $vw$ is gone.

**Articulation points.** *A vertex $v$ that is not the root is an articulation point exactly when it has a child $w$ with $\text{low}[w] \ge \text{tin}[v]$. The root is one exactly when it has at least two children.*

If $\text{low}[w] \ge \text{tin}[v]$, every way out of $T_w$ goes to $v$ itself, so deleting $v$ separates $T_w$ from the parent of $v$. If instead every child of $v$ has $\text{low}[w] < \text{tin}[v]$, each child subtree has a back edge to a proper ancestor of $v$, and after the deletion all of them remain attached to the part above. The root has no part above. Its child subtrees have no edges between them, so with two or more they fall apart when it is deleted, and with one child the remaining tree stays connected.

The tests differ by one sign because the two failures differ. A back edge that returns exactly to $v$ rescues the subtree when the edge $vw$ is lost, but is useless when $v$ itself is lost.

## Worked example

Take seven vertices with the triangles $ABC$ and $DEF$, the edge $BD$ between them, and a vertex $G$ joined to $E$. Search from $A$, visiting neighbours in alphabetical order.

![The depth-first search tree of the example, with entry time and low value beside each vertex. Dashed curves are the back edges from C to A and from F to D. The thick edges BD and EG are bridges, and the doubled circles B, D and E are articulation points.](../../../figures/algorithms-and-data-structures/graph-algorithms/bridges-low-values.svg)

The entry order is $A, B, C, D, E, F, G$ with times 0 to 6. From $C$ a back edge reaches $A$, so $\text{low}[C] = 0$ and hence $\text{low}[B] = 0$. From $F$ a back edge reaches $D$, so $F$, $E$ and $D$ all have low value 3. The vertex $G$ has no other edge, so $\text{low}[G] = 6$.

Edge $BD$ is a bridge because $\text{low}[D] = 3 > 1 = \text{tin}[B]$, and $EG$ because $6 > 4$. The edge $DE$ is not, since $\text{low}[E] = 3 = \text{tin}[D]$. That same equality makes $D$ an articulation point: without $D$, the vertices $E, F, G$ are cut off from $A, B, C$. The other two are $B$, through its child $D$, and $E$, through $G$. The root $A$ has the single child $B$, so it is not one.

```python
def bridges_and_cuts(adj):
    """adj[v] lists pairs (neighbour, edge number)."""
    tin, low, bridges, cuts = {}, {}, [], set()

    def visit(v, came_by):
        tin[v] = low[v] = len(tin)
        children = 0
        for w, e in adj[v]:
            if e == came_by:
                continue
            if w in tin:                         # already visited
                low[v] = min(low[v], tin[w])
            else:
                children += 1
                visit(w, e)
                low[v] = min(low[v], low[w])
                if low[w] > tin[v]:
                    bridges.append(v + w)
                if came_by is not None and low[w] >= tin[v]:
                    cuts.add(v)
        if came_by is None and children > 1:
            cuts.add(v)

    for v in adj:
        if v not in tin:
            visit(v, None)
    return low, bridges, sorted(cuts)

adj = {v: [] for v in "ABCDEFG"}
for e, (u, v) in enumerate(["AB", "AC", "BC", "BD", "DE", "DF", "EF", "EG"]):
    adj[u].append((v, e))
    adj[v].append((u, e))
for result in bridges_and_cuts(adj):
    print(result)
```

```output
{'A': 0, 'B': 0, 'C': 0, 'D': 3, 'E': 3, 'F': 3, 'G': 6}
['EG', 'BD']
['B', 'D', 'E']
```

Each vertex is entered once and each edge is examined twice, once from each end, so with adjacency lists the running time is $O(n + m)$. As a check, start instead from $D$. It now has the two children $B$ and $E$, and the rule for the root reports it again. The answer does not depend on the starting vertex, although the individual low values do.

## Common mistakes

Skipping the parent by its name instead of skipping the edge fails when parallel edges are allowed. Two cables between $u$ and $v$ form a cycle and neither is a bridge, but a program that ignores every edge to the parent overlooks the second. Comparing edge numbers, as above, avoids this.

Another mistake is to apply the test for ordinary vertices to the root. Every child $w$ of the root satisfies $\text{low}[w] \ge \text{tin}[\text{root}]$, because nothing has an earlier time in that component, so the root would always be reported as soon as it has a child.

Finally, on an already visited neighbour the update uses $\text{tin}[w]$. Using $\text{low}[w]$ there would chain several back edges together. That can carry the value past an articulation point and hide it. The recursive code is also limited by the depth of the call stack: on a long path, a version with an explicit stack is needed.

## Connections

Deleting all the bridges leaves pieces in which every two vertices are joined by two paths with no common edge. If each piece is contracted to one vertex, the bridges form a forest that shows the weak links at a glance. The low value also has a directed relative, used in Tarjan's algorithm for [strongly connected components](strongly-connected-components.md), where edges between separate subtrees do occur and need extra care. When links have capacities, the question of how much must fail to separate two given vertices becomes one of minimum cuts, treated with [maximum flow](maximum-flow.md).
