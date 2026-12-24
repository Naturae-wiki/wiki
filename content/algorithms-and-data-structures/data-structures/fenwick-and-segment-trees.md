---
id: algorithms-and-data-structures/data-structures/fenwick-and-segment-trees
title: Fenwick trees and segment trees
summary: Answering range queries on an array that keeps changing, in logarithmic time.
prerequisites: [discrete-mathematics/graph-theory/trees, computer-architecture/digital-logic/binary-and-hexadecimal-numbers, algorithms-and-data-structures/foundations/divide-and-conquer-and-the-master-theorem]
tags: [data-structures, algorithms, range-queries]
aliases: [alberi di Fenwick, alberi dei segmenti, binary indexed tree]
references:
  - title: "Fenwick Tree"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/fenwick.md
    license: CC-BY-SA-4.0
    note: Checked the blocks stored by a Fenwick tree and the cost of sum and update.
  - title: "Segment Tree"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/segment_tree.md
    license: CC-BY-SA-4.0
    note: Checked the structure, the memory bound and the cost of queries and updates.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine the daily sales of a shop in an array, with two kinds of request arriving in any order: "what was the total from day 12 to day 80?" and "day 35 was wrong, correct it". A plain array corrects a day at once but must add up the whole range. A table of running totals answers any range with one subtraction, but one correction changes all the totals after it. Each solution makes one request constant and the other linear. The structures of this page store totals of blocks of many sizes, so that every range is made of few blocks and every element belongs to few blocks. Both requests then take logarithmic time.

## The problem

Given an array $a_1, \dots, a_n$ of numbers, support two operations: **update**, which adds $\delta$ to one element $a_i$, and **range query**, which returns $a_l + a_{l+1} + \dots + a_r$ for $1 \le l \le r \le n$. Replacing $a_i$ by a new value $v$ is an update with $\delta = v - a_i$. The positions are fixed: neither structure inserts new elements in the middle.

With **prefix sums** $S(i) = a_1 + \dots + a_i$ and $S(0) = 0$, a range sum is $S(r) - S(l-1)$. So it is enough to answer prefix queries, and that is what a Fenwick tree does.

## Fenwick tree: blocks from the binary digits

For $i \ge 1$, let $\text{low}(i)$ be the value of the lowest 1 bit of $i$. For example $12 = 1100_2$ gives $\text{low}(12) = 4$, and $\text{low}(7) = 1$. A Fenwick tree is a single array $T$ in which $T_i$ holds the sum of the $\text{low}(i)$ elements ending at position $i$:

$$
T_i = a_{i - \text{low}(i) + 1} + \dots + a_i .
$$

**Prefix query.** $T_i$ covers the last $\text{low}(i)$ elements of the prefix of length $i$. What remains is the prefix of length $i - \text{low}(i)$, which is $i$ with its lowest 1 bit removed. Repeat until 0. The number of blocks added is the number of 1 bits of $i$, at most $\lfloor \log_2 n \rfloor + 1$.

**Update.** Which blocks contain position $i$? $T_i$ does. The next one is $T_j$ with $j = i + \text{low}(i)$. To see it, write $i = u + 2^k$, where $2^k = \text{low}(i)$ and $u$ is a multiple of $2^{k+1}$. An index strictly between $i$ and $j = i + 2^k$ has the form $i + s$ with $0 < s < 2^k$, so its lowest bit is that of $s$, and its block starts after $i$ and misses it. The index $j$ has $\text{low}(j) \ge 2^{k+1}$, so its block starts at or before $u + 1$ and contains the whole block of $i$. An index beyond $j$ contains $i$ only if its block reaches back past $j$, in which case it contains position $j$ too, so the search continues from $j$ by the same rule. Each step at least doubles the lowest bit, so there are at most $\lfloor \log_2 n \rfloor + 1$ steps.

In two's complement arithmetic, `i & -i` gives $\text{low}(i)$, and the code is as short as the idea:

```python
class Fenwick:
    def __init__(self, values):
        self.t = [0] * (len(values) + 1)      # t[0] is unused
        for i, v in enumerate(values, 1):
            self.add(i, v)

    def add(self, i, delta):
        while i < len(self.t):
            self.t[i] += delta
            i += i & -i

    def prefix(self, i):
        total = 0
        while i > 0:
            total += self.t[i]
            i -= i & -i
        return total

f = Fenwick([3, 1, 4, 1, 5, 9, 2, 6])
print(f.t[1:])
print(f.prefix(7), f.prefix(7) - f.prefix(2))
f.add(3, 2)
print(f.t[1:], f.prefix(7))
```

```output
[3, 4, 4, 9, 5, 14, 2, 31]
25 21
[3, 4, 6, 11, 5, 14, 2, 33] 27
```

## Worked example with eight elements

Take $a = (3, 1, 4, 1, 5, 9, 2, 6)$. The blocks are $T_1 = 3$, $T_2 = 3 + 1 = 4$, $T_3 = 4$, $T_4 = 3+1+4+1 = 9$, $T_5 = 5$, $T_6 = 5 + 9 = 14$, $T_7 = 2$, and $T_8 = 31$, the sum of everything.

For $S(7)$, note that $7 = 111_2$. The indices visited are $7 = 111_2$, $6 = 110_2$, $4 = 100_2$, then 0. The sum is $2 + 14 + 9 = 25$, and directly $3+1+4+1+5+9+2 = 25$. The range from 3 to 7 is $S(7) - S(2) = 25 - 4 = 21$.

To add 2 to $a_3$, visit $3$, then $3 + 1 = 4$, then $4 + 4 = 8$. The entries $T_3$, $T_4$, $T_8$ grow by 2, and these are the three bars that lie above position 3 in the figure.

![The blocks of the Fenwick tree in the worked example: the bar labelled T with index i covers the elements that it sums. The three shaded bars T4, T6 and T7 fit together without gap or overlap to give the prefix sum of length 7, that is 9 + 14 + 2 = 25.](../../../figures/algorithms-and-data-structures/data-structures/fenwick-and-segment-trees.svg)

## Segment tree: every block, any associative operation

The subtraction $S(r) - S(l-1)$ needs an operation that can be undone. The minimum cannot: knowing the minimum of a prefix and of a shorter prefix does not give the minimum of the part between them. A **segment tree** avoids subtraction by building the range only from blocks that lie inside it.

It is a binary [tree](../../discrete-mathematics/graph-theory/trees.md) made by [divide and conquer](../foundations/divide-and-conquer-and-the-master-theorem.md). The root stands for the whole array, each internal node splits its segment into two halves, and the leaves are single elements. Each node stores the result for its segment, computed from its two children. The operation has to be associative, so that grouping does not matter: sum, minimum, maximum, greatest common divisor and matrix product all qualify. With $n$ leaves and two children per internal node there are $2n - 1$ nodes, and building takes $O(n)$ time.

An update changes a leaf and recomputes its ancestors, one per level. A query for $[l, r]$ starts from the root. If a node's segment lies inside the range, return its value; if it lies outside, contribute nothing; otherwise ask both children. On each level, only a segment that contains an end of the range in part can need splitting, and there are at most two of those, one at each end. So at most four nodes per level are visited, and the query takes $O(\log n)$ time.

```python
def build(a):                       # a has 2**k elements; root at index 1
    n = len(a)
    t = [None] * n + list(a)
    for v in range(n - 1, 0, -1):
        t[v] = min(t[2 * v], t[2 * v + 1])
    return t

def query(t, l, r, v=1, lo=1, hi=None):
    hi = hi or len(t) // 2
    if r < lo or hi < l:
        return float("inf")         # neutral element of min
    if l <= lo and hi <= r:
        return t[v]
    mid = (lo + hi) // 2
    return min(query(t, l, r, 2 * v, lo, mid),
               query(t, l, r, 2 * v + 1, mid + 1, hi))

t = build([3, 1, 4, 1, 5, 9, 2, 6])
print(t[1:8])
print(query(t, 3, 7), query(t, 5, 6))
```

```output
[1, 1, 2, 1, 1, 5, 2]
1 5
```

The query for positions 3 to 7 combines three nodes: the segment $[3,4]$ with minimum 1, $[5,6]$ with minimum 5, and the leaf 7 with value 2. The result is 1.

## Choosing between them

| | update | range query | numbers stored |
|---|---|---|---|
| plain array | $O(1)$ | $O(n)$ | $n$ |
| prefix sums | $O(n)$ | $O(1)$ | $n$ |
| Fenwick tree | $O(\log n)$ | $O(\log n)$ | $n$ |
| segment tree | $O(\log n)$ | $O(\log n)$ | $2n - 1$ |

If the array never changes, prefix sums are better than either tree. For sums with updates, the Fenwick tree is shorter and smaller. The segment tree is the choice for operations without an inverse, and it can be extended to update a whole range at once, by leaving a note at a node and passing it to the children only when needed (lazy propagation).

## Common mistakes

A Fenwick tree indexed from 0 with the rule above loops for ever in the update, because $\text{low}(0) = 0$ and the index never moves; store the elements from 1. To overwrite a value, add the difference, not the new value. In a range sum, subtract $S(l-1)$, not $S(l)$, or the element $a_l$ is lost.

In a segment tree, returning 0 for a segment outside the range is right for sums and wrong for minima, whose neutral element is $+\infty$. If the operation is not commutative, as for matrices, combine the left result before the right one. Finally, neither structure is a search tree: keys that come and go belong in a [balanced search tree](balanced-search-trees.md).
