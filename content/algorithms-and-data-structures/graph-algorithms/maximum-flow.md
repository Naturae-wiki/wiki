---
id: algorithms-and-data-structures/graph-algorithms/maximum-flow
title: Maximum flow and minimum cut
summary: The most that can be sent through a network of capacities, equal to its narrowest cut, found by augmenting paths.
prerequisites: [algorithms-and-data-structures/graph-algorithms/breadth-first-search]
tags: [graphs, algorithms, optimisation]
aliases: [flusso massimo, taglio minimo, max-flow min-cut]
references:
  - title: "Maximum flow - Ford-Fulkerson and Edmonds-Karp"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/edmonds_karp.md
    license: CC-BY-SA-4.0
    note: Checked the definitions, the residual network, the integrality theorem, the running times and how a minimum cut is read off.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Water enters a system of pipes at one point and leaves at another. Each pipe carries at most a given amount per second, and nothing is stored or lost at the junctions. How much can pass per second? Any line drawn across the system that separates the entrance from the exit gives a limit, because all the water has to cross it, and the pipes it cuts have a total capacity. The central fact of this page is that the tightest of these limits can always be reached. The algorithm that finds the flow also finds the line.

## Networks, flows and cuts

A **flow network** is a directed graph with a source $s$, a different vertex $t$ called the sink, and a capacity $c(u,v) \ge 0$ on each edge. Where there is no edge, put $c(u,v) = 0$. A **flow** assigns to each pair of vertices a number $f(u,v)$ such that

$$
0 \le f(u,v) \le c(u,v), \qquad \sum_u f(u,v) = \sum_w f(v,w) \quad \text{for every } v \ne s, t .
$$

The second condition, **conservation**, says that what enters a vertex leaves it. The **value** $|f|$ is the net amount leaving the source, $\sum_v f(s,v) - \sum_v f(v,s)$. The maximum flow problem asks for a flow of the largest value.

An **$s$-$t$ cut** divides the vertices into a set $S$ containing $s$ and the remaining set $T$ containing $t$. Its capacity is the sum of $c(u,v)$ over the edges with $u \in S$ and $v \in T$. Edges that go from $T$ to $S$ are not counted.

**Every flow is bounded by every cut.** Add up "flow out minus flow in" over all vertices of $S$. Each vertex other than $s$ contributes zero, so the sum is $|f|$. On the other hand an edge with both ends in $S$ appears once with each sign and cancels. What remains is

$$
|f| = \sum_{u \in S,\, v \in T} f(u,v) \;-\; \sum_{u \in S,\, v \in T} f(v,u) \;\le\; \sum_{u \in S,\, v \in T} c(u,v).
$$

So if a flow and a cut with equal numbers are found, the flow is maximum and the cut is minimum.

## Augmenting paths and the residual network

A natural idea is to find a path from $s$ to $t$ with spare capacity, fill it, and repeat. Done literally this can get stuck, because an early path may use an edge badly. The remedy is to allow flow to be taken back. For each ordered pair define the **residual capacity**

$$
r(u,v) = c(u,v) - f(u,v) + f(v,u),
$$

the unused capacity from $u$ to $v$ plus the flow from $v$ to $u$ that could be cancelled. The residual network has an edge wherever $r(u,v) > 0$. A path from $s$ to $t$ in it is an **augmenting path**, and the smallest residual capacity on the path is its bottleneck $k$.

Augmenting means pushing $k$ along each step of the path: first cancel opposite flow, then add new flow. This changes the net flow through each step by $k$ and respects the capacities. An inner vertex of the path receives $k$ more and passes on $k$ more, whether by adding or by cancelling, so conservation survives. The value rises by $k$. In terms of residual capacities, $r(u,v)$ falls by $k$ and $r(v,u)$ rises by $k$.

The **Ford-Fulkerson method** repeats this until there is no augmenting path. If the path is always one with the fewest edges, found by [breadth-first search](breadth-first-search.md), it is called the **Edmonds-Karp algorithm**.

```python
from collections import deque

def max_flow(capacity, s, t):
    r = {}
    for (u, v), c in capacity.items():
        r.setdefault(u, {})[v] = r.get(u, {}).get(v, 0) + c
        r.setdefault(v, {}).setdefault(u, 0)
    value = 0
    while True:
        parent, queue = {s: None}, deque([s])
        while queue and t not in parent:
            u = queue.popleft()
            for v in sorted(r[u]):
                if v not in parent and r[u][v] > 0:
                    parent[v] = u
                    queue.append(v)
        if t not in parent:
            return value, sorted(parent)
        path = [t]
        while path[-1] != s:
            path.append(parent[path[-1]])
        path.reverse()
        steps = list(zip(path, path[1:]))
        k = min(r[u][v] for u, v in steps)
        for u, v in steps:
            r[u][v] -= k
            r[v][u] += k
        value += k
        print(" ".join(path), "+", k)

network = {("s", "a"): 4, ("s", "b"): 3, ("a", "c"): 3, ("a", "d"): 2,
           ("b", "c"): 3, ("c", "t"): 3, ("d", "t"): 4}
print(max_flow(network, "s", "t"))
```

```output
s a c t + 3
s a d t + 1
s b c a d t + 1
(5, ['a', 'b', 'c', 's'])
```

## The example by hand

The first search finds $s, a, c, t$ with residual capacities $4, 3, 3$, so three units pass and both $a \to c$ and $c \to t$ are full. The second finds $s, a, d, t$ with $1, 2, 4$ and adds one unit. Now $s \to a$ is full.

From $s$ only $b$ can be reached directly, and from $b$ only $c$. The edge $c \to t$ is full, and in the original graph the search would end here with a flow of 4. In the residual network one can go from $c$ to $a$, since $a \to c$ carries 3 units that may be cancelled. The path $s, b, c, a, d, t$ has residual capacities $3, 3, 3, 1, 3$. One unit from $b$ takes the place at $c$ of one unit that came from $a$, and the unit from $a$ is diverted to $d$. The flow is now 5.

The last search reaches $a$, $b$ and $c$, but not $d$ or $t$. The cut with $S = \{s, a, b, c\}$ is crossed forwards by $a \to d$ and $c \to t$, of total capacity $2 + 3 = 5$. This equals the flow, so no better flow exists.

![Left: the residual network after two augmentations. The third path runs from c to a against the original edge, which means taking back one of the three units sent from a to c. Right: the final flow, written as flow over capacity. The vertices still reachable from s are shaded, and the two edges that leave them are full.](../../../figures/algorithms-and-data-structures/graph-algorithms/flow-residual-and-cut.svg)

## The max-flow min-cut theorem

**Theorem.** For a flow $f$ the following are equivalent: (1) $f$ is maximum; (2) there is no augmenting path; (3) $|f|$ equals the capacity of some cut. Hence the largest value of a flow equals the smallest capacity of a cut.

*Proof.* (1) implies (2), because an augmenting path would increase the value. (3) implies (1), because no flow exceeds any cut. For (2) implies (3), let $S$ be the set of vertices reachable from $s$ in the residual network. Without an augmenting path $t \notin S$, so $S$ defines a cut. If $u \in S$ and $v \notin S$, then $r(u,v) = 0$, otherwise $v$ would be reachable. Both $c(u,v) - f(u,v)$ and $f(v,u)$ are non-negative and their sum is zero, so $f(u,v) = c(u,v)$ and $f(v,u) = 0$. The formula for $|f|$ across the cut then gives exactly its capacity.

For the final sentence one needs a maximum flow to exist. It does, because a continuous function attains its maximum on the closed and bounded set of flows. The proof also shows how to obtain a minimum cut: run one more search and take what is reachable. $\blacksquare$

## Running time

If all capacities are integers, every bottleneck is an integer, so each augmentation adds at least 1 and the method stops with a flow that is an integer on every edge. This **integrality** is what makes flows useful for counting problems. With $E$ edges, and ignoring isolated vertices, one search costs $O(E)$ (the code also sorts neighbours, only to make its output reproducible), which gives $O(E\,|f^*|)$ in total for a maximum value $|f^*|$. The bound can be nearly attained. Take edges $s \to a$, $s \to b$, $a \to t$, $b \to t$ of capacity 1000 and $a \to b$ of capacity 1. If the paths alternate between $s, a, b, t$ and $s, b, a, t$, each adds one unit, and 2000 of them are needed. With irrational capacities and badly chosen paths the method may never stop.

Breadth-first search removes the dependence on the capacities. Let $d(v)$ be the number of edges on a shortest residual path from $s$ to $v$. Augmenting along a shortest path creates only edges $v \to u$ opposite to a path edge $u \to v$, and these lead from level $d(u)+1$ to level $d(u)$. So every edge $x \to y$ of the new network satisfies $d(y) \le d(x) + 1$ for the old distances, and therefore distances never decrease. Each augmentation uses up some edge $u \to v$, its bottleneck. That edge can return only when a later path goes from $v$ to $u$, and then the distance of $u$ is at least $d(v) + 1 = d(u) + 2$. As distances stay below the number $V$ of vertices, each of the at most $2E$ residual edges is a bottleneck $O(V)$ times. There are $O(VE)$ augmentations and the total time is $O(VE^2)$, for any real capacities on which arithmetic is exact.

## Matchings as flows

Suppose workers must be assigned to jobs, each worker to at most one job and each job to at most one worker, and only certain pairs are suitable. Draw an edge of capacity 1 from $s$ to each worker, from each worker to each suitable job, and from each job to $t$. An integer flow uses each worker and each job at most once, so it is an assignment, and its value is the number of pairs. Every assignment is also such a flow. The largest assignment is thus a maximum flow, and an augmenting path is a chain of reassignments that ends by employing one more worker.

## Common mistakes

Leaving out the backward edges gives a method that is fast and wrong: in the example it stops at 4. A second mistake is to add the capacities of edges in both directions across a cut. In the example the cut $S = \{s, b, c\}$ has capacity $4 + 3 = 7$, from $s \to a$ and $c \to t$; the edge $a \to c$ enters $S$ and does not count. Third, a full edge need not belong to a minimum cut. In the final flow $s \to a$ is full, yet raising its capacity alone changes nothing, because the cut with capacity 5 does not contain it.

The problem is also a [linear program](../design-techniques/linear-programming.md), and the theorem is an instance of duality: the cut is the certificate that the flow is optimal.
