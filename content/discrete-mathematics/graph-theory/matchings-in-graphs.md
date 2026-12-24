---
id: discrete-mathematics/graph-theory/matchings-in-graphs
title: Matchings in graphs
summary: Pairing vertices along edges, Hall's condition, augmenting paths and König's theorem.
prerequisites: [discrete-mathematics/graph-theory/graph-colouring, algorithms-and-data-structures/graph-algorithms/maximum-flow]
tags: [graph-theory, combinatorics, algorithms]
aliases: [accoppiamenti nei grafi, matching, teorema di Hall]
references:
  - title: "Kuhn's Algorithm for Maximum Bipartite Matching"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/kuhn_maximum_bipartite_matching.md
    license: CC-BY-SA-4.0
    note: Checked the definitions, Berge's lemma on augmenting paths and its proof by symmetric difference.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Four people apply for four jobs, and each is qualified for some of them. How many can be hired, if each person takes at most one job and each job at most one person? Draw a vertex for every person and every job, and an edge where the person is qualified. The question becomes: how many edges can be chosen so that no two share an end? Such a set of edges is a matching. The theory gives an algorithm that finds the largest one, and also something as useful in practice: when not everybody can be placed, a short proof that no arrangement could do better.

## Definitions

A **matching** in a finite simple [graph](graphs.md) $G$ is a set $M$ of edges no two of which share a vertex. A vertex is **matched** if it is an end of an edge in $M$, and **free** otherwise. A matching is **maximal** if no edge can be added to it, and **maximum** if no matching of $G$ has more edges. Every maximum matching is maximal, but not conversely: in the path $a - b - c - d$ the single edge $bc$ is maximal, while the maximum matching $\{ab, cd\}$ has two edges. A matching is **perfect** if it leaves no vertex free.

Most of this page concerns **bipartite** graphs, whose vertices split into two sides $L$ and $R$ with every edge joining the two sides. These are the graphs that admit a [colouring](graph-colouring.md) with two colours.

## Augmenting paths

Let $M$ be a matching. An **alternating path** uses edges outside $M$ and inside $M$ in turn. An **augmenting path** is an alternating path, without repeated vertices, that joins two distinct free vertices. It starts and ends with edges outside $M$, so it has one more edge outside $M$ than inside. Swapping the roles of its edges removes $k$ edges from $M$ and adds $k + 1$. The result is again a matching: inner vertices of the path exchange one matching edge for another, and the two ends were free. So an augmenting path always gives a matching larger by one.

Berge's lemma states the converse: **a matching with no augmenting path is maximum**. Suppose $N$ is a matching with $|N| > |M|$, and look at the edges that belong to exactly one of $M$ and $N$. Each vertex meets at most two of them, one from each matching, so they form disjoint paths and cycles along which the two matchings alternate. A cycle contains equally many edges of each. Since $N$ has more edges in total, some path has more edges of $N$ than of $M$. That path begins and ends with edges of $N$, and its two ends are free in $M$: it is an augmenting path for $M$. The lemma holds in every finite graph, bipartite or not.

## Worked example

Let the people be $a, b, c, d$ and the jobs $1, 2, 3, 4$, with qualifications

$$
a: 1, 2 \qquad b: 1 \qquad c: 2, 3 \qquad d: 2 .
$$

Start by assigning $a$ to 1 and $c$ to 2. Now $b$ wants 1, which is taken. Search for an augmenting path from $b$: go to 1, from there along the matching to $a$, then to 2, along the matching to $c$, and finally to 3, which is free. The path $b - 1 - a - 2 - c - 3$ has the matching edges $1a$ and $2c$. Swapping gives $b1$, $a2$, $c3$, three edges.

Next try $d$. From $d$ we reach 2, then $a$, then 1, then $b$, and $b$ has no other job. No free job was reached. The search has visited the people $a, b, d$ and the jobs $1, 2$, and this is a proof that $d$ cannot be added: the three people $a, b, d$ are qualified for only two jobs between them. The maximum is 3.

![The two stages of the worked example. Left: the matching a1, c2 (thick) and the augmenting path from b to 3, whose new edges are dashed. Right: the matching after the swap, with the three people a, b, d and the only two jobs 1, 2 that they can take shaded.](../../../figures/discrete-mathematics/graph-theory/matchings-in-graphs.svg)

The code below repeats this search for each person on the left. A call tries to place `u`, moving earlier people to other jobs when necessary.

```python
def maximum_matching(jobs):
    owner = {}                              # job -> person
    def place(u, seen):
        for v in jobs[u]:
            if v not in seen:
                seen.add(v)
                if v not in owner or place(owner[v], seen):
                    owner[v] = u
                    return True
        return False
    for u in jobs:
        place(u, set())
    return owner

print(maximum_matching({"a": [1, 2], "b": [1], "c": [2, 3], "d": [2]}))
```

```output
{1: 'b', 2: 'a', 3: 'c'}
```

Each search looks at every edge at most once, so with $|L|$ people and $m$ edges the time is $O(|L|\,(m + 1))$. It is enough to try each person once: if no augmenting path starts at a person now, none will after later augmentations.

## Hall's theorem

For a set $A \subseteq L$ let $N(A)$ be the set of vertices adjacent to at least one member of $A$. If every vertex of $L$ can be matched, the partners of the members of $A$ are $|A|$ different vertices of $N(A)$, so $|N(A)| \ge |A|$. Hall's theorem says that this obvious necessary condition is also sufficient: **a bipartite graph has a matching that covers all of $L$ if and only if $|N(A)| \ge |A|$ for every $A \subseteq L$**. In the example the set $A = \{a, b, d\}$ has $N(A) = \{1, 2\}$ and violates the condition.

For the proof, take a maximum matching $M$ and suppose some $u \in L$ is free. Let $Z$ be the set of vertices reachable from $u$ by alternating paths, and put $A = Z \cap L$ and $B = Z \cap R$. No vertex of $B$ is free, or there would be an augmenting path. The partner of each vertex in $B$ is reached in the next step, so it lies in $A$; and each member of $A$ other than $u$ was reached through its partner in $B$. Hence $|A| = |B| + 1$. Finally, every neighbour of a member of $A$ is in $B$, since it is reached either by going forward or as its partner. So $N(A) = B$ has fewer members than $A$, and the condition fails.

## König's theorem

A **vertex cover** is a set $C$ of vertices that touches every edge. Any cover is at least as large as any matching, because the edges of a matching need different vertices to touch them. In a bipartite graph the two extremes meet: **the maximum size of a matching equals the minimum size of a vertex cover**.

To prove it, let $M$ be maximum and let $Z$ now contain all the vertices reachable by alternating paths from any free vertex of $L$, those free vertices included. Take

$$
C = (L \setminus Z) \cup (R \cap Z).
$$

An edge missed by $C$ would run from $x \in L \cap Z$ to $y \in R \setminus Z$. That is impossible, since from $x$ the path could continue to $y$, or had come from $y$ if $xy \in M$. So $C$ is a cover. Every vertex of $C$ is matched: free vertices of $L$ are in $Z$, and a free vertex of $R$ in $Z$ would complete an augmenting path. No edge of $M$ has both ends in $C$, because the partner of a vertex in $R \cap Z$ is in $Z$. So $|C| \le |M|$, and with the opposite inequality they are equal.

In the example $Z = \{d, 2, a, 1, b\}$, so $C = \{c, 1, 2\}$: three vertices touching all six edges, which certifies that three is the maximum.

## Links and common mistakes

Bipartite matching is a case of [maximum flow](../../algorithms-and-data-structures/graph-algorithms/maximum-flow.md). Add a source joined to all of $L$ and a sink joined from all of $R$, with every capacity equal to 1. Integer flows correspond to matchings, augmenting paths to augmenting paths, and König's theorem to the equality of maximum flow and minimum cut.

König's theorem and the simple search above need the graph to be bipartite. In a triangle the maximum matching has one edge, but a vertex cover needs two vertices. Odd cycles also confuse the search, and general graphs need a more careful method, Edmonds' blossom algorithm. Another frequent mistake is to stop at a maximal matching. It can fall short, though never below half the maximum: each edge of a maximum matching must share a vertex with some chosen edge, and a chosen edge can block at most two of them. Finally, Hall's condition must hold for every subset. Checking that each person has at least one job, or that there are enough jobs overall, is not enough, as the example shows. When both sides also have preferences, the aim changes from size to stability, which is the subject of stable matching.
