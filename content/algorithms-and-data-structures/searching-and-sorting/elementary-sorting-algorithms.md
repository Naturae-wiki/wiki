---
id: algorithms-and-data-structures/searching-and-sorting/elementary-sorting-algorithms
title: Elementary sorting algorithms
summary: Insertion, selection and bubble sort, quadratic in the worst case but simple, stable or in place.
prerequisites: [algorithms-and-data-structures/foundations/loop-invariants-and-correctness, algorithms-and-data-structures/foundations/analysis-of-algorithms]
tags: [algorithms, sorting, insertion-sort]
aliases: [ordinamento per inserzione, ordinamento per selezione, bubble sort]
references:
  - title: "Insertion sort"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Insertion_sort
    license: CC-BY-SA-4.0
    note: Checked best, worst and average costs, stability, the comparison with selection sort and the use on small arrays.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Watch someone put a hand of cards in order. Some people pick up one card at a time and slide it into its place among those already in the hand. Others look for the lowest card, put it first, then look for the next lowest. Both methods work without any special knowledge, and both become hopeless with ten thousand cards. As programs they are called insertion sort and selection sort. They are worth studying because they are short enough to analyse completely, and because insertion sort is a good choice when the input is small or nearly in order.

## The sorting problem

The input is an array of $n$ elements that can be compared, for example numbers. The output is an array with the same elements, each as many times as before, such that $a[0] \le a[1] \le \dots \le a[n-1]$. In practice the elements are often records, sorted by one of their fields, the **key**.

Two properties matter besides speed. A sort is **in place** if it needs only a constant amount of memory beyond the array. It is **stable** if records with equal keys keep the relative order they had in the input. Stability is useful when sorting twice: a list sorted by name and then, with a stable sort, by city is ordered by name within each city.

## Insertion sort

The left part of the array is kept sorted. Each round takes the next element $x$, shifts the larger elements of the sorted part one place to the right, and puts $x$ into the gap.

```python
def insertion_sort(a):
    comparisons = moves = 0
    for i in range(1, len(a)):
        x, j = a[i], i
        while j > 0:
            comparisons += 1
            if a[j - 1] <= x:
                break
            a[j] = a[j - 1]
            moves += 1
            j -= 1
        a[j] = x
    return comparisons, moves

a = [5, 2, 4, 6, 1, 3]
print(insertion_sort(a), a)
```

```output
(12, 9) [1, 2, 3, 4, 5, 6]
```

**Correctness.** The [invariant](../foundations/loop-invariants-and-correctness.md) of the outer loop is: *before the round with index $i$, the first $i$ places hold the elements that were there at the start, in sorted order.* For $i = 1$ this is trivial. In a round, the inner loop stops at a position $j$ where everything to the left is at most $x$ (by sortedness it is enough that $a[j-1] \le x$, or that $j = 0$), and the elements shifted to the right are all greater than $x$. So with $x$ at position $j$ the first $i + 1$ places are sorted. After the last round, $i + 1 = n$.

The sort is in place. It is also stable, because the test is $a[j-1] \le x$: an element never passes an equal one that stood before it.

![Insertion sort on 5, 2, 4, 6, 1, 3. Each row shows the array after one round, with the inserted element in green, the rest of the sorted part in blue and the untouched part in white. On the right are the comparisons and shifts of that round.](../../../figures/algorithms-and-data-structures/searching-and-sorting/insertion-sort-trace.svg)

## Inversions explain the cost

An **inversion** is a pair of positions $i < j$ with $a[i] > a[j]$, that is, a pair in the wrong order. The array 5, 2, 4, 6, 1, 3 has nine: 5 stands before the smaller 2, 4, 1 and 3; 2 before 1; 4 before 1 and 3; 6 before 1 and 3.

When insertion sort handles $x$, it shifts exactly those earlier elements that are greater than $x$. Sorting the prefix has not changed which elements these are. So the total number of shifts equals the number $I$ of inversions of the input, 9 in the example. Each of the $n - 1$ rounds makes one comparison per shift and at most one more, the one that stops the loop. Hence

$$
I \le \text{comparisons} \le I + n - 1 ,
$$

and the running time is $\Theta(n + I)$. Everything about the cost follows from the value of $I$.

- *Best case.* A sorted array has $I = 0$, and $n - 1$ comparisons suffice: linear time.
- *Worst case.* In a strictly decreasing array every pair is an inversion, so $I = n(n-1)/2$ and the time is $\Theta(n^2)$.
- *Average case.* Assume distinct elements, with all orders equally likely. Pair each order with its reversal. Any two elements are inverted in exactly one of the two, so together they have $n(n-1)/2$ inversions, and the mean is $n(n-1)/4$. This is half the worst case, and still quadratic.

If no element is more than $d \ge 1$ places from its final position, the time is $O(nd)$: two inverted elements then start less than $2d$ places apart, so $I < 2nd$. That is why insertion sort is suitable for data that are almost sorted.

## Selection sort

Selection sort finds the smallest element of the unsorted part and swaps it into the first unsorted place.

```python
def selection_sort(a):
    comparisons = swaps = 0
    for i in range(len(a) - 1):
        k = i
        for j in range(i + 1, len(a)):
            comparisons += 1
            if a[j] < a[k]:
                k = j
        if k != i:
            a[i], a[k] = a[k], a[i]
            swaps += 1
    return comparisons, swaps
```

The invariant is stronger than before: before round $i$, the first $i$ places hold the $i$ smallest elements in sorted order, so they are final. When $n - 1$ places are final, the last one is too.

The inner loop does not look at the outcome of the comparisons to decide how long to run. The number of comparisons is therefore $(n-1) + (n-2) + \dots + 1 = n(n-1)/2$ for *every* input, including a sorted one. The strength of the method is that it writes little: at most $n - 1$ swaps, one per round.

It is in place, but in this form not stable. Write $2_a$ and $2_b$ for two records with the same key. On $2_a, 2_b, 1$ the first round swaps $2_a$ with 1 and gives $1, 2_b, 2_a$, and the order of the two equal keys has been reversed.

## Bubble sort

Bubble sort goes through the array and swaps neighbours that are in the wrong order. A pass carries the largest element to the end, the next pass carries the second largest to the place before it, and so on. If a pass makes no swap, all neighbours are in order and the sort can stop.

```python
def bubble_sort(a):
    comparisons = swaps = 0
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for j in range(end):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return comparisons, swaps
```

Swapping two neighbours that are out of order removes exactly one inversion, the one formed by that pair, since their order relative to all other elements is unchanged. So bubble sort makes exactly $I$ swaps, as many as insertion sort makes shifts, and a swap costs more than a shift. It is stable and in place.

The same remark gives a general limit. *Any* algorithm that changes the array only by swapping neighbours removes at most one inversion per swap, so it needs at least $I$ swaps, which is $n(n-1)/4$ on average. To be faster than quadratic on average, a sort must move elements over long distances in one step.

## The three side by side

```python
for name, data in [("example", [5, 2, 4, 6, 1, 3]),
                   ("sorted", [1, 2, 3, 4, 5, 6]),
                   ("reversed", [6, 5, 4, 3, 2, 1])]:
    print(name, [f(data[:]) for f in (insertion_sort, selection_sort, bubble_sort)])
```

```output
example [(12, 9), (15, 3), (15, 9)]
sorted [(5, 0), (15, 0), (5, 0)]
reversed [(15, 15), (15, 3), (15, 15)]
```

Each pair gives the comparisons and the shifts or swaps, for insertion, selection and bubble sort in this order. With $n = 6$ the maximum $n(n-1)/2$ is 15. The sorted input costs insertion and bubble sort 5 comparisons, and selection sort the usual 15.

| | insertion | selection | bubble |
|---|---|---|---|
| comparisons, best | $n-1$ | $n(n-1)/2$ | $n-1$ |
| comparisons, worst | $n(n-1)/2$ | $n(n-1)/2$ | $n(n-1)/2$ |
| data movements | $I$ shifts | at most $n-1$ swaps | $I$ swaps |
| stable | yes | no (as written) | yes |
| extra memory | constant | constant | constant |

## Common mistakes

**Writing `<` for `<=` in insertion sort.** With the test `a[j - 1] < x` as the reason to stop, equal elements are shifted past each other. The array is still sorted, but stability is lost.

**Assuming that binary search makes insertion sort fast.** The place of $x$ can be found with $O(\log n)$ comparisons by [binary search](binary-search.md), which helps if comparisons are expensive. The shifts remain, and their number is $I$.

**Dismissing quadratic algorithms altogether.** For a few dozen elements at most, insertion sort is often faster than methods with better growth, because each step is so cheap. Library sorts commonly switch to it for short pieces; the best threshold is found by measurement.

**Concluding too much from one run.** A test on sorted data makes insertion sort look linear. Doubling a randomly ordered input shows the factor of about 4 that $n^2$ predicts.

## Where this leads

For a million elements in random order, $n(n-1)/4$ is about $2.5 \times 10^{11}$ shifts. [Merge sort](merge-sort.md) and [quicksort](quicksort.md) break the quadratic barrier by moving elements far in one step, and heapsort can be seen as selection sort with a better way of finding the extreme element.
