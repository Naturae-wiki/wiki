---
id: algorithms-and-data-structures/graph-algorithms/strongly-connected-components
title: Strongly connected components
summary: Splitting a directed graph into maximal parts whose vertices all reach each other, in linear time.
prerequisites: [algorithms-and-data-structures/graph-algorithms/topological-sorting]
tags: [algorithms, graph-algorithms]
aliases: [componenti fortemente connesse, algoritmo di Kosaraju]
references:
  - title: "Strongly connected components and the condensation graph"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/strongly-connected-components.md
    license: CC-BY-SA-4.0
    note: Checked the definitions, the acyclic condensation, the lemma on exit times, both searches of Kosaraju's algorithm and Tarjan's one-search method.
  - title: "2-SAT"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/2SAT.md
    license: CC-BY-SA-4.0
    note: Checked the implication graph and the criterion that no variable shares a component with its negation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a town with one-way streets, being able to drive from the station to the museum does not mean that you can drive back. Some squares, though, belong together: from any of them you can reach any other and return. Group the squares in this way and the map simplifies. Inside a group you can go wherever you like, and between groups traffic flows in one direction only, because if it were possible to leave a group and come back, the two groups would have been one. These groups are the strongly connected components of a directed graph, and two depth-first searches are enough to find them all.

## Definition

Let $G$ be a directed graph with $n$ vertices and $m$ edges. Write $u \leftrightarrow v$ if there is a path from $u$ to $v$ and a path from $v$ to $u$, where a path with no edges counts, so that $u \leftrightarrow u$.

This is an [equivalence relation](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md). It is reflexive by the convention on empty paths and symmetric by its form. It is transitive because paths can be joined: from $u$ to $v$ to $w$, and from $w$ to $v$ to $u$. Its classes are the **strongly connected components**. Every vertex belongs to exactly one of them, and a vertex that lies on no cycle forms a component by itself.

An edge may lead from one component to another, so the components partition the vertices but not the edges.

## The condensation

Shrink each component to a single point. The **condensation** of $G$ has one vertex for each component, and an edge from $C$ to $C'$, with $C \ne C'$, whenever some edge of $G$ goes from a vertex of $C$ to one of $C'$.

**The condensation is acyclic.** Suppose that it had a cycle through two different components $C$ and $C'$. Within a component one can move freely, so the edges of the cycle could be linked into paths of $G$ from any vertex of $C$ to any vertex of $C'$ and back. Then those vertices would be equivalent and $C$ and $C'$ would be the same class.

Every directed graph is therefore a DAG of strongly connected parts, and the condensation has a [topological order](topological-sorting.md).

![Above, a directed graph with nine vertices. Dashed frames enclose its strongly connected components, and the small number beside each vertex tells when it finishes in the first search, from 1st to 9th. Below, the condensation, which has no cycles; each component carries the largest finishing number of its vertices, and the numbers decrease along every arrow.](../../../figures/algorithms-and-data-structures/graph-algorithms/scc-and-condensation.svg)

## What finishing times reveal

Run a [depth-first search](depth-first-search.md) on all of $G$, and let $f(v)$ be the finishing time of $v$. For a component $C$ let $f(C)$ be the largest finishing time of its vertices.

**Lemma.** If the condensation has an edge from $C$ to $C'$, then $f(C) > f(C')$.

*Proof.* We use one fact about depth-first search: if, when $x$ is discovered, there is a path from $x$ to $y$ whose other vertices are all undiscovered, then $y$ is discovered and finished before $x$ finishes. Otherwise, take the first vertex on the path that is not discovered before $x$ finishes. The vertex before it is $x$ or has been discovered during the visit of $x$, so all its edges have been examined by the time $x$ finishes, including the one to this vertex, which would have been discovered. This is a contradiction. Vertices discovered during the visit of $x$ also finish before $x$.

Now let $x$ be the first vertex discovered in $C \cup C'$.

- If $x$ is in $C$, then every other vertex of $C$ and $C'$ can be reached from $x$ by a path within $C \cup C'$, and all of these are undiscovered. They all finish before $x$, so $f(C) = f(x) > f(C')$.
- If $x$ is in $C'$, all the rest of $C'$ finishes before $x$, so $f(C') = f(x)$. No vertex of $C$ can be reached from $x$, since the condensation is acyclic. So the vertices of $C$ are still undiscovered when $x$ finishes, and they finish later. $\blacksquare$

In particular, the vertex that finishes *last* belongs to a component that no edge enters.

## Kosaraju's algorithm

A search started in a component from which no edge leaves visits that component and nothing else. The lemma does not point to such a component, but to one that no edge *enters*. The remedy is to reverse all edges. The reversed graph has the same components, since "there and back" is unaffected by swapping the two directions, and an entrance becomes an exit.

1. Search $G$ and list the vertices in order of finishing.
2. Go through this list backwards. From each vertex not yet assigned, search the reversed graph among the unassigned vertices. The vertices found form one component.

```python
def components(adj):
    finished, seen = [], set()

    def visit(graph, v, out):
        seen.add(v)
        for u in graph[v]:
            if u not in seen:
                visit(graph, u, out)
        out.append(v)

    for v in adj:
        if v not in seen:
            visit(adj, v, finished)

    back = {v: [] for v in adj}
    for v in adj:
        for u in adj[v]:
            back[u].append(v)

    seen.clear()
    result = []
    for v in reversed(finished):
        if v not in seen:
            result.append([])
            visit(back, v, result[-1])
    return finished, result

adj = {"A": "B", "B": "CD", "C": "A", "D": "E", "E": "F",
       "F": "DI", "G": "FH", "H": "GI", "I": ""}
finished, comps = components(adj)
print("".join(finished))
print(["".join(sorted(c)) for c in comps])
```

```output
CIFEDBAHG
['GH', 'ABC', 'DEF', 'I']
```

**Why each search finds one component.** Assume that all the earlier searches of step 2 removed whole components, and let $r$ be the next starting vertex, in component $C$. No vertex of $C$ has been removed, so the search reaches all of $C$. Could it go further? An edge of the reversed graph from $C$ to another component $C'$ is an edge of $G$ from $C'$ to $C$, so $f(C') > f(C)$ by the lemma. Since $r$ has the largest finishing time among the vertices left, $f(C) = f(r)$, and $C'$ contains a vertex that finishes later than $r$. That vertex has been removed, and with it all of $C'$. By induction, every search removes exactly one component.

The same argument shows that components are produced in order of decreasing $f(C)$, which by the lemma is a topological order of the condensation.

## The example by hand

The first search starts at A and goes to B, then C. The edge from C leads back to A, which is active, so C finishes first. Back in B, the search goes to D, E and F. From F, D is active and I is new; I has no edges and finishes second. Then F, E, D, B and A finish. The outer loop starts again at G, which finds F finished and visits H. H finishes, then G. The order is C, I, F, E, D, B, A, H, G.

Now read it backwards on the reversed graph. The only edge that enters G in the original graph comes from H, and the only one that enters H comes from G, so the search from G gives G, H. The next unassigned vertex is A. The edge into A comes from C, the edge into C from B, and the edge into B from A: component A, B, C. Next is D, entered from B, already assigned, and from F; F is entered from E and from G, and E from D: component D, E, F. Finally I is entered from F and H, both assigned, and stands alone.

## Cost

Each search handles every vertex once and every edge once, and building the reversed graph takes one more pass. The total is $O(n + m)$ time and memory with adjacency lists. For comparison, a separate search from every vertex costs $O(n(n + m))$. The recursive program suits small graphs; for long paths it needs an explicit stack.

*Tarjan's algorithm* needs only one search and no reversed graph. It keeps the discovered but unassigned vertices on a stack and computes, for each vertex $v$, the earliest discovery time of an unassigned vertex that can be reached by going down the tree from $v$ and then taking at most one other edge. If that is the time of $v$ itself, then $v$ was the first of its component to be discovered, and the component is popped from the stack. The bound is the same, $O(n + m)$, and the components come out in reverse topological order. We give this method without proof.

## Checks and limiting cases

In a DAG no two vertices reach each other, so there are $n$ components of one vertex, the condensation is $G$ itself, up to parallel edges, and the list of step 1 read backwards is a topological order. At the other extreme, a directed cycle through all the vertices forms a single component.

## Common mistakes

**Skipping the reversal.** It is tempting to search the original graph in order of *increasing* finishing time, hoping that the first vertex to finish lies in a component without exits. It need not. In the example C finishes first, and a search from C in the original graph reaches A, B, D, E, F and I as well. The lemma speaks about the latest vertex of each component, and says nothing about the earliest.

**Confusing weak and strong connection.** Ignoring the directions, the example is in one piece. It still has four strongly connected components.

## Uses

Many questions about a directed graph can be answered on its condensation, by working along a topological order. A set of modules that import each other in a circle is a component with more than one vertex, and a build tool can treat it as one unit. In logic, a formula made of clauses with two literals each becomes a graph of implications, and it can be satisfied exactly when no variable is in the same component as its negation. This makes a special case of the satisfiability problem solvable in linear time, although no efficient algorithm is known for the general one.
