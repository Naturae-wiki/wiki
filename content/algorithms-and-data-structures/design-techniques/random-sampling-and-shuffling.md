---
id: algorithms-and-data-structures/design-techniques/random-sampling-and-shuffling
title: Random sampling and shuffling
summary: Shuffling an array so that every order is equally likely, and drawing a uniform sample from a stream of unknown length, with the proofs and the usual biased mistakes.
prerequisites: [algorithms-and-data-structures/design-techniques/randomised-algorithms, discrete-mathematics/logic-and-proof/mathematical-induction]
tags: [algorithms, probability, randomised-algorithms]
aliases: [mescolamento di Fisher-Yates, campionamento casuale, reservoir sampling]
references:
  - title: "Reservoir sampling"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Reservoir_sampling
    license: CC-BY-SA-4.0
    note: Checked Algorithm R, its proof by induction, the variant with random keys and the existence of a faster method that skips items.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shuffling a pack of cards with a program seems to need no thought: exchange cards at random for a while and the result looks disordered. But looking disordered is not the requirement. A fair shuffle must give every possible order the same probability, and a loop that differs from the right one by a single number fails to do so, without any visible sign. The same holds for drawing a sample: each group of $k$ items must be as likely as any other. The remedy in both cases is to build the result one element at a time and to prove by induction that it is uniform after each step.

## What fair means

A **uniform shuffle** of $n$ distinct items produces each of the $n!$ permutations with probability $1/n!$. A **uniform sample** of size $k$ without replacement produces each of the $\binom{n}{k}$ subsets with the same probability.

Both are stronger than a statement about single items. In a uniform shuffle each item is in each position with probability $1/n$, but for $n \ge 3$ the converse is false: choosing a random rotation of the array also puts each item in each position with probability $1/n$, and yet only $n$ of the $n!$ orders can occur.

We assume a source that returns independent integers uniform in any requested range. Real programs use a pseudorandom generator, whose limits are discussed below.

## The Fisher-Yates shuffle

Go through the positions from the last to the second. At position $i$ (counting from 0) choose $j$ uniformly among $0, 1, \dots, i$ and exchange the elements in positions $i$ and $j$. The case $j = i$, in which nothing moves, is allowed and necessary.

```python
import random

def shuffle(a, randint=random.randint):
    for i in range(len(a) - 1, 0, -1):
        j = randint(0, i)          # both ends included
        a[i], a[j] = a[j], a[i]
```

It takes $n-1$ random integers, $\Theta(n)$ time and a constant amount of extra memory.

**Why it is uniform.** Induction on $n$. For $n = 1$ there is one order. For $n > 1$, the first step puts into the last position an element chosen uniformly among all $n$, and no later step touches that position. The remaining steps are the same algorithm applied to the other $n-1$ elements, with random numbers independent of the first; by the induction hypothesis these end in any given order with probability $1/(n-1)!$, whatever arrangement they started from. So a given permutation, with its given last element, has probability

$$
\frac1n \cdot \frac{1}{(n-1)!} = \frac{1}{n!}.
$$

Counting gives the same result. There are $n(n-1)\cdots 2 = n!$ equally likely sequences of choices, and $n!$ results. The proof shows that each sequence leads to a different one.

**Example.** Shuffle $[a, b, c, d]$ with the choices $j = 1$ at $i = 3$, $j = 2$ at $i = 2$ and $j = 0$ at $i = 1$. The array becomes $[a, d, c, b]$, then stays the same, then becomes $[d, a, c, b]$. No other sequence of choices ends there, so its probability is $\frac14 \cdot \frac13 \cdot \frac12 = \frac1{24}$.

## A shuffle that is almost right

A common variant chooses $j$ among all the positions at every step:

```python
from itertools import product, permutations
from collections import Counter

def naive(a, choices):
    a = list(a)
    for i, j in enumerate(choices):   # j uniform in 0..n-1 each time
        a[i], a[j] = a[j], a[i]
    return "".join(a)

count = Counter(naive("abc", c) for c in product(range(3), repeat=3))
for p in map("".join, permutations("abc")):
    print(p, count[p], "of 27")
```

```output
abc 4 of 27
acb 5 of 27
bac 5 of 27
bca 5 of 27
cab 4 of 27
cba 4 of 27
```

The program does not simulate: it goes through all the $3^3 = 27$ equally likely sequences of choices. They cannot be divided equally among 6 orders, because 27 is not a multiple of 6. Three orders appear 5 times and three 4 times, so *bca* has probability $5/27 \approx 0.185$ and *cab* $4/27 \approx 0.148$, instead of $1/6 \approx 0.167$.

The argument is general. For $n \ge 3$ the variant has $n^n$ equally likely sequences, and a uniform result would require $n!$ to divide $n^n$. But $n!$ is divisible by $n-1$, which has no common factor with $n$ and is greater than 1, so it does not divide $n^n$.

![Number of choice sequences that lead to each order of three items. Exchanging with any position gives 4 or 5 of the 27 sequences to each order; the Fisher-Yates shuffle has 6 sequences, one for each order.](../../../figures/algorithms-and-data-structures/design-techniques/shuffle-bias.svg)

## Sampling from a known length

If the $n$ items are in an array, stop Fisher-Yates after $k$ steps: the last $k$ positions hold a uniform sample, in uniform order, for $k$ random numbers.

If the items can only be read in order but $n$ is known, **selection sampling** decides on each as it passes. If $m$ items are still to be chosen and $r$ are left to read, including the present one, take it with probability $m/r$. For $k = 2$ and $n = 4$, the probability of taking exactly the first and the third is

$$
\frac24 \cdot \left(1 - \frac13\right) \cdot \frac12 = \frac16 = \frac{1}{\binom42},
$$

as it should be. Exactly $k$ items are always chosen, since the probability becomes 1 when $m = r$ and 0 when $m = 0$.

## Sampling from a stream of unknown length

Now suppose that $n$ is not known: lines arriving on a connection, or records in a file too large to read twice. **Reservoir sampling** keeps $k$ items that are, at every moment, a uniform sample of what has been read.

Put the first $k$ items in the reservoir. When item $i$ arrives, with $i > k$ and counting from 1, draw $j$ uniformly in $1, \dots, i$. If $j \le k$, item $i$ replaces the one in place $j$; otherwise it is discarded.

```python
def reservoir(stream, k, randint=random.randint):
    kept = []
    for i, item in enumerate(stream, start=1):
        if i <= k:
            kept.append(item)
        else:
            j = randint(1, i)
            if j <= k:
                kept[j - 1] = item
    return kept
```

**Claim.** After $i \ge k$ items, every subset of size $k$ of the first $i$ is in the reservoir with probability $1/\binom ik$.

**Proof.** For $i = k$ there is one subset. Suppose that the claim holds for $i - 1$, and take a subset $S$ of size $k$ of the first $i$ items.

If $S$ does not contain item $i$, the reservoir must have been $S$ already, and item $i$ must be discarded:

$$
\frac{1}{\binom{i-1}{k}} \cdot \frac{i-k}{i} = \frac{1}{\binom ik}, \qquad\text{because}\quad \binom ik = \frac{i}{i-k}\binom{i-1}{k}.
$$

If $S$ contains item $i$, the reservoir must have contained the other $k-1$ items of $S$ and one more, which can be any of the remaining $i - 1 - (k-1) = i-k$ items; and $j$ must point to exactly that one, with probability $1/i$. The total is

$$
(i-k)\cdot\frac{1}{\binom{i-1}{k}}\cdot\frac1i,
$$

the same value. $\blacksquare$

It follows that each item is present with probability $k/i$. The case $k=1$ is worth checking by hand: with three items, the first remains with probability $\frac12\cdot\frac23 = \frac13$, the second with $\frac12 \cdot \frac23 = \frac13$, and the third enters with $\frac13$.

The memory is $k$ items, whatever the length. The expected number of replacements is $\sum_{i=k+1}^{n} k/i \approx k \ln(n/k)$: for $k = 10$ and $n = 10^6$, about 115. Nearly all the random numbers thus serve to discard, and faster versions draw directly how many items to skip.

A different view gives each item an independent uniform key in $[0,1)$ and keeps the $k$ largest keys, in a [heap](../data-structures/heaps-and-priority-queues.md) of size $k$. If the keys are distinct, all sets are equally likely by symmetry. This version is convenient when several machines read parts of the stream, since their results can be merged by key.

## Common mistakes

The range of the random index is the critical point. Choosing $j$ in $0, \dots, i-1$ in Fisher-Yates forbids an element to stay where it is, and produces only the permutations made of a single cycle, $(n-1)!$ of them.

Sorting with a comparison that answers at random is not a shuffle. The result depends on the sorting algorithm, is generally not uniform, and some sorting routines misbehave when comparisons contradict each other. Sorting by random keys drawn once for each item is correct if the keys are distinct, at a cost of $O(n \log n)$.

Reducing a random integer with a remainder introduces a small bias. With 8 random values, $x \bmod 3$ gives 0 and 1 three times and 2 twice. The cure is to reject the values 6 and 7 and draw again.

A generator with a state of $s$ bits can produce at most $2^s$ different shuffles from its different starting states. Since $52! \approx 2^{225.6}$, a 64-bit state cannot reach most orders of a pack of cards. When someone gains by predicting the result, as in a game for money, the source must also be a cryptographic one.

Finally, the reservoir at two different moments does not give two independent samples: most of its content is shared.

## Where this leads

Random order is a tool of [randomised algorithms](randomised-algorithms.md): shuffling the input of [quicksort](../searching-and-sorting/quicksort.md) makes its expected time independent of the order in which the data arrived. Uniform samples are the starting point of [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) and of statistical estimates, whose error formulas assume that the sample was drawn fairly.
