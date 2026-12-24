---
id: algorithms-and-data-structures/graph-algorithms/dijkstra-algorithm
title: Dijkstra's algorithm
summary: Shortest paths from one source with non-negative weights, settling the closest vertex first.
prerequisites: [algorithms-and-data-structures/graph-algorithms/breadth-first-search, algorithms-and-data-structures/data-structures/heaps-and-priority-queues]
tags: [algorithms, graph-algorithms, shortest-paths]
aliases: [algoritmo di Dijkstra, cammini minimi]
references:
  - title: "Dijkstra Algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/dijkstra.md
    license: CC-BY-SA-4.0
    note: Checked the statement, the correctness proof with non-negative weights, the predecessor array and the O(n^2 + m) version.
  - title: "Dijkstra on sparse graphs"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/dijkstra_sparse.md
    license: CC-BY-SA-4.0
    note: Checked the version with a priority queue and old entries, its O(m log n) cost and the cost with Fibonacci heaps.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Water is let into a network of pipes at one point and flows along each pipe at the same speed. It reaches the junctions one after another, and the time at which a junction gets wet is the length of the shortest route to it. Dijkstra's algorithm simulates this flood without following the water inch by inch: it jumps from one arrival to the next. At each step, among the junctions not yet reached, it picks the one where water will arrive first. Nothing that happens later can bring that arrival forward, so its time is final. [Breadth-first search](breadth-first-search.md) is the case in which all the pipes have the same length.

## The problem

Let $G$ be a directed graph with $n$ vertices and $m$ edges, in which the edge from $u$ to $v$ has a weight $w(u, v) \ge 0$. The weight may be a length, a time or a price. The *length* of a path is the sum of the weights of its edges, and $\delta(v)$ is the smallest length of a path from a fixed source $s$ to $v$, or $\infty$ if there is none. The task is to find $\delta(v)$ for all $v$, with paths that achieve it. An undirected graph is treated by replacing each edge with two directed ones of the same weight.

The condition $w \ge 0$ is essential to the method, as shown below.

## The algorithm

Keep for each vertex an estimate $d[v]$, the length of the shortest path found so far, and a set of *settled* vertices, whose estimates are final. At the start $d[s] = 0$, all other estimates are $\infty$ and nothing is settled. Then repeat:

1. Among the unsettled vertices choose one, $v$, with the smallest $d[v]$. If there is none or $d[v] = \infty$, stop.
2. Settle $v$.
3. For each edge from $v$ to $u$, *relax* it: if $d[v] + w(v, u) < d[u]$, set $d[u] = d[v] + w(v, u)$ and make $v$ the parent of $u$.

Step 1 is a request for the minimum of a changing collection, the job of a [priority queue](../data-structures/heaps-and-priority-queues.md). Python's `heapq` cannot change the key of an entry already in the heap. A simple way out is to insert a new entry at every improvement and leave the old one where it is. The new entry has a smaller key and comes out first; when the old one comes out, its vertex is already settled and the entry is skipped.

```python
import heapq

def dijkstra(graph, s):
    dist, parent, settled = {s: 0}, {s: None}, []
    heap, skipped = [(0, s)], 0
    while heap:
        d, v = heapq.heappop(heap)
        if v in settled:               # an outdated entry
            skipped += 1
            continue
        settled.append(v)
        for u, w in graph[v].items():
            if u not in dist or d + w < dist[u]:
                dist[u], parent[u] = d + w, v
                heapq.heappush(heap, (d + w, u))
    return dist, parent, settled, skipped

graph = {"S": {"A": 4, "B": 1}, "A": {"C": 1, "D": 5}, "B": {"A": 2, "C": 5},
         "C": {"D": 3}, "D": {}, "E": {"D": 1}}
dist, parent, settled, skipped = dijkstra(graph, "S")
print(dist)
print(settled, skipped)
```

```output
{'S': 0, 'A': 3, 'B': 1, 'C': 4, 'D': 7}
['S', 'B', 'A', 'C', 'D'] 3
```

Here `settled` is a list so that the order can be printed. For large graphs it should be a set, or an array of marks, so that the membership test takes constant time.

## A run by hand

Settling S gives the estimates $d[A] = 4$ and $d[B] = 1$. The smaller belongs to B, so B is settled at 1. Its edges improve A to $1 + 2 = 3$ and give C the estimate $1 + 5 = 6$. Next comes A at 3, which improves C to $3 + 1 = 4$ and gives D the estimate $3 + 5 = 8$. Then C is settled at 4 and improves D to $4 + 3 = 7$, and finally D is settled at 7. E has an edge to D, but no path leads from S to E, so its distance stays infinite.

![Dijkstra's algorithm from S. Above, the graph with its weights, the final distances and thick arrows from each parent. Below, the estimates after each vertex is settled: shaded cells are final, and bold entries were improved in that step.](../../../figures/algorithms-and-data-structures/graph-algorithms/dijkstra-trace.svg)

Three estimates were improved after being set: those of A, C and D. Each left an old entry in the heap, which explains the three entries skipped by the program. Following parents back from D gives C, A, B, S. The shortest path is S, B, A, C, D, of length $1 + 2 + 1 + 3 = 7$. It has four edges, while S, A, D has only two and length 9, so breadth-first search would have made a poor choice.

## Why settled means final

**Claim.** When a vertex $v$ is settled with $d[v] < \infty$, $d[v] = \delta(v)$.

An estimate that is not $\infty$ is always the length of some path from $s$, so $d[v] \ge \delta(v)$ at all times. It remains to exclude $d[v] > \delta(v)$. We use induction on the order of settling. The first vertex is $s$, with $d[s] = 0 = \delta(s)$, since no path has negative length.

Let $v \neq s$ be the vertex about to be settled, and assume that the claim holds for all those settled before. Take a shortest path from $s$ to $v$. It starts at a settled vertex and ends at an unsettled one, so somewhere it leaves the settled set for the first time: let $x$ be the last vertex before this step and $y$ the first unsettled one ($y$ may be $v$ itself). When $x$ was settled, $d[x] = \delta(x)$, and the edge from $x$ to $y$ was relaxed, so

$$
d[y] \le \delta(x) + w(x, y) \le \delta(v) .
$$

The second inequality holds because the part of the path up to $y$ has length at least $\delta(x) + w(x, y)$ and the rest, from $y$ to $v$, has non-negative length. This is the point where $w \ge 0$ is used. Finally, the algorithm chose $v$ and not $y$, so $d[v] \le d[y]$. Together, $d[v] \le \delta(v)$, and equality follows.

When the algorithm stops, each vertex left has an infinite estimate. Such a vertex is truly unreachable: on a path to it, the first unsettled vertex would have received a finite estimate from its settled predecessor.

## What goes wrong with negative weights

Take four edges: S to A with weight 2, S to B with weight 3, B to A with weight $-2$, and A to C with weight 1. The algorithm settles A at 2, although the path through B has length $3 - 2 = 1$. It then relaxes the edge from A and gives C the estimate 3. The improvement of A is noticed when B is settled, but too late, since the edges leaving A are not examined again. The answer for C is 3, and the correct one is 2.

```python
bad = {"S": {"A": 2, "B": 3}, "A": {"C": 1}, "B": {"A": -2}, "C": {}}
print(dijkstra(bad, "S")[0])
```

```output
{'S': 0, 'A': 1, 'B': 3, 'C': 3}
```

Adding a constant to all the weights to make them non-negative is no cure, because it penalises paths with more edges. Adding 2 here makes the direct edge to A cost 4 and the route through B cost $5 + 0 = 5$, which reverses the correct choice. Negative weights need another method, the Bellman-Ford algorithm.

## Cost

Each vertex is settled at most once and each edge is relaxed at most once. The rest depends on how the minimum is found.

With a plain array of estimates, each choice scans up to $n$ entries and each relaxation takes constant time. The total is $O(n^2 + m)$, which is $O(n^2)$ in a graph without parallel edges.

With a heap as in the program, there is at most one insertion for each edge, plus the source, so at most $m + 1$ entries go in and come out. Each operation costs $O(\log m)$. Without parallel edges $m \le n^2$, so $\log m \le 2 \log n$ and the total is $O((n + m) \log n)$, counting the preparation of the arrays.

For a road network with $n = 10^6$ junctions and $m = 3 \times 10^6$ directed edges, $n^2 = 10^{12}$ while $m \log_2 n \approx 6 \times 10^7$: the heap wins by a wide margin. In a dense graph, with $m$ close to $n^2$, the array has the better bound. A more elaborate structure, the Fibonacci heap, achieves $O(n \log n + m)$, but its overhead makes it less attractive in practice.

As a check, set all weights to 1. Vertices are then settled in order of the number of edges from $s$, the layers of breadth-first search, and the distances agree. The queue does the same work without the logarithm.

## Common mistakes

An estimate is not a distance until the vertex is settled. If only the path to one target is needed, it is right to stop when the target comes out of the heap, but wrong to stop when it is first given an estimate: D was first given 8.

Forgetting to skip old entries leaves the distances correct with non-negative weights, but vertices are processed repeatedly and the bound on the running time is lost. Finally, the parents describe shortest paths from $s$ only. The path in the tree between two other vertices need not be a shortest one between them.

## Where this leads

The proof rests on the fact that a locally best choice is never regretted, the mark of a greedy algorithm. The Bellman-Ford algorithm gives up this order to allow negative weights, and A* search keeps it, but adds an estimate of the remaining distance to steer towards a target. In computer networks, each router of a link-state protocol runs this computation on its map of the network to decide where to forward packets.
