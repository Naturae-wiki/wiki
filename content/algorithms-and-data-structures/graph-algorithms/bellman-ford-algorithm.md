---
id: algorithms-and-data-structures/graph-algorithms/bellman-ford-algorithm
title: Bellman-Ford algorithm
summary: Shortest paths with negative weights by repeated relaxation, and the detection of negative cycles.
prerequisites: [algorithms-and-data-structures/graph-algorithms/dijkstra-algorithm]
tags: [algorithms, graph-algorithms, shortest-paths]
aliases: [algoritmo di Bellman-Ford, cammini minimi con pesi negativi]
references:
  - title: "Bellman-Ford Algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/bellman_ford.md
    license: CC-BY-SA-4.0
    note: Checked the n - 1 rounds and their proof, early stopping, the negative cycle criterion, how the cycle is recovered and the queue variant.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose that the edges of a graph are steps of a trade and the weights are costs, some of them negative because the step earns money. [Dijkstra's algorithm](dijkstra-algorithm.md) is no longer reliable, because it declares a distance final as soon as it is the smallest in view, and a later gain can prove it wrong. The Bellman-Ford algorithm declares nothing final until the end. It goes through the whole list of edges, improves whatever can be improved, and does this again and again. A number of rounds equal to the number of vertices minus one is enough. If one more round still finds an improvement, there is a cycle that makes a profit each time it is travelled, and the shortest path does not exist.

## The problem with negative cycles

Let $G$ be a directed graph with $n$ vertices and $m$ edges, let $w(u, v)$ be the weight of the edge from $u$ to $v$, of any sign, and let $s$ be the source. A route from $s$ to $v$ may repeat vertices. Its length is the sum of its weights.

A *negative cycle* is a cycle whose weights add up to less than zero. If one can be reached from $s$, and $v$ can be reached from it, then going round it more and more times makes the route to $v$ as short as we please. There is no minimum, and we write $\delta(v) = -\infty$.

If $v$ can be reached and there is no such negative cycle, a shortest route exists, and one of them is a path without repeated vertices. Any repeated vertex would enclose a cycle of weight at least zero, and cutting it out does not make the route longer. A path without repetitions has at most $n - 1$ edges. This number is the key to the algorithm.

## The algorithm

Set $d[s] = 0$ and $d[v] = \infty$ for the others. To *relax* the edge from $u$ to $v$ means the same as in Dijkstra's algorithm: if $d[u] + w(u, v) < d[v]$, then replace $d[v]$ by $d[u] + w(u, v)$ and make $u$ the parent of $v$. A **round** relaxes every edge once, in any order. Carry out $n - 1$ rounds, or stop earlier if a round changes nothing. A round number $n$ serves as a test: if it still changes something, there is a negative cycle within reach of $s$.

```python
from math import inf

def bellman_ford(vertices, edges, s):
    dist, parent = {v: inf for v in vertices}, {s: None}
    dist[s] = 0
    for _ in vertices:                     # n rounds, the last one is the test
        changed = None
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v], parent[v] = dist[u] + w, u
                changed = v
        if changed is None:
            return dist, parent, None
    v = changed                            # negative cycle: walk back to it
    for _ in vertices:
        v = parent[v]
    cycle, u = [v], parent[v]
    while u != v:
        cycle.append(u)
        u = parent[u]
    return dist, parent, cycle[::-1]

edges = [("C", "D", 3), ("D", "B", 1), ("A", "C", 2),
         ("B", "A", -3), ("S", "A", 4), ("S", "B", 5)]
print(bellman_ford("SABCD", edges, "S"))
```

```output
({'S': 0, 'A': 2, 'B': 5, 'C': 4, 'D': 7}, {'S': None, 'A': 'B', 'B': 'S', 'C': 'A', 'D': 'C'}, None)
```

The graph is given simply as a list of edges, since a round needs no other organisation.

## A run by hand

The edges are relaxed in the order in which they are listed, which is deliberately unfavourable.

- Round 1. The first four edges start at vertices with $d = \infty$ and do nothing. Then $d[A] = 4$ and $d[B] = 5$.
- Round 2. The edge from A gives $d[C] = 4 + 2 = 6$. After it, the edge from B improves A to $5 - 3 = 2$. The value of C is now out of date.
- Round 3. C to D gives $d[D] = 6 + 3 = 9$, and then A to C improves C to $2 + 2 = 4$.
- Round 4. C to D gives $d[D] = 4 + 3 = 7$.
- Round 5 changes nothing, so the values are final and no negative cycle can be reached.

![Left, the example graph; thick arrows lead from each parent to its child in the result. Right, the estimates after each round, with bold shaded entries where they changed. All n - 1 = 4 rounds are needed with this order of the edges, and the fifth confirms the result.](../../../figures/algorithms-and-data-structures/graph-algorithms/bellman-ford-rounds.svg)

The shortest path to D is S, B, A, C, D, with $5 - 3 + 2 + 3 = 7$ and four edges, the maximum possible with five vertices. The graph has a cycle, B, A, C, D, B, but its weight is $-3 + 2 + 3 + 1 = 3$, so it does no harm.

If the list is reversed, the edges of this path are met in the right order, and one round finds everything. The order of the edges changes the number of rounds, not the result.

## Why n − 1 rounds are enough

**Theorem.** If no negative cycle can be reached from $s$, then $d[v] = \delta(v)$ for every $v$ after $n - 1$ rounds.

*Proof.* A finite estimate is always the length of some route from $s$, so $d[v] \ge \delta(v)$ at all times. In particular, unreachable vertices keep $d = \infty$.

Let $v$ be reachable, and take a shortest path $s = v_0, v_1, \dots, v_k = v$ without repeated vertices, so that $k \le n - 1$. Each initial part of it is a shortest path to its last vertex, since a shorter route there would also shorten the route to $v$. We show by induction that $d[v_i] = \delta(v_i)$ after round $i$. For $i = 0$ we have $d[s] = 0 = \delta(s)$, where $\delta(s)$ is not negative because no negative cycle passes through $s$. If the claim holds for $i - 1$, then during round $i$ the edge from $v_{i-1}$ to $v_i$ is relaxed, and afterwards

$$
d[v_i] \le \delta(v_{i-1}) + w(v_{i-1}, v_i) = \delta(v_i) .
$$

With $d[v_i] \ge \delta(v_i)$ equality follows, and later rounds cannot change it. $\blacksquare$

After round $i$, then, each vertex that has a shortest path with at most $i$ edges is correct. Others may be correct too, if the order of the edges is lucky.

## Why the extra round detects a cycle

If no negative cycle is reachable, all distances are exact after $n - 1$ rounds, and nothing can improve in round $n$.

Conversely, suppose that round $n$ changes nothing. Then $d[v] \le d[u] + w(u, v)$ for every edge from $u$ to $v$. Take any cycle $u_1, u_2, \dots, u_r, u_1$ reachable from $s$; its estimates are finite. Add up the inequalities for its $r$ edges. Each $d[u_i]$ appears once on the left and once on the right, so these terms cancel, and what remains is

$$
0 \le w(u_1, u_2) + w(u_2, u_3) + \dots + w(u_r, u_1) .
$$

No reachable cycle is negative. The test therefore never errs in either direction, for cycles reachable from $s$.

To find the cycle itself, take a vertex improved in round $n$ and follow parents back $n$ times. A vertex improved in round $i \ge 2$ has a parent that was itself improved in round $i-1$ or later, for otherwise the same relaxation would already have been made in round $i - 1$. So the walk back never runs out of parents within $n$ steps. Since there are only $n$ vertices, it repeats one, and after $n$ steps it is on a cycle of parents. In the program, change the weight of the edge from D to B from 1 to $-3$. The cycle then weighs $-3 + 2 + 3 - 3 = -1$.

```python
edges[1] = ("D", "B", -3)
print(bellman_ford("SABCD", edges, "S")[2])
```

```output
['C', 'D', 'B', 'A']
```

A cycle of parents is always negative. Whenever $u$ is the parent of $v$, $d[v] \ge d[u] + w(u, v)$: equality holds when the parent is set, and later $d[u]$ can only fall. Just before the relaxation that closes the cycle, the inequality is strict for the closing edge, since it is about to improve something. Adding up around the cycle, the estimates cancel and leave $0 > $ the sum of the weights.

## Cost

A round takes $\Theta(m)$ time, and there are at most $n$ of them, so the worst case is $O(nm)$. Memory for the estimates and parents is $O(n)$. With $n = 1000$ and $m = 5000$ the bound is 5 million relaxations, against some 50,000 heap steps, $m \log_2 n$, for Dijkstra's algorithm. When all weights are non-negative, Dijkstra is normally the better choice.

A common variant keeps a queue of the vertices whose estimate has changed and relaxes only the edges that leave them. It is often much faster, but the worst case is still $O(nm)$. On a directed acyclic graph a single round suffices if the edges are taken by [topological order](topological-sorting.md) of their starting vertices, whatever their signs.

## Common mistakes

**Undirected graphs with negative edges.** Replacing an undirected edge of weight $-2$ by two directed ones creates the cycle there and back, of weight $-4$. The algorithm will rightly report it, and the problem of shortest paths without repetitions in such a graph needs other methods.

**Trusting the distances after a negative cycle is found.** They are intermediate values. The vertices with $\delta = -\infty$ are those reachable from a negative cycle that $s$ itself can reach; the vertices improved in round $n$ may be only some of them.

**A large integer for infinity.** If $\infty$ is stored as, say, $10^9$, then an unreachable $u$ and a negative edge give $10^9 - 3 < 10^9$, and an unreachable vertex appears to improve. Skip edges whose start still has the value for infinity.

## Where it is used

In a distance-vector protocol, each router of a network repeatedly improves its estimates from those of its neighbours. This is Bellman-Ford with the relaxations spread over many machines, one of the approaches to [routing](../../computer-networks/internet-protocols/routing.md). In currency trading, let an edge have weight $-\log r$, where $r$ is the exchange rate. A cycle of exchanges multiplies money by the product of its rates, which exceeds 1 exactly when the sum of the weights is negative, so a negative cycle is an opportunity for arbitrage. The Floyd-Warshall algorithm solves the same problem for all pairs of vertices at once.
