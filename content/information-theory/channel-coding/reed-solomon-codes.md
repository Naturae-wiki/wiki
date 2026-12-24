---
id: information-theory/channel-coding/reed-solomon-codes
title: Reed-Solomon codes
summary: Codes made of polynomial values over a finite field, which correct bursts of errors on discs and in QR codes.
prerequisites: [information-theory/channel-coding/hamming-distance-and-error-correction, discrete-mathematics/number-theory/finite-fields]
tags: [channel-coding, error-correction, finite-fields]
aliases: [codici di Reed-Solomon, codici RS]
references:
  - title: "Reed-Solomon error correction"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Reed%E2%80%93Solomon_error_correction
    license: CC-BY-SA-4.0
    note: Checked the definition by evaluation, the distance n - k + 1, the bound for errors and erasures, the (255, 223) code, the CD and QR codes and the decoders.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two points determine a line. If you want to send a line to someone and fear that some of the data will be damaged, send six of its points instead of two. If two of them arrive wrong, the other four still lie on one line, and no other line passes through as many of the six points. The receiver finds the line that explains most of the data and recovers everything. Reed-Solomon codes are this idea with polynomials of any chosen degree in place of lines, and with a finite field in place of the real numbers, so that each value fits in a fixed number of bits.

## Definition

Let $\mathbb F_q$ be a [finite field](../../discrete-mathematics/number-theory/finite-fields.md) with $q$ elements, and choose $n \le q$ different elements $x_1, \dots, x_n$ of it, the evaluation points. A message is a list of $k \le n$ field elements $m_0, \dots, m_{k-1}$, read as the coefficients of

$$
f(x) = m_0 + m_1x + \dots + m_{k-1}x^{k-1}
$$

The codeword is the list of values $\left(f(x_1), \dots, f(x_n)\right)$. This is the **Reed-Solomon code** of length $n$ and dimension $k$, introduced by Irving Reed and Gustave Solomon in 1960. Lengths and distances are counted in **symbols**, elements of the field, not in bits.

In most applications $q = 256$, so a symbol is a byte. The examples here use the integers modulo 7, where the arithmetic can be done by hand.

## Why the distance is large

**A non-zero polynomial of degree at most $k-1$ over a field has at most $k-1$ roots.** Each root $r$ allows a factor $x - r$ to be divided out, which lowers the degree by one, and the other roots remain roots of the quotient, because in a field a product is zero only if one of its factors is.

Let $f$ and $g$ be different messages. Their codewords agree at $x_i$ exactly when $f - g$ is zero there, which happens at most $k-1$ times. So they differ in at least $n - k + 1$ places. The value is attained by $f = 0$ and $g = (x-x_1)\cdots(x-x_{k-1})$, so the minimum distance is

$$
d = n - k + 1
$$

No code can do better. Take any code with $q^k$ codewords of length $n$ and distance $d$, and delete the first $d-1$ symbols of every codeword. Two codewords differ in at least $d$ places, so what remains is still different. Hence there are at most $q^{n-d+1}$ codewords, which gives $k \le n - d + 1$. This is the **Singleton bound**, and Reed-Solomon codes meet it with equality.

By the general rule for [minimum distance](hamming-distance-and-error-correction.md), the code corrects any pattern of up to

$$
t = \left\lfloor \frac{n-k}{2} \right\rfloor
$$

wrong symbols. If a symbol is known to be lost, which is called an **erasure**, less is needed: a polynomial of degree below $k$ is fixed by any $k$ of its values, so up to $n-k$ erasures can be repaired. In general, $e$ errors and $s$ erasures are handled if $2e + s \le n - k$. Each error costs two check symbols, one to find where it is and one to find its value.

## Worked example

Take $q = 7$, $n = 6$, $k = 2$, with points $0, 1, \dots, 5$. Then $d = 5$ and $t = 2$. The message $(3, 2)$ is the polynomial $f(x) = 3 + 2x$, and its codeword, modulo 7, is

$$
(3,\ 5,\ 0,\ 2,\ 4,\ 6)
$$

Let the symbols at $x = 1$ and $x = 4$ be damaged, so that $(3, 1, 0, 2, 0, 6)$ arrives.

![The six symbols of the example as points over the integers modulo 7. Four of the received points lie on the line 3 + 2x, which wraps round from 6 to 0; the two squares are the damaged symbols and the open circles show what was sent.](../../../figures/information-theory/channel-coding/reed-solomon-line.svg)

*With erasures.* Suppose first that the receiver knows which symbols are bad. Any two of the others are enough. From $f(2) = 0$ and $f(5) = 6$ the slope is $6/(5-2) = 6/3 = 2$, and $f(0) = 0 - 2\cdot2 = -4 = 3$. The message is $(3,2)$.

*With errors.* If the positions are unknown, one could try all 49 lines and keep the one that passes through at least four points. There is only one, by the distance argument. With real parameters a search is hopeless, and algebra has to find the errors.

## Finding the errors by linear algebra

The following method is due to Berlekamp and Welch. Let $y_i$ be the received values, and let the errors be at most $t$ in number, where $k + 2t \le n$. Consider a polynomial $E$ of degree exactly $t$ with leading coefficient $1$ that is zero at every point where an error occurred. Then for every $i$

$$
E(x_i)\,y_i = E(x_i)\,f(x_i)
$$

because either $y_i = f(x_i)$ or both sides are zero. The product $Q = Ef$ has degree at most $k + t - 1$. Neither $E$ nor $f$ is known, but the equations

$$
Q(x_i) = y_i\,E(x_i), \qquad i = 1, \dots, n
$$

are **linear** in the coefficients of $Q$ ($k+t$ of them) and of $E$ ($t$ of them, apart from the leading one). That makes $k + 2t \le n$ unknowns in $n$ equations. A solution exists, since the true pair is one. And any solution will do: $Q - Ef$ has degree at most $k + t - 1$ and is zero wherever $y_i = f(x_i)$, which is at least $n - t \ge k + t$ points. It has more roots than its degree permits, so it is the zero polynomial. Thus $f = Q/E$.

In the example the damaged points are $1$ and $4$, so $E = (x-1)(x-4) = x^2 + 2x + 4$ modulo 7, and

$$
Q = (x^2 + 2x + 4)(2x + 3) = 2x^3 + 7x^2 + 14x + 12 = 2x^3 + 5
$$

At $x = 3$, for instance, $Q = 54 + 5 = 59 = 3$ and $yE = 2\cdot(9+6+4) = 38 = 3$. At the damaged point $x = 1$, $Q = 7 = 0$ and $E = 7 = 0$, whatever was received. The receiver obtains these coefficients by solving six equations in six unknowns, and the division returns $2x + 3$.

The program confirms the guarantee by brute force. For each of the 49 messages it damages every pair of symbols in every possible way, and decodes by choosing the codeword that agrees with most symbols.

```python
from itertools import combinations, product

q, n, k = 7, 6, 2

def encode(m):
    return [sum(c * x**j for j, c in enumerate(m)) % q for x in range(n)]

book = {m: encode(m) for m in product(range(q), repeat=k)}

def decode(y):
    return max(book, key=lambda m: sum(a == b for a, b in zip(book[m], y)))

print(encode((3, 2)), decode([3, 1, 0, 2, 0, 6]))

cases = right = 0
for m, c in book.items():
    for i, j in combinations(range(n), 2):
        for a, b in product(range(1, q), repeat=2):
            y = c[:]
            y[i], y[j] = (y[i] + a) % q, (y[j] + b) % q
            cases += 1
            right += decode(y) == m
print(right, "of", cases)
```

```output
[3, 5, 0, 2, 4, 6] (3, 2)
26460 of 26460
```

The total is $49 \cdot 15 \cdot 36$: messages, pairs of positions, and wrong values.

## Bytes and bursts

With $q = 256$ a common choice is $n = 255$ and $k = 223$: 32 check bytes for 223 message bytes, and up to 16 wrong bytes corrected wherever they are. A symbol counts as one error whether one or all eight of its bits are wrong. That makes the code suited to **bursts**, in which a scratch or a moment of interference damages many consecutive bits. A burst of $b$ bits touches at most $\lceil (b-1)/8\rceil + 1$ bytes. A burst of 121 bits touches at most 16 bytes, so the code always repairs it, if nothing else in the block is wrong. In return, 17 single wrong bits in 17 different bytes are too many, although they are far fewer than 121. For scattered errors of single bits other codes make better use of the redundancy.

**Interleaving** goes further. Write several codewords as the rows of a table and send the table column by column. A burst then hits neighbouring symbols that belong to different codewords, and each codeword suffers only a few errors. Compact discs combine both ideas: they use two shortened Reed-Solomon codes over bytes, with 28 bytes in 32 and 24 bytes in 28, and interleaving between them. The first corrects small errors and marks what it cannot repair, and the second treats the marked bytes as erasures, which cost half as much. QR codes use Reed-Solomon codes over bytes as well, which is why they can still be read when a corner of the data area is dirty.

## Common mistakes

**Counting errors in bits.** The guarantee is in symbols, for better (bursts) and for worse (scattered bits).

**Taking too many points.** With $q$ elements there are only $q$ different points, so $n \le q$ in this construction. Repeating a point would add a copy of a symbol and not a new condition.

**Expecting a warning beyond the limit.** With more than $t$ errors the decoder often finds no polynomial that fits and reports a failure, but it may also find a wrong one. In the example, three errors can put the received word at distance 2 from another codeword.

**Dividing as with ordinary integers.** $6/3$ happened to be $2$ in both worlds, but $1/3$ modulo 7 is $5$, because $3\cdot5 = 15 = 1$. For $q = 256$ the field is not the integers modulo 256, in which $2$ has no inverse, but the field built from polynomials over the bits.

## Connections

The code is linear over $\mathbb F_q$, in the same sense as the [linear codes](linear-codes-and-hamming-codes.md) over the bits. Many standards describe it in another way, as the multiples of a generator polynomial, like a [cyclic redundancy check](cyclic-redundancy-check.md) over a larger field; this yields a code with the same parameters, and other decoders, such as the Berlekamp-Massey algorithm, that are faster than solving a general linear system. The same principle, that $k$ values determine a polynomial and $k-1$ leave it completely open, also serves to divide a secret among several people.
