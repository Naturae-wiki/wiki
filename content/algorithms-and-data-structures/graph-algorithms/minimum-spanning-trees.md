---
id: algorithms-and-data-structures/graph-algorithms/minimum-spanning-trees
title: Minimum spanning trees
summary: The cheapest set of edges connecting all vertices, with the cut property and the algorithms of Kruskal and Prim.
prerequisites: [algorithms-and-data-structures/design-techniques/greedy-algorithms, algorithms-and-data-structures/data-structures/union-find, algorithms-and-data-structures/data-structures/heaps-and-priority-queues, discrete-mathematics/graph-theory/graphs]
tags: [algorithms, graph-algorithms, greedy]
aliases: [albero ricoprente minimo, algoritmo di Kruskal, algoritmo di Prim]
references:
  - title: "Minimum spanning tree - Kruskal's algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/mst_kruskal.md
    license: CC-BY-SA-4.0
    note: Checked the definition, uniqueness with distinct weights, the smallest maximum edge, Kruskal's algorithm and the forest in the disconnected case.
  - title: "Minimum spanning tree - Prim's algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/mst_prim.md
    license: CC-BY-SA-4.0
    note: Checked Prim's algorithm, the exchange step of its proof and its costs in dense and sparse graphs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Six villages are to be joined by an electricity network. The cost of a line is known for each pair where a line is possible, and every village must be connected to every other, directly or through others. Which lines should be built to spend as little as possible? If the chosen lines contained a loop, one line of the loop could be left out without cutting anyone off, so when costs are positive the best network has no loops: it is a tree. What is remarkable is that the cheapest tree can be found greedily, by taking cheap lines one at a time and never changing one's mind. A single fact about dividing the villages into two groups explains why, and two classical algorithms follow from it.

## The problem

Let $G$ be a connected undirected [graph](../../discrete-mathematics/graph-theory/graphs.md) with $n$ vertices and $m$ edges, where edge $e$ has weight $w(e)$, any real number. A **spanning tree** is a set of edges that connects all the vertices and contains no cycle. Four facts about it are used below:

- it has exactly $n - 1$ edges;
- between any two vertices it contains exactly one path without repetitions;
- adding another edge $e$ of $G$ creates exactly one cycle, made of $e$ and the path between its ends;
- removing then any edge of that cycle leaves a spanning tree again.

A **minimum spanning tree** is one whose total weight is as small as possible. It exists, since a connected graph has at least one spanning tree and only finitely many. It need not be unique: in a triangle with three equal weights, any two edges will do.

## The cut property

A **cut** divides the vertices into two non-empty groups, $S$ and the rest. An edge *crosses* the cut if it has one end in each.

**Theorem.** Let $A$ be a set of edges contained in some minimum spanning tree, and take a cut that no edge of $A$ crosses. If $e$ is an edge of smallest weight among those that cross the cut, then $A$ together with $e$ is also contained in some minimum spanning tree.

*Proof.* Let $T$ be a minimum spanning tree that contains $A$. If $e$ is in $T$ we are done. If not, add it. This creates a cycle, made of $e$ and the path in $T$ between the ends of $e$. These ends are on opposite sides of the cut, so the path must cross it somewhere: let $f$ be an edge of the path that does. Remove $f$. The result $T'$ is a spanning tree with weight $w(T) + w(e) - w(f)$, and since $w(e) \le w(f)$ by the choice of $e$, it is no heavier than $T$. So $T'$ is a minimum spanning tree. It contains $e$, and it still contains $A$, because $f$ crosses the cut and so was not in $A$. $\blacksquare$

This is an [exchange argument](../design-techniques/greedy-algorithms.md). It gives a general recipe: start with $A$ empty, repeatedly find a cut that $A$ does not cross, and add a lightest edge across it. After $n - 1$ steps $A$ is a minimum spanning tree. The two algorithms differ in how they choose the cut.

## Kruskal's algorithm

Go through the edges in order of increasing weight and keep each one that joins two different trees of the forest built so far. An edge with both ends in the same tree would close a cycle and is skipped. The [union-find](../data-structures/union-find.md) structure answers whether two vertices are in the same tree. The version here, with a simple form of path compression, is enough to show the idea.

```python
def kruskal(vertices, edges):
    parent = {v: v for v in vertices}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    tree = []
    for w, a, b in sorted(edges):
        if find(a) != find(b):
            parent[find(a)] = find(b)
            tree.append((w, a, b))
    return tree

edges = [(4, "A", "B"), (3, "A", "C"), (2, "B", "C"), (6, "B", "D"), (7, "C", "D"),
         (8, "C", "E"), (5, "D", "E"), (9, "D", "F"), (10, "E", "F")]
tree = kruskal("ABCDEF", edges)
print([a + b for w, a, b in tree], sum(w for w, a, b in tree))
```

```output
['BC', 'AC', 'DE', 'BD', 'DF'] 25
```

By hand: BC (2) and AC (3) are kept. AB (4) is skipped, since A and B are already connected through C. DE (5) starts a second tree, and BD (6) joins the two. CD (7) and CE (8) are skipped. DF (9) brings in F, and EF (10) is skipped. The total is $2 + 3 + 5 + 6 + 9 = 25$.

*Why it is correct.* Suppose that the edge $e$ is kept and joins the tree $X$ to another. Take the cut between $X$ and all other vertices. No edge kept so far crosses it. An edge strictly lighter than $e$ that crossed it would have been examined earlier; its ends, which are in different trees now, were in different trees then too, since trees only merge, so it would have been kept. This is a contradiction, so $e$ is a lightest edge across the cut and the theorem applies.

## Prim's algorithm

Prim's algorithm grows a single tree from an arbitrary starting vertex. At each step it adds a lightest edge that leads from the tree to a vertex outside. The cut is the one between the tree and the rest, so correctness follows at once from the theorem. A [priority queue](../data-structures/heaps-and-priority-queues.md) supplies the lightest edge. Edges whose far end has joined the tree in the meantime are discarded when they come out.

```python
import heapq

def prim(vertices, edges, start):
    near = {v: [] for v in vertices}
    for w, a, b in edges:
        near[a].append((w, a, b))
        near[b].append((w, b, a))
    inside, tree, heap = {start}, [], list(near[start])
    heapq.heapify(heap)
    while heap:
        w, a, b = heapq.heappop(heap)
        if b not in inside:
            inside.add(b)
            tree.append((w, a, b))
            for edge in near[b]:
                heapq.heappush(heap, edge)
    return tree

tree = prim("ABCDEF", edges, "A")
print([a + b for w, a, b in tree], sum(w for w, a, b in tree))
```

```output
['AC', 'CB', 'BD', 'DE', 'DF'] 25
```

From A the choice is between AC (3) and AB (4), so C joins. Then CB (2) is the lightest way out, then BD (6), then DE (5), which was not available before, and finally DF (9). The weights are not taken in increasing order, unlike in Kruskal's algorithm. The tree is the same.

![The example after three edges have been chosen (thick), with vertices of the same tree in the same shade, and the edge chosen next (dashed). Kruskal's algorithm has a forest of three trees, one of them the single vertex F. Prim's algorithm, started at A, has one tree and two vertices still outside. On the right, the final tree, the same for both.](../../../figures/algorithms-and-data-structures/graph-algorithms/kruskal-and-prim.svg)

## Checks

The example is small enough to try all sets of five edges. Such a set is a spanning tree exactly when Kruskal's algorithm, given only those edges, keeps all five.

```python
from itertools import combinations

weights = sorted(sum(w for w, a, b in c) for c in combinations(edges, 5)
                 if len(kruskal("ABCDEF", c)) == 5)
print(len(weights), weights[:3])
```

```output
55 [25, 26, 26]
```

Of the 126 sets of five edges, 55 are spanning trees, and only one of them has weight 25. This is no accident. **If all weights are different, the minimum spanning tree is unique.** Suppose there were two, $T$ and $T'$, and let $e$ be the lightest edge that belongs to only one of them, say to $T$. Adding $e$ to $T'$ creates a cycle, which contains some edge $f$ not in $T$, since $T$ has no cycles. So $f$ belongs only to $T'$, and it is heavier than $e$. Replacing $f$ by $e$ in $T'$ gives a lighter spanning tree, a contradiction.

If all weights are equal, every spanning tree is minimum, with weight $n - 1$ times the common value, and any graph search finds one.

## Cost

Kruskal's algorithm spends $O(m \log m)$ on sorting. In a graph without parallel edges $m < n^2$, so this is $O(m \log n)$. The operations of a full union-find structure add almost nothing. If the edges come already sorted, the rest is nearly linear.

Prim's algorithm with a heap puts each edge into the queue at most twice, which also gives $O(m \log n)$. In a dense graph there is a simpler and better version. Keep in an array, for each vertex outside, its lightest edge into the tree. Each of the $n$ steps scans the array and updates it in $O(n)$ time, for a total of $O(n^2)$, against $O(n^2 \log n)$ for the heap when $m$ is close to $n^2/2$.

## Common mistakes

**Confusing it with shortest paths.** The minimum spanning tree minimises the total weight, not the distances. In the tree, A and B are at distance $3 + 2 = 5$, while the edge AB has weight 4. Conversely, the shortest paths from A form a tree of weight at least 30. The code of Prim resembles [Dijkstra's algorithm](dijkstra-algorithm.md), but its key is the weight of one edge, not the length of the path from the start.

**Checking only for repeated vertices.** An edge may join two vertices that both already have chosen edges, as BD does in Kruskal's run. What counts is whether they are in the same *tree*.

**Disconnected or directed graphs.** If $G$ is not connected, Kruskal's algorithm returns a minimum spanning tree of each component, while Prim's stops after the component of its start. With directed edges, the problem of the cheapest tree leading out of a root is a different one, and these greedy methods can fail on it.

## Where it is used

Besides the design of networks, minimum spanning trees serve to group data: stopping Kruskal's algorithm when $k$ trees remain divides points into $k$ clusters, merged always across the smallest gap. They also give a quick bound for the travelling salesman problem. With non-negative weights, removing one edge from a round trip leaves a spanning tree, so no tour can cost less than the minimum spanning tree, and some [approximation algorithms](../design-techniques/approximation-algorithms.md) start from this remark.
