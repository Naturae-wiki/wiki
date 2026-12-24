---
id: discrete-mathematics/combinatorics/catalan-numbers
title: Catalan numbers
summary: One sequence that counts balanced brackets, binary trees and triangulations, and why.
prerequisites: [discrete-mathematics/combinatorics/counting-with-generating-functions, discrete-mathematics/graph-theory/trees]
tags: [combinatorics, bijections, trees]
aliases: [numeri di Catalan]
references:
  - title: "Catalan Numbers"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/catalan-numbers.md
    license: CC-BY-SA-4.0
    note: Checked the list of objects counted, the recurrence, the reflection argument and the closed form.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some counting problems that look unrelated have the same answers: 1, 1, 2, 5, 14, 42, 132. There are 5 ways to write three correctly nested pairs of brackets, 5 shapes of binary tree with three nodes, and 5 ways to cut a pentagon into triangles. This is no accident. Each of these objects is either empty or splits, in one way, into two smaller objects of the same kind, and the splitting is all that the count depends on.

The page on [generating functions](counting-with-generating-functions.md) derives the formula for these numbers by algebra. Here we look at the objects: why they match one another, and how the formula can be read directly from a picture.

## The recurrence

A bracket string is balanced if it has as many closing as opening brackets and no prefix has more closing than opening ones. Let $C_n$ be the number of balanced strings with $n$ pairs. The empty string gives $C_0 = 1$.

In a non-empty balanced string, the first bracket is opened, and it is matched by the closing bracket at which the count of open brackets first returns to zero. So the string is `(A)B`, with $A$ and $B$ balanced, possibly empty. The parts are determined by the string, and conversely any two balanced strings $A$, $B$ give a balanced string. If $A$ has $k$ pairs, $B$ has $n-1-k$. Therefore

$$
C_n = \sum_{k=0}^{n-1} C_k\,C_{n-1-k}, \qquad n \ge 1 .
$$

For example, $C_3 = C_0C_2 + C_1C_1 + C_2C_0 = 2 + 1 + 2 = 5$ and $C_4 = 5 + 2 + 2 + 5 = 14$. Together with $C_0 = 1$, the recurrence fixes the whole sequence. Any family of objects with one empty object and the same kind of splitting is counted by the same numbers.

## Three families, one splitting

**Binary trees.** A binary tree, in which left and right children are distinguished, is either empty or a root with a left subtree and a right subtree. A tree with $n \ge 1$ nodes has $n-1$ of them shared between the subtrees, $k$ on the left and $n-1-k$ on the right. The recurrence is the same, so there are $C_n$ shapes. The matching with brackets is explicit: the string `(A)B` becomes a root whose left subtree is the tree of $A$ and whose right subtree is the tree of $B$.

**Triangulations.** Take a convex polygon with $n+2$ vertices numbered $0, 1, \dots, n+1$, and cut it into triangles by diagonals that do not cross. The side from $0$ to $n+1$ belongs to exactly one triangle; call its third vertex $k+1$, with $0 \le k \le n-1$. On one side of this triangle remains the polygon with vertices $0, \dots, k+1$, which has $k+2$ of them, and on the other the polygon with vertices $k+1, \dots, n+1$, which has $(n-1-k)+2$. Each is triangulated independently. If a "polygon" with two vertices, a single side, counts as having one triangulation, then the number of triangulations is $C_n$. Every one has $n$ triangles, and they correspond to the $n$ nodes of the tree.

![The five objects of size three in each family. Each column shows one balanced string, the binary tree built from it by the rule (A)B, and the matching triangulation of the pentagon. The bottom side of the pentagon plays the part of the root: its shaded triangle corresponds to the root of the tree, drawn filled.](../../../figures/discrete-mathematics/combinatorics/catalan-families.svg)

As a worked translation, take `(())()`. Here $A$ is `()` and $B$ is `()`, so the tree has a root with one child on each side. For the polygon, $k = 1$: the triangle on the side from 0 to 4 has its third vertex at 2, leaving a triangle 0, 1, 2 and a triangle 2, 3, 4.

## The closed form by reflection

Read an opening bracket as a step up and a closing bracket as a step down. A string with $n$ of each is a path of $2n$ steps from height 0 back to height 0, and there are $\binom{2n}{n}$ of them, one for each choice of the positions of the up steps. The balanced strings are the paths that never go below 0. We count the others, the bad paths.

A bad path reaches height $-1$ at some moment. Take the first such moment and exchange up and down in all the steps after it. Up to that point the path has made one more step down than up. In the rest it makes one more step up than down, and after the exchange one more down than up. The new path therefore ends at height $-2$, and it has $n-1$ steps up and $n+1$ down.

This operation can be undone. Any path with $n-1$ up steps and $n+1$ down steps ends at $-2$, so it must pass through $-1$; exchanging the steps after its first visit there gives back a bad path ending at 0. So bad paths are exactly as many as these paths, namely $\binom{2n}{n-1}$, taken as 0 when $n = 0$. Hence

$$
C_n = \binom{2n}{n} - \binom{2n}{n-1} = \binom{2n}{n}\left(1 - \frac{n}{n+1}\right) = \frac{1}{n+1}\binom{2n}{n}.
$$

The middle step uses $\binom{2n}{n-1} = \frac{n}{n+1}\binom{2n}{n}$, which follows from writing out the factorials.

For $n = 3$ there are $\binom63 = 20$ paths, of which $\binom62 = 15$ are bad, leaving 5. To see the exchange at work, take the bad string `())(()`. Its heights are $1, 0, -1, 0, 1, 0$, so the first visit to $-1$ is after the third bracket. Exchanging the last three gives `())))(`, with two opening and four closing brackets.

## Checking by computer

The recurrence, the formula and a direct listing of the strings should agree.

```python
from itertools import product
from math import comb

def balanced(s):
    height = 0
    for c in s:
        height += 1 if c == "(" else -1
        if height < 0:
            return False
    return height == 0

C = [1]
for n in range(1, 8):
    C.append(sum(C[k] * C[n - 1 - k] for k in range(n)))

print(C)
print([comb(2 * n, n) // (n + 1) for n in range(8)])
print([sum(map(balanced, product("()", repeat=2 * n))) for n in range(8)])
```
```output
[1, 1, 2, 5, 14, 42, 132, 429]
[1, 1, 2, 5, 14, 42, 132, 429]
[1, 1, 2, 5, 14, 42, 132, 429]
```

## How fast they grow

The ratio of neighbours is $C_n / C_{n-1} = (4n-2)/(n+1)$, which increases towards 4. So $C_n < 4^n$ for $n \ge 1$, but the base 4 is the right one. Stirling's formula for the factorials gives

$$
C_n \sim \frac{4^n}{n^{3/2}\sqrt{\pi}} .
$$

At $n = 10$ the exact value is 16,796 and the estimate is about 18,708, some 11% too high. The relative error tends to 0 as $n$ grows.

The growth has practical consequences. A program that tries every way of bracketing a product of $n+1$ matrices faces $C_n$ possibilities, too many already for a few dozen factors. Since the same splittings recur, dynamic programming finds the best one with a number of steps proportional to $n^3$. The trees also have an ordinary reading: the number of binary search trees that hold a given set of $n$ distinct keys is $C_n$, because the shape determines where each key goes.

## Common mistakes

The index is the usual source of errors. $C_n$ counts triangulations of a polygon with $n+2$ sides, not $n$, and bracketings of $n+1$ factors, not $n$. A quick test with the pentagon, which has 5, settles it.

The trees counted here distinguish left from right. A root with only a left child differs from a root with only a right child, so $C_2 = 2$. If the two are regarded as the same, the count is a different sequence. The vertices of the polygon are numbered too: triangulations that differ by a rotation are counted separately. All five of the pentagon are rotations of one another, and treating them as one is a problem of counting up to symmetry, the subject of [the next page](counting-up-to-symmetry.md).
