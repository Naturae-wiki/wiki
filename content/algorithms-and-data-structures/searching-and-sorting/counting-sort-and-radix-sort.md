---
id: algorithms-and-data-structures/searching-and-sorting/counting-sort-and-radix-sort
title: Counting sort and radix sort
summary: Sorting integers in linear time by using their digits instead of comparisons.
prerequisites: [algorithms-and-data-structures/searching-and-sorting/lower-bound-for-comparison-sorting]
tags: [algorithms, sorting]
aliases: [ordinamento per conteggio, counting sort, radix sort]
references:
  - title: "Suffix Array"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/suffix-array.md
    license: CC-BY-SA-4.0
    note: Checked counting sort with cumulative counts filled from the end, and radix sort as stable sorts from the least significant part.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A teacher has a pile of tests marked from 0 to 10 and wants them in order of mark. Nobody would compare the tests in pairs. It is enough to prepare eleven places on the table, one for each mark, drop each test in its place, and collect the piles from left to right. The mark itself says where the test belongs. Counting sort is this procedure, with one refinement that avoids separate piles. Radix sort extends it to numbers with too many possible values for one place each: it sorts them by one digit at a time, and it starts, surprisingly, from the last digit.

## Counting sort

Let there be $n$ records, each with a key that is an integer from $0$ to $k-1$. Three passes are needed.

1. Count how many records have each key.
2. Turn the counts into running totals, so that `end[x]` is the number of records with key at most $x$. In the sorted output, the records with key $x$ then occupy the positions from `end[x-1]` to `end[x] - 1`, counting from 0 (with `end[-1]` read as 0).
3. Go through the input from the last record to the first. For a record with key $x$, reduce `end[x]` by 1 and write the record at that position.

```python
def counting_sort(records, k, key):
    end = [0] * k
    for r in records:
        end[key(r)] += 1
    for x in range(1, k):
        end[x] += end[x - 1]
    out = [None] * len(records)
    for r in reversed(records):
        end[key(r)] -= 1
        out[end[key(r)]] = r
    return out

tests = [("Ada", 3), ("Ben", 1), ("Cleo", 4), ("Dan", 1), ("Eva", 3), ("Fay", 0)]
print(counting_sort(tests, 5, key=lambda r: r[1]))
```

```output
[('Fay', 0), ('Ben', 1), ('Dan', 1), ('Ada', 3), ('Eva', 3), ('Cleo', 4)]
```

By hand: the marks 0, 1, 2, 3, 4 occur 1, 2, 0, 2, 1 times, and the running totals are 1, 3, 3, 5, 6. Scanning from the back, Fay goes to position $1 - 1 = 0$. Eva goes to position $5 - 1 = 4$, and the total for mark 3 becomes 4. Dan goes to position 2, Cleo to 5, Ben to 1 and Ada to 3.

Ben and Dan have the same mark and have kept their input order, and so have Ada and Eva. A sort with this property is called **stable**. The reason is in the third pass. Among records with equal keys, the last one in the input is met first and gets the highest of the positions reserved for that key; the one before it gets the next lower position, and so on. Stability will turn out to be what makes radix sort work.

## Cost, and the lower bound

The first and third passes take $\Theta(n)$ time, the second takes $\Theta(k)$, so the total is $\Theta(n + k)$, with $\Theta(n+k)$ extra memory for the output and the totals. If $k$ is at most a constant times $n$, sorting is linear.

This does not contradict the [lower bound for comparison sorting](lower-bound-for-comparison-sorting.md), by which every comparison sort needs at least about $n \log_2 n$ comparisons in the worst case. That theorem is about algorithms that learn about the input only through questions of the form "is $a \le b$?", each with two possible answers. Counting sort never asks such a question. It uses a key as an *index* into an array, which is a single step with $k$ possible outcomes. The gain is paid for with an assumption: the keys must be integers in a known range, or be translated into them.

The range matters. To sort 1,000 keys between $0$ and $2^{32} - 1$, the array of totals would need $2^{32}$ entries, over four billion, nearly all of them unused.

## Radix sort

Write each key in some base $b$ with $d$ digits, adding zeros on the left if needed. *Least significant digit* radix sort applies a stable sort by the last digit, then by the last but one, and so on up to the first. Each pass is a counting sort with only $b$ possible keys.

```python
def radix_sort(a, d, b=10, show=False):
    for i in range(d):
        a = counting_sort(a, b, key=lambda x: x // b**i % b)
        if show:
            print(a)
    return a

radix_sort([482, 417, 285, 412, 87, 480, 217, 83], 3, show=True)
```

```output
[480, 482, 412, 83, 285, 417, 87, 217]
[412, 417, 217, 480, 482, 83, 285, 87]
[83, 87, 217, 285, 412, 417, 480, 482]
```

![Radix sort of eight numbers, one column per state. The shaded digit is the one just used for sorting, and lines follow each number from one state to the next. Lines that arrive at equal shaded digits never cross, because each pass is stable.](../../../figures/algorithms-and-data-structures/searching-and-sorting/radix-sort-passes.svg)

After the first pass only the units are in order: 0, 2, 2, 3, 5, 7, 7, 7. The second pass orders the tens and leaves 480 before 482, because they arrived in that order. After it, the numbers are sorted by their last two digits: 12, 17, 17, 80, 82, 83, 85, 87. The third pass finishes. Note that 87 is treated as 087.

## Why it works

**Claim.** After $i$ passes the numbers are sorted by the value of their last $i$ digits.

The proof is by induction on $i$. For $i = 0$ there is nothing to show, since every number has the same empty group of digits. Suppose that the claim holds after $i - 1$ passes, and take two numbers $x$ and $y$ such that, on the last $i$ digits, $x$ is smaller than $y$. We must show that $x$ precedes $y$ after pass $i$. There are two cases.

- The $i$-th digits from the right differ. Then that of $x$ is smaller, because the higher digit decides, and pass $i$ puts $x$ first.
- The $i$-th digits are equal. Then $x$ is smaller on the last $i-1$ digits, so by the induction hypothesis $x$ was already before $y$ when the pass began. The pass is stable, and leaves it there.

After $d$ passes the numbers are sorted by all their digits, that is, by value. The second case fails for an unstable pass. Take 12 and 11. The units pass gives 11, 12. In the tens pass the digits are equal, and a sort that happens to exchange equal keys gives 12, 11, which is wrong.

## Choosing the base

Each pass costs $\Theta(n + b)$, so the total is

$$
\Theta\big(d\,(n + b)\big).
$$

A larger base means fewer digits but more counters. In a computer, the natural digits are groups of $r$ bits, so $b = 2^r$, and a key of $w$ bits has $\lceil w/r \rceil$ digits. For $n = 10^6$ keys of 32 bits, the quantity $\lceil 32/r \rceil (10^6 + 2^r)$ takes these values:

| $r$ | passes | $\lceil 32/r \rceil (10^6 + 2^r)$ |
|---|---|---|
| 1 | 32 | 32,000,064 |
| 8 | 4 | 4,001,024 |
| 11 | 3 | 3,006,144 |
| 16 | 2 | 2,131,072 |
| 32 | 1 | 4,295,967,296 |

By this count 16 bits are best. It is only a rough guide to running time, since it treats all memory accesses as equal. With 65,536 counters, the writes of a pass are scattered over many distant places, which on real hardware is slower than writing to 256 places, so 8 or 11 bits may win.

For the theory, take $b = n$ (for $n \ge 2$). If the keys are smaller than $n^c$ for a constant integer $c$, they have at most $c$ digits in base $n$, and the total is $\Theta(n)$. With a *fixed* base the conclusion is different. If the $n$ keys are all distinct, some of them need at least $\log_b n$ digits, so $d \ge \log_b n$ and the cost is at least of order $n \log n$. Calling radix sort linear therefore always hides a statement about the length of the keys.

## Starting from the first digit

*Most significant digit* radix sort begins on the left. After the first pass the records are divided into groups by first digit, and each group must then be sorted *separately* by the remaining digits, recursively. Running stable passes over the whole array from left to right does not work: the final pass, on the units, would destroy the order established by the others wherever units differ.

The recursive version needs more bookkeeping, but it suits strings of different lengths, since it stops as soon as a group has only one element and may never look at the remaining characters. The groups it forms correspond to the nodes of a [trie](../data-structures/tries.md).

## Common mistakes

**Scanning forwards in the third pass.** With totals that mark the *end* of each block, a forward scan still sorts by key, but it reverses equal keys. Counting sort of plain integers looks correct, and radix sort built on it fails.

**Forgetting negative keys.** A key of $-3$ is not a valid index, and Python may not even complain: it counts negative indices from the end of the list, so the result can be silently wrong. Subtract the smallest key from all of them before sorting and add it back at the end.

**Using it everywhere.** The keys must break into a small number of digits from a small alphabet. For keys known only through a comparison function, [merge sort](merge-sort.md) and [quicksort](quicksort.md) remain the tools. For short arrays the counters alone may cost more than a simple comparison sort.

## Where this leads

The two methods show that a lower bound is a statement about a model of computation, and that changing the permitted operations can change the answer. The same step from comparing to indexing separates [binary search](binary-search.md) from [hash tables](../data-structures/hash-tables.md). Sorting pairs of small integers by their second and then their first component, which is a radix sort with two digits, is also a standard step in building indexes of all the suffixes of a text.
