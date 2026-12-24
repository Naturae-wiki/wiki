---
id: discrete-mathematics/graph-theory/graphs
title: Graphs
summary: Vertices joined by edges, directed or not, with degrees, paths, connectivity and the matrix and list representations.
prerequisites: [discrete-mathematics/logic-and-proof/sets-relations-and-functions]
tags: [graph-theory, discrete-mathematics, data-representation]
aliases: [grafi, grafo, teoria dei grafi]
references:
  - title: "Graphs (sets, functions, relations)"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/relations/graphs.tex
    license: CC-BY-4.0
    note: Checked the definition of a directed graph as a set with a relation, and the role of isolated vertices.
  - title: "Search for connected components in a graph"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/search-for-connected-components.md
    license: CC-BY-SA-4.0
    note: Checked the definition of components, the search that finds them, its O(n + m) cost and the adjacency list form.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A graph records which pairs of things are connected and forgets everything else about them. The things are drawn as points, called vertices or nodes, and the connections as lines, called edges. Cities and roads, web pages and links, tasks and the order in which they must be done, people and friendships all fit this pattern. Because the description is so bare, one theorem or one algorithm about graphs serves all these uses. The drawing is only an aid: two pictures that look different show the same graph if the same pairs are joined.

## Undirected and directed graphs

A simple undirected graph is a pair $G = (V, E)$, where $V$ is a set of vertices and $E$ is a set of unordered pairs $\{u, v\}$ with $u, v \in V$ and $u \ne v$. All graphs here are finite. Two vertices joined by an edge are adjacent, or neighbours, and the edge is incident to both. We write $n = |V|$ and $m = |E|$. Since each edge is a pair of different vertices,

$$
0 \le m \le \frac{n(n-1)}{2} ,
$$

and the upper limit is reached by the complete graph $K_n$, in which all pairs are adjacent.

In a directed graph the edges are ordered pairs $(u, v)$, drawn as arrows from $u$ to $v$. Then $E \subseteq V \times V$ is just a [relation](../logic-and-proof/sets-relations-and-functions.md) on $V$, and conversely each relation on $V$ can be drawn as a directed graph. This definition admits loops $(v, v)$, although many texts exclude them.

There are variants. A multigraph may have several edges between the same two vertices, and a weighted graph attaches a number to each edge, such as a length or a cost. Results stated for simple graphs may fail for the variants, so it matters which kind is meant. On this page "graph" alone means a simple undirected one.

## Degrees and the handshake lemma

The degree $\deg(v)$ is the number of edges incident to $v$. The degrees and the number of edges are tied together:

$$
\sum_{v \in V} \deg(v) = 2m .
$$

The proof counts edge ends. Each edge has two ends, so there are $2m$ ends in total; grouping them by the vertex they touch gives the sum of the degrees. A consequence is that the number of vertices of odd degree is even, because otherwise the sum would be odd. No party can have exactly five guests who shook hands with an odd number of others.

In a directed graph one distinguishes the out-degree, the number of edges leaving $v$, from the in-degree, the number entering it. Each edge leaves one vertex and enters one, so both sums equal $m$.

## Walks, paths and cycles

A walk is a sequence of vertices $v_0, v_1, \dots, v_k$ in which each consecutive pair is an edge. Its length is $k$, the number of edges, not of vertices. A path is a walk with no repeated vertex. A cycle is a walk with $k \ge 3$ that returns to its start, $v_k = v_0$, while $v_0, \dots, v_{k-1}$ are all different.

If a walk leads from $u$ to $v$, then so does a path. Take a shortest walk from $u$ to $v$. If it visited some vertex twice, cutting out the part between the two visits would leave a shorter walk with the same ends, which is impossible. So it repeats no vertex. It follows that a path, having at most $n$ vertices, has length at most $n-1$, and two vertices that can reach each other can do so in at most $n-1$ steps.

## Connectivity

Say that $u$ is connected to $v$ if there is a path from $u$ to $v$. In an undirected graph this relation is reflexive (a path of length 0), symmetric (reverse the path) and transitive (join two walks and shorten the result to a path). It therefore splits $V$ into classes, the connected components of the graph. The graph is connected when it has exactly one component.

A connected graph with $n$ vertices has at least $n-1$ edges. To see why, start with the $n$ vertices and no edges, which makes $n$ components, and insert the edges one at a time. An edge joins at most two components into one, so it lowers their number by at most 1. Going from $n$ components to 1 takes at least $n-1$ edges. The converse fails: many edges do not guarantee connectivity, since $K_{n-1}$ together with an isolated vertex is disconnected.

In a directed graph reachability need not be symmetric. A directed graph is strongly connected if every vertex can be reached from every other along the arrows.

## Two representations

A program needs the graph as data. Number the vertices $1, \dots, n$. The adjacency matrix is the $n \times n$ table with

$$
A_{ij} = \begin{cases} 1 & \text{if } \{i, j\} \in E, \\ 0 & \text{otherwise.} \end{cases}
$$

For an undirected graph it is symmetric, with zeros on the diagonal, and row $i$ adds up to $\deg(i)$. The adjacency lists instead store, for each vertex, the list of its neighbours.

![One graph in three forms. On the left the drawing, with the triangle 1, 2, 3, the edge from 3 to 4 and the separate edge from 5 to 6. In the middle its symmetric adjacency matrix, with ten ones. On the right the adjacency lists, which hold the same ten entries without the zeros.](../../../figures/discrete-mathematics/graph-theory/graph-representations.svg)

The matrix uses $n^2$ entries whatever the number of edges, answers "are $i$ and $j$ adjacent?" with one look-up, and needs a scan of $n$ entries to list the neighbours of a vertex. The lists use $n$ headers and $2m$ entries, give the neighbours directly, and answer the adjacency question by searching a list of length $\deg(i)$. Lists suit sparse graphs, where $m$ is far below $n^2$, and a matrix suits dense ones. A road network with a million junctions and three roads at each has 1.5 million edges: 3 million list entries, against $10^{12}$ matrix entries.

## Worked example

The graph in the figure has $V = \{1, \dots, 6\}$ and $E = \{12, 13, 23, 34, 56\}$, writing $12$ for $\{1, 2\}$. Its degrees are $2, 2, 3, 1, 1, 1$, with sum $10 = 2 \cdot 5$ as the handshake lemma requires, and four vertices have odd degree. The components are $\{1, 2, 3, 4\}$ and $\{5, 6\}$. With $m = 5 = n - 1$ edges the graph would have enough to be connected, but one of them closes the cycle $1, 2, 3, 1$ and joins nothing new.

The components can be found mechanically: begin at an unvisited vertex, repeatedly follow edges to unvisited neighbours, and start again elsewhere when nothing new is reachable.

```python
adj = {1: [2, 3], 2: [1, 3], 3: [1, 2, 4], 4: [3], 5: [6], 6: [5]}

def components(adj):
    seen, result = set(), []
    for start in adj:
        if start in seen:
            continue
        seen.add(start)
        group = [start]
        for v in group:              # group grows while we read it
            for u in adj[v]:
                if u not in seen:
                    seen.add(u)
                    group.append(u)
        result.append(group)
    return result

print(components(adj))
print(sum(len(nb) for nb in adj.values()))
```

```output
[[1, 2, 3, 4], [5, 6]]
10
```

Every list is read once, so the work is proportional to $n + m$.

## Common mistakes

An edge list alone does not determine a graph, because isolated vertices do not appear in any edge; $V$ must be given too. When an undirected graph is stored, each edge must be entered in both directions. Forgetting one of them silently produces a directed graph, which the symmetry of the matrix would reveal.

Terminology varies between books. Some call a path what is here a walk, and say "simple path" when vertices may not repeat. Check the definitions before using a theorem. Finally, "connected" does not mean "adjacent": vertices 1 and 4 in the example are connected through 3 but share no edge.

## Where this leads

Connected graphs without cycles are [trees](trees.md), the subject of the next page. In a connected graph the degrees decide whether all edges can be traversed in one go, as shown in [Eulerian and Hamiltonian paths](eulerian-and-hamiltonian-paths.md), and conflicts between neighbours lead to [graph colouring](graph-colouring.md). The algorithms part of the wiki takes the representations from here and builds on them breadth-first and depth-first search, shortest paths and network flows.
