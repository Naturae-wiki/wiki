---
id: algorithms-and-data-structures/searching-and-sorting/merge-sort
title: Merge sort
summary: Sorting by halves and merging, in time proportional to n log n for every input.
prerequisites: [algorithms-and-data-structures/foundations/divide-and-conquer-and-the-master-theorem, algorithms-and-data-structures/searching-and-sorting/elementary-sorting-algorithms]
tags: [algorithms, sorting, divide-and-conquer]
aliases: [ordinamento per fusione, mergesort]
references:
  - title: "Merge sort"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Merge_sort
    license: CC-BY-SA-4.0
    note: Checked the worst-case number of comparisons, memory use, stability, bottom-up and natural variants, linked lists and Timsort.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two piles of exam papers, each already in alphabetical order, are easy to combine into one. Compare the two top papers, take the one that comes first, and repeat. Each paper is handled once, so the work is proportional to the number of papers. Merge sort turns this into a complete sorting method: split the pile into two halves, sort each half in the same way, and merge. The halving stops at single papers, which are sorted already. All the real work is in the merging.

## Merging two sorted lists

Let $l$ and $r$ be sorted lists with $p$ and $q$ elements. Two indices $i$ and $j$ mark the first element of each that has not been taken yet.

```python
def merge(l, r):
    out, i, j = [], 0, 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            out.append(l[i])
            i += 1
        else:
            out.append(r[j])
            j += 1
    return out + l[i:] + r[j:]

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    return merge(merge_sort(a[:mid]), merge_sort(a[mid:]))

print(merge_sort([7, 2, 9, 4, 3, 8, 1, 6]))
```

```output
[1, 2, 3, 4, 6, 7, 8, 9]
```

**Why the merge is correct.** The invariant is: *`out` is sorted, it contains exactly the first $i$ elements of $l$ and the first $j$ of $r$, and no element of `out` is greater than an element not yet taken.* At the start `out` is empty. In a round, the smaller of $l[i]$ and $r[j]$ is the smallest of all remaining elements, because each list is sorted. By the invariant it is at least as large as everything in `out`, so appending it keeps `out` sorted, and it is not greater than anything that remains. When one list is exhausted, the rest of the other is sorted and not smaller than anything in `out`, so it can be appended as it is.

**Cost of the merge.** Every comparison puts one element into `out`, and the last element needs none because one list is already empty. So a merge makes at most $p + q - 1$ comparisons. It makes at least $\min(p, q)$, since one of the lists must be used up. In all cases it copies $p + q$ elements, so its time is $\Theta(p+q)$.

The correctness of the whole algorithm follows by strong induction on the length. Lists of length 0 or 1 are sorted. For $n \ge 2$ both halves are shorter than $n$, so by hypothesis they come back sorted, and the merge combines them.

## Worked example

Take 7, 2, 9, 4, 3, 8, 1, 6. The splitting goes down to eight single elements without any comparison. Then:

- four merges of single elements give 2 7, 4 9, 3 8 and 1 6, with 1 comparison each;
- merging 2 7 with 4 9 gives 2 4 7 9. The comparisons are 2:4, 7:4 and 7:9, after which 9 is left over. Merging 3 8 with 1 6 compares 3:1, 3:6 and 8:6, and gives 1 3 6 8;
- merging 2 4 7 9 with 1 3 6 8 compares 2:1, 2:3, 4:3, 4:6, 7:6, 7:8 and 9:8, and 9 is left over.

The total is $4\cdot 1 + 2\cdot 3 + 7 = 17$ comparisons.

![Merge sort on eight values. In the upper, grey half the list is split until single elements remain; in the lower, blue half neighbouring lists are merged. The number of comparisons actually made at each of the three merging levels is 4, 6 and 7.](../../../figures/algorithms-and-data-structures/searching-and-sorting/merge-sort-tree.svg)

## Running time

Let $T(n)$ be the time for $n$ elements. Two calls on halves and a linear amount of splitting and merging give

$$
T(n) = 2\,T(n/2) + \Theta(n),
$$

up to rounding of the halves. In the [master theorem](../foundations/divide-and-conquer-and-the-master-theorem.md) this is the balanced case $a = b = 2$ with a linear combining cost, so $T(n) = \Theta(n\log n)$. The figure shows the reason. Each level of merging handles all $n$ elements once, and there are about $\log_2 n$ levels. Because the merge copies every element whatever the outcome of the comparisons, this holds for *every* input: best, average and worst case have the same order of growth.

The worst-case number of comparisons can be found exactly when $n = 2^t$. If every merge needs the maximum, then

$$
C(1) = 0, \qquad C(n) = 2\,C(n/2) + n - 1 .
$$

At the level where lists of length $n/2^s$ are produced there are $2^s$ merges, each with at most $n/2^s - 1$ comparisons, so the level contributes $n - 2^s$. Summing over $s = 0, \dots, t-1$,

$$
C(n) = \sum_{s=0}^{t-1} (n - 2^s) = n t - (2^t - 1) = n\log_2 n - n + 1 .
$$

For $n = 8$ this is $24 - 8 + 1 = 17$, so the example happens to be a worst case. For $n = 2$ it is 1, as it should be. If the input is already sorted, each merge uses up its left list after $n/2^{s+1}$ comparisons, and the total is $\frac n2 \log_2 n$, which is 12 for $n = 8$. A sorted input is cheaper in comparisons, but by less than a factor of 2.

For $n = 10^6$, where the general formula is $n\lceil\log_2 n\rceil - 2^{\lceil\log_2 n\rceil} + 1$, the worst case is about $1.9\times10^7$ comparisons. [Insertion sort](elementary-sorting-algorithms.md) needs about $2.5\times10^{11}$ on average for a random order.

## Stability and memory

When $l[i] = r[j]$, the program takes $l[i]$. The left list holds the elements that came first in the input, so equal elements keep their order and the sort is **stable**. Writing `<` instead of `<=` would still sort, but not stably.

The price is memory. Merging two neighbouring parts of an array directly inside that array would overwrite elements not yet read, so the usual implementation merges into a second array. The auxiliary space is $\Theta(n)$, plus $\Theta(\log n)$ for the stack of recursive calls. A careful program allocates one auxiliary array for the whole run, instead of new lists at every call as above, and copying only the left half before each merge reduces it to about $n/2$ elements.

On a linked list the picture changes. Merging needs only new links between existing nodes, and no second copy of the data, so the extra space beyond the links can be reduced to a constant.

## Variants

**Bottom-up merge sort** drops the recursion. It merges neighbouring runs of length 1, then of length 2, 4 and so on until one run is left. For $n = 2^t$ it does the same merges as the recursive version.

**Natural merge sort** starts from the ascending runs that the input already contains. For a sorted input there is a single run, found with $n-1$ comparisons, and the time is linear. Timsort, used for many years by Python's built-in sort, combines this idea with insertion sort for short runs.

**External sorting** handles data larger than memory. Sort pieces that fit in memory, write each to disk, and then merge the sorted files. Merging reads each file from beginning to end and holds only a small part of each in memory, which suits devices that are much faster at sequential than at random access.

## A by-product: counting inversions

An inversion is a pair of elements in the wrong order. When the merge takes $r[j]$ while $l[i], l[i+1], \dots$ are still waiting, $r[j]$ is smaller than all of them, and each forms an inversion with it. Adding the number of waiting elements counts all pairs with one element in each half; the recursion counts the pairs inside the halves.

```python
def count_inversions(a):
    if len(a) <= 1:
        return a, 0
    mid = len(a) // 2
    l, x = count_inversions(a[:mid])
    r, y = count_inversions(a[mid:])
    out, i, total = [], 0, x + y
    for v in r:
        while i < len(l) and l[i] <= v:
            out.append(l[i])
            i += 1
        out.append(v)
        total += len(l) - i
    return out + l[i:], total

print(count_inversions([7, 2, 9, 4, 3, 8, 1, 6])[1])
```

```output
16
```

By hand, the elements 7, 2, 9, 4, 3, 8, 1, 6 are followed by 5, 1, 5, 2, 1, 2, 0 and 0 smaller ones, which add up to 16. The count takes $\Theta(n\log n)$ time, although there may be $n(n-1)/2$ inversions, because one step can account for many pairs at once. This is also how merge sort escapes the quadratic cost of sorts that swap neighbours.

## Common mistakes

**Forgetting the leftovers.** When the loop ends, one list may still hold several elements. Omitting `l[i:]` or `r[j:]` loses data.

**A base case that is too small.** If only the empty list is a base case, a list of one element is split into an empty list and itself, and the recursion does not end.

**Hidden quadratic work.** Removing the first element of a Python list with `pop(0)` shifts all the others. A merge written that way can take quadratic time; indices avoid it.

## Where this leads

The result $\Theta(n \log n)$ cannot be improved in order of growth by any method that learns about the elements only through comparisons, as the lower bound for comparison sorting shows later. [Quicksort](quicksort.md) also divides and conquers, but does its work before the recursive calls and needs no second array, at the price of a bad worst case.
