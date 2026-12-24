---
id: information-theory/channel-coding/low-density-parity-check-codes
title: Low-density parity-check codes
summary: Linear codes with a sparse parity-check matrix, decoded by passing messages on a graph, with performance close to capacity.
prerequisites: [information-theory/channel-coding/linear-codes-and-hamming-codes, information-theory/channel-coding/channel-capacity]
tags: [information-theory, error-correction, coding]
aliases: [codici LDPC, codici a controllo di parità a bassa densità, Gallager codes]
references:
  - title: "Low-density parity-check code"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Low-density_parity-check_code
    license: CC-BY-SA-4.0
    note: Checked the definition, Gallager's 1960 thesis, iterative decoding of erasures, the threshold behaviour, error floors and the standards that use the codes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The proof that reliable communication is possible at any rate below [capacity](channel-capacity.md) uses long random codes, and for a random code no efficient decoder is known. Low-density parity-check codes, or LDPC codes, change the question. Instead of looking for a code with the best possible distance and then for a way to decode it, they start from a decoder that is cheap and choose the code so that this decoder works well. The decoder treats each parity check as a tiny puzzle involving a few bits, solves the puzzles separately, and lets them exchange what they have learnt. This is affordable because every check looks at few bits and every bit takes part in few checks.

## A sparse matrix and its graph

An LDPC code is a [linear code](linear-codes-and-hamming-codes.md) given by a parity-check matrix $H$ in which nearly all entries are zero. As always, a word $x$ belongs to the code when $Hx^{\mathsf T} = 0$, with sums modulo 2. "Sparse" is a statement about a family of codes: as the length $n$ grows, the number of ones in each row and column stays bounded, so the total number of ones grows like $n$ and not like $n^2$.

The code is **regular** of type $(c, d)$ if every column has $c$ ones and every row has $d$. With $m$ rows, counting the ones by columns and by rows gives $nc = md$, so $m/n = c/d$ and the rate satisfies

$$
R = \frac{n - \operatorname{rank} H}{n} \ge 1 - \frac{c}{d}
$$

with equality when the rows are independent. The matrix is drawn as a **Tanner graph**: one circle for each bit, one square for each check, and an edge wherever $H$ has a one.

The example on this page has 10 bits and 5 checks of type $(2, 4)$, so that all the work fits on paper:

| check | bits that must have an even sum |
|---|---|
| A | 1, 2, 3, 4 |
| B | 1, 5, 6, 7 |
| C | 2, 5, 8, 9 |
| D | 3, 6, 8, 10 |
| E | 4, 7, 9, 10 |

Every bit appears in exactly two checks, so the five rows add up to zero and one of them is redundant. The rank is 4, and the rate is $6/10$ rather than $1 - 2/4 = 0.5$. Real codes have hundreds or thousands of bits and usually many columns with three or more ones.

## Decoding erasures one check at a time

Take first the binary erasure channel, where a bit either arrives correctly or is lost, and the receiver knows which bits are lost. If a check contains exactly one lost bit, that bit equals the sum of the others. Filling it in may leave another check with a single unknown, and so on. This is the **peeling decoder**.

Suppose the codeword $1100100111$ is sent and bits 1, 2, 6 and 10 are lost.

- **Round 1.** Check C misses only bit 2, so $x_2 = x_5 + x_8 + x_9 = 1 + 1 + 1 = 1$. Check E misses only bit 10, so $x_{10} = x_4 + x_7 + x_9 = 0 + 0 + 1 = 1$. Checks A, B and D miss two bits each and have to wait.
- **Round 2.** Check A now misses only bit 1, so $x_1 = x_2 + x_3 + x_4 = 1 + 0 + 0 = 1$. Check D gives $x_6 = x_3 + x_8 + x_{10} = 0 + 1 + 1 = 0$.

All ten bits are known, and check B, which was not used, confirms them: $1 + 1 + 0 + 0 = 0$.

![Tanner graph of the example with bits as circles and checks as squares: the two bits marked round 1 are recovered by checks C and E, which had one unknown each, and the two bits marked round 2 by checks A and D afterwards.](../../../figures/information-theory/channel-coding/tanner-graph-peeling.svg)

Each edge of the graph is used at most a constant number of times, so with a queue of the checks that have one unknown left the time is proportional to the number of edges, which is proportional to $n$. Solving a general linear system by elimination would take time that grows like $n^3$.

## Where the decoder gets stuck

If bits 1, 2 and 5 are lost, checks A, B and C each miss two of them, and D and E miss none. No check can start. Such a set, in which every neighbouring check touches the set at least twice, is called a **stopping set**. The peeling decoder fails exactly when the lost bits contain a non-empty stopping set: the bits still unknown when it halts form one, and conversely the first bit of a stopping set to be recovered would need a check with no other unknown, which does not exist.

Here no decoder could do better, because $1100100000$ is itself a codeword and adding it to the message changes only the lost bits. In general, however, a stopping set need not contain a codeword, and then the peeling decoder fails where elimination would succeed. That is the price of speed. Short cycles in the graph are a common origin of small stopping sets, so constructions avoid them, above all cycles of length 4, which appear when two checks share two bits.

## The threshold

How many losses can a long code survive? Take a regular $(3, 6)$ code of rate $1/2$, a random graph and a very large $n$. Let $e$ be the probability that the channel loses a bit, and let $q$ be the probability that the message from a bit to a check is still "unknown". A check can tell a bit its value if the other five bits are known, which has probability $(1-q)^5$. A bit remains unknown to one of its checks if the channel lost it and its other two checks both failed. So one round changes $q$ into

$$
q' = e\,\bigl(1 - (1 - q)^5\bigr)^2, \qquad q_0 = e
$$

The product of probabilities requires independent messages, which holds for a fixed number of rounds as $n \to \infty$, because the neighbourhood of a bit in a random sparse graph is then a tree with probability tending to 1. The recursion is called **density evolution**. Iterating it shows a sharp change:

```python
def remaining(e, rounds=20000):
    q = e
    for _ in range(rounds):
        q = e * (1 - (1 - q)**5)**2
    return q

for e in (0.40, 0.42, 0.44, 0.48):
    print(e, round(remaining(e), 4))

low, high = 0.3, 0.5
for _ in range(20):
    mid = (low + high) / 2
    if remaining(mid) < 1e-9: low = mid
    else: high = mid
print("threshold", round(low, 3))
```

```output
0.4 0.0
0.42 0.0
0.44 0.3265
0.48 0.4181
threshold 0.429
```

Below about $0.429$ the unknown fraction goes to zero; above it, the process stalls at a positive value. A rate of $1/2$ allows at most $e = 0.5$ on this channel, whose capacity is $1 - e$. The simple regular code therefore loses some of the possible range. **Irregular** codes, in which some bits have many more checks than others, can come arbitrarily close to capacity on the erasure channel, a result quoted here without proof: the well-protected bits are settled first and then help the rest.

## Bits that are flipped or noisy

When bits may be wrong, messages carry degrees of belief. Let $p_i$ be the probability that bit $i$ is 1, according to what is known outside a given check. For independent bits, the difference between the probability that their sum is even and that it is odd is $\prod_i (1 - 2p_i)$: this is true for one bit, and adding a further bit with probability $p$ keeps the parity with weight $1-p$ and swaps it with weight $p$, which multiplies the difference by $1 - 2p$. So a check tells a bit that it is 1 with probability

$$
\frac{1 - \prod_i (1 - 2p_i)}{2}
$$

where the product runs over the other bits of the check. With three others, each having $p_i = 0.1$, the result is $(1 - 0.8^3)/2 = 0.244$: the check knows less than any of its members, as it should. Each bit then multiplies the odds received from the channel and from its other checks, and sends the result back. This is **belief propagation**, or the sum-product algorithm. It repeats until $Hx^{\mathsf T} = 0$ for the most likely bits or a limit on the rounds is reached. On a graph that is a tree the probabilities would be exact; with cycles they are approximations, since a bit eventually hears an echo of its own opinion.

## Common mistakes

**Judging the code by its minimum distance.** The distance of the example is 3, and long LDPC codes often have less distance than the best known codes. Their strength is the typical error pattern at rates near capacity, handled by a fast decoder.

**Sending a message back to its source.** The message to a check must leave out what that check said. Otherwise it is counted twice and beliefs grow without evidence.

**Assuming a sparse generator matrix.** $H$ is sparse, but a generator matrix derived from it is generally dense. Practical codes give $H$ extra structure to keep encoding cheap.

**Trusting the curve below the measured range.** The error rate falls steeply near the threshold, but at low noise it may flatten into an **error floor**, caused by small troublesome sets of bits. Some systems add a second, outer code to remove what remains.

## Connections

Robert Gallager introduced the codes in his thesis of 1960. Today they are found in standards for satellite television, Wi-Fi and the data channels of 5G. [Reed-Solomon codes](reed-solomon-codes.md) take the opposite approach, with an algebraic guarantee on the number of errors corrected, and [Hamming codes](linear-codes-and-hamming-codes.md) are the small case in which one syndrome points straight at the error.
