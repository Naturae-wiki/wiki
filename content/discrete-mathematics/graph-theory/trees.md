---
id: discrete-mathematics/graph-theory/trees
title: Trees
summary: Connected graphs without cycles, their equivalent definitions, rooted and binary trees, and the link between height and size.
prerequisites: [discrete-mathematics/graph-theory/graphs, discrete-mathematics/logic-and-proof/mathematical-induction]
tags: [graph-theory, trees, discrete-mathematics]
aliases: [alberi, albero (teoria dei grafi), alberi binari]
references:
  - title: "Tree (graph theory)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tree_(graph_theory)
    license: CC-BY-SA-4.0
    note: Checked the equivalent definitions, the two leaves, the edge count of a forest and the conventions for depth and height.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A tree is a [graph](graphs.md) that holds together with no edge to spare. Remove any edge and it falls apart; add any edge and a cycle appears. Between two vertices there is exactly one route. Choosing one vertex as the root turns the same object into a hierarchy, the form in which trees appear in file systems, in the structure of programs and in many data structures. This page proves that the different descriptions of a tree agree, and then relates the height of a tree to the number of vertices it can hold.

## Definition and leaves

A tree is a connected undirected graph without cycles. A graph without cycles that need not be connected is a forest, and its components are trees. We consider finite, simple graphs with $n \ge 1$ vertices. A single vertex is a tree.

A leaf is a vertex of degree 1. **Every tree with $n \ge 2$ vertices has at least two leaves.** Take a longest path $v_0, v_1, \dots, v_k$; since the tree is connected and has two vertices, $k \ge 1$. Suppose $v_0$ had a neighbour $w$ other than $v_1$. If $w$ were not on the path, the path could be extended by $w$. If $w = v_i$ with $i \ge 2$, then $v_0, v_1, \dots, v_i, v_0$ would be a cycle. Both are impossible, so $v_0$ has degree 1, and the same holds for $v_k$.

Leaves are what make [induction](../logic-and-proof/mathematical-induction.md) on trees work. Removing a leaf leaves a tree: no cycle can appear, and a path between two other vertices never passes through a vertex of degree 1.

## Equivalent definitions

For a graph $G$ with $n \ge 1$ vertices the following statements are equivalent.

1. $G$ is connected and has no cycle.
2. Any two vertices are joined by exactly one path.
3. $G$ is connected, and removing any edge disconnects it.
4. $G$ is connected and has $n-1$ edges.
5. $G$ has no cycle and has $n-1$ edges.

**1 implies 2.** Connectivity gives at least one path. If two different paths led from $u$ to $v$, follow them from $u$ to the last vertex they share before separating, and then along the first path until it meets the second again. The two stretches between these points form a cycle.

**2 implies 3.** The graph is connected. For an edge $\{u, v\}$ the edge itself is the only path from $u$ to $v$, so without it no path is left.

**3 implies 1.** If there were a cycle, removing one of its edges would keep the graph connected, since any walk using that edge can go round the rest of the cycle.

**1 implies 4 and 5.** Use induction on $n$. For $n = 1$ there are $0$ edges. For $n \ge 2$ remove a leaf: a tree with $n-1$ vertices remains, which has $n-2$ edges by hypothesis, and the leaf had one edge. The total is $n-1$.

**4 implies 1.** If a connected graph has a cycle, remove an edge of it; the graph stays connected. Repeat until no cycle is left. The result is a tree on $n$ vertices, so it has $n-1$ edges. The graph had $n-1$ to begin with, so nothing was removed and there was no cycle.

**5 implies 1.** Let the forest have $c$ components with $n_1, \dots, n_c$ vertices. Each is a tree, so the number of edges is $(n_1 - 1) + \dots + (n_c - 1) = n - c$. This equals $n-1$ only if $c = 1$.

The last step gives a useful formula in passing: a forest with $n$ vertices and $c$ trees has $n - c$ edges.

## Rooted trees

A rooted tree is a tree with one vertex singled out as the root. The unique path from each vertex to the root then supplies a direction. The first vertex after $v$ on this path is the parent of $v$, and $v$ is its child. Every vertex other than the root has exactly one parent, which is another way to see that there are $n-1$ edges: match each edge with its lower end. The vertices on the path from $v$ to the root are the ancestors of $v$, and $v$ is their descendant. Books differ on whether $v$ counts as its own ancestor.

The depth of $v$ is the length of its path to the root, and the height of the tree is the largest depth. A single vertex has height 0. In a rooted tree a leaf is a vertex without children.

![A tree on seven vertices drawn twice, freely on the left and hung from vertex 1 on the right, with the depth of each level. The leaves 4, 6 and 7 are shaded; the rooted tree has height 3.](../../../figures/discrete-mathematics/graph-theory/rooted-tree.svg)

In the figure the edges are $12, 13, 24, 25, 36, 57$: six edges for seven vertices, as required. Rooted at 1, vertex 7 has parent 5, ancestors 5, 2 and 1 above it, and depth 3. The choice of the root matters. Rooted at 2, the same tree has height 3, because of the path $2, 1, 3, 6$; rooted at 7, it has height 5, along $7, 5, 2, 1, 3, 6$.

## Binary trees: height against size

In a binary tree each vertex has at most two children, and each child is marked as the left or the right one. The marking is part of the structure: a root with only a left child differs from a root with only a right child.

Let the height be $h$. There is one vertex at depth 0, and each vertex has at most two children, so by induction there are at most $2^d$ vertices at depth $d$. Adding the levels,

$$
n \le \sum_{d=0}^{h} 2^d = 2^{h+1} - 1 .
$$

There is at least one vertex at each depth from 0 to $h$, so $n \ge h+1$. Solving both inequalities for $h$ gives, for a binary tree with $n \ge 1$ vertices,

$$
\lceil \log_2 (n+1) \rceil - 1 \;\le\; h \;\le\; n-1 .
$$

The rounding is allowed because $h$ is an integer. For the rooted tree in the figure, which is binary, $n = 7$ and the bounds are $2 \le h \le 6$; its height is 3. The lower limit is met by the tree with 1, 2 and 4 vertices on its levels, the upper one by a chain. For $n = 1000$ the height lies between 9 and 999: the lower bound follows from $2^9 - 1 = 511 < 1000 \le 1023 = 2^{10} - 1$. This gap is the reason why search trees are kept balanced.

A similar bound holds for leaves. A binary tree of height $h$ has at most $2^h$ leaves, again by induction on $h$: a tree of height 0 has one leaf, and if $h \ge 1$ the leaves are those of at most two subtrees of height at most $h-1$, so there are at most $2 \cdot 2^{h-1}$. A binary tree with $L$ leaves therefore has height at least $\log_2 L$.

## Counting children

If every internal vertex of a binary tree has exactly two children, then the number of leaves is one more than the number $I$ of internal vertices. Every vertex except the root is a child, so $n - 1 = 2I$. Since $n = I + L$, it follows that $L = I + 1$. A knock-out tournament shows the same count: each match eliminates one player, so $L$ players need $L - 1$ matches, whatever the draw.

## Common mistakes

Having $n-1$ edges is not enough by itself. A triangle plus an isolated vertex has 4 vertices and 3 edges but is not a tree; one of the two other conditions, connected or acyclic, must be checked too.

Height is counted here in edges. Some authors count vertices along the path, which shifts every height by one and turns the bound into $n \le 2^h - 1$. A formula copied from one book into the convention of another is off by a factor of about two in $n$. The root also deserves care: a root with a single child has degree 1, yet it is not a leaf of the rooted tree.

## Where this leads

Every connected graph contains a tree that reaches all its vertices, called a spanning tree; the proof that 4 implies 1 builds one by deleting cycle edges. The height bound returns in binary search trees, heaps and balanced trees, and the leaf bound yields the lower limit on comparison sorting. Trees are also the starting point for Euler's formula on planar graphs.
