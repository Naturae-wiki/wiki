---
id: algorithms-and-data-structures/data-structures/union-find
title: Union-find
summary: Keeping track of disjoint sets with union by rank and path compression, at almost constant amortised cost.
prerequisites: [discrete-mathematics/graph-theory/trees, algorithms-and-data-structures/foundations/amortised-analysis]
tags: [data-structures, algorithms, graphs]
aliases: [insiemi disgiunti, strutture union-find, disjoint-set union]
references:
  - title: "Disjoint Set Union"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/disjoint_set_union.md
    license: CC-BY-SA-4.0
    note: Checked the operations, union by size and by rank, path compression, the cost of each combination and the inverse Ackermann bound.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Friendships are reported one at a time, and at any moment someone may ask whether two people are linked by a chain of friends. Relabelling a whole group at every merger would answer the question quickly but make mergers slow. Union-find gives each group a representative instead, and lets every member point towards it, directly or through others. Merging two groups means making one representative point to the other. Asking whether two people belong together means following the pointers from both and comparing where they end. Two small rules keep the routes so short that, averaged over a long run, an operation costs practically a constant.

## The operations and the forest

The structure maintains a partition of $n$ elements $0, 1, \dots, n-1$ into disjoint sets. At the start each element is alone in its set. There are two operations:

- $\text{find}(x)$ returns the **representative** of the set containing $x$, an element of that set which is the same for all its members;
- $\text{union}(x, y)$ merges the sets containing $x$ and $y$, and does nothing if they are already one set.

So $x$ and $y$ are in the same set exactly when $\text{find}(x) = \text{find}(y)$. The representative may change after a union.

Each set is stored as a rooted [tree](../../discrete-mathematics/graph-theory/trees.md) whose links point upwards, from child to parent. One array is enough: `parent[x]` is the parent of $x$, and a root is its own parent. The root is the representative. To find it, follow the links until an element points to itself. To unite two sets, find both roots and make one the parent of the other.

Without further care the trees can become chains. Starting from single elements, attach the root 0 to 1, then 1 to 2, then 2 to 3, and so on. After $n - 1$ unions element 0 is at depth $n-1$, and $\text{find}(0)$ takes $\Theta(n)$ steps.

## Union by rank

Give each root a number called its **rank**, initially 0. When two different roots are united, the one of smaller rank becomes a child of the other, and no rank changes. If the ranks are equal, either may become the parent, and the new root's rank increases by 1. As long as nothing else alters the trees, the rank is the height of the tree.

**A root of rank $r$ has at least $2^r$ elements in its tree.** This holds at the start, since $2^0 = 1$. A union that leaves the root's rank unchanged only adds elements. A union that raises the rank from $r$ to $r+1$ joins two trees of rank $r$, with at least $2^r + 2^r = 2^{r+1}$ elements.

Since a tree has at most $n$ elements, every rank is at most $\log_2 n$, so a find follows at most $\lfloor \log_2 n \rfloor$ links. Union by rank alone therefore gives $O(\log n)$ in the worst case. Comparing the number of elements instead of the rank (**union by size**) works equally well: whenever an element's depth grows by one, its set at least doubles, which can happen at most $\log_2 n$ times.

## Path compression

After $\text{find}(x)$ has reached the root, every element on the path is known to belong to that root. **Path compression** makes all of them point to it directly. This about doubles the work of the current find, and later finds from those elements, or from elements below them, become shorter.

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x == y:
            return False
        if self.rank[x] < self.rank[y]:
            x, y = y, x
        self.parent[y] = x
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1
        return True

u = UnionFind(8)
for x, y in [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (4, 6), (0, 4)]:
    u.union(x, y)
print(u.parent)
print(u.find(7), u.parent)
print(u.rank)
```

```output
[0, 0, 0, 2, 0, 4, 4, 6]
0 [0, 0, 0, 2, 0, 4, 0, 0]
[3, 0, 1, 0, 2, 0, 1, 0]
```

## Worked example

Follow the program by hand. The first four unions make pairs with roots 0, 2, 4, 6, each of rank 1. Uniting 0 with 2 is a tie, so 2 becomes a child of 0, whose rank becomes 2; in the same way 6 becomes a child of 4. Uniting 0 with 4 is again a tie, and 0 becomes the root of all eight elements with rank 3. This is the worst case for eight elements, since $2^3 = 8$.

Now $\text{find}(7)$ follows the path $7, 6, 4, 0$, three links. Compression makes 7 and 6 point to 0; 4 already did. A second $\text{find}(7)$ follows one link. Element 5 was not on the path and still points to 4.

![The tree of the worked example, with arrows from child to parent, and the array that stores it. In (a) the path from 7 to the root 0, drawn thick, has three links. In (b), after find(7), the elements 7 and 6 point straight to 0, and elements off the path have kept their parents.](../../../figures/algorithms-and-data-structures/data-structures/union-find-path-compression.svg)

The rank of 0 remains 3 although the tree now has height 2. With compression, the rank is an upper bound on the height, not the height itself. It is not corrected, because recomputing it would cost more than it saves, and the bound on the number of elements still holds: compression moves elements within a tree and never out of it.

## Why the two together are almost constant

With both rules a single find can still take about $\log_2 n$ steps, but a long sequence cannot consist of such finds. The following argument, by [amortised analysis](../foundations/amortised-analysis.md), shows how little they cost in total.

Let $\log^* n$ be the number of times $\log_2$ must be applied, starting from $n$, until the result is at most 1. For example $65536 \to 16 \to 4 \to 2 \to 1$, so $\log^* 65536 = 4$, and $\log^* n \le 5$ for all $n \le 2^{65536}$.

Three facts about ranks are needed. First, once an element stops being a root its rank never changes. Second, ranks strictly increase along every path towards a root; compression preserves this, since it replaces a parent by an ancestor of higher rank. Third, at most $n/2^r$ elements ever get rank $r$. To see this, assign to an element, when it reaches rank $r$, the at least $2^r$ elements of its tree. No element is assigned twice, because from then on its root always has rank at least $r$, and that root can only change to one of rank greater than $r$.

Divide the ranks into the groups $\{0\}, \{1\}, \{2\}, \{3, 4\}, \{5, \dots, 16\}, \{17, \dots, 65536\}, \dots$, where after the first each has the form $k+1, \dots, 2^k$. Ranks are at most $\log_2 n$, so for $n \ge 2$ at most $\log^* n + 1$ groups are used. Take $m$ operations. A union contains two finds, so there are at most $2m$ finds. Pay for each link from $v$ to its parent $p$ as follows.

- If $p$ is the root, or $v$ and $p$ have ranks in different groups, charge the find. This happens at most $\log^* n + 1$ times per find: one last link, and one for each change of group.
- Otherwise charge $v$. Compression then gives $v$ a new parent of higher rank than $p$. After at most $2^k$ such charges the parent's rank has left the group of $v$ for good, and $v$ is never charged again. The number of elements with rank in the group is at most $\sum_{r > k} n/2^r = n/2^k$, so each group is charged at most $n$ in total.

Adding up, $m$ operations on $n$ elements cost $O\big((m + n)\log^* n\big)$. If $m \ge n$, that is $O(\log^* n)$ amortised per operation.

A finer analysis, not given here, replaces $\log^* n$ by $\alpha(n)$, the inverse of the extremely fast-growing Ackermann function. It grows even more slowly and is at most 4 for any $n$ that could occur in practice. This is what "almost constant" means: the bound does grow without limit, but no real input is large enough to show it. The bound for path compression alone, in the third row below, is also quoted without proof.

| Rules used | One find, worst case | Amortised per operation, $m \ge n$ |
|---|---|---|
| none | $\Theta(n)$ | $O(n)$ |
| union by rank | $\Theta(\log n)$ | $O(\log n)$ |
| path compression | $\Theta(n)$ | $O(\log n)$ |
| both | $\Theta(\log n)$ | $O(\alpha(n))$ |

## Common mistakes

**Uniting the elements instead of their roots.** Setting `parent[y] = x` for a $y$ that is not a root cuts $y$ and the elements below it from the rest of their set.

**Raising the rank at every union.** It increases only in a tie. Otherwise the bound of $2^r$ elements fails.

**Comparing `parent[x]` with `parent[y]`.** In panel (b), 3 and 5 have the parents 2 and 4 but belong to the same set. Only the roots decide.

**Expecting to split sets.** The structure has no operation to undo a union, and compression destroys the information that would be needed. It suits problems in which links are only added.

## Where this leads

Give each vertex of a graph an element and call union for each edge: the sets are then the connected components. A call that returns False has found an edge whose ends were already connected, that is, an edge closing a cycle. Kruskal's algorithm uses this test to build a minimum spanning tree, taking the edges in order of weight and keeping those that join two different sets.
