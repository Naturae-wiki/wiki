---
id: algorithms-and-data-structures/graph-algorithms/a-star-search
title: A* search
summary: Shortest path search guided by an estimate of the remaining distance, exact when the estimate never exceeds it.
prerequisites: [algorithms-and-data-structures/graph-algorithms/dijkstra-algorithm]
tags: [algorithms, graph-algorithms, shortest-paths, heuristics]
aliases: [algoritmo A*, ricerca A*, A star]
references:
  - title: "A* search algorithm"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/A*_search_algorithm
    license: CC-BY-SA-4.0
    note: Checked admissible and consistent heuristics, repeated expansions, the reduced weights and the bound for an inflated estimate.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Someone driving from Florence to Milan does not first study all the roads that lead south to Rome. [Dijkstra's algorithm](dijkstra-algorithm.md) does: it settles places in order of their distance from the start, in every direction, until the target happens to be the next. It has no notion of where the target lies. A* search adds one piece of knowledge, an estimate of how far each vertex still is from the target, and prefers the vertices that look best for the *whole* journey, not those that are merely close to the start. If the estimate is never too large, the path found is still a shortest one.

## The algorithm

Let $G$ be a finite directed graph with weights $w(u,v) \ge 0$, a source $s$ and a single target $t$. Write $\delta(v)$ for the length of a shortest path from $s$ to $v$, $r(v)$ for the length of a shortest path from $v$ to $t$ ($\infty$ if there is none), and $C^* = \delta(t)$ for the answer.

A **heuristic** is a function $h(v) \ge 0$ meant as a guess of $r(v)$. The search keeps, as Dijkstra's algorithm does, the length $g(v)$ of the best path to $v$ found so far. It takes vertices from a priority queue in increasing order of

$$
f(v) = g(v) + h(v),
$$

the estimated length of a route from $s$ to $t$ through $v$. Taking a vertex out and relaxing its outgoing edges is called *expanding* it. Whenever $g(u)$ improves, $u$ is put in the queue with its new $f$, even if it was expanded before. The search stops when $t$ is taken out.

```python
import heapq

def a_star(graph, h, s, t):
    g, parent, expanded = {s: 0}, {s: None}, []
    queue = [(h[s], h[s], s)]           # ties in f: smaller h first
    while queue:
        f, _, v = heapq.heappop(queue)
        if f > g[v] + h[v]:             # an outdated entry
            continue
        expanded.append(v)
        if v == t:
            path = [t]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return g[t], path[::-1], expanded
        for u, w in graph[v].items():
            if u not in g or g[v] + w < g[u]:
                g[u], parent[u] = g[v] + w, v
                heapq.heappush(queue, (g[u] + h[u], h[u], u))
    return None                         # t cannot be reached
```

With $h(v) = 0$ for all $v$ this is Dijkstra's algorithm, stopped when the target is settled.

## A grid with a wall

On a grid where each move goes one cell up, down, left or right at cost 1, a natural estimate is the Manhattan distance, the number of rows plus the number of columns between a cell and the target. It is what the distance would be without walls, and walls can only lengthen the way.

![The same grid searched twice, from S to G around a wall. Numbers give the order of settling and thick frames show the path found. Dijkstra's algorithm spreads in all directions and settles 33 of the 35 free cells; A* goes straight for the target, fills the pocket in front of the wall, then goes round it, and settles 16. Both paths have length 9.](../../../figures/algorithms-and-data-structures/graph-algorithms/a-star-grid.svg)

Follow the start of the right-hand run. S is five columns from G, so $f(S) = 0 + 5 = 5$. A step to the right costs 1 and brings the target 1 nearer: $f = 1 + 4 = 5$. A step in any other direction has $f = 1 + 6 = 7$. The search therefore runs right until the wall stops it at the cell numbered 4, where $f = 3 + 2 = 5$. Now the best open cells have $f = 7$, and it spends some expansions on the pocket before the wall. Only then does it take up cells with $f = 9$, which lead over the top to G.

The two paths differ, although both are shortest. When several shortest paths exist, the way ties are broken decides which is returned.

## Why the answer is right

A heuristic is **admissible** if it never overestimates: $h(v) \le r(v)$ for every $v$. Since $r(t) = 0$, this forces $h(t) = 0$.

**Theorem.** If $h$ is admissible and $t$ is reachable, A* returns a path of length $C^*$.

*It stops.* Each value given to $g(u)$ is the length of a path without repeated vertices: returning to a vertex cannot make its $g$ strictly smaller, because weights are non-negative. A finite graph has finitely many such paths, so $g$ improves finitely often and the queue receives finitely many entries.

*It is never misled.* Fix a shortest path $s = v_0, v_1, \dots, v_k = t$. As long as $t$ has not been taken out with $g(t) = C^*$, let $x = v_i$ be the first vertex on this path not yet expanded with $g(x) = \delta(x)$. Then $x$ is in the queue with $g(x) = \delta(x)$. For $i = 0$ this is the initial entry. For $i > 0$, the previous vertex was expanded with its exact distance, and relaxing the edge from it gave $x$ the value $\delta(x)$ at the latest then; $x$ was queued when it received that value, and has not been expanded with it since. By admissibility,

$$
f(x) = \delta(x) + h(x) \le \delta(x) + r(x) = C^* .
$$

So the queue always holds an entry with $f \le C^*$, and it cannot run empty. An entry for $t$ with $g(t) > C^*$ has $f(t) = g(t) > C^*$, and is not taken out before $x$. Hence $t$ leaves the queue with $g(t) = C^*$. $\blacksquare$

## Consistent heuristics

Admissibility guarantees the answer but not that each vertex is expanded only once. A stronger condition does. The heuristic is **consistent** if $h(t) = 0$ and, for every edge from $u$ to $v$,

$$
h(u) \le w(u,v) + h(v),
$$

a triangle inequality. Adding it up along a shortest path from $v$ to $t$ gives $h(v) \le r(v)$, so consistent heuristics are admissible.

The condition says that the modified weights $w'(u,v) = w(u,v) + h(v) - h(u)$ are non-negative. Along a path from $s$ to $v$ the terms in $h$ cancel in pairs, so its modified length is its true length plus $h(v) - h(s)$. If $g(v)$ is the true length, the modified one is $f(v) - h(s)$, which orders the queue just as $f$ does. So **A\* with a consistent heuristic is Dijkstra's algorithm on the weights $w'$**. The proof for Dijkstra's algorithm applies: when a vertex is first expanded, its $g$ is final.

The Manhattan distance on the grid is consistent, because one move changes it by exactly 1. On a road map the straight-line distance is consistent when weights are road lengths. If weights are travel times, it must be divided by the highest speed possible anywhere on the map.

## An admissible heuristic that is not consistent

Take the edges S to A with weight 1, S to C with 3, A to C with 1 and C to G with 3. The shortest path is S, A, C, G, of length 5. The estimates $h(S) = 0$, $h(A) = 4$, $h(C) = 0$, $h(G) = 0$ are admissible, since $r(A) = 4$. But $h(A) = 4 > 1 + h(C)$, so they are not consistent.

```python
graph = {"S": {"A": 1, "C": 3}, "A": {"C": 1}, "C": {"G": 3}, "G": {}}
print(a_star(graph, {"S": 0, "A": 4, "C": 0, "G": 0}, "S", "G"))
print(a_star(graph, {"S": 5, "A": 4, "C": 3, "G": 0}, "S", "G"))
```

```output
(5, ['S', 'A', 'C', 'G'], ['S', 'C', 'A', 'C', 'G'])
(5, ['S', 'A', 'C', 'G'], ['S', 'A', 'C', 'G'])
```

In the first run C is expanded with $g = 3$ and $f = 3$, before A with $f = 5$. Then A shows that C can be reached with $g = 2$, and C is expanded again. Many programs keep a "closed" set and never touch a vertex twice. Here such a program would return S, C, G, of length 6. The second run uses the exact distances as estimates, which are consistent, and goes straight along the path.

## What a good estimate saves

With a consistent $h$, consider a vertex $v$ reachable from $s$.

- If $\delta(v) + h(v) < C^*$, then $v$ is expanded. By consistency $\delta + h$ does not decrease along a shortest path to $v$, so each vertex of that path has a value below $C^*$ and leaves the queue before $t$.
- If $\delta(v) + h(v) > C^*$, then $v$ is not expanded.
- With equality, it depends on how ties are broken.

So a larger consistent estimate can only shrink the first set. For $h = 0$ this set is everything nearer than the target. For $h = r$ it is empty, and the search moves along shortest paths, provided ties are resolved well. In the grid, 5 of the 16 expanded cells, the target included, have $f = 9 = C^*$ and the other 11 have a smaller $f$.

In the worst case A* does no better than Dijkstra's algorithm, and it pays for evaluating $h$. With an inconsistent heuristic repeated expansions can make it much slower.

If speed matters more than an exact answer, the estimate may be inflated. Suppose $h(v) \le \varepsilon\, r(v)$ for some $\varepsilon \ge 1$. In the proof above, $f(x) \le \delta(x) + \varepsilon\, r(x) \le \varepsilon C^*$, so the path returned has length at most $\varepsilon C^*$.

## Common mistakes

Stopping when the target is first *seen*, not when it is taken out of the queue, can return a path that is too long, exactly as in Dijkstra's algorithm.

Using the Manhattan distance where diagonal moves are allowed breaks admissibility. If a diagonal step costs 1, a cell one row and one column away is at distance 1, but the estimate says 2.

An estimate in the wrong unit, kilometres against minutes for example, produces no error message. The search still returns a path, but perhaps not a shortest one.

## Where this fits

A* is Dijkstra's algorithm with one more ingredient, and [breadth-first search](breadth-first-search.md) is the case with equal weights and no estimate. It is used in route planning, in games and in puzzles whose positions form a graph too large to store. The use of an optimistic bound to discard what cannot lead to a better solution is also the principle of [branch and bound](../design-techniques/backtracking-and-branch-and-bound.md).
