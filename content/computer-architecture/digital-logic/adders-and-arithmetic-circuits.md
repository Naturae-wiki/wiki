---
id: computer-architecture/digital-logic/adders-and-arithmetic-circuits
title: Adders and arithmetic circuits
summary: Adding numbers with gates, the delay of the carry and faster designs, up to the arithmetic logic unit.
prerequisites: [computer-architecture/digital-logic/combinational-circuits, computer-architecture/digital-logic/integer-representation]
tags: [computer-architecture, digital-logic, arithmetic]
aliases: [sommatori, circuiti aritmetici, unità aritmetico-logica]
references:
  - title: "Adder (electronics)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Adder_(electronics)
    license: CC-BY-SA-4.0
    note: Checked the half and full adder, the 65 gate delays of a 32-bit ripple-carry adder, generate and propagate, and the carry-save adder.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Adding on paper goes from right to left: add a column, write a digit, carry to the next column. In binary each column needs only a few gates, and a row of identical small circuits adds whole words. The difficulty is time. The leftmost column cannot be sure of its digit until it knows the carry, which may have started at the far right. Fast adders are ways of finding out about the carries without waiting for them to walk across the word.

## Half adder and full adder

The sum of two bits $a$ and $b$ is a number from 0 to 2, which takes two bits: a sum digit, 1 when exactly one input is 1, and a carry, 1 when both are. So a **half adder** consists of an XOR and an AND:

$$
s = a \oplus b, \qquad c_\text{out} = ab
$$

In the middle of a word there is a third bit, the carry from the right. A **full adder** adds $a$, $b$ and $c$, with a total from 0 to 3. The sum digit is 1 when the number of ones is odd. The carry is 1 when at least two inputs are 1, which is the majority function:

$$
s = a \oplus b \oplus c, \qquad c_\text{out} = ab + c\,(a \oplus b)
$$

The second formula says that the carry leaves when $a$ and $b$ are both 1, or when exactly one of them is and a carry comes in. Computing $p = a \oplus b$ once and using it twice, a full adder has 5 gates: two XORs, two ANDs and an OR.

## Ripple-carry adder

Chain $n$ full adders, connecting the carry out of position $i$ to the carry in of position $i + 1$. Call $c_i$ the carry into position $i$, so that $c_0$ is an input and $c_n$ is the carry out of the word. This **ripple-carry adder** uses $5n$ gates.

**Worked example.** Add 1011 and 0110, which are 11 and 6, with $c_0 = 0$.

| position $i$ | $a_i$ | $b_i$ | $c_i$ | $s_i$ | $c_{i+1}$ |
|---|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 1 | 0 | 1 |
| 3 | 1 | 0 | 1 | 0 | 1 |

The result is 1 0001, or 17. In four bits the carry is dropped and 0001 remains.

To measure the delay, let every gate take one unit of time and let all inputs arrive at time 0. The first carry $c_1$ passes through an XOR, an AND and an OR, and is ready at time 3. In each later position the XOR of $a$ and $b$ has been ready since time 1, so the carry passes only through an AND and an OR and gains 2 units. Hence $c_n$ is ready at time $3 + 2(n - 1) = 2n + 1$: 9 units for 4 bits, 65 for 32 bits and 129 for 64. This is the worst case, met when a carry travels the whole word, as in $1111 + 0000$ with $c_0 = 1$. A circuit driven by a clock must allow for it even if most sums finish earlier.

![Top, the four full adders of the example 1011 + 0110, with the value of each carry and the time by which it is certain to be ready. Bottom, the worst delay against the word length for the ripple-carry adder and for a parallel prefix adder, both obtained by following the gates: the first grows in proportion to the length, the second with its logarithm.](../../../figures/computer-architecture/digital-logic/ripple-and-prefix-adders.svg)

## Looking ahead for the carry

For each position define two signals that do not depend on any carry: **generate**, $g_i = a_i b_i$, and **propagate**, $p_i = a_i \oplus b_i$. The carry rule becomes

$$
c_{i+1} = g_i + p_i c_i
$$

Substituting the rule into itself gives, for two positions, $c_{i+2} = g_{i+1} + p_{i+1} g_i + p_{i+1} p_i c_i$. This has the same shape as before. A block of two positions therefore behaves like a single position, with

$$
G = g_{i+1} + p_{i+1} g_i, \qquad P = p_{i+1} p_i
$$

In words, the block generates a carry if its upper half does, or if its lower half does and the upper half passes it on. It propagates a carry if both halves do. The argument did not use the size of the halves, so blocks combine into larger blocks in the same way.

Moreover, the combination is associative: the carry out of three adjacent blocks does not depend on which two are joined first. This permits a tree in place of a chain. Joining neighbours gives blocks of 2, then of 4, then of 8, and after $\lceil \log_2 n \rceil$ rounds the signal $G$ is known for every block that starts at position 0. With $c_0 = 0$, this $G$ is the carry itself. A design of this kind is called a **parallel prefix adder**.

The signals $g$ and $p$ take 1 unit and each round takes at most 2, an AND and an OR, so every carry is ready by time $2\lceil \log_2 n \rceil + 1$. The sum digits need one more XOR, $s_i = p_i \oplus c_i$. When $n$ is a power of two this costs nothing overall: the last sum digit uses the carry $c_{n-1}$, which covers one position fewer than $c_n$ and is ready one unit earlier. The total is then $2\log_2 n + 1$, or 13 units for 64 bits against 129. The program builds both adders, keeping for every signal its value and the time at which it is ready.

```python
from operator import and_, or_, xor

def gate(op, x, y):
    return op(x[0], y[0]), 1 + max(x[1], y[1])

def ripple(a, b):
    c, s = (0, 0), []
    for x, y in zip(a, b):
        p = gate(xor, x, y)
        s.append(gate(xor, p, c))
        c = gate(or_, gate(and_, x, y), gate(and_, p, c))
    return s + [c]

def prefix(a, b):
    n = len(a)
    p = [gate(xor, x, y) for x, y in zip(a, b)]
    G, P, d = [gate(and_, x, y) for x, y in zip(a, b)], p[:], 1
    while d < n:
        for i in range(n - 1, d - 1, -1):
            G[i] = gate(or_, G[i], gate(and_, P[i], G[i - d]))
            P[i] = gate(and_, P[i], P[i - d])
        d *= 2
    return [p[0]] + [gate(xor, p[i], G[i - 1]) for i in range(1, n)] + [G[-1]]

for n in (4, 16, 64):
    a, b = 2**n - 5, 6
    bits = lambda v: [(v >> i & 1, 0) for i in range(n)]
    for add in (ripple, prefix):
        out = add(bits(a), bits(b))
        assert sum(v << i for i, (v, t) in enumerate(out)) == a + b
        print(n, add.__name__, max(t for v, t in out))
```

```output
4 ripple 9
4 prefix 5
16 ripple 33
16 prefix 9
64 ripple 129
64 prefix 13
```

Speed is paid for in area. This prefix adder needs about $3n\log_2 n$ gates, and its long wires and gates with many destinations are slower than the model admits. Real designs often mix the ideas, with fast carries between short blocks.

## Subtraction and flags

In [two's complement](integer-representation.md), $-b = \bar b + 1$. An adder thus subtracts if every bit of $b$ passes through an XOR with a control signal $k$, and $k$ is also used as $c_0$. For $k = 0$ the bits pass unchanged and the result is $a + b$; for $k = 1$ they are inverted and the result is $a + \bar b + 1 = a - b$. For example, $0110 - 0011$ becomes $0110 + 1100 + 1 = 1\,0011$, which leaves 0011.

The carries also report what happened. After a subtraction, $c_n = 1$ means that $a \ge b$ in the unsigned reading, because the adder computed $a + (2^n - b)$, which reaches $2^n$ exactly in that case. Signed overflow is $v = c_n \oplus c_{n-1}$. To see why, look at the top position, writing $b$ for the second input after any inversion. If the two sign bits are both 0, then $c_n = 0$ and the sign of the result is $c_{n-1}$, which must be 0. If they are both 1, then $c_n = 1$ and the sign of the result is again $c_{n-1}$, which must be 1. If they differ, overflow is impossible and $c_n = c_{n-1}$. In all cases the overflow occurs when the two carries differ.

## The arithmetic logic unit

An arithmetic logic unit, or ALU, takes two words and an operation code. In its simplest form it computes all its results side by side (sum or difference, AND, OR, XOR), and a multiplexer for each bit, controlled by the code, passes one of them to the output. It also reports the flags: zero, sign, carry and overflow. A comparison is a subtraction whose result is thrown away and whose flags are kept: $a < b$ for signed numbers when the sign and overflow flags differ.

Multiplication adds $n$ shifted copies of one factor, each multiplied by a bit of the other. Adding them one after another with fast adders would repeat the carry problem $n - 1$ times. A row of unconnected full adders does better: it turns three numbers into two with the same total, in the time of a single full adder. Repeating this **carry-save** step on groups of three leaves two numbers after a number of rounds proportional to $\log n$, and one ordinary addition finishes the work.

## Common mistakes

- **Treating the delay as the time of one full adder.** The full adders all work at once, but their first answers are provisional until the carries settle.
- **Using carry as the sign of signed overflow.** $1111 + 0001$ has a carry out and is $-1 + 1 = 0$, which is correct.
- **Inverting without the extra 1.** $a + \bar b$ is $a - b - 1$.
- **Taking the unit-delay model literally.** It explains growth with $n$, not the time in picoseconds, since real gates differ and wires take time.

## Where it leads

The ALU is the calculating part of a [processor](../processors/von-neumann-architecture.md), and the delay of its adder is one of the terms that limit the clock rate. What is missing is a place to keep operands and results between one step and the next, which [flip-flops and registers](flip-flops-and-registers.md) provide.
