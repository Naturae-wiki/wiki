---
id: computer-architecture/digital-logic/binary-and-hexadecimal-numbers
title: Binary and hexadecimal numbers
summary: Positional notation in bases two and sixteen, conversions, and bits, bytes and their multiples.
prerequisites: []
tags: [digital-logic, number-systems, data-representation]
aliases: [sistema binario, sistema esadecimale, numeri binari ed esadecimali]
references:
  - title: "Hexadecimal"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hexadecimal
    license: CC-BY-SA-4.0
    note: Checked the digit values, the 0x prefix, conversion by repeated division, the four-bit grouping and which fractions repeat.
  - title: "RISC-V Instruction Set Manual, Volume I: Introduction"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/intro.adoc
    license: CC-BY-4.0
    note: Checked the sizes of nibble, byte and word, and the binary prefix KiB (1024 bytes, IEC 80000-13).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The number of days in a leap year can be written 366, CCCLXVI or 101101110. The quantity is the same; the notation differs. A circuit is easiest to make reliable when each element has to distinguish only two conditions, such as a low and a high voltage, so computers write numbers with two digits, 0 and 1. This is binary. It is convenient for circuits and tiring for people, because the strings are long. Hexadecimal, with sixteen digits, is a shorthand for binary: one hexadecimal digit stands for exactly four binary ones.

## Positional notation

In decimal, 366 means $3\cdot100 + 6\cdot10 + 6$: the value of a digit depends on its place, and the places are worth powers of ten. The same works with any integer base $b \ge 2$ and the digits $0$ to $b-1$:

$$
(d_{k-1}\dots d_1 d_0)_b = d_{k-1}b^{k-1} + \dots + d_1 b + d_0, \qquad 0 \le d_i < b
$$

A subscript gives the base when it matters. The rightmost place is number $0$ and is worth $b^0 = 1$. In binary the places are worth $1, 2, 4, 8, 16, \dots$, so

$$
101101110_2 = 256 + 64 + 32 + 8 + 4 + 2 = 366
$$

Hexadecimal needs sixteen digits, so after 0 to 9 come the letters A to F for ten to fifteen. In many programming languages hexadecimal is marked by the prefix `0x` and binary by `0b`: `0x16E` is $1\cdot256 + 6\cdot16 + 14 = 366$.

Every non-negative integer has exactly one such representation without leading zeros. The reason is also the recipe for finding it. In the formula above every term except $d_0$ is a multiple of $b$, so $d_0$ must be the remainder of the number divided by $b$, and the quotient must be the number formed by the other digits. Repeating the argument on the quotient fixes $d_1$, then $d_2$, until the quotient is zero.

## From decimal to binary and hexadecimal

Take $2026$. Divide by two repeatedly and write down the remainders: $0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1$. The first remainder is the *last* digit, so read them backwards: $2026 = 11111101010_2$. Adding the places confirms it: $1024+512+256+128+64+32+8+2 = 2026$.

![The number 2026 converted to binary by repeated division, with the remainders read from bottom to top, and then to hexadecimal by cutting the bits into groups of four from the right. A zero is added in front to complete the first group, and the groups 0111, 1110 and 1010 are the digits 7, E and A.](../../../figures/computer-architecture/digital-logic/binary-hex-conversion.svg)

Dividing by $16$ works in the same way: $2026 = 126\cdot16 + 10$, then $126 = 7\cdot16 + 14$, then $7 = 0\cdot16+7$. The remainders $10, 14, 7$ read backwards are $7, 14, 10$, so $2026 = \mathtt{7EA}_{16}$.

```python
def to_base(n, b):
    digits = ""
    while True:
        n, r = divmod(n, b)
        digits = "0123456789ABCDEF"[r] + digits
        if n == 0:
            return digits

print(to_base(2026, 2), to_base(2026, 16), to_base(0, 2))
print(int("7EA", 16), 0x7EA, 0b11111101010)
```

```output
11111101010 7EA 0
2026 2026 2026
```

## Between binary and hexadecimal

No arithmetic is needed here. Group the bits in fours starting from the right, add zeros at the front if the last group is short, and translate each group separately. This works because $16 = 2^4$. The four bits in places $4i$ to $4i+3$ contribute

$$
(8a_3 + 4a_2 + 2a_1 + a_0)\cdot 2^{4i} = (8a_3 + 4a_2 + 2a_1 + a_0)\cdot 16^{i}
$$

and the bracket is a number from $0$ to $15$, that is, one hexadecimal digit in place $i$. Decimal has no such shortcut, because $10$ is not a power of $2$: changing a single bit can change every decimal digit. Setting the bit worth $32$ in $970 = 1111001010_2$ gives $1002$.

| hex | binary | hex | binary | hex | binary | hex | binary |
|---|---|---|---|---|---|---|---|
| 0 | 0000 | 4 | 0100 | 8 | 1000 | C | 1100 |
| 1 | 0001 | 5 | 0101 | 9 | 1001 | D | 1101 |
| 2 | 0010 | 6 | 0110 | A | 1010 | E | 1110 |
| 3 | 0011 | 7 | 0111 | B | 1011 | F | 1111 |

## Counting with a fixed number of bits

A **bit** is one binary digit. With $n$ bits there are $2^n$ different strings, since each added bit doubles the number of choices. Used for non-negative integers, they cover the range $0$ to $2^n - 1$, and the largest value is written with $n$ ones. The upper limit is not $2^n$, because zero takes one of the strings.

A **byte** is 8 bits: $256$ values, from $0$ to $255$, or `00` to `FF`. It is exactly two hexadecimal digits, and this is why memory contents, colour codes and the hardware addresses of network cards are usually printed in hexadecimal. The colour `#FF8000` is three bytes, $255$ of red, $128$ of green and $0$ of blue.

In the other direction, a positive integer $N$ needs $\lfloor\log_2 N\rfloor + 1$ binary digits, because a number of $n$ digits without leading zeros satisfies $2^{n-1} \le N < 2^n$. For $2026$, which lies between $1024 = 2^{10}$ and $2048 = 2^{11}$, that is $11$ digits, as found above. Hexadecimal needs about a quarter as many.

## Adding in binary

Column addition works as in decimal, with a carry whenever a column reaches the base, here $1 + 1 = 10_2$. For $11 + 6$:

```text
  carries 111
           1011     11
         +  110      6
          -----     --
          10001     17
```

The sum of two $n$-bit numbers can need $n+1$ bits. What a machine does when the extra bit has no place to go is a topic of [integer representation](integer-representation.md).

## Fractions

Places to the right of the point are worth $\tfrac12, \tfrac14, \tfrac18, \dots$, so $0.101_2 = 0.5 + 0.125 = 0.625$. A fraction in lowest terms has a finite binary expansion exactly when its denominator is a power of two: a finite expansion with $k$ places is an integer divided by $2^k$, and conversely $m/2^k$ is the integer $m$ written in binary with the point moved $k$ places. The decimal $0.1 = 1/10$ is not of this kind, since $10$ has the factor $5$. In binary it repeats for ever, $0.0001100110011\dots$, and a machine that keeps finitely many binary digits can only store an approximation.

## Multiples of the byte

Memory chips are addressed with a whole number of bits, so their sizes are naturally powers of two. By coincidence $2^{10} = 1024$ is close to $1000$, and for a long time "kilobyte" was used for both. The binary prefixes remove the ambiguity.

| decimal unit | bytes | binary unit | bytes | ratio |
|---|---|---|---|---|
| kB | $10^3$ | KiB | $2^{10}$ | 1.024 |
| MB | $10^6$ | MiB | $2^{20}$ | 1.049 |
| GB | $10^9$ | GiB | $2^{30}$ | 1.074 |
| TB | $10^{12}$ | TiB | $2^{40}$ | 1.100 |

The gap grows with the size. A disc sold as $500$ GB holds $500\cdot10^9/2^{30} \approx 465.7$ GiB, and a program that counts in GiB but prints "GB" seems to have lost some of it. With $32$ bits one can address $2^{32}$ bytes $= 4\cdot2^{30}$ bytes $= 4$ GiB.

## Common mistakes

- **Reading the remainders in the order they appear.** The first remainder is the least significant digit.
- **Grouping bits from the left.** For $11111101010_2$ this gives $1111\,1101\,010$ and a wrong result. The groups start at the units, whose place is fixed.
- **Reading $10$ as ten in every base.** The string "10" means the base itself: two in binary, sixteen in hexadecimal.
- **Mixing bits and bytes.** Network speeds are usually given in bits per second (b), file sizes in bytes (B), a factor of eight.
- **Thinking that a number "is" hexadecimal.** The machine stores bits. Hexadecimal and decimal are ways to print them.

## Where this leads

This page needs only school arithmetic. The same strings of bits can stand for other things once a convention is agreed: negative numbers in [integer representation](integer-representation.md), real numbers in [floating-point representation](floating-point-representation.md), text in [character encoding](character-encoding.md). The circuits that operate on them begin with [Boolean algebra and logic gates](boolean-algebra-and-logic-gates.md).
