---
id: algorithms-and-data-structures/graph-algorithms/topological-sorting
title: Topological sorting
summary: Ordering the vertices of a directed acyclic graph so that every edge points forward.
prerequisites: [algorithms-and-data-structures/graph-algorithms/depth-first-search]
tags: [algorithms, graph-algorithms, scheduling]
aliases: [ordinamento topologico, topological order]
references:
  - title: "Topological Sorting"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/topological-sort.md
    license: CC-BY-SA-4.0
    note: Checked the definition, non-uniqueness, impossibility with cycles, and the order by decreasing finishing time of depth-first search.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some tasks have to wait for others: the onion must be chopped before it is fried, a source file compiled before the program is linked, a course passed before the next one starts. Draw an arrow from each task to those that depend on it. Someone who can do one thing at a time needs a list of all the tasks in which no arrow points backwards. Finding such a list is topological sorting. It is possible exactly when the arrows contain no cycle, and there are two short linear-time methods for it, one that works from the front of the list and one that works from the back.

## Definition

Let $G = (V, E)$ be a directed graph with $n$ vertices and $m$ edges. A *topological order* of $G$ is a list containing each vertex once such that, for every edge from $u$ to $v$, $u$ comes before $v$. By following edges one at a time, the same is true whenever there is a path of at least one edge from $u$ to $v$.

If $G$ has a cycle there is no such order, because a vertex on the cycle would have to come before itself. So the graph must be a directed acyclic graph, or DAG. This condition is also sufficient, as both algorithms below prove by producing an order.

An order is usually not unique. Two vertices with no path between them in either direction may appear in either order. In mathematical terms, reachability in a DAG is a [partial order](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md) on the vertices, and a topological sort extends it to a total one.

## From the front: Kahn's algorithm

The first task in the list must be one that waits for nothing, that is, a vertex of in-degree 0. Every DAG with at least one vertex has one. Otherwise we could start anywhere and keep stepping backwards along an incoming edge; since there are finitely many vertices, some vertex would be met twice, and the stretch between the two meetings would be a cycle.

This suggests the method. Write down a vertex of in-degree 0, delete it with its outgoing edges, and repeat. What remains after a deletion is still acyclic, so the argument applies again until nothing is left. When $v$ is written, all vertices with an edge to $v$ have been deleted, and so written, before it. The list is a topological order.

Nothing need actually be deleted. It is enough to keep, for each vertex, a counter of the incoming edges not yet removed, and a collection of the vertices whose counter has reached zero.

```python
from collections import deque

def kahn(adj):
    waiting = {v: 0 for v in adj}
    for v in adj:
        for u in adj[v]:
            waiting[u] += 1
    ready = deque(v for v in adj if waiting[v] == 0)
    order = []
    while ready:
        v = ready.popleft()
        order.append(v)
        for u in adj[v]:
            waiting[u] -= 1
            if waiting[u] == 0:
                ready.append(u)
    if len(order) < len(adj):
        raise ValueError("the graph has a cycle")
    return order

adj = {"A": "D", "B": "C", "C": "F", "D": "G", "E": "F", "F": "G", "G": ""}
print(kahn(adj))
```

```output
['A', 'B', 'E', 'D', 'C', 'F', 'G']
```

If the graph has a cycle, no vertex on it ever reaches counter zero, because each waits for the one before it. The list then comes out shorter than $n$, which is how the program detects the problem. Conversely, if the list is short, every vertex left over still has an incoming edge from a vertex left over, and the backwards walk above finds a cycle among them.

## A worked example: pasta with tomato sauce

The program describes a small recipe: A boil water, B chop onion, C fry onion, D cook pasta, E open tomatoes, F simmer sauce, G mix. The initial counters are 0 for A, B and E, 1 for C and D, and 2 for F and G. The collection of ready tasks starts as A, B, E.

Taking A brings D to zero; D joins the queue. Taking B does the same for C. Taking E lowers F from 2 to 1. Taking D lowers G from 2 to 1. Taking C brings F to 0, and taking F brings G to 0. The result is A, B, E, D, C, F, G.

![Above, the graph of the recipe, with the in-degree written at the upper left of each vertex and the three tasks that wait for nothing shaded. Below, the same seven vertices in the order found, numbered from 1 to 7, with the same edges: all the arrows point to the right.](../../../figures/algorithms-and-data-structures/graph-algorithms/topological-order.svg)

How many orders are valid? G is always last. B must precede C and both E and C precede F, so B, C, E can be arranged in 3 ways (E in any of three positions), followed by F. The chain A, D is independent of these four, and can be interleaved with them in $\binom{6}{2} = 15$ ways, choosing which two of the first six places it occupies. That makes $3 \cdot 15 = 45$ orders, out of $7! = 5040$ arrangements. A brute-force count confirms it:

```python
from itertools import permutations

valid = 0
for p in permutations(adj):
    place = {v: i for i, v in enumerate(p)}
    valid += all(place[v] < place[u] for v in adj for u in adj[v])
print(valid)
```

```output
45
```

## From the back: finishing times

[Depth-first search](depth-first-search.md) gives a second method. Run it on the whole graph and list the vertices by decreasing finishing time.

To see that this works, take an edge from $u$ to $v$ in a DAG and look at the moment when the search examines it. The state of $v$ can be:

- undiscovered: then $v$ is visited at once and finishes before $u$ does;
- finished: then $v$ has finished, while $u$ has not;
- active: then this would be a back edge, which closes a cycle, and a DAG has none.

In both possible cases $f(v) < f(u)$, so $u$ comes before $v$ in the list. In practice there is no need to sort by time. Append each vertex to a list when it finishes and reverse the list at the end.

```python
def by_finishing_time(adj):
    seen, finished = set(), []
    def visit(v):
        seen.add(v)
        for u in adj[v]:
            if u not in seen:
                visit(u)
        finished.append(v)
    for v in adj:
        if v not in seen:
            visit(v)
    return finished[::-1]

print(by_finishing_time(adj))
```

```output
['E', 'B', 'C', 'F', 'A', 'D', 'G']
```

By hand: from A the search goes to D and G, which finish in the order G, D, A. From B it goes to C and F and finishes F, C, B. Then E finishes. Reversing G, D, A, F, C, B, E gives the output. It differs from Kahn's result, and both are correct.

This short version assumes that the input is acyclic. On a graph with a cycle it still returns a list, which cannot be a topological order, and gives no warning. A safe version must also look for back edges.

## Cost and uniqueness

With adjacency lists, each method handles every vertex once and every edge a constant number of times (twice in Kahn's algorithm, to count it and to remove it), so both take $O(n + m)$ time. The extra memory is $O(n)$.

The order is unique exactly when each vertex in it has an edge to the next one. If all these edges exist, they fix every position. If one is missing, say between consecutive vertices $u$ and $v$, exchanging the two gives another valid order: only an edge from $u$ to $v$ could forbid it, since any longer path would need a vertex placed between them. In Kahn's algorithm, uniqueness shows as a collection of ready vertices that never holds more than one.

## Working along the order

A topological order lets a quantity be computed for each vertex from its predecessors in a single pass, since these come first. Suppose that the recipe tasks take, in invented but plausible minutes, A 8, B 3, C 5, D 10, E 1, F 15 and G 2, and that there are enough cooks to do independent tasks at the same time. The earliest finish of a task is its own duration plus the latest finish among the tasks it waits for. Along the order found by Kahn's algorithm:

| Task | A | B | E | D | C | F | G |
|---|---|---|---|---|---|---|---|
| Waits for | none | none | none | A | B | C, E | D, F |
| Earliest finish | 8 | 3 | 1 | 18 | 8 | 23 | 25 |

The meal takes 25 minutes, against 44 for one cook who cannot overlap any tasks. Tracing back which predecessor set each time gives B, C, F, G, with $3 + 5 + 15 + 2 = 25$: the *critical path*. Boiling the water a minute faster would not help. This is a longest path computation, and it is easy here because the graph is acyclic; in general directed graphs, no polynomial-time algorithm is known for the longest simple path.

## Common mistakes

The direction of the arrows is a convention that must be fixed first. If edges point from a task to what it *needs*, as in many package lists, the order comes out reversed, with prerequisites last. Another error is to use the order of *discovery* instead of the reverse order of finishing. In the example, the discovery order is A, D, G, B, C, F, E, which puts "mix" before "simmer sauce".

## Where this leads

Build tools, spreadsheets that recalculate cells and package managers all order dependent work in this way. In a graph with cycles, the vertices that lie on common cycles can be merged into groups, and the graph of the groups is acyclic. Finding these strongly connected components, again with finishing times, is the subject of a later page. The idea of computing values in an order where everything needed is ready also underlies dynamic programming.
