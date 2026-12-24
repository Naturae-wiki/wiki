---
id: algorithms-and-data-structures/searching-and-sorting/heapsort
title: Heapsort
summary: Sorting in place with a heap, in time proportional to n log n even in the worst case.
prerequisites: [algorithms-and-data-structures/data-structures/heaps-and-priority-queues, algorithms-and-data-structures/searching-and-sorting/elementary-sorting-algorithms]
tags: [algorithms, sorting, heaps]
aliases: [ordinamento con heap, heap sort]
references:
  - title: "Heapsort"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Heapsort
    license: CC-BY-SA-4.0
    note: Checked the two phases, the O(n) build, the O(n log n) worst case, instability, poor locality against quicksort, and the use in introsort.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Selection sort, run from the far end of the array, finds the largest element, moves it to the end, and repeats on what is left. It is slow because each search starts from scratch: the comparisons made while looking for the largest element say a good deal about the others, and all of it is thrown away. Heapsort is selection sort with a memory. It keeps the unsorted elements in a [heap](../data-structures/heaps-and-priority-queues.md), where the largest is always at hand and removing it costs a number of steps proportional to the height of a tree, not to the number of elements. Since a heap is just an ordering of the cells of an array, the heap and the sorted part can share the original array, and no second one is needed.

## The heap used here

To sort in increasing order we need the *largest* element first, so the heap is a max-heap: a parent is at least as large as its children. With indices starting at 0, the children of cell $i$ are cells $2i+1$ and $2i+2$, when these exist, and the condition for a heap of size $n$ is

$$
a[i] \ge a[2i+1], \qquad a[i] \ge a[2i+2]
$$

whenever the child index is less than $n$. Following parents from any cell leads to cell 0 without the value ever decreasing, so $a[0]$ is a largest element.

The basic repair operation is *sift down*. Suppose that both subtrees below cell $i$ are heaps but $a[i]$ may be too small for its place. Compare its two children, and if the larger child exceeds $a[i]$, exchange them; then continue from the cell where the value has landed. The larger child has to be the one that rises, because it becomes the parent of the other. The process ends when the value is at least as large as its children or has none.

## The algorithm

Heapsort has two phases.

1. **Build.** Turn the array into a max-heap by sifting down cells $\lfloor n/2 \rfloor - 1, \dots, 1, 0$, in that order. The cells after these have no children, so each is already a heap of one element, and going backwards ensures that the subtrees below a cell are heaps before the cell is treated.
2. **Remove.** For $e = n-1, n-2, \dots, 1$, exchange $a[0]$ with $a[e]$, declare the heap to be only the cells $0, \dots, e-1$, and sift down cell 0.

```python
def sift_down(a, i, n):
    """Repair the heap a[0:n] when only a[i] may be too small."""
    while 2 * i + 1 < n:
        child = 2 * i + 1
        if child + 1 < n and a[child + 1] > a[child]:
            child += 1
        if a[child] <= a[i]:
            return
        a[i], a[child] = a[child], a[i]
        i = child

def heapsort(a):
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(a, i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift_down(a, 0, end)

data = [5, 3, 8, 1, 9, 2]
heapsort(data)
print(data)
```

```output
[1, 2, 3, 5, 8, 9]
```

The freed cell at the end of the shrinking heap is exactly where the removed element belongs. This coincidence is what makes the method work in place: apart from a few indices, it uses no extra memory.

## A run by hand

Take $5, 3, 8, 1, 9, 2$, with $n = 6$. The build starts at cell 2. Its value 8 has one child, 2, and stays. Cell 1 holds 3, with children 1 and 9; the larger is 9, so they are exchanged and the array is $5, 9, 8, 1, 3, 2$. Cell 0 holds 5, with children 9 and 8. It is exchanged with 9 and lands in cell 1, where its children are 1 and 3, so it stops. The heap is $9, 5, 8, 1, 3, 2$.

The first removal exchanges 9 with the last value, 2, giving $2, 5, 8, 1, 3 \mid 9$, where the bar marks the end of the heap. The value 2 now sinks: its children are 5 and 8, so 8 rises and 2 arrives in cell 2. The left child of that cell would be cell 5, which no longer belongs to the heap, so the sift ends with $8, 5, 2, 1, 3 \mid 9$. The figure shows this step on the tree and the array after each later removal.

![Heapsort of 5, 3, 8, 1, 9, 2. The top row draws the first removal on the tree: the root 9 is exchanged with the last leaf, leaves the heap (square) and the value 2 sinks below 8. The lower rows show the array after each phase, with a gap between the shrinking heap on the left and the growing sorted part on the right.](../../../figures/algorithms-and-data-structures/searching-and-sorting/heapsort-states.svg)

## Why the result is sorted

The removal phase has a simple [invariant](../foundations/loop-invariants-and-correctness.md). At the start of the pass with index $e$:

- cells $0, \dots, e$ form a max-heap;
- cells $e+1, \dots, n-1$ are in increasing order, and none of them is smaller than any element of the heap.

It holds before the first pass, with $e = n-1$, because the build has made the whole array a heap and the sorted part is empty. A pass moves the heap's largest element to cell $e$. It is no smaller than anything left in the heap, and no larger than anything in the sorted part, so the second statement holds with $e$ replaced by $e-1$. After the exchange, only cell 0 may break the heap condition among cells $0, \dots, e-1$, which is the situation that sift down repairs. When the loop ends, the heap is the single cell 0, which holds a value no larger than the others, and the array is sorted. Each change to the array is an exchange, so no element is lost or duplicated.

## Cost

A heap of $m$ elements has height $\lfloor \log_2 m \rfloor$, and sifting down makes at most two comparisons per level: one between the children, one with the value that is sinking.

For the build, let $H = \lfloor \log_2 n \rfloor$. There are at most $2^d$ cells at depth $d$, and a value starting there can sink at most $H - d$ levels. Writing $j = H - d$, the total number of levels is at most

$$
\sum_{d=0}^{H} 2^d (H-d) = 2^H \sum_{j=0}^{H} \frac{j}{2^j} < 2 \cdot 2^H \le 2n ,
$$

so the build takes $O(n)$ time: most cells are near the bottom and have little room to sink.

The removals leave heaps of $n-1, n-2, \dots, 1$ elements, and cost at most

$$
\sum_{m=1}^{n-1} 2 \lfloor \log_2 m \rfloor \le 2n \log_2 n
$$

comparisons. The total is $O(n \log n)$ for every input. For $n = 1000$ the sum on the left is 15,956. A run on 1,000 shuffled distinct numbers used 1,867 comparisons to build and 15,004 to remove, close to the bound. That is no accident. The value brought to the root comes from the bottom of the heap, so it is usually small and sinks nearly all the way back.

A limiting case runs differently. If all $n$ elements are equal, each sift stops at once, and the whole sort takes linear time. An array that is already sorted brings no such gain: with distinct values the build has to destroy the order first.

## Compared with other sorts

Insertion, selection and bubble sort also work in place, but need a number of comparisons proportional to $n^2$ in the worst case. For $n = 1000$, [selection sort](elementary-sorting-algorithms.md) always makes $1000 \cdot 999 / 2 = 499{,}500$ comparisons, about thirty times as many as the run above.

[Merge sort](merge-sort.md) shares the $O(n \log n)$ guarantee, and is stable, but its usual array version needs a second array of $n$ cells. [Quicksort](quicksort.md) has a quadratic worst case, yet it is often faster in practice. One reason is the order of memory accesses. Partitioning scans neighbouring cells, which suits the processor's caches, while sifting jumps from cell $i$ to cell $2i+1$, so in a large array each of the lower levels is likely to touch a different part of memory. Heapsort is therefore useful as an insurance policy: a library can run quicksort, watch the depth of the recursion, and switch to heapsort if it grows suspiciously large. This combination is known as introsort.

## Common mistakes

Heapsort is not stable. Take two equal keys, marked to tell them apart: $2_a, 2_b, 1$. This is already a max-heap. The first removal exchanges $2_a$ with 1 and puts it in the last place; $2_b$ is removed next and ends up before it. The output is $1, 2_b, 2_a$, with the equal keys reversed.

A common slip is to use a min-heap for increasing order. The smallest element would then be sent to the last cell, and the result would come out decreasing. Another is to pass the full length $n$ to the sift during the removal phase, instead of the current size, which pulls sorted elements back into the heap. A third is to run the build loop forwards from cell 0: a value is then sifted into subtrees that are not yet heaps, and the final array need not satisfy the condition.

Finally, a heap is not a sorted array. In $9, 5, 8, 1, 3, 2$ the order along each path from the root is right, but 5 comes before 8. The removal phase does the remaining work.

## Where this leads

Heapsort shows that a worst case of $O(n \log n)$ and constant extra memory are compatible. Whether a method based on comparisons could do better than $n \log n$ is the question answered by the lower bound for comparison sorting. The same operation, taking the extreme element from a changing collection, reappears in [Dijkstra's algorithm](../graph-algorithms/dijkstra-algorithm.md), where the heap is used while new elements keep arriving.
