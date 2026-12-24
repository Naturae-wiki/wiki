---
id: algorithms-and-data-structures/searching-and-sorting/binary-search
title: Binary search
summary: Finding a value in a sorted array by halving the range, in logarithmic time, and the errors that are easy to make.
prerequisites: [algorithms-and-data-structures/foundations/loop-invariants-and-correctness, algorithms-and-data-structures/foundations/analysis-of-algorithms]
tags: [algorithms, searching, binary-search]
aliases: [ricerca binaria, ricerca dicotomica]
references:
  - title: "Binary search"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/num_methods/binary_search.md
    license: CC-BY-SA-4.0
    note: Checked lower and upper bounds, search on a monotone predicate, the logarithmic bound and the overflow bug in the JDK.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To find a name in a printed directory nobody starts at page one. You open it somewhere in the middle, see whether the name comes earlier or later, and forget about the other half. Every look discards about half of what is left, so a directory twice as thick needs only one more look. Binary search is this idea made exact. It needs data that are sorted and can be opened at any position, as in an array. The idea is short, but the details of the boundaries are a famous source of errors, so we fix them with an invariant.

## The question to ask

"Where is $x$?" is ambiguous if $x$ occurs several times and has no answer if it does not occur. A better question always has exactly one answer. Let $a[0] \le a[1] \le \dots \le a[n-1]$ be sorted. The **lower bound** of $x$ is

$$
L(x) = \text{the smallest index } i \text{ with } a[i] \ge x, \text{ or } n \text{ if there is none.}
$$

Because the array is sorted, all elements before $L(x)$ are smaller than $x$ and all from $L(x)$ on are at least $x$. So $L(x)$ is also the number of elements smaller than $x$, and the place where $x$ can be inserted without spoiling the order. Membership follows with one more test: $x$ occurs if and only if $L(x) < n$ and $a[L(x)] = x$.

The possible answers are the $n + 1$ numbers $0, 1, \dots, n$, not the $n$ indices of the array.

```python
def lower_bound(a, x):
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo

a = [3, 8, 12, 12, 20, 27, 31, 45, 52, 60]
print(lower_bound(a, 30), lower_bound(a, 12), lower_bound(a, 99))
```

```output
6 2 10
```

## Why it is correct

The variables `lo` and `hi` enclose the elements not yet judged, $a[lo], \dots, a[hi-1]$. The invariant, in the sense of [loop invariants](../foundations/loop-invariants-and-correctness.md), says that everything outside has been judged:

$$
0 \le lo \le hi \le n, \qquad a[i] < x \text{ for all } i < lo, \qquad a[i] \ge x \text{ for all } i \ge hi .
$$

*Initialisation.* With $lo = 0$ and $hi = n$ there is no element outside, and nothing to prove.

*Maintenance.* If $lo < hi$, then $mid = \lfloor (lo + hi)/2 \rfloor$ satisfies $lo \le mid < hi$, so $a[mid]$ exists. If $a[mid] < x$, every element up to and including $mid$ is at most $a[mid]$, hence smaller than $x$, and `lo` may move to $mid + 1$. If $a[mid] \ge x$, every element from $mid$ on is at least $a[mid] \ge x$, and `hi` may move to $mid$. This is where sortedness is used.

*Termination.* In the first case `lo` grows to at least $lo + 1$, and in the second `hi` falls to at most $hi - 1$. The integer $hi - lo$ decreases in every round and is never negative.

*Conclusion.* At the end $lo = hi$. All elements before this index are smaller than $x$, all others are at least $x$, which is the definition of $L(x)$.

## Worked example

Search for $x = 30$ in the array of the program, which has $n = 10$ elements.

1. $lo = 0$, $hi = 10$, $mid = 5$: $a[5] = 27 < 30$, so $lo = 6$.
2. $lo = 6$, $hi = 10$, $mid = 8$: $a[8] = 52 \ge 30$, so $hi = 8$.
3. $lo = 6$, $hi = 8$, $mid = 7$: $a[7] = 45 \ge 30$, so $hi = 7$.
4. $lo = 6$, $hi = 7$, $mid = 6$: $a[6] = 31 \ge 30$, so $hi = 6$.

Now $lo = hi = 6$. The value $a[6] = 31$ is not 30, so 30 is absent, and it would be inserted at index 6.

![Binary search for 30, one row per round. The thick cell is the middle element compared with 30. Shaded cells on the left are known to be smaller than 30, shaded cells on the right are known to be at least 30, and the white part between them shrinks from ten cells to none.](../../../figures/algorithms-and-data-structures/searching-and-sorting/binary-search-trace.svg)

## The number of comparisons

Let $s = hi - lo$ be the number of unjudged elements. Then $mid = lo + \lfloor s/2\rfloor$. After one round there remain either $\lfloor s/2 \rfloor$ elements (when `hi` moves) or $s - 1 - \lfloor s/2 \rfloor$ (when `lo` moves), and the second number is never larger than the first. So the largest number of rounds satisfies

$$
R(0) = 0, \qquad R(s) = 1 + R(\lfloor s/2 \rfloor) .
$$

Halving and rounding down removes the last binary digit of $s$, so $R(n)$ is the number of binary digits of $n$:

$$
R(n) = \lfloor \log_2 n \rfloor + 1 \quad (n \ge 1).
$$

It is reached, for instance, when $x \le a[0]$ and `hi` moves every time. For $n = 10$ it is 4, as in the example. A million elements need at most 20 rounds and a thousand million at most 30, where a linear search may need as many comparisons as there are elements. Each round costs constant time, so the running time is $O(\log n)$ with constant auxiliary space.

No method based on such two-way comparisons has a better worst case. After $r$ tests with two outcomes each, an algorithm can have reached at most $2^r$ different states, and it must be able to give $n+1$ different answers. So $2^r \ge n + 1$. Since $2^{\lfloor \log_2 n\rfloor} \le n < n + 1$, this forces $r \ge \lfloor \log_2 n \rfloor + 1$, exactly what binary search achieves.

## Counting occurrences

Replacing `a[mid] < x` by `a[mid] <= x` gives the **upper bound** $U(x)$, the smallest index whose element is greater than $x$, or $n$. The proof is the same with the inequalities changed. The occurrences of $x$ are exactly those with $L(x) \le i < U(x)$, so there are $U(x) - L(x)$ of them. In the example $L(12) = 2$ and $U(12) = 4$: two occurrences, found without scanning over them. The Python module `bisect` provides both functions, as `bisect_left` and `bisect_right`.

## Searching for an answer instead of an element

The proof used only one fact about the test `a[mid] >= x`: going from left to right, it is false for a while and then true. So the same loop finds the first integer at which any **monotone** condition becomes true, with no array at all.

Suppose parcels weighing 4, 2, 7, 3, 5, 1 (invented numbers) must be sent in this order within 3 days, one lorry load a day. What is the smallest sufficient capacity $c$? Whether a given $c$ suffices is easy to test: load each day as many parcels as fit, since postponing a parcel that fits cannot save a day. If $c$ suffices, so does $c + 1$, with the same plan, so the condition is monotone. The answer lies between 7, the heaviest parcel, and 22, the total weight.

```python
def days(weights, c):
    d, load = 1, 0
    for w in weights:
        if load + w > c:
            d, load = d + 1, 0
        load += w
    return d

w, lo, hi = [4, 2, 7, 3, 5, 1], 7, 22
while lo < hi:
    mid = (lo + hi) // 2
    if days(w, mid) > 3:
        lo = mid + 1
    else:
        hi = mid
print(lo, days(w, lo), days(w, lo - 1))
```

```output
9 3 4
```

The capacity 9 works with the loads $4 + 2$, $7$ and $3 + 5 + 1$, and 8 needs a fourth day. For a real variable the same idea is the bisection method of [root finding](../../numerical-analysis/core-algorithms/root-finding.md), which stops at a tolerance instead of an exact boundary.

## Common mistakes

**A range that does not shrink.** With `lo = mid` instead of `lo = mid + 1`, a range of one element gives $mid = lo$, and if that element is smaller than $x$ nothing changes and the loop repeats for ever.

**Mixed conventions.** Here `hi` is the first index *after* the range. Starting with `hi = len(a) - 1` in this code makes the answer $n$ impossible: the search for 99 returns 9 instead of 10. Versions with `hi` inside the range are correct too, but then the loop condition and the update must change with it.

**Using the result as if it were a hit.** `lower_bound(a, 99)` returns 10, and `a[10]` does not exist. Test the bound first, then the equality.

**Overflow.** In languages with fixed-width integers the sum $lo + hi$ can exceed the largest integer although both are valid indices. This bug survived for about nine years in the Java library. Writing $lo + (hi - lo)/2$ avoids it for non-negative indices. Python integers do not overflow.

**Unsorted data.** The program does not notice; it returns some index that means nothing. Checking the order costs linear time, which defeats the purpose.

## When to use it

Binary search pays when many queries are made on data that rarely change. For a single query on unsorted data a linear scan is cheaper than sorting first. In a linked list the comparisons are still few, but reaching the middle takes linear time. In an array, inserting a new element moves up to $n$ others, even though its place is found quickly; [binary search trees](../data-structures/binary-search-trees.md), when kept balanced, preserve the halving idea and make insertion cheap as well. The counting argument used above for the optimality of the search returns, with sorting in place of searching, in the lower bound for comparison sorting.
