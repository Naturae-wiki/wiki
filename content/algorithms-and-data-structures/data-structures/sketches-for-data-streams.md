---
id: algorithms-and-data-structures/data-structures/sketches-for-data-streams
title: Sketches for data streams
summary: Counting distinct or frequent items in a stream with a tiny, approximate memory.
prerequisites: [algorithms-and-data-structures/data-structures/bloom-filters, probability-and-statistics/probability/expectation-and-variance]
tags: [data-structures, algorithms, randomised-algorithms]
aliases: [sketch per flussi di dati, count-min sketch, algoritmi di streaming]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'Count-Min sketches for Telemetry: analysis of performance in P4 implementations'
    author: José A. Hernández et al.
    url: https://arxiv.org/abs/2406.12586
    license: CC-BY-4.0
    note: 'Description of the count-min sketch: one hash per row, update, minimum as estimate, collisions, error bound with the choice of rows and columns. Distinct counting not covered.'
---

A router sees millions of packets and would like to know which addresses send the most, and how many different addresses there are. Keeping a counter for each address would answer both questions, but the table grows with the number of addresses. A sketch is a summary of fixed, small size that is updated as each item goes by and is never told to look back. The price is an approximate answer. As in a [Bloom filter](bloom-filters.md), items are hashed into a space too small for them and collide; the art is to arrange the collisions so that their effect can be bounded.

## The setting

A **stream** is a sequence of $N$ items from a large set, read once and in order. The **frequency** $f(x)$ is the number of times $x$ occurs, so $\sum_x f(x) = N$, and $D$ denotes the number of distinct items. Two questions are considered here: the value of $f(x)$ for a given $x$, and the value of $D$.

Exact answers need much memory in the worst case. If a summary gives the exact number of distinct items at any time, one can test whether $x$ has been seen by feeding it once more and noting whether the answer changes. The summary therefore determines the whole set of items seen. Among $u$ possible items there are $2^u$ sets, so some of them require at least $u$ bits. Sketches escape this bound by accepting both an error and a small probability that the error is larger than promised.

## The count-min sketch

The first sketch estimates frequencies. It is a table of counters with $k$ rows and $w$ columns, all zero at the start, and each row $i$ has its own hash function $h_i$ from items to columns. When $x$ arrives, add 1 to the counter $T[i][h_i(x)]$ in each row. To estimate $f(x)$, read the same $k$ counters and take the smallest:

$$
\hat f(x) = \min_{1 \le i \le k} T[i][h_i(x)] .
$$

Each of these counters has been increased every time $x$ arrived, and possibly for other items too. So each is at least $f(x)$, and the smallest is the one least polluted by collisions. The estimate never falls below the true value.

Here is a table small enough to follow, with $k = 2$ rows and $w = 4$ columns. The items are the integers 1 to 6, and the hash functions are $h_1(x) = ((3x + 1) \bmod 11) \bmod 4$ and $h_2(x) = ((5x + 2) \bmod 11) \bmod 4$.

```python
freq = {1: 7, 2: 1, 3: 2, 4: 4, 5: 1, 6: 3}      # N = 18, in any order
params = [(3, 1), (5, 2)]

def h(i, x):
    a, b = params[i]
    return (a * x + b) % 11 % 4

T = [[0] * 4 for _ in params]
for x, f in freq.items():
    for _ in range(f):
        for i in range(len(T)):
            T[i][h(i, x)] += 1

print(T)
for x, f in freq.items():
    print(x, "true", f, "estimate", min(T[i][h(i, x)] for i in range(len(T))))
```

```output
[[10, 1, 6, 1], [4, 2, 5, 7]]
1 true 7 estimate 7
2 true 1 estimate 1
3 true 2 estimate 5
4 true 4 estimate 4
5 true 1 estimate 1
6 true 3 estimate 5
```

![The finished table of the example, with the items that fall in each cell written under its counter. The two shaded cells are those read for item 4: the first also contains item 3 and shows 6, the second contains item 4 alone and shows the exact count 4, which the minimum selects.](../../../figures/algorithms-and-data-structures/data-structures/count-min-table.svg)

Item 1 collides with item 6 in the first row, giving 10, but is alone in the second, which gives the correct 7. Item 3 is less fortunate: it shares a cell with item 4 in one row and with item 6 in the other, and its estimate is 5 instead of 2.

## How wrong can it be

Choose each $h_i$ at random, independently of the others, from a universal family: one in which two different items land in the same column with probability at most $1/w$. In one row, the excess of the counter of $x$ is the sum of $f(y)$ over the other items $y$ that share its column. By linearity of [expectation](../../probability-and-statistics/probability/expectation-and-variance.md),

$$
\mathbb E[\text{excess}] \le \sum_{y \ne x} \frac{f(y)}{w} \le \frac{N}{w} .
$$

The excess is never negative, so Markov's inequality applies: a non-negative variable is at least $c$ times a positive bound on its mean with probability at most $1/c$. Take $c = e$ and $w = \lceil e/\varepsilon \rceil$. Then the excess in one row is $\varepsilon N$ or more with probability at most $1/e$. The minimum is that bad only if every row is, and the rows are independent, so

$$
P\bigl(\hat f(x) \ge f(x) + \varepsilon N\bigr) \le e^{-k} \le \delta
\qquad \text{if } k = \lceil \ln(1/\delta) \rceil .
$$

For $\varepsilon = 0.001$ and $\delta = 0.01$ this gives $w = 2719$ and $k = 5$: 13,595 counters, whatever the number of distinct items. After $N = 10^6$ arrivals a given estimate is too high by 1,000 or more with probability at most 1 in 100.

The error is proportional to $N$, not to $f(x)$. For an item that makes up a tenth of that stream, an excess of 1,000 is one per cent. For an item seen three times the estimate may be useless. The sketch is therefore good at finding **heavy hitters**, items whose share of the stream is large. To list them, keep beside the table a small set of candidates: when an item arrives, estimate it and put it in the set if the estimate is at least a chosen fraction of the arrivals so far, and discard candidates that no longer qualify. A truly heavy item is not missed, because the estimate is never too low, but a lighter one may be included.

## Counting distinct items

The second question calls for a sketch that ignores repetitions. Hash each item to a number in the interval $(0, 1)$, and treat the values of different items as independent and uniform. An item that returns has the same value again, so $D$ distinct items produce $D$ random points, however often each occurs. The more points there are, the closer the smallest ones lie to zero.

Keep the $k$ smallest different hash values, for some $k \ge 2$, and let $V$ be the largest of them, the $k$-th smallest of all. If fewer than $k$ values have been seen, their number is $D$. Otherwise the estimate is

$$
\hat D = \frac{k-1}{V} .
$$

The numerator is justified by the distribution of $V$. It lies near $v$ when one point is there, $k-1$ points are below and $D-k$ above, so its density is $\frac{D!}{(k-1)!\,(D-k)!}\, v^{k-1}(1-v)^{D-k}$. Dividing by $v$ and integrating, with $\int_0^1 v^{a}(1-v)^{b}\,\dd v = \frac{a!\,b!}{(a+b+1)!}$, gives

$$
\mathbb E\!\left[\frac1V\right] = \frac{D!}{(k-1)!\,(D-k)!} \cdot \frac{(k-2)!\,(D-k)!}{(D-1)!} = \frac{D}{k-1},
$$

so $\mathbb E[\hat D] = D$ whenever $D \ge k$. The same integral with $v^{k-3}$, for $k \ge 3$, gives the variance of $\hat D / D$ as $\frac{D-k+1}{D(k-2)}$, which is less than $\frac1{k-2}$. The typical relative error is thus at most about $1/\sqrt{k-2}$, independent of $D$. With $k = 256$ it is about 6 per cent.

```python
import hashlib

def unit_hash(x):
    digest = hashlib.sha256(str(x).encode()).digest()[:8]
    return (int.from_bytes(digest, "big") + 1) / (2**64 + 1)

def distinct(stream, k):
    smallest = set()
    for x in stream:
        smallest.add(unit_hash(x))
        if len(smallest) > k:
            smallest.remove(max(smallest))
    return len(smallest) if len(smallest) < k else (k - 1) / max(smallest)

stream = [i * i % 10007 for i in range(20000)]
print(len(stream), len(set(stream)), round(distinct(stream, 256)))
```

```output
20000 5004 5240
```

The estimate, 5240, is 4.7 per cent above the true count of 5004 and was made with 256 stored values.

A heap would replace the search for the maximum in serious use. The widely used HyperLogLog sketch develops the same principle further. It splits the items into groups by a part of the hash and, for each group, records only the largest number of leading zeros seen, which takes a few bits instead of a whole hash value. A run of $j$ zeros is expected about once in $2^j$ distinct items, so a long run is a sign of many items, and averaging over the groups reduces the effect of luck.

## Merging and limits

Both sketches can be combined. If two routers use the same hash functions, adding their count-min tables cell by cell gives exactly the table of the joined stream. For distinct items, take the union of the two sets of values and keep the $k$ smallest; an item seen by both routers is counted once. Two exact counts of distinct items could not be combined in this way, since their sum counts the common items twice.

As a check on the first sketch, let $w$ grow. The expected excess $N/w$ goes to zero, and when no two items share a column in some row the table is just an exact table of counters. With $w = 1$ every estimate is $N$.

## Common mistakes

Taking the average of the rows instead of the minimum brings the errors back, since every row errs upwards. Using the same hash function in all rows makes them identical, and nothing is gained from having several. The guarantee also holds for each query separately: among 1,000 queries with $\delta = 0.01$ as many as 10 bad answers may be expected on average, and a promise for all of them together needs a smaller $\delta$.

The estimate is never too low as long as every removal, if removals are allowed, cancels an earlier arrival of the same item. Subtracting an item that never arrived can spoil the counts of others. Finally, the analysis assumes that the stream does not depend on the hash functions. Someone who knows them can choose items that collide, so a secret random choice is needed when the input may be hostile.
