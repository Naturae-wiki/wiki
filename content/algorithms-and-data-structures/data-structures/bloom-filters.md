---
id: algorithms-and-data-structures/data-structures/bloom-filters
title: Bloom filters
summary: A compact set that may give false positives but no false negatives, and how to choose its size.
prerequisites: [algorithms-and-data-structures/data-structures/hash-tables]
tags: [data-structures, hashing, probabilistic-data-structures]
aliases: [filtro di Bloom, filtri di Bloom]
references:
  - title: "Bloom filter"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bloom_filter
    license: CC-BY-SA-4.0
    note: Checked 9.6 bits per key at 1%, 4.8 more per factor of 10, the 44% overhead, counting filters and the independence caveat.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program is about to look up a key in a large file on disk, and the key is often not there. It would help to have a small note in memory that says "certainly absent" for most of the missing keys, so that the slow lookup is skipped. The note may sometimes be wrong in one direction, saying "perhaps present" about a key that is absent, because the only price is a wasted lookup. It must not be wrong in the other direction, since then a stored key would be overlooked. A Bloom filter is such a note. It does not store the keys, only a few marks per key in an array of bits, and about ten bits per key are enough to be wrong on about one absent key in a hundred, whatever the length of the keys.

## The structure and its two operations

A **Bloom filter** consists of an array of $m$ bits, all 0 at the start, and $k$ hash functions $h_1, \dots, h_k$, each mapping a key to a position from 0 to $m-1$.

*Insert $x$*: set the bits at positions $h_1(x), \dots, h_k(x)$ to 1. A bit that is already 1 stays 1.

*Query $x$*: look at the same $k$ positions. If at least one of them is 0, answer "absent". If all are 1, answer "possibly present".

Both take $k$ hash computations and at most $k$ accesses to the array, however many keys have been inserted.

**There are no false negatives.** If $x$ was inserted, its $k$ bits were set to 1 at that moment. No operation ever turns a 1 back into 0, and the hash functions give the same positions at every call. So a later query of $x$ finds only 1s. Conversely, a 0 at one of its positions proves that $x$ was never inserted.

**False positives are possible.** The bits of an absent key may all have been set by other keys. Unlike a [hash table](hash-tables.md), the filter does not keep the keys, so it cannot compare and notice the mistake.

## Worked example with 16 bits

Take $m = 16$, $k = 3$ and integer keys, with $h_a(x) = (a x \bmod 101) \bmod 16$ for $a = 7, 13, 29$. Insert 18, 42 and 77:

| key | $7x \bmod 101$ | $13x \bmod 101$ | $29x \bmod 101$ | positions |
|---|---|---|---|---|
| 18 | 25 | 32 | 17 | 9, 0, 1 |
| 42 | 92 | 41 | 6 | 12, 9, 6 |
| 77 | 34 | 92 | 11 | 2, 12, 11 |

Positions 9 and 12 are each set twice, so 7 bits are 1 rather than 9. Now query two keys that were not inserted. For 50 the positions are 15, 12 and 4. Bit 12 is 1, but bit 15 is 0, so the answer is "absent", which is right. For 16 the positions are 11, 6 and 12. All three are 1, and the filter answers "possibly present": a false positive, caused by 77 and 42 together.

![The filter after inserting 18, 42 and 77, with the position number under each bit. The query for 16 meets three bits set by other keys and gives a false positive; the query for 50 meets two bits equal to 0, so 50 is certainly absent.](../../../figures/algorithms-and-data-structures/data-structures/bloom-filter-bits.svg)

## The false positive rate

Assume that the hash functions behave like independent, uniformly random choices of a position. Insert $n$ different keys. A given bit is missed by one hash value with probability $1 - 1/m$, and by all $kn$ of them with probability

$$
\left(1 - \frac1m\right)^{kn} \approx e^{-kn/m} .
$$

The approximation uses $\ln(1 - 1/m) \approx -1/m$, which is good when $m$ is large. So the expected fraction of 1s is about $1 - e^{-kn/m}$. An absent key is a false positive if its $k$ positions, chosen independently, all hit a 1:

$$
f \approx \left(1 - e^{-kn/m}\right)^k .
$$

This formula is an approximation for a second reason. The true rate is the mean of $Y^k$, where $Y$ is the random fraction of 1s, and we have replaced it by the $k$-th power of the mean of $Y$. Since $y \mapsto y^k$ is convex, the true mean is at least as large. For the tiny filter above ($m = 16$, $k = n = 3$) the formula gives 0.080 and the exact calculation 0.091. For $m = 1000$, $n = 100$, $k = 7$ the values are 0.00819 and 0.00827, and the gap shrinks further as $m$ grows with $m/n$ and $k$ fixed.

As a check, $n = 0$ gives $f = 0$: an empty filter answers "absent" to everything. If $n \to \infty$ with $m$ fixed, $f \to 1$, since a filter full of 1s answers "possibly present" to everything.

## Choosing the size

For given $m$ and $n$, more hash functions mean more bits to test but also a fuller array. To balance the two effects, put $p = e^{-kn/m}$, the expected fraction of 0s. Then $k = -\frac mn \ln p$ and

$$
\ln f = k \ln(1-p) = -\frac mn\, \ln p\,\ln(1-p) .
$$

So $f$ is smallest where $g(p) = \ln p \ln(1-p)$ is largest on $0 < p < 1$. The function is symmetric under $p \leftrightarrow 1-p$, and its derivative is

$$
g'(p) = \frac{\ln(1-p)}{p} - \frac{\ln p}{1-p} = \frac{-u(p)}{p(1-p)}, \qquad u(p) = p\ln p - (1-p)\ln(1-p) .
$$

On $0 < p < \frac12$ we have $u''(p) = \frac1p - \frac1{1-p} > 0$, so $u$ is strictly convex there; it tends to 0 at $p \to 0$ and equals 0 at $p = \frac12$, hence it is negative in between. Therefore $g$ increases up to $p = \frac12$ and, by symmetry, decreases afterwards. The best filter is half full, which means

$$
k = \frac mn \ln 2, \qquad f = 2^{-k}, \qquad \frac mn = \frac{\log_2 (1/f)}{\ln 2} \approx 1.44 \log_2\frac1f .
$$

In practice $k$ is rounded to an integer. For a target of $f = 0.01$ one needs $m/n = 6.64/0.693 \approx 9.59$ bits per key and $k = 6.64$, so 7 hash functions, with which the rate is still 0.0100. A million keys then take about 1.2 megabytes, whether they are short numbers or long web addresses. Each further factor of 10 in $f$ costs another 4.8 bits per key.

![False positive rate given by the formula, against the number of hash functions, for 6, 10 and 14 bits per key. Each curve falls, reaches its lowest point (dot) near 0.69 times the bits per key, and rises again because the array fills up.](../../../figures/algorithms-and-data-structures/data-structures/bloom-filter-rate.svg)

## An implementation and a test

The $k$ positions can be cut from one long hash value. Here 28 bytes of BLAKE2 give seven numbers of 32 bits. A whole byte per bit is used for simplicity.

```python
from hashlib import blake2b

class BloomFilter:
    def __init__(self, m, k):
        self.m, self.k, self.bits = m, k, bytearray(m)

    def positions(self, key):
        h = blake2b(key.encode(), digest_size=4 * self.k).digest()
        return [int.from_bytes(h[4*i:4*i + 4], "big") % self.m for i in range(self.k)]

    def add(self, key):
        for p in self.positions(key):
            self.bits[p] = 1

    def __contains__(self, key):
        return all(self.bits[p] for p in self.positions(key))

s = BloomFilter(10_000, 7)
for i in range(1000):
    s.add(f"user{i}")
print(sum(f"user{i}" in s for i in range(1000)))
print(sum(f"guest{i}" in s for i in range(100_000)))
```

```output
1000
807
```

All inserted keys are found. With 10 bits per key and $k = 7$ the formula predicts $f = 0.0082$, that is about 820 false positives among the 100,000 absent keys, close to the count.

## Common mistakes

**Deleting by clearing bits.** Clearing the bits of 42 in the example would clear 9 and 12, which 18 and 77 also need, and both would become false negatives. A *counting* filter replaces each bit by a small counter, increased on insertion and decreased on deletion. With 3 or 4 bits per counter it takes 3 to 4 times the space, and deleting a key that was never inserted damages it.

**Inserting more than planned.** The filter designed for 1% has a rate of about 16% when it holds twice the planned number of keys. An ordinary Bloom filter cannot be enlarged without going back to the keys, since the old positions depend on $m$.

**Reading $f$ as the chance that a "yes" is wrong.** $f$ is the probability of a "yes" given that the key is absent. If 1000 stored keys and 99,000 absent ones are queried at $f = 0.01$, about 990 of roughly 1990 positive answers are false. The meaning of a positive answer depends on how often absent keys are asked for.

**Trusting it against an adversary.** The analysis assumes random positions. Someone who knows the hash functions can search for keys that are false positives; a secret key in the hash function makes this harder.

## Where it fits

A Bloom filter is worth having when an exact answer exists elsewhere but is expensive, on a disk or across a network, and when many queries are for absent keys. If the stored set fits comfortably in memory, a hash table answers exactly and can also hold values. The filter is not the smallest possible structure of its kind: any method with rate $f$ on a large universe of keys needs about $\log_2(1/f)$ bits per key, so the Bloom filter spends about 44% more than this limit, in exchange for its simplicity.
