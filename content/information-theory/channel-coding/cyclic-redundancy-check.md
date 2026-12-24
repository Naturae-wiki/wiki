---
id: information-theory/channel-coding/cyclic-redundancy-check
title: Cyclic redundancy check
summary: Detecting transmission errors with the remainder of a polynomial division over the bits.
prerequisites: [information-theory/channel-coding/linear-codes-and-hamming-codes]
tags: [channel-coding, error-detection, networks]
aliases: [controllo di ridondanza ciclico, codice ciclico di ridondanza, CRC]
references:
  - title: "Computer Networks: A Systems Approach, Error Detection"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/direct/error.rst
    license: CC-BY-4.0
    note: Checked the procedure, the classes of errors detected, the CRC-32 polynomial of Ethernet, the shift register and detection against correction.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Append to a number a few digits chosen so that the result is a multiple of 97. Anyone who receives it can divide by 97, and if a remainder is left, something was damaged. A cyclic redundancy check, or CRC, does the same with polynomials whose coefficients are bits. The change is worth making for two reasons. Without carries, the division becomes a sequence of shifts and exclusive ors, which a tiny circuit performs as the bits go by. And the algebra of polynomials tells exactly which patterns of errors are certain to be noticed. Ethernet frames, ZIP files and PNG images all carry a 32-bit CRC.

## Words as polynomials

Read a string of bits as the coefficients of a polynomial, highest power first: $110101$ is $x^5 + x^4 + x^2 + 1$. Coefficients are added modulo 2, so $x^i + x^i = 0$ and subtraction is the same as addition, as for the [linear codes](linear-codes-and-hamming-codes.md) that this page builds on. Multiplying by $x$ shifts the string one place to the left.

Polynomials can be divided with remainder. Given a divisor $G$ of degree $k$, every polynomial $A$ is $A = QG + R$ for exactly one pair $Q, R$ with the degree of $R$ below $k$. Long division finds them: as long as the degree of what remains is at least $k$, cancel its leading term by adding $G$ shifted to the right place.

## The procedure

Sender and receiver agree on a **generator polynomial** $G$ of degree $k$ whose constant term is $1$. To send a message $M$:

1. form $x^kM$, that is, append $k$ zeros;
2. compute the remainder $R$ of $x^kM$ divided by $G$;
3. send $P = x^kM + R$. As $R$ has degree below $k$, this just writes $R$ in the place of the $k$ zeros.

Since $x^kM = QG + R$, we have $P = QG + R + R = QG$: the transmitted polynomial is a multiple of $G$. The receiver divides what arrives by $G$ and accepts it if the remainder is $0$.

The accepted words of length $n$ are the multiples of $G$ of degree below $n$. The sum of two multiples is a multiple, so they form a linear code. It has $n-k$ message bits and $k$ check bits, and the remainder plays the part of the syndrome.

## Worked example

Take $G = x^3 + x + 1$, written $1011$, and the message $110101$. Append three zeros and divide. At each step the divisor is placed under the leading one and added without carries.

![Division modulo 2 of 110101000 by 1011. Each lower line of a pair is the divisor, aligned with the first remaining 1, and the line under the rule is the sum with the next bit or bits brought down. Three bits are left at the end, 111, and they replace the zeros.](../../../figures/information-theory/channel-coding/crc-long-division.svg)

The remainder is $111$, and the word sent is $110101111$.

The result can be checked by another route. Compute the remainders of the powers of $x$, using $x^3 = x + 1$ and multiplying by $x$ each time:

| power | $x^0$ | $x^1$ | $x^2$ | $x^3$ | $x^4$ | $x^5$ | $x^6$ | $x^7$ | $x^8$ |
|---|---|---|---|---|---|---|---|---|---|
| remainder | 001 | 010 | 100 | 011 | 110 | 111 | 101 | 001 | 010 |

The extended message $110101000$ is $x^8 + x^7 + x^5 + x^3$, and remainders add: $010 + 001 + 111 + 011 = 111$.

If the bit of $x^4$ is flipped on the way, the receiver finds the remainder of $P + x^4$, which is that of $x^4$ alone, $110$, and rejects the word.

## Which errors are caught

Let $E$ be the polynomial with a term $x^i$ for each flipped bit. The receiver divides $P + E$, and since $G$ divides $P$, **an error goes unnoticed exactly when $G$ divides $E$**. Everything else follows from this.

**Single errors.** $E = x^i$. All divisors of $x^i$ are powers of $x$, and $G$, which has at least the two terms $x^k$ and $1$, is not one of them. Every single error is detected.

**Double errors.** $E = x^i + x^j = x^j(x^{i-j} + 1)$ with $i > j$. The factor $x$ does not help $G$, whose constant term is $1$, so the error is missed exactly when $G$ divides $x^{i-j} + 1$, that is, when $x^{i-j}$ has remainder 1. In the table this first happens for $x^7$. With $G = 1011$, two errors closer than 7 places are always detected, and two errors exactly 7 places apart never are. Good generators of degree $k$ push this distance to $2^k - 1$, the largest possible: there are only $2^k - 1$ non-zero remainders, so the sequence of powers must repeat by then. The generator of CRC-32 reaches it, so any two errors are detected in a frame of up to $2^{32} - 1$ bits.

**Odd numbers of errors.** If $x + 1$ divides $G$, every odd number of errors is detected. For if $G$ divides $E$, then $E(x) = (x+1)B(x)$, and at $x = 1$ this gives $E(1) = 0$; but $E(1)$ is the number of terms modulo 2.

**Bursts.** A burst of length $b$ is a set of errors that all lie within $b$ consecutive bits, the first and last of which are wrong. Then $E = x^iB$, with $B$ of degree $b-1$ and constant term $1$. Again $x^i$ is irrelevant, and the burst is missed only if $G$ divides $B$.

- If $b \le k$, $B$ is non-zero and has degree below $k$, so $G$ cannot divide it. All bursts of up to $k$ bits are detected.
- If $b = k+1$, the only multiple with the right degree is $G$ itself. Of the $2^{k-1}$ possible patterns, one is missed.
- If $b > k+1$, the missed patterns are $B = QG$ with $Q$ of degree $b-1-k$ and constant term $1$. There are $2^{b-k-2}$ of them among $2^{b-2}$, a fraction $2^{-k}$.

For a 32-bit CRC that last fraction is about one in 4.3 billion, on the assumption that all patterns are equally likely.

## In hardware and software

The division needs to remember only the current remainder, $k$ bits. A shift register holds it. For each bit that arrives, the register shifts by one place, and if a one falls out of the top, the lower bits of $G$ are added. That is one exclusive or gate for each non-zero term of $G$ below $x^k$, at any length of message.

Standards add details. The usual CRC-32 has

$$
G = x^{32} + x^{26} + x^{23} + x^{22} + x^{16} + x^{12} + x^{11} + x^{10} + x^8 + x^7 + x^5 + x^4 + x^2 + x + 1
$$

but it processes each byte from the lowest bit, starts from a register full of ones and inverts the result. Starting from zero would make extra zeros in front of a message invisible, since they do not change the remainder. The program does the small example with the plain procedure, then CRC-32 with its conventions, and compares the latter with the library.

```python
import zlib

def remainder(bits, g):
    bits, k = [int(b) for b in bits], len(g) - 1
    for i in range(len(bits) - k):
        if bits[i]:
            for j in range(k + 1):
                bits[i + j] ^= int(g[j])
    return "".join(map(str, bits[-k:]))

print(remainder("110101" + "000", "1011"), remainder("110101111", "1011"))
print("one error:", remainder("110111111", "1011"))
print("two errors 7 apart:", remainder("010101101", "1011"))

def crc32(data):
    r = 0xFFFFFFFF
    for byte in data:
        r ^= byte
        for _ in range(8):             # shift right: lowest bit first
            r = r >> 1 ^ (0xEDB88320 if r & 1 else 0)
    return r ^ 0xFFFFFFFF

text = b"110101"
print(hex(crc32(text)), crc32(text) == zlib.crc32(text))
```

```output
111 000
one error: 110
two errors 7 apart: 000
0xb9bfa552 True
```

The constant `0xEDB88320` holds the terms of $G$ below $x^{32}$ with the order of the bits reversed. Faster versions use a table to handle a whole byte at each step.

## Common mistakes

**Mixing conventions.** Two programs can use the same $G$ and disagree because of the initial value, the order of the bits or the final inversion. The name of the polynomial alone does not specify a CRC.

**Assuming that all generators have all the guarantees.** CRC-32 has 15 terms, so $G(1) = 1$ and $x + 1$ is not a factor. Some error patterns with an odd number of flips escape it: $G$ itself, with 15, is one.

**Using a CRC against tampering.** It is a public function with a simple linear structure. Anyone who changes a message can compute a new CRC, or choose further changes that leave it as it was. Protection against an adversary needs a secret key and a function built for the purpose, a message authentication code.

**Correcting when detecting was the aim.** The code of $x^3 + x + 1$ with words of 7 bits has seven different non-zero remainders for its seven single errors: it is a Hamming code with its columns in another order, and could repair one error. A receiver that does so gives up the certainty of noticing two. Networks usually discard the frame, and if the data matter some layer has them sent again.

## Connections

A CRC is a [linear code](linear-codes-and-hamming-codes.md) with a parity-check matrix whose columns are the remainders in the table. Doing arithmetic with such remainders leads to [finite fields](../../discrete-mathematics/number-theory/finite-fields.md), on which [Reed-Solomon codes](reed-solomon-codes.md) are built when errors must be corrected and not only detected. In networks the CRC protects single links, and higher layers add checks of their own.
