---
id: algorithms-and-data-structures/searching-and-sorting/lower-bound-for-comparison-sorting
title: Lower bound for comparison sorting
summary: Why no sort that only compares elements can beat about n log n comparisons, shown with decision trees.
prerequisites: [algorithms-and-data-structures/searching-and-sorting/merge-sort, discrete-mathematics/combinatorics/permutations-and-combinations, discrete-mathematics/graph-theory/trees]
tags: [algorithms, sorting, lower-bounds]
aliases: [limite inferiore per l'ordinamento per confronti, albero di decisione, decision tree lower bound]
references:
  - title: "Comparison sort"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Comparison_sort
    license: CC-BY-SA-4.0
    note: Checked the worst-case and average bounds, the approximation n log2 n - n/ln 2 and the table of minimum numbers of comparisons up to n = 12.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Merge sort uses about $n\log_2 n$ comparisons. Perhaps a cleverer method needs only a number proportional to $n$? If the method learns about the elements only by comparing them, the answer is no, and this can be proved for all methods at once, including those nobody has invented yet. The idea is to count possibilities. The input may be in any of $n!$ orders, and the algorithm has to find out which one. A comparison has two outcomes, so in the worst case it does no better than halve the number of orders still possible. Getting from $n!$ down to 1 by halving takes about $\log_2 n!$ steps.

## The model

A **comparison sort** is an algorithm that obtains information about the order of its input only from questions of the form "is $a_i < a_j$?". It may copy and move elements and do any calculation with indices, all free of charge. We count only the comparisons, so a lower bound on them is also a lower bound, up to a constant factor, on running time.

Insertion sort, [merge sort](merge-sort.md), [quicksort](quicksort.md) and [heapsort](heapsort.md) are of this type. A method that looks at the digits of a number, or uses a value as an index in an array, is not.

For a lower bound we may choose the inputs that we like, so let the $n$ elements be distinct. Then the input is one of $n!$ [permutations](../../discrete-mathematics/combinatorics/permutations-and-combinations.md) of the sorted order.

## Decision trees

Fix a deterministic comparison sort and the number $n$. The first comparison is the same for every input, since the algorithm knows nothing yet. The second depends only on the answer to the first, and so on. The whole behaviour can thus be drawn as a [binary tree](../../discrete-mathematics/graph-theory/trees.md). Each internal node is a comparison, its two branches are the answers, and each leaf is the point where the algorithm stops and outputs a certain rearrangement of its input. A run on one input is a path from the root to a leaf, and the number of comparisons is the length of the path.

![The decision tree of insertion sort for three distinct elements x, y, z. Each box shows the comparison and the number of the six orders that are still possible; each leaf names the only one left. Four orders are found after three comparisons and two after two. The thick path is the run for x = 5, y = 8, z = 2.](../../../figures/algorithms-and-data-structures/searching-and-sorting/insertion-sort-decision-tree.svg)

The figure shows the tree of insertion sort for $n = 3$. On the input 5, 8, 2 it asks whether $y < x$ (no), whether $z < y$ (yes) and whether $z < x$ (yes), and concludes $z < x < y$.

**Different orders end in different leaves.** At a leaf the algorithm performs one fixed rearrangement, for example "output the third element, then the first, then the second". That rearrangement sorts exactly one of the $n!$ orders. If two orders led to the same leaf, one of them would be sorted wrongly. So a correct tree has at least $n!$ leaves.

## The worst case

**Theorem.** Every deterministic comparison sort makes at least $\lceil \log_2 n!\rceil$ comparisons on some input of $n$ distinct elements.

*Proof.* A binary tree of height $h$ has at most $2^h$ leaves. This is true for $h = 0$, and for $h \ge 1$ the two subtrees of the root have height at most $h - 1$, so by induction at most $2^{h-1}$ leaves each. The decision tree has at least $n!$ leaves, so $2^h \ge n!$, that is $h \ge \log_2 n!$. The height is the length of the longest path, which is the number of comparisons in the worst case, and it is an integer. $\square$

To see how large this is, use the series $e^n = \sum_k n^k/k!$. All its terms are positive, so $e^n$ is greater than the single term $n^n/n!$. Hence $n! > (n/e)^n$ and

$$
\log_2 n! \;>\; n\log_2 n - n\log_2 e \;\approx\; n\log_2 n - 1.443\,n .
$$

In the other direction $n! \le n^n$ gives $\log_2 n! \le n\log_2 n$. So the bound is $\Theta(n\log n)$. Since merge sort and heapsort run in $O(n\log n)$ time in the worst case, they are optimal among comparison sorts up to a constant factor.

For $n = 10^6$ the bound is 18,488,885 comparisons. The worst case of merge sort, from its exact formula, is 18,951,425, only 2.5% more.

## The average case

Could an algorithm be slow on a few inputs and fast on most? Not by much.

**Theorem.** If all $n!$ orders are equally likely, the average number of comparisons is at least $\log_2 n!$.

*Proof.* Let $d_1, \dots, d_L$ with $L = n!$ be the depths of the leaves reached by the $L$ orders. Imagine walking down the tree and tossing a fair coin at each node. The leaf at depth $d_i$ is reached with probability $2^{-d_i}$, and probabilities of different leaves add up to at most 1. So the mean of the $L$ numbers $2^{-d_i}$ is at most $1/L$. The geometric mean of positive numbers does not exceed their arithmetic mean, and the geometric mean of the $2^{-d_i}$ is $2^{-D}$, where $D$ is the average of the $d_i$. Therefore $2^{-D} \le 1/L$, which gives $D \ge \log_2 L$. $\square$

In the figure the average is $(4\cdot 3 + 2\cdot 2)/6 = 8/3 \approx 2.67$, just above $\log_2 6 \approx 2.58$.

The theorem extends to algorithms that toss coins, such as quicksort with a random pivot. For each fixed outcome of the tosses the algorithm is deterministic and has an average of at least $\log_2 n!$ over the inputs. Averaging over the tosses keeps this bound, so at least one input has an expected cost of at least $\log_2 n!$.

## Can the bound be reached?

For three elements the bound is $\lceil 2.58\rceil = 3$, and insertion sort attains it. For five elements it is $\lceil\log_2 120\rceil = 7$. Merge sort may need 8 there, but 7 are enough with the following plan for $a, b, c, d, e$.

1. Compare $a$ with $b$ and $c$ with $d$, and name them so that $a < b$ and $c < d$. Compare $b$ with $d$, and name the pairs so that $b < d$. Now $a < b < d$ and $c < d$, after 3 comparisons.
2. Insert $e$ into the chain $a < b < d$ by binary search. There are four possible places, so 2 comparisons suffice.
3. Insert $c$. It is known to be below $d$, so it is compared only with those of $a$, $b$, $e$ that are below $d$. There are at most three of them, hence at most four places, and again 2 comparisons suffice.

The program runs the plan on all 120 orders and prints the largest and the average number of comparisons, next to $\log_2 120$.

```python
from itertools import permutations
from math import ceil, factorial, log2

count = 0
def less(x, y):
    global count
    count += 1
    return x < y

def insert(chain, x):                  # binary search
    lo, hi = 0, len(chain)
    while lo < hi:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if less(x, chain[mid]) else (mid + 1, hi)
    return chain[:lo] + [x] + chain[lo:]

def sort5(a, b, c, d, e):
    if less(b, a): a, b = b, a
    if less(d, c): c, d = d, c
    if less(d, b): a, b, c, d = c, d, a, b
    chain = insert([a, b, d], e)
    k = chain.index(d)                 # a position, known without comparing
    return insert(chain[:k], c) + chain[k:]

costs = []
for p in permutations(range(5)):
    count = 0
    assert sort5(*p) == [0, 1, 2, 3, 4]
    costs.append(count)
print(max(costs), sum(costs) / 120, log2(120))
print([ceil(log2(factorial(n))) for n in range(1, 13)])
```

```output
7 6.933333333333334 6.906890595608519
[0, 1, 3, 5, 7, 10, 13, 16, 19, 22, 26, 29]
```

(The positions are tracked here with `index`, which a real implementation would remember from the insertion.) It is known, though not proved here, that the bound is attained for every $n$ up to 11. For $n = 12$ it says 29, but computer searches have shown that 30 comparisons are necessary. So the counting argument gives a valid bound that is not always the exact optimum.

## Limits of the theorem

**Special inputs can be cheap.** A sorted list is recognised with $n - 1$ comparisons. The theorem allows this, but such luck is rare: at most $2^k$ leaves have depth $k$ or less, so at most a fraction $2^k/n!$ of the orders can be sorted within $k$ comparisons. For $n = 10$ and $k = 15$ that is at most $32768/3628800$, less than 1%.

**Extra knowledge lowers the bound.** If only $N$ orders are possible, the same proof gives $\lceil\log_2 N\rceil$. Inserting one new element into a sorted list of $n$ has $n + 1$ possible results and needs $\lceil\log_2(n+1)\rceil$ comparisons in the worst case, which binary search attains.

**Other operations escape it.** If the keys are integers from a small range, counting how often each value occurs sorts them in linear time without comparing any two. The proof does not apply, because using a key as an index has many possible outcomes, not two.

## Common mistakes

**"Sorting takes at least $n\log n$ time."** This is proved for comparison sorts. Without the qualification it is false.

**Arguing from one algorithm.** That merge sort needs $n\log n$ comparisons says nothing about other methods. The proof works because *every* comparison sort has a decision tree.

**Confusing a decision tree with the recursion tree of merge sort.** The recursion tree describes one run and has $n$ leaves. The decision tree describes all runs and has at least $n!$.

**Trying to build the tree.** It is a tool for proofs. For $n = 10$ it already has at least 3,628,800 leaves.

## Where this leads

Counting sort and radix sort, which come next, use the digits of integers to beat the bound. The bound also limits other structures. Inserting $n$ elements into a priority queue and removing the smallest $n$ times sorts them. If the queue works by comparisons, one insertion and one removal together must therefore cost at least $(\log_2 n!)/n$ comparisons on average, which is more than $\log_2 n - 1.443$ for a queue that grows to $n$ elements. The [heap](../data-structures/heaps-and-priority-queues.md) is therefore optimal up to a constant factor.
