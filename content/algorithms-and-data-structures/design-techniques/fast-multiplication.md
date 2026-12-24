---
id: algorithms-and-data-structures/design-techniques/fast-multiplication
title: Fast multiplication
summary: Multiplying numbers and matrices with fewer elementary products, by Karatsuba, Strassen and the Fourier transform.
prerequisites: [algorithms-and-data-structures/foundations/divide-and-conquer-and-the-master-theorem, numerical-analysis/core-algorithms/fast-fourier-transform]
tags: [algorithms, divide-and-conquer, arithmetic]
aliases: [moltiplicazione veloce, algoritmo di Karatsuba, algoritmo di Strassen]
references:
  - title: "Fast Fourier transform"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/fft.md
    license: CC-BY-SA-4.0
    note: Checked multiplication through the transform, carries, the limits of floating point precision and the Schönhage-Strassen bound.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The multiplication learnt at school combines every digit of one number with every digit of the other, so two numbers of $n$ digits need $n^2$ products of digits. It looks unavoidable, since each pair of digits does influence the result. But influence is not the same as a separate product: one multiplication of two sums contains several digit pairs at once. If the sums are chosen well, a few additions, which cost little, replace a multiplication, which costs much. Used once, the exchange saves a small fraction. Used recursively, it changes the exponent.

## What is being counted

A number of $n$ digits in base $\beta$ is an array of digits. Adding two such numbers takes $\Theta(n)$ operations on digits, and multiplying by $\beta^m$ is only a shift. School multiplication takes $\Theta(n^2)$. The aim is to go below that for large $n$. For numbers that fit in one machine word none of this matters, because the processor multiplies them in one instruction.

## Karatsuba's three products

Let $x$ and $y$ have $n = 2m$ digits and split them in half:

$$
x = a\beta^m + b, \qquad y = c\beta^m + d,
$$

so that

$$
xy = ac\,\beta^{2m} + (ad + bc)\,\beta^m + bd.
$$

Computed literally, this needs four products of half length: $T(n) = 4T(n/2) + \Theta(n)$, which is $\Theta(n^2)$ by the [master theorem](../foundations/divide-and-conquer-and-the-master-theorem.md). Splitting alone gains nothing. But $ad$ and $bc$ are not needed one by one, only their sum, and

$$
(a+b)(c+d) = ac + (ad + bc) + bd .
$$

So compute $P = ac$, $Q = bd$ and $R = (a+b)(c+d)$. The middle coefficient is $R - P - Q$, and three products are enough.

**Example.** For $1234 \times 5678$ in base ten with $m = 2$: $a = 12$, $b = 34$, $c = 56$, $d = 78$.

$$
P = 12\cdot 56 = 672, \quad Q = 34 \cdot 78 = 2652, \quad R = 46 \cdot 134 = 6164,
$$

and $R - P - Q = 2840$. Then

$$
6\,720\,000 + 284\,000 + 2652 = 7\,006\,652 .
$$

![The product 1234 × 5678 as a square of four partial products. School multiplication computes all four; Karatsuba computes the two on the diagonal and one product of sums, whose value 6164 is the total of the four, and obtains the middle pair 936 + 1904 = 2840 by subtraction.](../../../figures/algorithms-and-data-structures/design-techniques/karatsuba-square.svg)

## Why the exponent changes

The recurrence is $T(n) = 3T(n/2) + \Theta(n)$. The sums $a+b$ and $c+d$ may have one digit more than $m$; that adds only linear work at each call and does not change the order. In the recursion tree, level $i$ has $3^i$ calls on numbers of length about $n/2^i$, so the linear work of the level is proportional to $(3/2)^i n$. It grows with $i$, and the leaves dominate. There are $\log_2 n$ levels, hence $3^{\log_2 n} = n^{\log_2 3}$ leaves:

$$
T(n) = \Theta(n^{\log_2 3}), \qquad \log_2 3 \approx 1.585 .
$$

For $n = 1024 = 2^{10}$, ignoring the extra digit of the sums, there are $3^{10} = 59\,049$ products of digits, against $1024^2 = 1\,048\,576$ for the school method, about 18 times fewer. As a check, for $n = 2$ the counts are 3 and 4.

This program works on Python integers in base two and counts the products of small numbers, stopping the recursion when a factor is below 16.

```python
def karatsuba(x, y):
    """Product of two non-negative integers and the number of small products."""
    if x < 16 or y < 16:
        return x * y, 1
    m = max(x.bit_length(), y.bit_length()) // 2
    a, b = x >> m, x & ((1 << m) - 1)
    c, d = y >> m, y & ((1 << m) - 1)
    p, i = karatsuba(a, c)
    q, j = karatsuba(b, d)
    r, k = karatsuba(a + b, c + d)
    return (p << 2 * m) + ((r - p - q) << m) + q, i + j + k

print(karatsuba(1234, 5678))
x, y = 3**200, 7**110
print(karatsuba(x, y)[0] == x * y)
```

```output
(7006652, 9)
True
```

## Strassen: the same idea for matrices

Multiplying two $n \times n$ matrices by the definition takes $n^3$ products of entries. Divide each matrix into four blocks of side $n/2$. The product of block matrices follows the usual rule, with 8 products of blocks, and $T(n) = 8T(n/2) + \Theta(n^2)$ is again $\Theta(n^3)$. Strassen found that 7 are enough. With

$$
\begin{aligned}
M_1 &= (A_{11}+A_{22})(B_{11}+B_{22}) & M_5 &= (A_{11}+A_{12})B_{22}\\
M_2 &= (A_{21}+A_{22})B_{11} & M_6 &= (A_{21}-A_{11})(B_{11}+B_{12})\\
M_3 &= A_{11}(B_{12}-B_{22}) & M_7 &= (A_{12}-A_{22})(B_{21}+B_{22})\\
M_4 &= A_{22}(B_{21}-B_{11})
\end{aligned}
$$

the blocks of the product $C = AB$ are

$$
\begin{aligned}
C_{11} &= M_1 + M_4 - M_5 + M_7, & C_{12} &= M_3 + M_5,\\
C_{21} &= M_2 + M_4, & C_{22} &= M_1 - M_2 + M_3 + M_6 .
\end{aligned}
$$

One can be verified in a line: $M_3 + M_5 = A_{11}B_{12} - A_{11}B_{22} + A_{11}B_{22} + A_{12}B_{22} = A_{11}B_{12} + A_{12}B_{22}$. The others are checked in the same way. No step exchanges the order of an $A$ and a $B$, and this matters: the entries are themselves matrices, whose product is not commutative, so an identity that used $AB = BA$ could not be applied recursively.

The recurrence $T(n) = 7T(n/2) + \Theta(n^2)$ gives $\Theta(n^{\log_2 7})$, with $\log_2 7 \approx 2.807$.

**Example.** For

$$
A = \begin{pmatrix}1&2\\3&4\end{pmatrix}, \qquad B = \begin{pmatrix}5&6\\7&8\end{pmatrix}
$$

the seven products are $M_1 = 5\cdot 13 = 65$, $M_2 = 7 \cdot 5 = 35$, $M_3 = 1\cdot(-2) = -2$, $M_4 = 4 \cdot 2 = 8$, $M_5 = 3 \cdot 8 = 24$, $M_6 = 2 \cdot 11 = 22$, $M_7 = (-2)\cdot 15 = -30$. Then $C_{11} = 65 + 8 - 24 - 30 = 19$, $C_{12} = 22$, $C_{21} = 43$, $C_{22} = 65 - 35 - 2 + 22 = 50$, the same as by the definition.

## Numbers as polynomials: the Fourier transform

A number is the value of a polynomial at the base: $1234 = A(10)$ with $A(t) = 4 + 3t + 2t^2 + t^3$. To multiply two numbers, multiply the polynomials and then propagate the carries, which takes linear time. A product of degree less than $N$ is determined by its values at $N$ distinct points, and values are multiplied point by point, with only $N$ products. Karatsuba's method is itself of this kind: $P$, $Q$ and $R$ are the values of the product of $at+b$ and $ct+d$ at infinity (the leading coefficient), at $0$ and at $1$.

In general, evaluating and interpolating at $N$ arbitrary points by the direct formulas takes about $N^2$ operations, which gains nothing. At the $N$-th roots of unity both are discrete Fourier transforms, which the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) computes with $O(N \log N)$ operations. So the steps are: transform both lists of digits, padded with zeros to a length $N \ge 2n$; multiply the values; transform back; round to integers; carry.

For $12 \times 34$ the coefficients, lowest first, are $(2,1)$ and $(4,3)$, and their product is $(8, 10, 3)$. Carrying turns $8 + 10\cdot 10 + 3 \cdot 100$ into $408$.

The count $O(n \log n)$ refers to operations on numbers of fixed precision. For unlimited $n$ the precision must grow too. Schönhage and Strassen, in 1971, replaced the complex numbers with exact modular arithmetic and obtained $O(n \log n \log\log n)$ operations on bits.

## Common mistakes

The asymptotic order does not say which method is faster at a given size. Karatsuba and Strassen do more additions and handle more memory, so real programs use the direct method below a threshold found by measurement, as the code above does with its base case.

Forgetting that $a+b$ can be one digit longer than its parts is a frequent error in programs with fixed-size arrays. So is forgetting the padding in the Fourier method: without it the high coefficients wrap round and add to the low ones, because the transform computes a cyclic product.

With floating point entries, Strassen's additions and subtractions can lose more accuracy than the direct product, particularly when entries differ greatly in size. In the Fourier method the rounding to integers is right only while the error is below one half, which limits the length and the size of the digits.

## Where this leads

The method behind all three algorithms is to find an algebraic identity with fewer products and let the recursion amplify it. Modular exponentiation with large keys, computer algebra and the exact arithmetic of long decimals rely on fast multiplication of integers. A line of later work applies the same search to larger blocks and more pieces, lowering the exponent further at the price of larger hidden constants. For matrices, inversion and the solution of linear systems have the same exponent as the product, so any improvement carries over to them.
