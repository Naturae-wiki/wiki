---
id: algorithms-and-data-structures/searching-and-sorting/quicksort
title: Quicksort
summary: Sorting by partitioning around a pivot, fast on average, with a random pivot to avoid bad inputs.
prerequisites: [algorithms-and-data-structures/foundations/divide-and-conquer-and-the-master-theorem, algorithms-and-data-structures/searching-and-sorting/elementary-sorting-algorithms, probability-and-statistics/probability/random-variables]
tags: [algorithms, sorting, randomised-algorithms]
aliases: [ordinamento rapido, quick sort]
references:
  - title: "Quicksort"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quicksort
    license: CC-BY-SA-4.0
    note: Checked both partition schemes, worst and expected cost (1.39 n log2 n), equal keys, the stack bound and introsort.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Choose one element of the array, the **pivot**. Move everything smaller than the pivot to its left and everything else to its right. The pivot is now in its final place, and no element on the left will ever need to be compared with one on the right. What remains are two independent, smaller sorting problems, solved in the same way. This is quicksort. [Merge sort](merge-sort.md) splits without looking and does the work when it combines; quicksort does the work when it splits, and then there is nothing to combine.

## Partitioning

The heart of the method is a single scan that rearranges a part of the array in place. This version, known as Lomuto's scheme, takes the last element $p$ as the pivot. It works on the positions from `lo` to `hi`, both included, and returns the final position of the pivot.

```python
def partition(a, lo, hi):
    p, i = a[hi], lo
    for j in range(lo, hi):
        if a[j] < p:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi] = a[hi], a[i]
    return i

a = [7, 2, 9, 4, 3, 8, 1, 6]
print(partition(a, 0, 7), a)
```

```output
4 [2, 4, 3, 1, 6, 8, 7, 9]
```

The invariant before each round is: *the elements at positions $lo, \dots, i-1$ are smaller than $p$, and those at positions $i, \dots, j-1$ are at least $p$.* At the start both ranges are empty. If $a[j] \ge p$, the second range simply grows by one. If $a[j] < p$, it is exchanged with $a[i]$, the first element of the second range (or with itself if that range is empty); the first range grows by one, and the element moved to position $j$ still belongs to the second. After the loop only the pivot, at position `hi`, is left. Exchanging it with $a[i]$ puts it between the two ranges.

A part with $s$ elements costs $s - 1$ comparisons, because the pivot is compared once with each of the others.

![Partition of 7, 2, 9, 4, 3, 8, 1, 6 around the pivot 6, one row per comparison. The thick bar marks the index i, the border between the elements smaller than 6 on its left and those already found to be at least 6 on its right. In the last row the pivot has been swapped into position 4.](../../../figures/algorithms-and-data-structures/searching-and-sorting/quicksort-partition.svg)

## The algorithm on the example

Quicksort partitions the array and then calls itself on the part before the pivot and on the part after it. Parts with at most one element are sorted already. Correctness follows by strong induction on the length: the two parts come back sorted, everything on the left is smaller than the pivot, and everything on the right is at least as large.

Continue with the array above, always taking the last element as the pivot. The first partition makes 7 comparisons and leaves 2 4 3 1 and 8 7 9.

- In 2 4 3 1 the pivot is 1. After 3 comparisons the parts are empty and 4 3 2. There the pivot is 2, with 2 comparisons, and 3 4 remains, which takes 1 more.
- In 8 7 9 the pivot is 9, with 2 comparisons, and 8 7 remains, which takes 1 more.

The total is $7 + 3 + 2 + 1 + 2 + 1 = 16$ comparisons. The pivots 1 and 9 were bad ones: each was an extreme element and left all the others on one side.

## Best and worst case

If every pivot falls in the middle, the cost satisfies $T(n) = 2T(n/2) + \Theta(n)$, and the [master theorem](../foundations/divide-and-conquer-and-the-master-theorem.md) gives $\Theta(n\log n)$.

If every pivot is the smallest or largest element, each partition only removes the pivot, and the number of comparisons is

$$
(n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2},
$$

which is quadratic. No input can cost more, since two elements are compared at most once: one of them is the pivot at that moment, and it takes no part in later calls. With the last element as the pivot, this worst case is an array that is *already sorted*, a very common input.

## A random pivot

The remedy is to choose the pivot at random, uniformly among the elements of the current part. The array may be as unfavourable as you like; the algorithm's own coin tosses decide the cost.

**Theorem.** For $n$ distinct elements and uniformly random, independent pivot choices, the expected number of comparisons is, for every input,

$$
E(n) = 2(n+1)H_n - 4n, \qquad H_n = 1 + \tfrac12 + \dots + \tfrac1n .
$$

*Proof.* Name the elements in sorted order $z_1 < z_2 < \dots < z_n$. For $i < j$ let $X_{ij}$ be 1 if $z_i$ and $z_j$ are compared during the run and 0 otherwise. The number of comparisons is the sum of all the $X_{ij}$.

Look at the set $\{z_i, z_{i+1}, \dots, z_j\}$, which has $j - i + 1$ elements. As long as no pivot has been chosen from it, all its elements are on the same side of every pivot and stay in the same part. Consider the first pivot chosen from the set. If it is $z_i$ or $z_j$, it is compared with all other elements of its part, including the other of the two. If it is strictly between them, $z_i$ and $z_j$ go to different parts and are never compared. Each element of the set is equally likely to be the first chosen, so

$$
\Pr(X_{ij} = 1) = \frac{2}{j-i+1} .
$$

The expectation of $X_{ij}$ equals this probability. Expectation is [linear](../../probability-and-statistics/probability/random-variables.md), even though the $X_{ij}$ are dependent. For each $s$ from 2 to $n$ there are $n + 1 - s$ pairs with $j - i + 1 = s$, so

$$
E(n) = \sum_{s=2}^{n} (n+1-s)\,\frac2s = 2(n+1)(H_n - 1) - 2(n-1) = 2(n+1)H_n - 4n . \qquad \blacksquare
$$

Since $H_n = \ln n + O(1)$, we get $E(n) = 2n\ln n + O(n) \approx 1.39\,n\log_2 n$ for large $n$. The leading term is only about 39% above the minimum possible for comparison sorts, which is about $n \log_2 n$.

**Check by hand.** For $n = 2$ the formula gives $6\cdot\frac32 - 8 = 1$. For $n = 3$, the first partition costs 2 comparisons. With probability $\frac13$ the pivot is the middle element and nothing more is needed; otherwise a part with two elements costs 1 more. The mean is $2 + \frac23 = \frac83$, and the formula gives $8 \cdot \frac{11}{6} - 12 = \frac83$. For $n = 8$ it gives about 16.9, against a maximum of 28, so the 16 comparisons of the example are ordinary.

## Equal elements

The theorem assumes distinct elements, and the assumption matters. If all elements are equal, no element is smaller than the pivot. The scheme above then puts everything on one side whatever pivot is chosen, and takes $n(n-1)/2$ comparisons. Data with few distinct keys are common, so practical versions form three groups: smaller, equal and greater. The equal ones are finished and need no further call.

```python
import random

def quicksort(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    while lo < hi:
        p = a[random.randint(lo, hi)]
        lt, i, gt = lo, lo, hi          # a[lo:lt] < p, a[lt:i] == p, a[gt+1:hi+1] > p
        while i <= gt:
            if a[i] < p:
                a[lt], a[i] = a[i], a[lt]
                lt, i = lt + 1, i + 1
            elif a[i] > p:
                a[gt], a[i] = a[i], a[gt]
                gt -= 1
            else:
                i += 1
        if lt - lo < hi - gt:           # recurse on the smaller side, loop on the other
            quicksort(a, lo, lt - 1)
            lo = gt + 1
        else:
            quicksort(a, gt + 1, hi)
            hi = lt - 1

a = [3, 1, 3, 2, 3, 1, 2, 3]
quicksort(a)
print(a)
```

```output
[1, 1, 2, 2, 3, 3, 3, 3]
```

The program may test an element twice, once for smaller and once for greater, which the count in the theorem treats as one comparison with the pivot. With $k$ distinct keys, each round of the outer loop removes one key completely, so there are at most $k$ partitions. For equal elements throughout, one scan is enough and the time is linear.

## Memory

Quicksort needs no second array, but the recursive calls occupy a stack. If both sides are handled by recursion, an unlucky run can reach depth $n$. The program above recurses only on the smaller side, which has fewer than half of the elements, and continues with the larger one in the loop. Each nested call then works on less than half of what its caller had, so the depth is $O(\log n)$ even in the worst case for time.

## Common mistakes

**"Random pivots remove the worst case."** Quadratic runs remain possible. What changes is that no fixed input of distinct elements makes them likely, and that sorted data are no longer special.

**Confusing the two kinds of average.** With a fixed pivot rule, "fast on average" is a statement about random inputs, and real inputs need not be random. With random pivots, the expectation is over the choices of the algorithm and holds for each input of distinct elements.

**Including the pivot in a recursive call.** Calling on `lo..i` instead of `lo..i-1` may repeat the same part for ever when the pivot is the largest element.

**Expecting stability.** The long-distance exchanges can reverse equal keys. When their order matters, use a stable sort.

## In practice and beyond

Quicksort is popular because it scans memory sequentially and, apart from the stack of calls, works in place. Hoare's original partition, with two indices that move towards each other, makes fewer exchanges than the version shown here. Some libraries take the median of a few elements as the pivot, hand short parts to [insertion sort](elementary-sorting-algorithms.md), and change to heapsort if the recursion becomes too deep, which guarantees $O(n\log n)$; this combination is called introsort. The same partition, followed on one side only, finds the $k$-th smallest element without sorting, and the analysis with indicator variables is a model for other randomised algorithms.
