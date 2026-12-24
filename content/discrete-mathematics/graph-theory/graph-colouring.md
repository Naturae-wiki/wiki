---
id: discrete-mathematics/graph-theory/graph-colouring
title: Graph colouring
summary: Assigning colours so that neighbours differ, the chromatic number, greedy colouring and bipartite graphs.
prerequisites: [discrete-mathematics/graph-theory/graphs]
tags: [graph-theory, colouring, greedy-algorithms]
aliases: [colorazione dei grafi, numero cromatico, grafi bipartiti]
references:
  - title: "Graph coloring"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Graph_coloring
    license: CC-BY-SA-4.0
    note: Checked the clique and degree bounds, Brooks' theorem, greedy behaviour on crown graphs and the complexity of 2- and 3-colouring.
  - title: "Check whether a graph is bipartite"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/bipartite-check.md
    license: CC-BY-SA-4.0
    note: Checked the even cycle criterion and the search that assigns the two sides.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some things must not share a resource: two exams taken by the same student cannot be held at the same hour, two nearby transmitters should not use the same frequency. Make a [graph](graphs.md) with an edge between every two things in conflict, and hand out colours so that neighbours always differ. The colours stand for hours or frequencies, and the question is how few are enough. Two colours lead to a clean theory and a fast algorithm. From three colours on, the problem becomes hard in general, and simple rules give bounds instead of exact answers.

## Definitions

A proper colouring of a graph $G = (V, E)$ with $k$ colours is a function $c: V \to \{1, \dots, k\}$ such that $c(u) \ne c(v)$ for every edge $\{u, v\}$. The function does not have to use all $k$ values. The chromatic number $\chi(G)$ is the smallest $k$ for which a proper colouring exists. Graphs here are finite and simple; a loop would make a proper colouring impossible, and parallel edges would change nothing.

The vertices of one colour form an independent set, a set in which no two vertices are adjacent. So a colouring with $k$ colours is a partition of $V$ into at most $k$ independent sets.

Some values follow directly. A graph with at least one vertex has $\chi = 1$ exactly when it has no edges. The complete graph $K_n$ has $\chi(K_n) = n$, since all its vertices need different colours. A cycle with an even number of vertices has $\chi = 2$, by alternating. An odd cycle has $\chi = 3$: alternating two colours gives the first and the last vertex the same colour although they are adjacent, and a third colour for the last vertex repairs this.

## A lower bound and an upper bound

A clique is a set of vertices that are all adjacent to one another. Its vertices need different colours, so if $\omega(G)$ is the size of a largest clique,

$$
\chi(G) \ge \omega(G) .
$$

For an upper bound, colour the vertices greedily. Put them in some order and give each in turn the smallest colour not used by its neighbours that are already coloured. When $v$ is reached, at most $\deg(v)$ colours are blocked, so one of the first $\deg(v) + 1$ is free. With $\Delta(G)$ for the largest degree,

$$
\chi(G) \le \Delta(G) + 1 .
$$

Complete graphs and odd cycles attain this bound. Brooks' theorem, which we only quote, says that among connected graphs they are the only ones: every other connected graph satisfies $\chi(G) \le \Delta(G)$.

Both bounds can be far off. The star with one centre and 100 leaves has $\Delta + 1 = 101$ but $\chi = 2$. The cycle on 5 vertices has $\omega = 2$ but $\chi = 3$, and the gap can be made as large as we like: there are graphs without triangles whose chromatic number exceeds any given number, a fact we also only quote.

## Worked example: an exam timetable

Six exams $A, \dots, F$ have a student in common in the pairs $AB, AC, BC, BD, CD, DE, EF, AF$. How many time slots are needed?

Greedy colouring in alphabetical order goes as follows. $A$ gets 1. $B$ is adjacent to $A$ and gets 2. $C$ is adjacent to $A$ and $B$ and gets 3. $D$ is adjacent to $B$ (2) and $C$ (3), so 1 is free. $E$ is adjacent to $D$ (1) and gets 2. $F$ is adjacent to $A$ (1) and $E$ (2) and gets 3.

![The conflict graph of the six exams with the greedy colour of each vertex, and the timetable read from it: A and D in slot 1, B and E in slot 2, C and F in slot 3.](../../../figures/discrete-mathematics/graph-theory/exam-colouring.svg)

Three slots suffice. Fewer are impossible, because $A$, $B$ and $C$ are pairwise adjacent and need three different ones. The clique bound and the colouring we found meet, so $\chi = 3$. This is the usual way to certify an optimal colouring by hand: exhibit a colouring with $k$ colours and a clique of size $k$. When $\chi > \omega$, as in the cycle on 5 vertices, no such clique exists and another argument is needed.

## Greedy depends on the order

The degree bound holds for every order, but the number of colours used does not stay the same. Take vertices $a_1, \dots, a_n$ and $b_1, \dots, b_n$, with $n \ge 2$, and join $a_i$ to $b_j$ whenever $i \ne j$. This crown graph has $\chi = 2$: one colour for the $a$'s and one for the $b$'s. Greedy finds that colouring if all the $a$'s come first. In the order $a_1, b_1, a_2, b_2, \dots$ something else happens. The vertices $a_1$ and $b_1$ are not adjacent and both get 1. Then $a_2$ is adjacent to $b_1$ and gets 2, and $b_2$ is adjacent to $a_1$ and gets 2. By induction each pair $a_i, b_i$ sees the colours $1, \dots, i-1$ and receives colour $i$, so greedy uses $n$ colours.

![The crown graph with four vertices on each side, coloured greedily in two orders. Taking one side first needs 2 colours. Taking the pairs a1 b1, a2 b2 and so on needs 4, one new colour for each pair.](../../../figures/discrete-mathematics/graph-theory/greedy-colouring-order.svg)

A good order always exists. Take a colouring with $\chi$ colours and list the vertices of colour 1 first, then those of colour 2, and so on. Greedy never gives a vertex of class $i$ a colour above $i$: by induction the earlier classes received colours below $i$, and vertices of the same class do not block one another. The difficulty is that finding this order requires knowing the colouring.

## Two colours: bipartite graphs

A graph is bipartite if $V$ can be split into two sides so that every edge joins one side to the other. This is the same as having a proper colouring with two colours. One side may be empty when there are no edges.

**Theorem.** A graph is bipartite if and only if it has no cycle of odd length.

If the graph is bipartite, a walk changes side at every step, so a closed walk has an even number of steps, and every cycle is even. For the converse it is enough to treat each connected component separately. Fix a vertex $s$ in it and let $d(v)$ be the length of a shortest path from $s$ to $v$. Colour $v$ by the parity of $d(v)$. Suppose an edge $\{u, v\}$ had both ends of the same parity. The distances of two neighbours differ by at most 1, so $d(u) = d(v)$. Take shortest paths from $s$ to $u$ and to $v$, and let $w$ be the last vertex they have in common. It is at the same distance from $s$ on both paths, so the parts from $w$ to $u$ and from $w$ to $v$ have equal length $\ell$. Since $u \ne v$, $\ell \ge 1$. These parts and the edge $\{u, v\}$ form a cycle of length $2\ell + 1$, which is odd. So without odd cycles no such edge exists, and the colouring is proper.

The proof is also an algorithm. Visit each component from a starting vertex, give each new vertex the colour opposite to the one it was reached from, and stop with the answer "no" if an edge joins equal colours. With adjacency lists this takes time proportional to $|V| + |E|$.

## Three or more colours

Deciding whether a graph can be coloured with 3 colours is NP-complete, and the same is true for each fixed $k \ge 3$. No polynomial-time algorithm for these problems is known. In practice one uses greedy colouring with a sensible order, for instance by decreasing degree, or exact search on small graphs. Particular families are easier: graphs whose vertices are time intervals, with edges between overlapping ones, are coloured optimally by the greedy method when the intervals are taken by starting time.

## Common mistakes

"Greedy used 4 colours" shows $\chi \le 4$ and not $\chi = 4$. "There is no triangle" does not imply that two colours are enough, as the cycle on 5 vertices shows; for bipartiteness all odd cycles count. In modelling, edges stand for conflicts, not for compatibility; with the opposite convention the colour classes lose their meaning.

## Where this leads

Compilers assign variables to processor registers by colouring a graph in which two variables are adjacent when both are needed at the same time. Bipartite graphs are the setting for matching workers to tasks. Maps give planar graphs, for which four colours always suffice, a theorem whose known proofs rely on extensive computer checking.
