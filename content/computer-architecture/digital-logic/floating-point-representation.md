---
id: computer-architecture/digital-logic/floating-point-representation
title: Floating-point representation
summary: Storing real numbers as sign, exponent and significand in the IEEE 754 format, with its special values.
prerequisites: [computer-architecture/digital-logic/integer-representation]
tags: [computer-architecture, floating-point, binary]
aliases: [rappresentazione in virgola mobile, IEEE 754]
references:
  - title: "Single-precision floating-point format"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Single-precision_floating-point_format
    license: CC-BY-SA-4.0
    note: Checked the field widths, the bias, the reserved exponents, the subnormals, the extreme values and the exact integers.
  - title: "RISC-V Instruction Set Manual, F Extension for Single-Precision Floating-Point"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/f-st-ext.adoc
    license: CC-BY-4.0
    note: Checked the rounding modes, the exception flags, the canonical NaN and the result of comparisons with NaN.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Scientific notation writes a very large or a very small number with a few significant digits and a power of ten: $6.02 \times 10^{23}$. Floating point does the same in binary, with a fixed number of bits for the digits and a fixed number for the exponent. The point "floats" because the exponent moves it. The result is a finite set of numbers, dense near zero and sparse far from it, that covers a huge range with a nearly constant relative precision. Every other real number has to be replaced by one of these.

## The three fields

The IEEE 754 standard defines several binary formats with the same structure. A word is divided into a sign bit $s$, an exponent field of $w$ bits read as an unsigned integer $E$, and a fraction field of $t$ bits read as an unsigned integer $F$. When $E$ is neither all zeros nor all ones, the word stands for the **normal** number

$$
x = (-1)^s \left(1 + \frac{F}{2^t}\right) 2^{E - B}, \qquad B = 2^{w-1} - 1
$$

The factor $1 + F/2^t$, between 1 included and 2 excluded, is the significand. In binary, a nonzero number in scientific notation always has the digit 1 before the point, so that digit is not stored, and $t$ stored bits give a precision of $t + 1$ bits. The constant $B$ is the bias. It lets the exponent be negative without a sign of its own: the true exponent is $E - B$.

| format | sign | exponent $w$ | fraction $t$ | bias $B$ | largest finite value | smallest normal value |
|---|---|---|---|---|---|---|
| binary32 (single) | 1 | 8 | 23 | 127 | about $3.40 \times 10^{38}$ | about $1.18 \times 10^{-38}$ |
| binary64 (double) | 1 | 11 | 52 | 1023 | about $1.80 \times 10^{308}$ | about $2.23 \times 10^{-308}$ |

**An exact example.** The number $-6.5$ is $-110.1$ in binary, or $-1.101 \times 2^2$. In binary32 the sign is 1, the exponent field is $2 + 127 = 129$, which is 10000001, and the fraction is 101 followed by twenty zeros. Grouping the 32 bits in fours gives C0D00000 in hexadecimal.

## Rounding, and what happens to 0.1

A fraction has a finite binary expansion only when, in lowest terms, its denominator is a power of two. One tenth is not of that kind, so it must be rounded. Write $0.1 = 1.6 \times 2^{-4}$. The exponent field is $-4 + 127 = 123$, and the fraction field should be $0.6 \times 2^{23} = 5033164.8$. The nearest integer is 5033165, which is 4CCCCD in hexadecimal. The word is 3DCCCCCD, and its exact value is about $0.100000001490$, too large by 1.5 parts in a hundred million.

Rounding to the nearest number is the usual rule; when two are equally near, the one whose last bit is 0 is taken, so that ties do not push results in one direction. The standard also defines rounding towards zero, up and down. It requires the basic operations (addition, subtraction, multiplication, division and square root) to return the exact result correctly rounded, as though computed with unlimited precision first. This is why the same sequence of basic operations, in the same format and rounding mode, gives the same numbers on different machines.

The program takes a binary32 word apart and rebuilds its value from the formula, with exact fractions.

```python
import struct
from fractions import Fraction

def fields(x):
    word = int.from_bytes(struct.pack(">f", x), "big")
    return word, word >> 31, word >> 23 & 0xFF, word & 0x7FFFFF

for x in (-6.5, 0.1):
    word, s, E, F = fields(x)
    value = (-1)**s * (1 + Fraction(F, 2**23)) * Fraction(2)**(E - 127)
    print(f"{word:08X}", s, E, F, f"{float(value):.12f}")
print(0.1 + 0.2 == 0.3, 0.1 + 0.2)
```

```output
C0D00000 1 129 5242880 -6.500000000000
3DCCCCCD 0 123 5033165 0.100000001490
False 0.30000000000000004
```

The last line uses binary64, the format of Python's floats. The three constants are each rounded before the addition, and the rounded sum lands on the neighbour of the number nearest to 0.3.

## Spacing of the numbers

Between $2^e$ and $2^{e+1}$ the representable numbers are equally spaced, at distance $2^{e-t}$, because increasing $F$ by one changes the significand by $2^{-t}$. At each power of two the distance doubles. So the absolute gap grows with the number while the gap divided by the number stays between $2^{-t-1}$ and $2^{-t}$.

In binary32 the gap reaches 1 at $2^{23}$ and 2 at $2^{24} = 16777216$. All integers up to $2^{24}$ are exact, and $16777217$ is the first that is not: it lies midway between two neighbours and is rounded to $16777216$. For binary64 the corresponding limit is $2^{53}$.

![Top: the binary32 word for 0.1 with its three fields. Bottom: the non-negative numbers up to 4 of a toy format with 3 exponent bits and 2 fraction bits. The gap doubles at 0.5, 1 and 2, and the subnormal numbers, drawn shorter, fill the interval from 0 to 0.25 with the same gap as the interval above it.](../../../figures/computer-architecture/digital-logic/floating-point-layout.svg)

## Zero, subnormals, infinity and NaN

The hidden leading 1 leaves no way to write zero, so two exponent codes are reserved.

When $E = 0$, the significand has a leading 0 and the exponent is $1 - B$, so that $x = (-1)^s (F/2^t)\, 2^{1-B}$. For $F = 0$ this is zero, which exists as $+0$ and $-0$; the two compare as equal. For $F > 0$ these are the **subnormal** numbers. Without them there would be a hole between zero and the smallest normal number, much wider than the gaps just above it. With them, $x - y$ is zero only when $x = y$, for finite $x$ and $y$. Their price is precision, since the leading zeros of $F$ are not significant digits. In binary32 the smallest is $2^{-149} \approx 1.4 \times 10^{-45}$.

When $E$ is all ones, $F = 0$ means infinity, with a sign, and $F > 0$ means **NaN**, "not a number". With the default handling, a result too large for the format becomes infinity when rounding to nearest, and a nonzero finite number divided by zero gives infinity too, while a flag records the event. Operations without a sensible value, such as $0/0$ or $\infty - \infty$, give NaN, and nearly every later operation that uses it returns NaN again, so an invalid step remains visible at the end. A NaN is unequal to everything, itself included; the test `x != x` is true for NaN and for no other floating-point value.

## Order of the bit patterns

Placing the exponent above the fraction, and biasing it, has a useful effect. For two numbers with sign bit 0, neither of them NaN, the larger number has the larger word, when both words are read as unsigned integers. The exponent field decides first, as it should, and for equal exponents the fraction does. The word after a given number is therefore the next representable one, even across a power of two, where the fraction returns to zero and the carry enters the exponent. The same step leads from the largest subnormal to the smallest normal number, and from the largest finite number to infinity. For negative numbers the order is reversed, because the sign is stored separately and not in [two's complement](integer-representation.md).

## Common mistakes

- **Testing equality after rounding.** Two formulas that agree on paper may differ in the last bit. Compare with a tolerance suited to the size of the numbers and to the errors expected.
- **Believing that floating point is random or always inexact.** Integers of moderate size and fractions such as 0.375 are exact, and so are their sums and products as long as the result fits in the precision.
- **Relying on associativity.** In binary64, $(10^{16} + 1) - 10^{16}$ gives 0, and $(10^{16} - 10^{16}) + 1$ gives 1. Addition is commutative for numbers, but the grouping matters.
- **Storing money in binary fractions.** One cent is not representable; use an integer count of cents or a decimal type.
- **Taking the smallest normal number for the precision.** The first concerns the range and comes from the exponent; the second is the relative gap, about $1.2 \times 10^{-7}$ in binary32 and $2.2 \times 10^{-16}$ in binary64, and comes from the fraction.

## Where it leads

This page describes the numbers and the error of a single operation. How such errors add up, and how a badly arranged formula can lose all its digits, is the subject of [rounding errors](../../numerical-analysis/core-algorithms/rounding-errors.md). Machine learning often uses formats of 16 bits or fewer, which follow the same scheme and trade precision and range for speed and memory.
