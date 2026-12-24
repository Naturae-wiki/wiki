---
id: information-theory/channel-coding/hamming-distance-and-error-correction
title: Hamming distance and error correction
summary: How the distance between codewords sets the number of errors a code can detect and correct.
prerequisites: [discrete-mathematics/logic-and-proof/propositional-logic, discrete-mathematics/combinatorics/permutations-and-combinations]
tags: [channel-coding, error-correction, combinatorics]
aliases: [distanza di Hamming, codici correttori di errori, minimum distance]
references:
  - title: "Hamming distance"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hamming_distance
    license: CC-BY-SA-4.0
    note: Checked the definition, the metric properties and the detection and correction limits in terms of minimum distance.
  - title: "Computer Networks: A Systems Approach, Error Detection"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/direct/error.rst
    license: CC-BY-4.0
    note: Checked the role of redundant bits and the choice between retransmission and error correction.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

If every string of bits were a valid message, a flipped bit would turn one valid message into another and nobody could notice. Error control works by declaring many strings invalid. The valid ones, the codewords, are spread out so that a few errors cannot lead from one to another. A damaged word then falls in the empty space between codewords, which reveals the damage, and if it is still closer to the original than to any other codeword, the damage can also be undone. All this depends on one number: how far apart the codewords are.

## Definition

The **Hamming distance** $d(x,y)$ between two strings of the same length is the number of positions in which they differ. For example, $d(10110, 11011) = 3$: the strings differ in positions 2, 3 and 5. For bit strings, it is the number of ones in the bitwise exclusive or, since $a \oplus b$ is true exactly when $a$ and $b$ differ: $10110 \oplus 11011 = 01101$.

It behaves like a distance. It is zero only for equal strings and it is symmetric. It also satisfies the **triangle inequality** $d(x,z) \le d(x,y) + d(y,z)$: at a position where $x$ and $z$ differ, $y$ cannot agree with both, so that position is counted at least once on the right.

A **code** of length $n$ is a set of at least two strings of length $n$, the codewords. Its **minimum distance** $d$ is the smallest distance between two different codewords. A pattern of $t$ errors changes $t$ symbols, so the received word is at distance $t$ from the one sent.

## How many errors can be handled

**Detection.** A receiver that checks whether the word is in the code detects every pattern of up to $s$ errors exactly when $d \ge s + 1$. If $d \ge s+1$, then changing between $1$ and $s$ symbols of a codeword cannot produce another codeword. If $d \le s$, two codewords at distance $d$ exist, and the $d$ errors that turn one into the other go unnoticed.

**Correction.** The natural decoder outputs the codeword nearest to the received word. It corrects every pattern of up to $t$ errors exactly when $d \ge 2t+1$.

*Proof.* Suppose $d \ge 2t+1$, the codeword $c$ was sent and $y$ was received, with $d(c,y) \le t$. For any other codeword $c'$ the triangle inequality gives $d(c',y) \ge d(c,c') - d(c,y) \ge 2t + 1 - t = t+1$, so $c$ is strictly the nearest. Conversely, let $d \le 2t$ and take codewords $c, c'$ at distance $d$. Starting from $c$, change $\lceil d/2\rceil \le t$ of the positions where they differ to the symbols of $c'$. The result is at distance $\lfloor d/2\rfloor \le t$ from $c'$ and could have come from either with at most $t$ errors, so no decoder is right in both cases. $\blacksquare$

A code of minimum distance $d$ therefore detects up to $d-1$ errors, or corrects up to $\lfloor (d-1)/2\rfloor$.

| minimum distance | detects up to | or corrects up to |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1 | 0 |
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 4 | 2 |

## The picture for three bits

Strings of three bits are the corners of a cube, and the distance is the number of edges on a shortest path. The even parity code $\{000, 011, 101, 110\}$ occupies every other corner, so $d = 2$: one error always leads to an unused corner, but each unused corner is next to three codewords and there is no way to choose. The repetition code $\{000,111\}$ has $d = 3$. Each codeword together with its three neighbours forms a ball of radius 1, and the two balls do not overlap: the nearest-codeword rule is here a majority vote.

![The eight strings of three bits as corners of a cube, with codewords drawn as double circles. Left: with even parity every neighbour of a codeword is outside the code, so one error is detected but not located. Right: with repetition the thick edges join each codeword to its ball of radius 1, so one error is corrected.](../../../figures/information-theory/channel-coding/hamming-cubes.svg)

## Worked example: four messages in five bits

Two message bits have four values. Encode them as

$$
00 \to 00000, \qquad 01 \to 01101, \qquad 10 \to 10110, \qquad 11 \to 11011
$$

The six distances are $3, 3, 4$ from $00000$ to the others, then $d(01101,10110) = 4$, $d(01101,11011) = 3$ and $d(10110,11011) = 3$. So $d = 3$ and any single error is corrected. Suppose $01111$ arrives. Its distances from the four codewords are $4, 1, 3, 2$, so the decoder answers $01101$, message $01$.

Two errors break the promise in different ways. If $00000$ is sent and $11000$ arrives, the distances are $2, 3, 3, 2$: a tie, so the receiver knows that something is wrong but cannot repair it. If $01100$ arrives instead, it is at distance $1$ from $01101$, and the decoder confidently returns the wrong message.

```python
def distance(x, y):
    return sum(a != b for a, b in zip(x, y))

code = ["00000", "01101", "10110", "11011"]

def nearest(word):
    best = min(distance(word, c) for c in code)
    return best, [c for c in code if distance(word, c) == best]

for word in ["01111", "11000", "01100"]:
    print(word, *nearest(word))
```

```output
01111 1 ['01101']
11000 2 ['00000', '11011']
01100 1 ['01101']
```

On a line that flips each bit independently with probability $0.01$, the message is certainly recovered if at most one of the five bits is flipped. More flips occur with probability $1 - 0.99^5 - 5\cdot0.01\cdot0.99^4 \approx 0.00098$. Two unprotected bits would be damaged with probability $1 - 0.99^2 = 0.0199$, twenty times as often. The price is sending five bits instead of two.

## Why the nearest codeword

If each bit is flipped independently with probability $p$, a particular word at distance $k$ from the transmitted one is received with probability $p^k(1-p)^{n-k}$. For $0 < p < \tfrac12$ this decreases with $k$, because each extra error multiplies it by $p/(1-p) < 1$. The nearest codeword is therefore the one most likely to have produced what arrived. If codewords are sent equally often, choosing it minimises the probability of error. The conclusion depends on the assumptions: for $p > \tfrac12$ the *farthest* codeword would be the best choice, and for errors that come in bursts the count of flips is not the right measure of likelihood.

## How many codewords can fit

The balls of radius $t$ around the codewords of a $t$-error-correcting code must not overlap. A ball in the space of $n$-bit strings contains $\sum_{i=0}^{t}\binom ni$ strings, since there are $\binom ni$ ways to choose the $i$ flipped positions. The balls of $M$ codewords fit into $2^n$ strings only if

$$
M\sum_{i=0}^{t}\binom ni \le 2^n
$$

This is the **Hamming bound**. For $n = 5$ and $t = 1$ it gives $M \le 32/6$, so at most $5$ codewords. The code above has $4$, whose balls cover $4\cdot 6 = 24$ of the $32$ strings; the other $8$, among them $11000$, are at distance $2$ from two codewords. For $n = 3$, $t = 1$ it gives $M \le 8/4 = 2$, reached by the repetition code: such codes, whose balls fill the space, are called perfect. The bound is a necessary condition only, and satisfying it does not guarantee that a code exists.

## Common mistakes

- **Claiming full detection and full correction together.** A code with $d = 3$ detects two errors or corrects one. A receiver that corrects one error will miscorrect some double errors. Doing both, correcting up to $t$ and still detecting up to $s \ge t$, needs $d \ge t + s + 1$, so $d = 4$ corrects one and detects two.
- **Judging by the average distance.** The guarantee is set by the closest pair of codewords.
- **Thinking that larger patterns are always missed.** Beyond $d-1$ errors detection is not guaranteed, but many patterns are still caught: an undetected one has to land exactly on another codeword.
- **Counting erasures as errors.** If the positions of the lost symbols are known, $d-1$ of them can be filled in, because two codewords that agree on all the other positions would be at distance at most $d-1$.

## Connections

Counting balls uses the binomial coefficients of [permutations and combinations](../../discrete-mathematics/combinatorics/permutations-and-combinations.md), and the exclusive or comes from [propositional logic](../../discrete-mathematics/logic-and-proof/propositional-logic.md). [Channel capacity](channel-capacity.md) uses a closely related decoder on long random codes and tells how much redundancy is unavoidable. Searching through all codewords becomes hopeless for long codes; linear codes, starting with Hamming codes, replace the search by a little algebra.
