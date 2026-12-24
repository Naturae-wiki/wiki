---
id: discrete-mathematics/graph-theory/eulerian-and-hamiltonian-paths
title: Eulerian and Hamiltonian paths
summary: Walks that use every edge once, settled by vertex degrees, and paths that visit every vertex once, with no such easy test.
prerequisites: [discrete-mathematics/graph-theory/graphs]
tags: [graph-theory, paths, complexity]
aliases: [cammini euleriani e hamiltoniani, circuito euleriano, ciclo hamiltoniano]
references:
  - title: "Finding the Eulerian path in O(M)"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/euler_path.md
    license: CC-BY-SA-4.0
    note: Checked the degree conditions, the role of isolated vertices and the linear-time stack algorithm.
  - title: "Hamiltonian path"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hamiltonian_path
    license: CC-BY-SA-4.0
    note: Checked Ore's theorem, the number of Hamiltonian cycles in a complete graph and the NP-completeness of the decision problem.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Can you draw a figure without lifting the pencil and without going over a line twice? Can a traveller visit every town exactly once and come home? Both questions ask for a route through a [graph](graphs.md) that uses everything once, the edges in the first case and the vertices in the second. They sound alike, but their difficulty is very different. The first is decided, for a connected graph, by looking at the degrees. For the second no comparably simple test is known, and there are strong reasons to think that none exists.

## Definitions

A trail is a walk that uses no edge more than once; it may pass through a vertex several times. An Euler trail contains every edge of the graph exactly once, and an Euler circuit is an Euler trail that ends where it began. The phrase "Eulerian path" is common for the same thing, although the walk usually repeats vertices.

A Hamiltonian path visits every vertex exactly once. A Hamiltonian cycle is a cycle through all the vertices. Neither has to use all the edges.

In this page graphs are finite and undirected. To avoid trivial exceptions, assume in the Eulerian part that the graph has at least one edge and that no vertex is isolated. An isolated vertex would not affect a trail through the edges, but it would spoil the word "connected" in the statements.

## Euler's condition

**Theorem.** A connected graph has an Euler circuit if and only if every vertex has even degree. It has an Euler trail that is not closed if and only if exactly two vertices have odd degree, and the trail then runs from one of them to the other.

**The condition is necessary.** Follow the trail and look at a vertex $v$. Each time the trail passes through $v$ it uses two edges, one to enter and one to leave. All edges at $v$ are used, so $\deg(v)$ is even, except that the first edge of the trail and the last one are not paired in this way. In a circuit those two edges meet at the same vertex and pair up with each other. In an open trail the starting and ending vertices each keep one unpaired edge, so exactly these two have odd degree.

**The condition is sufficient.** Let all degrees be even. Start at any vertex $s$ and walk along unused edges for as long as possible. On arriving at a vertex $v \ne s$, the walk has used an odd number of the edges at $v$: one for this arrival, and two for each earlier visit. Since $\deg(v)$ is even, an unused edge remains and the walk can go on. As the edges are finite in number, the walk must stop, and it can stop only at $s$. This gives a closed trail $C$.

If $C$ misses some edge, then, because the graph is connected, some unused edge touches a vertex $w$ of $C$. Without the edges of $C$ all degrees are still even, since $C$ uses an even number of edges at each vertex. So the same walk started at $w$ on unused edges yields another closed trail through $w$. Insert it into $C$ at a visit to $w$. The trail grows each time, and it ends up containing every edge.

If exactly two vertices $a$ and $b$ are odd, add a new vertex joined to both. Now all degrees are even, and an Euler circuit exists. Removing the new vertex and its two edges, which are consecutive in the circuit, leaves an Euler trail between $a$ and $b$.

By the handshake lemma the number of odd vertices is even, so it cannot be exactly one. With four or more, no Euler trail exists.

## Worked example: the house

The left graph in the figure is a children's drawing puzzle. Its edges are $AB, AC, AD, BC, BD, CD, CE, DE$. The degrees are $3$ for $A$ and $B$, $4$ for $C$ and $D$, and $2$ for $E$; the sum is $16 = 2 \cdot 8$. Two vertices are odd, so the house can be drawn in one stroke, but the pencil must start at one lower corner and finish at the other. Starting at the roof is bound to fail.

![Three graphs. The house on the left has an Euler trail, shown by the numbers 1 to 8 on its edges, and a Hamiltonian cycle. The two triangles sharing R in the middle have an Euler circuit but no Hamiltonian cycle. The complete graph on four vertices on the right has a Hamiltonian cycle, drawn thick, but no Euler trail.](../../../figures/discrete-mathematics/graph-theory/euler-and-hamilton.svg)

The splicing in the proof becomes a short program with a stack, known as Hierholzer's algorithm. Move forward while unused edges remain; when stuck, output the vertex and step back. The output, read backwards, is the trail.

```python
def euler_trail(edges, start):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    stack, trail = [start], []
    while stack:
        v = stack[-1]
        if adj[v]:
            u = adj[v].pop(0)
            adj[u].remove(v)       # the edge is used in both directions
            stack.append(u)
        else:
            trail.append(stack.pop())
    return "".join(reversed(trail))

print(euler_trail(["AB", "AC", "AD", "BC", "BD", "CD", "CE", "DE"], "A"))
```

```output
ABCADCEDB
```

The nine letters stand for eight edges. The code assumes that a trail exists and that `start` is an odd vertex if there are any. With a data structure that deletes an edge in constant time, the running time is proportional to the number of edges.

The seven bridges of Königsberg, the problem Euler studied, form a multigraph with four land areas of degrees $5, 3, 3, 3$. All four are odd, so no walk crosses each bridge exactly once. The theorem and its proof hold unchanged when parallel edges are allowed.

## Hamiltonian paths: conditions that help

For Hamiltonian cycles there are necessary conditions and sufficient ones, but no known condition that is both and also easy to check.

One necessary condition concerns removal. If a graph has a Hamiltonian cycle, deleting $k \ge 1$ vertices, with some vertex left over, leaves at most $k$ components, because deleting them from the cycle itself cuts it into at most $k$ pieces and the other edges can only join pieces. In the middle graph, deleting $R$ leaves two components, so there is no Hamiltonian cycle. There is still a Hamiltonian path, $P, Q, R, S, T$.

A sufficient condition is Ore's theorem: a simple graph with $n \ge 3$ vertices, in which every two non-adjacent vertices $u, v$ satisfy $\deg(u) + \deg(v) \ge n$, has a Hamiltonian cycle. In particular this holds when every degree is at least $n/2$, a result due to Dirac.

To see why Ore's theorem holds, suppose that a graph satisfies the condition but has no Hamiltonian cycle. Add edges as long as this creates no Hamiltonian cycle; degrees only grow, so the condition stays true. The final graph is not complete, because a complete graph on $n \ge 3$ vertices has a Hamiltonian cycle. Take two non-adjacent vertices $u$ and $v$. Adding $\{u, v\}$ would create a Hamiltonian cycle, so there is a Hamiltonian path $u = v_1, v_2, \dots, v_n = v$. Among the indices $i = 1, \dots, n-1$, exactly $\deg(u)$ have $v_{i+1}$ adjacent to $u$, and exactly $\deg(v)$ have $v_i$ adjacent to $v$. The two numbers add up to at least $n$ and there are only $n-1$ indices, so some $i$ has both properties. Then $v_1, \dots, v_i, v_n, v_{n-1}, \dots, v_{i+1}, v_1$ is a Hamiltonian cycle, a contradiction.

In the house the non-adjacent pairs are $A, E$ and $B, E$, each with sum $3 + 2 = 5 = n$, so a Hamiltonian cycle exists; one is $A, B, C, E, D, A$. The condition is not necessary: a cycle on 6 vertices is its own Hamiltonian cycle, although non-adjacent degrees add up only to $4$.

## Why the second problem is hard

Deciding whether a graph has a Hamiltonian cycle is NP-complete. A proposed cycle is quick to check, but no algorithm is known that finds one in polynomial time on every graph, and one would exist for this problem only if P equals NP. Trying everything is hopeless beyond small sizes. The complete graph $K_n$, for $n \ge 3$, has $(n-1)!/2$ Hamiltonian cycles: fix the starting vertex, order the others in $(n-1)!$ ways, and halve because each cycle is read in two directions. For $n = 4$ that is 3, and for $n = 20$ it is $19!/2 \approx 6.1 \times 10^{16}$.

Special graphs can still be easy, and practical solvers handle many large instances. NP-completeness concerns the worst case over all graphs.

## Common mistakes

Even degrees alone do not suffice: two separate triangles have only vertices of degree 2 and no Euler circuit, because the graph is not connected. The two properties are also independent of each other. As the figure shows, a graph may have an Euler circuit without a Hamiltonian cycle, or a Hamiltonian cycle without an Euler trail. Finally, failing a sufficient condition such as Ore's proves nothing; to show that a graph has no Hamiltonian cycle one needs an argument like the removal test, or an exhaustive search.

## Where this leads

Euler trails model routes that must cover every street, as in snow clearing, and appear in the reconstruction of a sequence from overlapping fragments. Adding edge lengths to the Hamiltonian problem gives the travelling salesman problem. The contrast between the two halves of this page is a first example of the boundary that computational complexity studies with the classes P and NP.
