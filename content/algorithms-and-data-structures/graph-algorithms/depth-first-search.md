---
id: algorithms-and-data-structures/graph-algorithms/depth-first-search
title: Depth-first search
summary: Exploring a graph by going as deep as possible, with the discovery and finishing times that reveal its structure.
prerequisites: [discrete-mathematics/graph-theory/graphs, algorithms-and-data-structures/data-structures/stacks-and-queues, algorithms-and-data-structures/foundations/recursion]
tags: [algorithms, graph-algorithms, recursion]
aliases: [visita in profondità, DFS]
references:
  - title: "Depth First Search"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/depth-first-search.md
    license: CC-BY-SA-4.0
    note: Checked the entry and exit times, the four classes of edges, the undirected case, cycle detection and the O(n + m) cost.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To explore a maze with a ball of string and a piece of chalk, walk down a corridor, mark each junction you reach, and always take an exit that leads somewhere unmarked. When no such exit remains, follow the string back to the previous junction and try the next one there. Depth-first search does this on a graph. It presses on from the most recently discovered vertex and backs up only when it is stuck. The route it takes is of little use for finding short paths. What makes the method valuable is its bookkeeping: noting when each vertex is entered and when it is left exposes cycles, ancestors and dependencies at almost no extra cost.

## The algorithm

The search works on a [graph](../../discrete-mathematics/graph-theory/graphs.md) with $n$ vertices and $m$ edges, given by adjacency lists. Visiting a vertex $v$ means marking it as discovered, then going through its neighbours and visiting, [recursively](../foundations/recursion.md), each one that is still undiscovered when its turn comes. In a directed graph the neighbours of $v$ are the vertices that its outgoing edges lead to. An outer loop starts a new visit from every vertex not yet discovered, so that the whole graph is covered.

A clock is advanced by 1 at each event. The *discovery time* $d(v)$ is the time when the visit of $v$ begins, and the *finishing time* $f(v)$ is the time when it ends, after all neighbours have been examined. There are $2n$ events, so the times are the numbers from 1 to $2n$, each used once.

If the visit of $v$ discovers $u$, then $v$ is the parent of $u$. The edges from parents to children form a set of rooted trees, the *depth-first forest*, with one tree for each visit started by the outer loop. The vertices below $v$ in its tree are its descendants. They are the vertices discovered while the visit of $v$ was in progress.

At any moment a vertex is in one of three states: undiscovered, active (discovered and not finished) or finished. The active vertices are the calls that are currently open, and they form the path in the forest from a root to the current vertex.

## Four kinds of edge

In a directed graph, consider the moment when the edge from $v$ to $u$ is examined. The state of $u$ sorts the edge into one of four classes.

- **Tree edge**: $u$ is undiscovered, so $v$ becomes its parent.
- **Back edge**: $u$ is active, so $u$ is an ancestor of $v$ or $v$ itself.
- **Forward edge**: $u$ is finished and $d(v) < d(u)$. Then $u$ was discovered while $v$ was active, so it is a descendant, reached earlier by another route.
- **Cross edge**: $u$ is finished and $d(u) < d(v)$. Then $u$ was finished before $v$ was discovered, and neither is an ancestor of the other.

```python
def dfs(adj):
    disc, fin, kind, clock = {}, {}, {}, 0

    def visit(v):
        nonlocal clock
        clock += 1
        disc[v] = clock
        for u in adj[v]:
            if u not in disc:
                kind[v + u] = "tree"
                visit(u)
            elif u not in fin:
                kind[v + u] = "back"
            else:
                kind[v + u] = "forward" if disc[v] < disc[u] else "cross"
        clock += 1
        fin[v] = clock

    for v in adj:
        if v not in disc:
            visit(v)
    return disc, fin, kind

adj = {"A": "BCD", "B": "D", "C": "D", "D": "B", "E": "CF", "F": ""}
disc, fin, kind = dfs(adj)
print({v: (disc[v], fin[v]) for v in adj})
print(kind)
```

```output
{'A': (1, 8), 'B': (2, 5), 'C': (6, 7), 'D': (3, 4), 'E': (9, 12), 'F': (10, 11)}
{'AB': 'tree', 'BD': 'tree', 'DB': 'back', 'AC': 'tree', 'CD': 'cross', 'AD': 'forward', 'EC': 'cross', 'EF': 'tree'}
```

## The run step by step

A is discovered at time 1 and leads to B at time 2, which leads to D at time 3. D has one outgoing edge, to B, which is active: a back edge. D is stuck and finishes at 4, then B finishes at 5. Back in A, the next neighbour is C, discovered at 6. Its edge leads to D, finished and discovered earlier: a cross edge. C finishes at 7. A still has the edge to D, which is finished and was discovered after A: a forward edge. A finishes at 8. Everything reachable from A has been seen, so the outer loop starts again at E, which finds C finished (a cross edge between two trees) and discovers F.

![Depth-first search of the example. Above, the graph, with discovery and finishing times beside each vertex and the four kinds of edge distinguished by line style. Below, the interval from discovery to finish of each vertex: an interval lies inside that of its parent, and those of unrelated vertices do not overlap.](../../../figures/algorithms-and-data-structures/graph-algorithms/dfs-times.svg)

The result depends on the order of the lists. If the list of A began with D, then D would be a child of A, B a child of D, and the edge from B to D the back edge.

## Intervals are nested or disjoint

For two vertices $u$ and $v$ with $d(u) < d(v)$, either

$$
d(u) < d(v) < f(v) < f(u) \qquad \text{or} \qquad d(u) < f(u) < d(v) < f(v) ,
$$

and the first case holds exactly when $v$ is a descendant of $u$.

The reason is the behaviour of the call [stack](../data-structures/stacks-and-queues.md). If $v$ is discovered while $u$ is active, the call for $v$ is opened above that of $u$ and must close first, so $f(v) < f(u)$, and $v$ is a descendant of $u$. If $u$ is not active when $v$ is discovered, then it has already finished, so $f(u) < d(v)$, and $v$ was not discovered during the visit of $u$. The intervals therefore match like brackets and never overlap partially.

This gives an ancestor test in constant time. After one search, $u$ is a proper ancestor of $v$ if and only if $d(u) < d(v)$ and $f(v) < f(u)$. In the example D, with $(3, 4)$, is a descendant of A, with $(1, 8)$, and not of C, with $(6, 7)$, although there is an edge from C to D.

## Finding cycles

**Theorem.** A directed graph contains a cycle if and only if a depth-first search of it finds a back edge.

If there is a back edge from $v$ to $u$, the tree edges lead from the ancestor $u$ down to $v$, and the back edge closes the cycle. (If $u = v$, the edge is a loop, a cycle of length 1.)

Conversely, suppose there is a cycle, and let $u$ be the first of its vertices to be discovered. Call the cycle $u = w_0, w_1, \dots, w_k = u$. We show that $w_1, \dots, w_{k-1}$ are all descendants of $u$. Suppose that $w_i$ is $u$ or a descendant of $u$. Before $w_i$ finishes, its edge to $w_{i+1}$ is examined, so $w_{i+1}$ is discovered before $f(w_i) \le f(u)$. It is also discovered after $u$, by the choice of $u$. So it is discovered while $u$ is active, and it is a descendant of $u$. In particular $w_{k-1}$ is $u$ or a descendant of it. When the edge from $w_{k-1}$ to $w_k = u$ is examined, $u$ is still active, so this is a back edge.

In the example the back edge from D to B reveals the cycle B, D, B, the only one in the graph.

## The undirected case

In an undirected graph, each edge is stored at both ends and examined twice. Classified by the first examination, all edges are tree or back edges. Take an edge between $u$ and $v$ with $u$ discovered first. Since $v$ is in the list of $u$, it is discovered before $u$ finishes, so $v$ is a descendant of $u$. The edge is thus a tree edge or joins a vertex to an ancestor. There is no room for cross edges.

The second examination needs care. After discovering $v$ from $u$, the search finds $u$ in the list of $v$, active, and a careless program would report a back edge and a cycle. In a simple graph the edge leading back to the parent must be skipped. With this correction, the graph has a cycle exactly when a back edge appears.

## Cost and the recursion limit

Each vertex is visited once and each adjacency list is read once, so the time is $O(n + m)$ with adjacency lists. The memory is $O(n)$ for the marks and the stack. In the worst case the recursion is as deep as the graph has vertices: on a path of $100{,}000$ vertices, started at one end, the program above exceeds Python's default limit, normally 1,000 nested calls. The remedy is an explicit stack that remembers, for each active vertex, how far its list has been read.

```python
def finishing_order(adj):
    seen, order = set(), []
    for root in adj:
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(adj[root]))]
        while stack:
            v, rest = stack[-1]
            u = next((u for u in rest if u not in seen), None)
            if u is None:                 # nothing left: v is finished
                order.append(v)
                stack.pop()
            else:
                seen.add(u)
                stack.append((u, iter(adj[u])))
    return order

print(finishing_order(adj) == sorted(fin, key=fin.get))
```

```output
True
```

## Common mistakes

It is not enough to take [breadth-first search](breadth-first-search.md) and replace the queue with a stack while still marking vertices when they are added. On a triangle A, B, C started at A, both B and C would be marked at once and become children of A, leaving the edge between B and C as a cross edge, which a true depth-first search of an undirected graph cannot produce.

In a directed graph, meeting a vertex that has already been discovered does not prove that there is a cycle. The vertex must still be active; the cross and forward edges of the example lead to finished vertices. A path in the forest is also not a shortest one in general: the forest reaches D from A through B, though a direct edge exists.

## Where this leads

If a directed graph has no back edge, decreasing finishing times list its vertices so that all edges point forwards. That is [topological sorting](topological-sorting.md), the next page. The same times are the key to finding strongly connected components in linear time.
