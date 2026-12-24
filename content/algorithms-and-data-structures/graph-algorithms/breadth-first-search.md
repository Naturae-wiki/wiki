---
id: algorithms-and-data-structures/graph-algorithms/breadth-first-search
title: Breadth-first search
summary: Exploring a graph in layers with a queue, which finds paths with the fewest edges.
prerequisites: [discrete-mathematics/graph-theory/graphs, algorithms-and-data-structures/data-structures/stacks-and-queues]
tags: [algorithms, graph-algorithms, shortest-paths]
aliases: [visita in ampiezza, BFS]
references:
  - title: "Breadth-first search"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/breadth-first-search.md
    license: CC-BY-SA-4.0
    note: Checked the algorithm, the fewest-edges property, the O(n + m) cost, the parent array and the use on graphs of game states.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Drop a stone in a pond and the ripple reaches nearby points before distant ones. Breadth-first search explores a graph in the same way. From a starting vertex it visits first all the neighbours, then the vertices two steps away, then those three steps away, and so on, layer by layer. A vertex is therefore met for the first time along a route with as few edges as possible. No measuring of distances is needed to keep the layers in order: a plain first in, first out queue does it.

## Distance and the algorithm

Let $G$ be a [graph](../../discrete-mathematics/graph-theory/graphs.md) with $n$ vertices and $m$ edges, directed or not, and let $s$ be the starting vertex, called the source. The *distance* $\delta(v)$ is the smallest number of edges on a path from $s$ to $v$, following the arrows if the graph is directed. If there is no path, $\delta(v) = \infty$. The vertices with $\delta(v) = k$ form layer $k$.

The algorithm keeps a [queue](../data-structures/stacks-and-queues.md) of vertices that have been discovered but not yet processed. It records for each discovered vertex a number $d[v]$, meant to be its distance, and a parent, the vertex from which it was discovered.

1. Set $d[s] = 0$ and put $s$ in the queue.
2. While the queue is not empty, take the vertex $v$ at its front. For each neighbour $u$ of $v$ that has not been discovered, set $d[u] = d[v] + 1$, make $v$ the parent of $u$, and put $u$ at the back of the queue.

In a directed graph, "neighbour of $v$" means a vertex $u$ with an edge from $v$ to $u$.

```python
from collections import deque

def bfs(adj, s):
    dist, parent = {s: 0}, {s: None}
    queue = deque([s])
    while queue:
        v = queue.popleft()
        for u in adj[v]:
            if u not in dist:          # not discovered yet
                dist[u] = dist[v] + 1
                parent[u] = v
                queue.append(u)
    return dist, parent

def path_to(parent, v):
    path = []
    while v is not None:
        path.append(v)
        v = parent[v]
    return path[::-1]

adj = {"A": "BC", "B": "AD", "C": "ADE", "D": "BCEF", "E": "CDF",
       "F": "DEG", "G": "F", "H": "I", "I": "H"}
dist, parent = bfs(adj, "A")
print(dist)
print(path_to(parent, "G"))
```

```output
{'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 3, 'G': 4}
['A', 'B', 'D', 'F', 'G']
```

A vertex is marked as discovered when it *enters* the queue. The dictionary `dist` serves as the mark: a vertex without an entry has not been discovered.

## Following the queue

The graph of the program has nine vertices and ten edges. Start from A. Processing A discovers B and C, both at distance 1. Processing B looks at A, already discovered, and discovers D at distance 2. Processing C finds A and D already known and discovers E at distance 2. Then D discovers F at distance 3, E discovers nothing, F discovers G at distance 4, and G discovers nothing. The queue is empty and the search ends. H and I were never discovered, so they cannot be reached from A.

![Breadth-first search from A. The vertices are drawn in columns by distance; thick edges join a vertex to its parent and dashed edges are not in the tree: in the part that was reached, they discovered nothing new. The table shows the queue after each vertex is processed, with distances: it never holds more than two distinct distances, the smaller ones in front.](../../../figures/algorithms-and-data-structures/graph-algorithms/bfs-layers.svg)

The thick edges, one from each discovered vertex other than A to its parent, form a tree rooted at A. Reading parents backwards from G gives G, F, D, B, A, hence the path A, B, D, F, G with four edges. It is a shortest path but not the only one: A, C, E, F, G also has four. Which of them is found depends on the order of the adjacency lists, whereas the distances do not.

## Why the distances are right

The claim is that when the search ends, the discovered vertices are those reachable from $s$, and $d[v] = \delta(v)$ for each of them. We prove by induction on $k$ that, as long as layer $k$ is not empty, there is a moment when:

- the queue contains exactly the vertices of layer $k$, each with $d = k$;
- the discovered vertices are exactly those at distance at most $k$.

For $k = 0$ this is the situation after step 1: layer 0 is $s$ alone. Suppose it holds for $k$. The next vertices to be processed are those of layer $k$, because anything discovered from now on joins the queue behind them. Consider the moment when the last of them has been processed. We check which vertices have been added.

A vertex $u$ added in this period is a neighbour of some $v$ in layer $k$, so extending a shortest path to $v$ gives $\delta(u) \le k+1$. It had not been discovered before, so $\delta(u) > k$. Hence $\delta(u) = k + 1$, and the algorithm assigned $d[u] = k+1$, which is correct. Conversely, let $u$ be any vertex at distance $k+1$, and let $v$ be the last vertex before $u$ on a shortest path. Then $\delta(v) = k$: the path gives $\delta(v) \le k$, and a smaller value would put $u$ closer than $k+1$. So $v$ was in the queue, and when it was processed $u$ was either discovered or had just been. The queue now holds exactly layer $k+1$, and the induction continues.

If layer $k+1$ is empty, the queue is empty too and the search stops. No reachable vertex has been missed, because a shortest path to a vertex at distance $j$ passes through all the layers $0, 1, \dots, j$: an empty layer cannot be followed by a non-empty one.

## Cost

Each reachable vertex enters the queue once, since it is marked at that moment, and leaves it once. When it leaves, its adjacency list is read once. With adjacency lists, the lists together hold $2m$ entries in an undirected graph and $m$ in a directed one. Looking up or setting a mark takes constant time with an array indexed by vertex. The total time is therefore $O(n + m)$, where the $n$ covers preparing the arrays. In the example, the lists of the seven vertices reached have $2 + 2 + 3 + 4 + 3 + 3 + 1 = 18$ entries, twice the nine edges of that component.

With an adjacency matrix, finding the neighbours of a vertex means reading a row of $n$ entries, and the time becomes $O(n^2)$.

The memory needed is $O(n)$, but the queue may hold a whole layer at once. In a star, where one centre is joined to $n-1$ other vertices, a search from the centre puts all of them in the queue together.

## Graphs that are never written down

The graph need not be stored: it is enough to be able to list the neighbours of a given vertex. This makes breadth-first search a tool for puzzles, where vertices are positions and edges are moves, and the answer uses the fewest moves. Take two jugs without marks, of 3 and 5 litres, and a tap. The aim is to have exactly 4 litres in the larger jug. A position is a pair (content of the small jug, content of the large one), and a move fills a jug, empties it, or pours from one to the other until the first is empty or the second is full.

```python
def moves(state):
    a, b = state
    p, q = min(a, 5 - b), min(b, 3 - a)     # amounts that can be poured
    return [(3, b), (a, 5), (0, b), (a, 0), (a - p, b + p), (a + q, b - q)]

class Jugs:                                 # looks like an adjacency table
    def __getitem__(self, state):
        return moves(state)

dist, parent = bfs(Jugs(), (0, 0))
print(path_to(parent, (3, 4)))
print(sorted(v for v in dist if v[1] == 4), dist[(3, 4)], dist[(0, 4)], len(dist))
```

```output
[(0, 0), (0, 5), (3, 2), (0, 2), (2, 0), (2, 5), (3, 4)]
[(0, 4), (3, 4)] 6 7 16
```

Six moves suffice, and no shorter solution exists: of the 16 positions that can be reached, two have 4 litres in the large jug, and they lie at distances 6 and 7.

## Common mistakes

Marking a vertex when it leaves the queue, and not when it enters, lets it be queued several times before it is processed. In the example D would be queued by B and again by C. If its list is read again each time, the bound on the running time is lost; if its parent is overwritten, the tree may change as well.

Breadth-first search counts edges and ignores their weights. If the direct road from A to B is 10 km long and the route through C consists of two roads of 1 km, the search reports the direct road, which has fewer edges but is five times as long. In general, it gives shortest routes by length only when all edges have the same positive length.

Replacing the queue with a stack destroys the layers, and with them the guarantee on distances. Finally, a single search explores only what the source can reach. To visit a whole graph, repeat the search from each vertex not yet discovered, keeping the marks between one search and the next; the total cost is still $O(n+m)$.

## Where this leads

In an undirected graph, an edge can join only vertices in the same layer or in consecutive ones, because its ends differ in distance by at most 1. A graph is bipartite exactly when no edge has both ends in the same layer, with one search in each component; this gives a linear-time test for [two-colourability](../../discrete-mathematics/graph-theory/graph-colouring.md). In the figure, the edge between D and E spoils it: it closes the triangles C, D, E and D, E, F, and a triangle needs three colours. [Dijkstra's algorithm](dijkstra-algorithm.md) extends the idea of growing distances to edges with different non-negative weights, with a priority queue in place of the plain one. [Depth-first search](depth-first-search.md) visits the same vertices in a very different order, which reveals other properties of the graph.
