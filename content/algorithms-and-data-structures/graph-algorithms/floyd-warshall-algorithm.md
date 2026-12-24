---
id: algorithms-and-data-structures/graph-algorithms/floyd-warshall-algorithm
title: Floyd-Warshall algorithm
summary: Shortest paths between all pairs of vertices by allowing one more intermediate vertex at a time.
prerequisites: [algorithms-and-data-structures/graph-algorithms/bellman-ford-algorithm, algorithms-and-data-structures/design-techniques/dynamic-programming]
tags: [algorithms, graph-algorithms, shortest-paths, dynamic-programming]
aliases: [algoritmo di Floyd-Warshall, cammini minimi tra tutte le coppie]
references:
  - title: "Floyd-Warshall Algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/all-pair-shortest-path-floyd-warshall.md
    license: CC-BY-SA-4.0
    note: Checked the phases, the update in place, the O(n^3) cost, path recovery from the middle vertex and the behaviour with negative cycles.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An airline publishes the prices of its direct flights and wants a table with the cheapest fare between any two cities, changes included. Begin with the direct prices. Now allow passengers to change in Amsterdam: for each pair of cities, compare the old fare with the sum of the fares to and from Amsterdam, and keep the lower. Then allow changes in Berlin as well, starting from the improved table. When every city has had its turn as a place to change, the table is complete. This is the Floyd-Warshall algorithm: three nested loops around a single comparison, and one of the neatest uses of [dynamic programming](../design-techniques/dynamic-programming.md).

## The subproblems

Let $G$ be a directed graph with vertices numbered $1, \dots, n$ and no edge from a vertex to itself. The edge from $i$ to $j$ has weight $w(i, j)$, which may be negative, but we assume for now that there is **no negative cycle**, so that shortest paths exist between vertices that are connected.

The *intermediate* vertices of a path are all of its vertices except the first and the last. For $k = 0, 1, \dots, n$ define

> $D_k(i, j)$ = the length of a shortest path from $i$ to $j$ whose intermediate vertices all belong to $\{1, \dots, k\}$, or $\infty$ if there is none.

The endpoints $i$ and $j$ need not belong to that set. With $k = 0$ no intermediate vertex is allowed, so $D_0(i, i) = 0$, $D_0(i, j) = w(i, j)$ if there is an edge, and $D_0(i, j) = \infty$ otherwise. With $k = n$ there is no restriction, so $D_n(i, j)$ is the distance we want.

The choice of the subproblem is the whole idea. Limiting the *number of edges* of a path would also work, and that is close to what [Bellman-Ford](bellman-ford-algorithm.md) does. Limiting *which vertices* may be used leads to a simpler step.

## The recurrence

For $k \ge 1$,

$$
D_k(i, j) = \min\big(D_{k-1}(i, j),\ D_{k-1}(i, k) + D_{k-1}(k, j)\big) .
$$

*Proof.* Among the shortest paths from $i$ to $j$ with intermediate vertices in $\{1, \dots, k\}$ there is one that repeats no vertex, since a repetition encloses a cycle of weight at least 0 that can be cut out. There are two possibilities.

- It does not pass through $k$ as an intermediate vertex. Then its length is $D_{k-1}(i, j)$.
- It passes through $k$, exactly once. The part before $k$ goes from $i$ to $k$ and the part after goes from $k$ to $j$, both with intermediate vertices in $\{1, \dots, k-1\}$. Each part must be shortest of its kind, or replacing it would improve the whole. The length is $D_{k-1}(i, k) + D_{k-1}(k, j)$.

So $D_k(i,j)$ is at least the minimum on the right. It is also at most that minimum, because both terms, when finite, are lengths of routes from $i$ to $j$ that use only permitted intermediate vertices. If joining the two parts repeats some vertex, cutting out the cycles gives a path that is no longer. $\blacksquare$

## One table is enough

The recurrence seems to require $n + 1$ tables. In fact one can be overwritten. In phase $k$ the only entries read, apart from the one being updated, are in column $k$ and in row $k$, and these do not change during the phase: the candidate for $D(i, k)$ is $D(i, k) + D(k, k)$, and $D(k, k) = 0$ when no cycle is negative. The same holds for $D(k, j)$. So it does not matter whether they are read before or after their own update.

The program also stores, for each pair, the vertex $k$ of the last phase that improved it.

```python
from math import inf

def floyd_warshall(n, w):
    V = range(1, n + 1)
    d = {(i, j): 0 if i == j else w.get((i, j), inf) for i in V for j in V}
    middle = {}
    for k in V:
        for i in V:
            for j in V:
                if d[i, k] + d[k, j] < d[i, j]:
                    d[i, j] = d[i, k] + d[k, j]
                    middle[i, j] = k
    return d, middle

def path(i, j, middle):                    # for i != j with a finite distance
    if (i, j) not in middle:
        return [i, j]
    k = middle[i, j]
    return path(i, k, middle)[:-1] + path(k, j, middle)

w = {(1, 2): 3, (1, 4): 7, (2, 3): -2, (2, 4): 5, (3, 1): 6, (3, 4): 1, (4, 1): 2}
d, middle = floyd_warshall(4, w)
for i in range(1, 5):
    print([d[i, j] for j in range(1, 5)])
print(path(2, 1, middle), path(3, 2, middle))
```

```output
[0, 3, 1, 2]
[1, 0, -2, -1]
[3, 6, 0, 1]
[2, 5, 3, 0]
[2, 3, 4, 1] [3, 4, 1, 2]
```

## The example by hand

![The example graph and its tables. Entry (i, j) is the length of the shortest path from i to j found so far. In each phase the row and column of the new intermediate vertex, shaded grey, are only read, and the entries that improve are shown in bold on ochre.](../../../figures/algorithms-and-data-structures/graph-algorithms/floyd-warshall-tables.svg)

Phase 1 allows a change at vertex 1. Only 3 and 4 have edges into 1, so only their rows can improve. For the pair $(3, 2)$ the new route costs $6 + 3 = 9$, and for $(4, 2)$ it costs $2 + 3 = 5$; both were $\infty$. For $(3, 4)$ the candidate $6 + 7 = 13$ loses against the direct edge of weight 1.

Phase 2 allows 1 and 2. It finds $1 \to 2 \to 3$ with $3 - 2 = 1$, and for $(4, 3)$ it adds $D(4, 2) = 5$ to $-2$ and gets 3. This last value represents the path 4, 1, 2, 3, although only one addition was made: the detour through 1 was already contained in $D(4, 2)$.

Phase 3 improves $(1, 4)$ to $1 + 1 = 2$, $(2, 4)$ to $-2 + 1 = -1$, and $(2, 1)$ to $-2 + 6 = 4$. Phase 4 improves $(2, 1)$ again, to $-1 + 2 = 1$, and then $(3, 1)$ to $1 + 2 = 3$ and $(3, 2)$ to $1 + 5 = 6$.

To recover the path from 2 to 1, look up its middle vertex, 4. The pair $(4, 1)$ has none, so it is an edge. The pair $(2, 4)$ has middle 3, and $(2, 3)$ and $(3, 4)$ are edges. The path is 2, 3, 4, 1, with length $-2 + 1 + 2 = 1$. The recursion ends because the parts of a path with middle $k$ have middles smaller than $k$: once phase $k$ has set the final value of $D(i, j)$, a later improvement of either part would have improved the whole as well.

## Negative cycles

If the graph has a negative cycle, the numbers lose their meaning for the pairs whose routes can touch it, but the algorithm still detects it. **There is a negative cycle if and only if some diagonal entry $D(i, i)$ is negative at the end.**

A finite entry is always the length of an actual route from $i$ to $j$. So if $D(i, i) < 0$, there is a closed route of negative weight. It splits into cycles without repeated vertices, at least one of which must be negative.

Conversely, a negative closed route contains a negative cycle without repeated vertices. The argument by splitting at $k$ shows, by induction on $k$, that after phase $k$ the entry $D(i, j)$ is *at most* the length of every path from $i$ to $j$, or cycle if $i = j$, with no repeated intermediate vertex and all of them in $\{1, \dots, k\}$. This direction needs no assumption on cycles, since entries never increase. At the end, for a vertex $i$ on the cycle, $D(i, i)$ is at most the weight of the cycle, which is negative.

More precisely, no shortest route from $i$ to $j$ exists exactly when there is a vertex $t$ with $D(t, t) < 0$ that can be reached from $i$ and from which $j$ can be reached. With negative cycles the entries can also grow in size exponentially, which matters in languages with integers of fixed width.

## Cost, and the alternatives

The three loops make $n^3$ comparisons, whatever the number of edges, and the table takes $\Theta(n^2)$ memory. For $n = 500$ that is $1.25 \times 10^8$ steps.

| Method for all pairs | Time | Weights |
|---|---|---|
| Floyd-Warshall | $\Theta(n^3)$ | any, no negative cycle |
| Dijkstra with a heap from every vertex | $O(n(n + m)\log n)$ | non-negative |
| Bellman-Ford from every vertex | $O(n^2 m)$ | any, no negative cycle |

In a dense graph, with $m$ close to $n^2$, Floyd-Warshall has the best bound of the three. In a sparse graph with non-negative weights, with $m$ proportional to $n$, repeating Dijkstra costs $O(n^2 \log n)$ and wins for large $n$.

If only reachability is of interest, replace the lengths by true and false, the sum by "and", and the minimum by "or". The same loops then compute which vertices can be reached from which, called the transitive closure of the graph.

## Common mistakes

**The loops in the wrong order.** The intermediate vertex $k$ must be in the *outer* loop. With $i$ and $j$ outside and $k$ inside, each pair is treated once and for all, when other entries are still incomplete. On the example this gives 4 instead of 1 for the pair $(2, 1)$, because the entry $(2, 4)$ was still 5 when it was needed.

**A finite number for infinity.** If $\infty$ is a large integer, adding a negative weight gives something smaller, and a pair without a path seems to improve. Two such numbers added together may overflow. Test that both parts are finite first.

**A forgotten diagonal.** $D(i, i)$ must start at 0, not $\infty$, so that the phases behave as proved above.

## Where this leads

The method is a pattern as well as an algorithm: restrict the intermediate points to the first $k$, then add one. The same recurrence, with languages in place of lengths, turns a finite automaton into a regular expression.
