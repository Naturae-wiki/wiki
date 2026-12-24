---
id: discrete-mathematics/number-theory/chinese-remainder-theorem
title: Chinese remainder theorem
summary: Remainders modulo pairwise coprime numbers determine a number modulo their product, and can be prescribed at will.
prerequisites: [discrete-mathematics/number-theory/modular-arithmetic]
tags: [number-theory, congruences, algorithms]
aliases: [teorema cinese del resto, teorema cinese dei resti]
references:
  - title: "Chinese Remainder Theorem"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/chinese-remainder-theorem.md
    license: CC-BY-SA-4.0
    note: Checked the statement, the stepwise and direct solutions, the example with 3, 5 and 7, the case of moduli that are not coprime and Garner's algorithm.
  - title: "Euler's totient function"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/phi-function.md
    license: CC-BY-SA-4.0
    note: Checked that the totient is multiplicative and how this follows from the theorem.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An old Chinese puzzle asks for a number of objects. Counted by threes, two are left over; counted by fives, three are left over; counted by sevens, two are left over. How many are there? One answer is 23. Another is 128, and all the others are obtained by adding or subtracting 105, which is $3\cdot 5\cdot 7$. The Chinese remainder theorem says that this always happens. When the moduli have no common factors, any combination of remainders is possible, and it fixes the number up to multiples of the product. A single calculation with a large modulus can then be replaced by several independent ones with small moduli.

## Statement

Let $m_1, \dots, m_k$ be positive integers that are **pairwise coprime**: $\gcd(m_i, m_j) = 1$ whenever $i \ne j$. Let $M = m_1 m_2 \cdots m_k$.

**Theorem.** For any integers $a_1, \dots, a_k$ the system

$$
x \equiv a_1 \pmod{m_1}, \quad x \equiv a_2 \pmod{m_2}, \quad \dots, \quad x \equiv a_k \pmod{m_k}
$$

has a solution, and any two solutions are congruent modulo $M$.

So there is exactly one solution among $0, 1, \dots, M - 1$, and the others differ from it by multiples of $M$.

## Two moduli: a picture and a proof

Take $m = 3$ and $n = 5$. Write each number $x$ from 0 to 14 in a table, in row $x \bmod 3$ and column $x \bmod 5$. From one number to the next the position moves one row down and one column to the right, and re-enters on the opposite side when it leaves the table. The left part of the figure shows the result: 15 numbers, 15 cells, none empty and none used twice.

![Each number from 0 upwards is written in the row and column given by its two remainders. For the coprime moduli 3 and 5, on the left, the numbers 0 to 14 fill every cell once; the thick cell shows that the remainders 2 and 3 belong to 8. For 4 and 6, on the right, the path closes after 12 steps and half of the cells stay empty.](../../../figures/discrete-mathematics/number-theory/remainder-tables.svg)

**Uniqueness.** Let $m$ and $n$ be coprime and let $x$ and $y$ have the same two remainders. Then $m$ and $n$ both divide $x - y$. Write $x - y = mt$. Since $n \mid mt$ and $m$ has an inverse modulo $n$, multiplying $mt \equiv 0$ by that inverse gives $t \equiv 0 \pmod n$. So $mn$ divides $x - y$.

**Existence, by counting.** By uniqueness, the $mn$ numbers $0, \dots, mn - 1$ give $mn$ different pairs of remainders. There are only $m\cdot n$ possible pairs, so every pair occurs. $\square$

This proves the theorem for two moduli without showing how to find $x$ except by search. For more moduli, combine the first two congruences into one modulo $m_1 m_2$, then add the third, and so on. This works because $m_1 m_2$ is coprime to $m_3$: a prime that divides both would divide $m_1$ or $m_2$ as well as $m_3$.

## Solving step by step

The constructive version uses one [modular inverse](modular-arithmetic.md) per step. To solve $x \equiv a \pmod m$ and $x \equiv b \pmod n$, write $x = a + ms$, which satisfies the first congruence for every integer $s$. The second one becomes

$$
ms \equiv b - a \pmod n, \qquad\text{so}\qquad s \equiv (b - a)\, m^{-1} \pmod n ,
$$

where $m^{-1}$ is the inverse of $m$ modulo $n$.

**Example.** The puzzle asks for $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$ and $x \equiv 2 \pmod 7$.

1. Put $x = 2 + 3s$. Then $3s \equiv 1 \pmod 5$. The inverse of 3 modulo 5 is 2, so $s = 2$ and $x \equiv 8 \pmod{15}$, as in the marked cell of the figure.
2. Put $x = 8 + 15t$. Then $15t \equiv 2 - 8 = -6 \equiv 1 \pmod 7$. As $15 \equiv 1$, $t = 1$ and $x \equiv 23 \pmod{105}$.

Check: $23 = 7\cdot 3 + 2 = 4\cdot 5 + 3 = 3\cdot 7 + 2$.

```python
def crt(remainders, moduli):
    x, m = 0, 1
    for a, n in zip(remainders, moduli):
        s = (a - x) * pow(m, -1, n) % n
        x, m = x + m * s, m * n
    return x, m

print(crt([2, 3, 2], [3, 5, 7]))
```

```output
(23, 105)
```

After each round, `x` satisfies all the congruences treated so far, `m` is the product of their moduli and $0 \le x < m$. The bound is kept because $s \le n - 1$ gives $x + ms \le (m-1) + m(n-1) = mn - 1$. For moduli that are not pairwise coprime, `pow` finds no inverse at some step and raises an error.

## A formula for all remainders at once

If many systems with the same moduli must be solved, it pays to prepare building blocks. Let $M_i = M/m_i$, the product of the other moduli. It is coprime to $m_i$, so it has an inverse $N_i$ modulo $m_i$. The number $e_i = M_i N_i$ is congruent to 1 modulo $m_i$ and to 0 modulo every other $m_j$, because $m_j \mid M_i$. Therefore

$$
x \equiv a_1 e_1 + a_2 e_2 + \dots + a_k e_k \pmod M
$$

solves the system: modulo $m_i$ all terms vanish except $a_i e_i \equiv a_i$.

For the moduli 3, 5, 7 the products $M_i$ are 35, 21 and 15. Modulo 3, $35 \equiv 2$ has the inverse 2; the other two are congruent to 1 already. So $e_1 = 70$, $e_2 = 21$, $e_3 = 15$, and

$$
x \equiv 2\cdot 70 + 3\cdot 21 + 2\cdot 15 = 233 = 2\cdot 105 + 23 ,
$$

in agreement with the first method. For remainders 1, 1, 1 the formula gives $106 \equiv 1$, as it must.

## Arithmetic on remainders

The correspondence between $x$ and its remainders respects addition and multiplication: the remainder of $xy$ modulo $m_i$ depends only on the remainders of $x$ and $y$ modulo $m_i$. So a computation modulo $M$ can be split into $k$ computations that do not interact, and reassembled at the end.

**Example.** The moduli 99, 100 and 101 are pairwise coprime, with product 999,900. To multiply 321 by 456, take the remainders $(24, 21, 18)$ and $(60, 56, 52)$ and multiply them place by place. The products 1440, 1176 and 936 reduce to $(54, 76, 27)$. The number below 999,900 with these remainders is 146,376, which is the product. The answer is right because we know in advance that the product is less than $M$. With a larger product, the method would return only its remainder modulo $M$.

```python
moduli = [99, 100, 101]
product = [321 % m * (456 % m) % m for m in moduli]
print(product, crt(product, moduli)[0], 321 * 456)
```

```output
[54, 76, 27] 146376 146376
```

This is used to work with very large integers as lists of machine-sized remainders. RSA decryption uses it too. The holder of the secret primes $p$ and $q$ computes the power modulo $p$ and modulo $q$ and combines the two results. The numbers have half the length, so with ordinary long multiplication each product costs about a quarter. The exponents can be shortened to half the length as well. Two exponentiations at one eighth of the cost make the whole about four times cheaper.

## Counting coprime residues

A number $x$ is coprime to $mn$ exactly when it is coprime to $m$ and to $n$, and $\gcd(x, m)$ depends only on $x \bmod m$. In the table for coprime $m$ and $n$, the residues coprime to $mn$ are thus the cells in which the row is coprime to $m$ and the column is coprime to $n$. There are $\varphi(m)$ such rows and $\varphi(n)$ such columns, where $\varphi$ counts coprime residues. Hence

$$
\varphi(mn) = \varphi(m)\,\varphi(n) \qquad \text{if } \gcd(m, n) = 1 .
$$

For 3 and 5, crossing out row 0 and column 0 leaves $2\cdot 4 = 8$ cells, which contain 1, 2, 4, 7, 8, 11, 13 and 14.

## Moduli with a common factor

If $g = \gcd(m, n) > 1$, the remainders are no longer independent. Any $x$ with $x \equiv a \pmod m$ and $x \equiv b \pmod n$ satisfies both modulo $g$, so $a \equiv b \pmod g$ is necessary. It is also sufficient: the congruence $ms \equiv b - a \pmod n$ has solutions exactly when $g \mid b - a$, and then $s$ is determined modulo $n/g$. So $x$ is determined modulo $mn/g$, the least common multiple of $m$ and $n$.

In the right part of the figure, with moduli 4 and 6, a cell is filled only if row and column are both even or both odd. The system $x \equiv 3 \pmod 4$, $x \equiv 5 \pmod 6$ has the solution 11, unique modulo 12. The system $x \equiv 2 \pmod 4$, $x \equiv 5 \pmod 6$ has none, since $x$ would be both even and odd.

## Common mistakes

**Asking only that the moduli have no factor common to all.** The numbers 6, 10 and 15 have greatest common divisor 1, but no two of them are coprime. The system $x \equiv 0 \pmod 6$, $x \equiv 1 \pmod{10}$ already has no solution.

**Expecting one integer.** The solution is a residue class modulo $M$. Only extra information, such as $0 \le x < M$, selects a number.

**Using the inverse of the wrong number.** In $s \equiv (b-a)m^{-1}$ the inverse of $m$ is taken modulo $n$, the *other* modulus. Modulo $m$ it does not exist, unless $m = 1$.

## Where this leads

The multiplicative property completes the computation of $\varphi$ needed for [Euler's theorem](fermat-and-euler-theorems.md). The same pattern, in which residues modulo a product correspond to tuples of residues, returns for polynomials: there, prescribing remainders modulo $x - x_i$ means prescribing the values at the points $x_i$, and the building blocks $e_i$ are those of Lagrange interpolation.
