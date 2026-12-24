---
id: algorithms-and-data-structures/searching-and-sorting/order-statistics-and-selection
title: Order statistics and selection
summary: Finding the k-th smallest element, or the median, in linear time without sorting.
prerequisites: [algorithms-and-data-structures/searching-and-sorting/quicksort]
tags: [algorithms, sorting, randomised-algorithms]
aliases: [statistiche d'ordine, problema della selezione, quickselect]
references:
  - title: "K-th order statistic in O(N)"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/sequences/k-th.md
    license: CC-BY-SA-4.0
    note: Checked selection by partitioning, the advice to choose a random pivot, its average O(N) cost and the existence of deterministic linear methods.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To find the median income of a town one could sort all the incomes and read the middle one. That answers far more than was asked: it also settles who is 17th and who is 18th, which nobody wanted to know. [Quicksort](quicksort.md) suggests how to avoid the extra work. After one partition around a pivot we know how many elements are smaller than it, so we know on which side the wanted element lies. The other side can be thrown away unsorted. Doing this repeatedly finds the median, or the element of any other rank, in time proportional to the number of elements.

## The problem

Let $a$ be a list of $n$ elements that can be compared, and $k$ an integer with $1 \le k \le n$. The **$k$-th order statistic** is the element at place $k$, counting from 1, when the list is sorted in increasing order. Equal elements are counted separately: the third order statistic of 5, 5, 8, 9 is 8, and both the first and the second are 5. The first is the minimum and the $n$-th is the maximum. For odd $n$ the median is the order statistic with $k = (n+1)/2$. For even $n$ there are two middle elements, and this page takes the lower one, $k = n/2$; statisticians often take the mean of the two.

Sorting solves the problem in $O(n \log n)$ time for all $k$ at once. The question is whether a single $k$ costs less.

For the minimum it does. Scan the list and keep the smallest element seen, which takes $n - 1$ comparisons. No method that works by comparisons can use fewer on distinct elements, because each element other than the minimum must be found larger than something at least once, and one comparison shows this for one element only. For the minimum and maximum together, with $n$ even, compare the elements in pairs, then look for the minimum among the $n/2$ smaller ones and for the maximum among the others. That is $n/2 + 2(n/2 - 1) = 3n/2 - 2$ comparisons, instead of the $2n - 2$ or so of two separate scans.

## Quickselect

Choose a pivot $p$ and divide the list into the elements smaller than $p$, those equal to it and those greater. Then:

- if at least $k$ elements are smaller, the answer is the $k$-th among the smaller ones;
- otherwise, if at least $k$ elements are smaller or equal, the answer is $p$;
- otherwise, the answer is among the greater ones, and its rank there is $k$ minus the number of elements discarded.

```python
import random

def select(a, k, choose=random.choice):
    while True:
        p = choose(a)
        smaller = [x for x in a if x < p]
        greater = [x for x in a if x > p]
        up_to_p = len(a) - len(greater)      # smaller or equal
        if k <= len(smaller):
            a = smaller
        elif k <= up_to_p:
            return p
        else:
            a, k = greater, k - up_to_p

a = [7, 2, 9, 4, 3, 8, 1, 6]
print([select(a, k) for k in range(1, 9)])
print(select([5, 9, 5, 8], 3))
```

```output
[1, 2, 3, 4, 6, 7, 8, 9]
8
```

The pivot itself is discarded at every round that does not return, so the loop ends. For clarity the program builds new lists. The in-place partition of quicksort does the same work without the extra memory, at the price of rearranging the input.

Let us find the third smallest of 7, 2, 9, 4, 3, 8, 1, 6 by hand, taking the last element as the pivot. The pivot 6 has four smaller elements, so we continue with 2, 4, 3, 1 and $k = 3$. The pivot 1 has none, so it is discarded and we continue with 2, 4, 3 and $k = 2$. The pivot 3 has one smaller element, so it is the second smallest, and the answer is 3. Counting one comparison of the pivot with each other element, the cost is $7 + 3 + 2 = 12$. Quicksort with the same rule for pivots, and lists that keep their order as here, uses 14; the in-place version on the quicksort page, which rearranges the parts, uses 16.

## Expected cost with random pivots

In the worst case each pivot is an extreme element of its list and only the pivot is removed. For distinct elements this can cost $(n-1) + (n-2) + \dots + 1 = n(n-1)/2$ comparisons. With pivots chosen uniformly at random, however, the expected cost is linear.

**Theorem.** For $n$ distinct elements and any $k$, quickselect with uniformly random, independent pivots makes fewer than $4n$ comparisons in expectation.

*Proof.* Let $C(n)$ be the largest expected number of comparisons over all $k$, for a list of $n$ elements. We prove $C(n) < 4n$ by strong induction. For $n = 1$ there are no comparisons. For $n > 1$, the first partition costs $n - 1$. The pivot has rank $i$ with probability $1/n$ for each $i$ from 1 to $n$, and leaves $i - 1$ elements on one side and $n - i$ on the other. Whichever side we continue with, or if we stop, the expected remaining cost is at most 4 times the size of the larger side, by the induction hypothesis. Hence

$$
C(n) \le (n - 1) + \frac{4}{n} \sum_{i=1}^{n} \max(i-1,\ n-i) .
$$

For even $n$ the sum contains each of the numbers $n/2, \dots, n-1$ twice, and equals $3n^2/4 - n/2$. For odd $n$ it contains $(n-1)/2$ once and the numbers $(n+1)/2, \dots, n-1$ twice, and equals $(3n^2 - 2n - 1)/4$. Both are less than $3n^2/4$, so $C(n) < n - 1 + 3n < 4n$. $\blacksquare$

The larger side has on average less than $\tfrac34 n$ elements, so sizes shrink roughly like a geometric series, and $n(1 + \tfrac34 + \tfrac{9}{16} + \dots) = 4n$. Quicksort has to work on both sides, so each level of its recursion costs about $n$ again, and a logarithm appears.

As a check, take $n = 3$ and $k = 2$. The first partition costs 2. With probability $\tfrac13$ the pivot is the median; otherwise two elements are left, at the cost of 1 more. The mean is $2 + \tfrac23 = \tfrac83$, well below 12. For the median of 101 elements, computing the expectation exactly from its recurrence gives about 310, against the bound of 404.

## A guarantee: the median of medians

Random pivots make slow runs unlikely, not impossible. A more careful choice of pivot gives linear time in the *worst* case. It needs a pivot that is certain to be neither very small nor very large, and finds one by recursion.

1. Divide the list into groups of five, the last of which may be smaller, and find the median of each group by sorting it.
2. Find the median $p$ of these medians, by the same selection algorithm.
3. Use $p$ as the pivot.

```python
def median_of_medians(a):
    groups = [sorted(a[i:i + 5]) for i in range(0, len(a), 5)]
    medians = [g[(len(g) - 1) // 2] for g in groups]
    if len(medians) == 1:
        return medians[0]
    return select(medians, (len(medians) + 1) // 2, median_of_medians)

numbers = [i * 37 % 101 for i in range(1, 101)]      # 1..100 in scrambled order
print(select(numbers, 50, median_of_medians))
```

```output
50
```

Why is $p$ a good pivot? There are $g = \lceil n/5 \rceil$ groups, and at least $g/2$ of the medians are greater than or equal to $p$. In each of these groups, except possibly the incomplete one, the median and the two elements above it are at least $p$. So at least

$$
3\left(\frac{g}{2} - 1\right) \ge \frac{3n}{10} - 3
$$

elements are not smaller than $p$, and at most $\tfrac{7n}{10} + 3$ are smaller. By symmetry at most $\tfrac{7n}{10} + 3$ are greater.

![The 35 elements of an example in seven groups of five. Each column is a group sorted downwards, and the columns are placed in order of their medians. The pivot 63, in the thick outer frame, is the median of the medians. The 12 elements in the blue region marked with a dot cannot exceed it, and the 12 in the ochre region marked with a bar cannot be below it. Nothing is known in advance about the white ones.](../../../figures/algorithms-and-data-structures/searching-and-sorting/median-of-medians-grid.svg)

In the figure, whatever the white elements are, at most $35 - 12 = 23$ elements can be left after the partition.

## Why the total is linear

Let $T(n)$ be the largest cost over all lists of at most $n$ elements. Sorting a group of five takes constant time, so the groups and the partition together cost at most $\alpha n$ for some constant $\alpha$, and

$$
T(n) \le T\big(\lceil n/5 \rceil\big) + T\big(\tfrac{7n}{10} + 3\big) + \alpha n .
$$

We show that $T(n) \le cn$ if $c$ is large enough. Choose $c \ge 20\alpha$, and also large enough for the claim to hold for the finitely many $n < 80$. For $n \ge 80$ both arguments on the right are smaller than $n$, so by induction

$$
T(n) \le c\left(\frac n5 + 1\right) + c\left(\frac{7n}{10} + 3\right) + \alpha n = cn - \left(\frac{cn}{10} - 4c - \alpha n\right).
$$

Since $n \ge 80$, we have $\tfrac{n}{10} - 4 \ge \tfrac{n}{20}$, so the bracket is at least $\tfrac{cn}{20} - \alpha n \ge 0$, and $T(n) \le cn$.

What matters is that $\tfrac15 + \tfrac{7}{10} = \tfrac{9}{10}$ is less than 1. With groups of three, the fractions would be $\tfrac13$ and $\tfrac23$. They add up to 1, nothing shrinks from level to level, and this argument gives only $O(n \log n)$. Groups of seven work, with $\tfrac17 + \tfrac57 = \tfrac67$.

## Which method to use

Quickselect with random pivots has small constants and is the usual choice. The median of medians does extra work at every round and is generally slower in practice. It matters as a proof that linear worst-case time is possible, and as a fallback when a run of random pivots goes badly.

If elements arrive one at a time and only the $k$ smallest are wanted, a [heap](../data-structures/heaps-and-priority-queues.md) that holds the best $k$ so far, with the largest of them on top, takes $O(n \log k)$ time and $O(k)$ memory. If many different ranks of the same data will be requested, sorting once is better.

## Common mistakes

**Forgetting to change $k$.** After moving to the greater side, the rank must be reduced by the number of discarded elements. After moving to the smaller side it stays as it is.

**Putting elements equal to the pivot on one side.** With many equal elements, a two-way partition can remove only the pivot each time and become quadratic, even with random pivots. The three-way division above avoids it.

**Taking the median of medians for the median.** It is only guaranteed to be near the middle. In the figure it has rank 21, while the median has rank 18.

## Where this leads

Quickselect is always correct and only its running time depends on chance, a type of method studied further among randomised algorithms. The $k$ smallest elements come at no extra asymptotic cost: once the $k$-th is known, one more scan collects those below it, together with as many copies of it as are needed.
