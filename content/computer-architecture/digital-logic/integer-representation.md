---
id: computer-architecture/digital-logic/integer-representation
title: Integer representation
summary: Storing signed integers in a fixed number of bits with two's complement, and what overflow does.
prerequisites: [computer-architecture/digital-logic/binary-and-hexadecimal-numbers]
tags: [computer-architecture, binary, integers]
aliases: [rappresentazione degli interi, complemento a due, "two's complement"]
references:
  - title: "RISC-V Instruction Set Manual, RV32I Base Integer Instruction Set"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/rv32.adoc
    license: CC-BY-4.0
    note: Checked that registers hold two's complement or unsigned integers, that addition ignores overflow, and the overflow tests.
  - title: "RISC-V Instruction Set Manual, M Extension for Integer Multiplication and Division"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/m-st-ext.adoc
    license: CC-BY-4.0
    note: Checked that dividing the most negative integer by minus one is the signed overflow case, and its result.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A register has a fixed number of bits, so it behaves like the odometer of a car: after the largest reading it goes back to zero and carries on. Two's complement takes advantage of this. On an odometer with four decimal digits, turning one step back from 0000 shows 9999, so 9999 is a natural name for minus one. In the same way, a register reads the upper half of its patterns as negative numbers. The bits do not say which reading is meant: the program decides whether a pattern stands for an unsigned or a signed integer, and the adder works for both.

## Unsigned and signed readings

Let a word have $n$ bits $b_{n-1} \dots b_1 b_0$. Read as an unsigned integer, as in [binary notation](binary-and-hexadecimal-numbers.md), it has the value

$$
U = \sum_{i=0}^{n-1} b_i 2^i, \qquad 0 \le U \le 2^n - 1
$$

Read in **two's complement**, the leftmost bit has a negative weight:

$$
S = -b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i, \qquad -2^{n-1} \le S \le 2^{n-1} - 1
$$

The smallest value sets the top bit alone, and the largest sets every bit except the top one. For $n = 8$ the signed range is $-128$ to $127$; for $n = 32$ it is $-2147483648$ to $2147483647$. The top bit is called the sign bit, because $S$ is negative exactly when that bit is 1: the other bits add up to at most $2^{n-1} - 1$, which cannot compensate $-2^{n-1}$.

If the sign bit is 0 the two readings agree. If it is 1, the weight changes from $+2^{n-1}$ to $-2^{n-1}$, a difference of $2^n$. So

$$
S = U - 2^n b_{n-1}
$$

and in both cases $S$ and $U$ leave the same remainder when divided by $2^n$. The rest of the page follows from this fact.

## One adder for both readings

An $n$-bit adder adds two patterns and discards the carry out of the top position, which means that it returns $(U_x + U_y) \bmod 2^n$. Each signed value differs from its unsigned counterpart by a multiple of $2^n$, so the signed sum $S_x + S_y$ differs from $U_x + U_y$ by a multiple of $2^n$ as well. The result pattern therefore represents $S_x + S_y$ up to a multiple of $2^n$. Whenever the true signed sum lies in the range, it is the one signed value with that remainder, and the pattern is exactly right. Subtraction works by the same argument, and so do the low $n$ bits of a product. This is why a processor can have a single add instruction, with no signed and unsigned versions.

Take four bits. The pattern 1101 is 13 unsigned and $-8 + 4 + 1 = -3$ signed. Adding 0101, which is 5 in both readings, gives 1 0010, and dropping the carry leaves 0010. In the signed reading this says $-3 + 5 = 2$, which is correct. In the unsigned reading, $13 + 5 = 18$ does not fit and has become $18 - 16 = 2$.

![The sixteen 4-bit patterns around a ring, with the unsigned value outside and the signed value in brackets. Adding 4 means moving four places clockwise: from 5 the walk crosses the boundary between 7 and −8, so the signed result is −7 while the unsigned result, 9, is right.](../../../figures/computer-architecture/digital-logic/twos-complement-ring.svg)

## Negation and sign extension

To negate a number, invert all its bits and add one. The reason is that a pattern $x$ plus its inverse $\bar x$ has a 1 in every position, and the pattern of all ones is $-1$ in the signed reading. Hence $\bar x = -1 - x$, and $\bar x + 1 = -x$. For example, 5 is 0101; its inverse is 1010, and adding one gives 1011, which is $-8 + 2 + 1 = -5$.

One value breaks the pattern. The range contains $-2^{n-1}$ but not $+2^{n-1}$, so the most negative number has no opposite. In four bits, inverting 1000 gives 0111, and adding one gives 1000 again: the negation of $-8$ is computed as $-8$.

A signed number is moved into a wider word by copying its sign bit into the new positions, called **sign extension**. Adding one position to a negative number replaces the weight $-2^{n-1}$ of the old sign bit by $-2^n + 2^{n-1}$, which is the same quantity, so the value is unchanged; repeating the step gives any width. Thus $-3$ goes from 1101 to 1111 1101. An unsigned number is extended with zeros instead, and mixing the two rules turns $-3$ into 13.

## Overflow

**Overflow** means that the exact result does not fit in the range of the reading in use. After an addition or a subtraction the pattern produced is then off by exactly $2^n$, and the test for it depends on the reading.

For signed addition, overflow happens exactly when the operands have the same sign and the result has the other one. If the signs differ, the sum lies between $-2^{n-1}$ and $2^{n-1} - 2$, so it fits. If both operands are non-negative and their sum is too large, it lies between $2^{n-1}$ and $2^n - 2$; subtracting $2^n$ makes it negative. If both are negative and the sum is too small, it lies between $-2^n$ and $-2^{n-1} - 1$, and adding $2^n$ makes it non-negative.

For unsigned addition, let $r$ be the result. Overflow happened exactly when $r < x$: without it $r = x + y \ge x$, and with it $r = x - (2^n - y)$, which is smaller than $x$ because $y < 2^n$. The RISC-V manual suggests this comparison, since a RISC-V processor neither stops nor sets a flag when an integer addition overflows.

In 8 bits, consider $100 + 50$. Unsigned, the result 150 is correct. Signed, the pattern 1001 0110 is read as $150 - 256 = -106$, and the rule detects it: two positive operands and a negative result. The next program checks the definition, the negation rule and the overflow rule on all 4-bit pairs.

```python
N = 4
MASK = 2**N - 1

def signed(u):
    return u - 2**N if u >> (N - 1) else u

overflows = 0
for x in range(2**N):
    if signed(x) != -2**(N - 1):
        assert signed((~x + 1) & MASK) == -signed(x)
    for y in range(2**N):
        r = (x + y) & MASK
        exact = signed(x) + signed(y)
        rule = (signed(x) < 0) == (signed(y) < 0) and (signed(r) < 0) != (signed(x) < 0)
        assert rule == (exact != signed(r))
        overflows += rule
print(signed(0b1101), signed(0b1000), overflows)
```

```output
-3 -8 64
```

A quarter of the 256 pairs overflow, all of them pairs with equal signs.

## What programming languages do

The machine wraps around, but a language may promise something else. In C, arithmetic on `unsigned int` and wider unsigned types is defined modulo $2^n$, while overflow in signed arithmetic is undefined behaviour: the compiler may assume that it never happens and remove a test such as `x + 1 < x` for an `int`. In Java, addition, subtraction and multiplication of `int` and `long` values wrap in two's complement. Python integers grow as needed, so the program above needs the mask to imitate a register.

## Common mistakes

- **Reading the sign bit as a separate minus sign.** The pattern 1001 is $-7$, not $-1$. A sign followed by a magnitude is a different system, with two patterns for zero.
- **Confusing the carry with signed overflow.** In the example $-3 + 5$ there is a carry out and no signed overflow; in $5 + 4$ in four bits there is signed overflow and no carry.
- **Expecting a non-negative absolute value.** The most negative number has no opposite to return. Dividing it by $-1$ overflows for the same reason.
- **Comparing with the wrong reading.** The pattern 1111 is larger than 0001 unsigned and smaller signed, so processors offer two comparisons, although one addition is enough.
- **Averaging with a sum.** The expression $(x + y)/2$ can overflow although the average fits. For $x \le y$ with both non-negative, $x + (y - x)/2$ avoids it.

## Where it leads

Integers of fixed width are exact inside their range and wrong by a multiple of $2^n$ outside it. [Floating-point representation](floating-point-representation.md) makes the opposite choice: an enormous range, with most results rounded. Its exponent field uses a third way to store signed numbers, adding a fixed bias. The page on [adders](adders-and-arithmetic-circuits.md) builds the circuit assumed here, turns negation into subtraction with a row of gates, and obtains the overflow signal from two carries.
