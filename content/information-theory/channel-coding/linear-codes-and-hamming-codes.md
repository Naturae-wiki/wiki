---
id: information-theory/channel-coding/linear-codes-and-hamming-codes
title: Linear codes and Hamming codes
summary: Codes that are vector spaces over the bits, with parity checks and syndromes that locate a single error.
prerequisites: [information-theory/channel-coding/hamming-distance-and-error-correction, discrete-mathematics/number-theory/modular-arithmetic, algebra/linear-algebra/vector-spaces]
tags: [channel-coding, error-correction, linear-algebra]
aliases: [codici lineari, codici di Hamming, parity-check matrix]
references:
  - title: "Hamming code"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hamming_code
    license: CC-BY-SA-4.0
    note: Checked the parameters, parity bits at powers of two, the syndrome as error position, perfection, the extended code and the 72-bit words of memory.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A code with a large [minimum distance](hamming-distance-and-error-correction.md) can repair errors, but a code given as a bare list of words is hard to use: with 64 message bits the list would have $2^{64}$ entries, and decoding by comparing with each would never finish. Structure is needed. The most fruitful one is also the simplest. Require that the sum of two codewords, bit by bit modulo 2, is again a codeword. The code is then a vector space, a few basis vectors describe all of it, and membership is tested by a few parity checks. In a Hamming code the checks that fail do more than report an error: read as a binary number, they give its position.

## The field of two elements

[Arithmetic modulo 2](../../discrete-mathematics/number-theory/modular-arithmetic.md) has two numbers, $0$ and $1$, with $1 + 1 = 0$. Addition is the exclusive or, and since $1\cdot1 = 1$, the one non-zero element has an inverse. So the two numbers form a field, written $\mathbb F_2$, and the strings of $n$ bits form a [vector space](../../algebra/linear-algebra/vector-spaces.md) $\mathbb F_2^n$ over it. The notions of subspace, basis and dimension carry over. Every vector is its own opposite, $x + x = 0$, so adding and subtracting are the same operation.

A **linear code** of length $n$ and dimension $k$, an $[n, k]$ code, is a $k$-dimensional subspace $C$ of $\mathbb F_2^n$. If $g_1, \dots, g_k$ is a basis, each codeword is $m_1g_1 + \dots + m_kg_k$ for exactly one choice of message bits $m_i$. There are therefore $2^k$ codewords, and $k$ vectors of $n$ bits are enough to encode. The matrix with rows $g_i$ is the **generator matrix**.

## Distance equals smallest weight

The **weight** of a word is its number of ones. In a linear code with $k \ge 1$, the minimum distance equals the smallest weight of a non-zero codeword.

*Proof.* The distance between $x$ and $y$ is the number of ones in $x + y$, that is, its weight. If $x \ne y$ are codewords, $x + y$ is a non-zero codeword, so every distance is the weight of some non-zero codeword. Conversely, the weight of a non-zero codeword $c$ is its distance from $0$, which belongs to every subspace. The two sets of numbers coincide, and so do their minima. $\blacksquare$

Instead of comparing all pairs, one looks at $2^k - 1$ words.

## Parity checks and the syndrome

A subspace can also be described by equations. A **parity-check matrix** $H$ of an $[n,k]$ code has $n - k$ independent rows, and

$$
x \in C \iff Hx^{\mathsf T} = 0
$$

Each row is a check: the bits it selects must contain an even number of ones. Suppose $c$ is sent and $y = c + e$ arrives, where the error word $e$ has ones at the flipped positions. The receiver computes the **syndrome**

$$
s = Hy^{\mathsf T} = Hc^{\mathsf T} + He^{\mathsf T} = He^{\mathsf T}
$$

The message has cancelled out, and the syndrome depends on the error alone. If one bit is flipped, at position $i$, the syndrome is the $i$-th column of $H$. If several are flipped, it is the sum of their columns.

This gives a rule for reading the minimum distance from $H$. A codeword of weight $w$ is a set of $w$ columns that add up to zero. So $d \ge 3$ exactly when no single column is zero and no two columns add up to zero, which means that **the columns are non-zero and all different**. In that case the $n$ possible single errors have $n$ different non-zero syndromes, and each can be recognised.

## Hamming codes

With $r$ checks a column has $r$ bits, and there are $2^r - 1$ non-zero columns. The **Hamming code** uses all of them, once each. For $r \ge 2$ its parameters are

$$
n = 2^r - 1, \qquad k = 2^r - 1 - r, \qquad d = 3
$$

The rows of $H$ are independent, because the columns include all $r$ unit vectors, so $k = n - r$. The distance is not more than 3, because the columns that represent 1, 2 and 3 add up to zero.

The order of the columns is free. The best trick is to let column $i$ be the number $i$ written in binary. Then the syndrome of a single error *is* its position. For $r = 3$:

$$
H = \begin{pmatrix} 0&0&0&1&1&1&1\\ 0&1&1&0&0&1&1\\ 1&0&1&0&1&0&1 \end{pmatrix}
$$

Read upwards, the checks have the names 1, 2 and 4. Check 1 covers the positions whose binary form has a one in the last place: $1, 3, 5, 7$. Check 2 covers $2, 3, 6, 7$ and check 4 covers $4, 5, 6, 7$. Positions 1, 2 and 4 each belong to just one check, so it is convenient to make them the parity bits and to put the message in positions 3, 5, 6 and 7. Each parity bit can then be computed independently of the others.

## Worked example

Send the message $1011$ with the $[7,4]$ code. Positions 3, 5, 6, 7 get $1, 0, 1, 1$. The parity bits make each check even:

- position 1: $1 + 0 + 1 = 0$, from positions 3, 5 and 7;
- position 2: $1 + 1 + 1 = 1$, from positions 3, 6 and 7;
- position 4: $0 + 1 + 1 = 0$, from positions 5, 6 and 7.

The codeword is $0110011$. Let position 6 be flipped on the way, so that $0110001$ arrives. Check 4 sees $0,0,0,1$, an odd number of ones, and fails. Check 2 sees $1,1,0,1$ and fails. Check 1 sees $0,1,0,1$ and holds. The syndrome is $110$, which is 6 in binary. The receiver flips bit 6 back and reads the message from positions 3, 5, 6, 7.

![The word of the example as sent and as received, with the bits that each check examines on its own line. Checks 4 and 2 contain the flipped bit and fail, check 1 does not contain it and holds, and the sum of the failed names is the position of the error.](../../../figures/information-theory/channel-coding/hamming-seven-checks.svg)

In a program the matrix disappears. Multiplying $H$ by a word adds up the binary forms of the positions that hold a one, so the syndrome is the exclusive or of those positions.

```python
from itertools import product

def syndrome(word):                    # word is a list, position 1 first
    s = 0
    for position, bit in enumerate(word, 1):
        if bit:
            s ^= position
    return s

def encode(m):
    word = [0, 0, m[0], 0, m[1], m[2], m[3]]
    s = syndrome(word)
    word[0], word[1], word[3] = s & 1, s >> 1 & 1, s >> 2 & 1
    return word

def correct(word):
    word, s = word[:], syndrome(word)
    if s:
        word[s - 1] ^= 1
    return word

print(encode([1, 0, 1, 1]), syndrome([0, 1, 1, 0, 0, 0, 1]))

code = [encode(m) for m in product([0, 1], repeat=4)]
repaired = 0
for c in code:
    for i in range(7):
        y = c[:]
        y[i] ^= 1
        repaired += correct(y) == c
print(repaired, "of", 7 * len(code), "single errors repaired")
print(sorted(sum(c) for c in code))
```

```output
[0, 1, 1, 0, 0, 1, 1] 6
112 of 112 single errors repaired
[0, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 7]
```

The last line confirms that the smallest non-zero weight, and hence the minimum distance, is 3.

If each bit is flipped independently with probability $0.01$, four unprotected bits are damaged with probability $1 - 0.99^4 = 0.0394$. The coded block fails if two or more of its seven bits are flipped, with probability $1 - 0.99^7 - 7\cdot0.01\cdot0.99^6 = 0.0020$, about 19 times less often.

## No room wasted

Around each codeword there are $n$ words at distance 1. Together with the codeword itself they make $1 + n = 2^r$ words, and the $2^k$ such balls contain $2^k\cdot2^r = 2^n$ words. The balls do not overlap, since $d = 3$, so they fill the space exactly. Hamming codes meet the Hamming bound with equality and are **perfect** codes.

The proportion of message bits is $k/n = 1 - r/(2^r-1)$: $\tfrac13$ for $r = 2$, which is the triple repetition code, then $\tfrac47$, $\tfrac{11}{15}$ and $\tfrac{26}{31}$. It tends to 1. Longer is not simply better, however: one error is corrected per block whatever its length, and a longer block is more likely to suffer two.

## One more bit: detecting double errors

Because the code is perfect, every non-zero syndrome names a position. Two errors produce the sum of two different columns, which is a third column, and the receiver flips an innocent bit, making three wrong bits out of two. Adding one parity bit over the whole word cures this. Codewords of weight 3 become weight 4, and the distance becomes 4. If the total parity is odd, assume one error and correct it, where a zero syndrome points to the added bit itself. If the total parity is even but the syndrome is not zero, two errors occurred: report them and change nothing. This scheme corrects single errors and detects double ones. With $r = 7$ checks, 64 data bits need $7 + 1 = 8$ extra bits, since $2^7 - 1 - 7 = 120 \ge 64$ while $2^6 - 1 - 6 = 57$ is too few. The unused message positions are fixed at zero and not stored. Memory with error correction is commonly organised in this way, as words of 72 bits.

## Common mistakes

**Taking a zero syndrome as proof that nothing happened.** It means only that the received word is in the code. An error word that is itself a codeword, such as three flips at positions 1, 2 and 3, goes unnoticed.

**Doing arithmetic in the integers.** A check with four ones holds. All sums are modulo 2.

**Expecting the position from any $H$.** The syndrome is always the column of the flipped bit, but it reads as the position only if the columns are numbered in this way.

## Connections

Linear codes make encoding cheap in general, but decoding by syndrome becomes hard when many errors must be corrected, because the table of syndromes grows exponentially with $n-k$. More structure helps again. A [cyclic redundancy check](cyclic-redundancy-check.md) is a linear code in which words are polynomials and the checks are a division, and [Reed-Solomon codes](reed-solomon-codes.md) replace bits by elements of a larger field to correct several symbols at once.
