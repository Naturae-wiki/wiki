---
id: discrete-mathematics/number-theory/modular-arithmetic
title: Modular arithmetic
summary: Arithmetic on remainders, congruences, inverses and fast modular exponentiation.
prerequisites: [discrete-mathematics/number-theory/euclidean-algorithm, discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders]
tags: [number-theory, congruences, algorithms]
aliases: [aritmetica modulare, congruenze, classi di resto]
references:
  - title: "Modular Multiplicative Inverse"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/module-inverse.md
    license: CC-BY-SA-4.0
    note: Checked when an inverse exists and how the extended Euclidean algorithm finds it.
  - title: "Linear Congruence Equation"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/linear_congruence_equation.md
    license: CC-BY-SA-4.0
    note: Checked the condition for solutions and their number, gcd(a, n).
  - title: "Binary Exponentiation"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/binary-exp.md
    license: CC-BY-SA-4.0
    note: Checked exponentiation by squaring and its logarithmic number of multiplications.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

If today is Thursday, what day will it be in 100 days? Nobody counts through the calendar. Every 7 days the week repeats, 100 is 14 weeks and 2 days, so it will be Saturday. In this question the numbers 2, 9 and 100 behave alike, because they leave the same remainder on division by 7. Modular arithmetic takes that seriously: it calculates with remainders alone and throws the quotients away. Addition and multiplication survive intact, numbers never grow beyond a fixed size, and only division needs care.

## Congruence

Fix an integer $n \ge 1$, the **modulus**. Two integers $a$ and $b$ are **congruent modulo $n$**, written

$$
a \equiv b \pmod n ,
$$

if $n$ divides $a - b$. Equivalently, $a$ and $b$ leave the same remainder on division by $n$. For if $a = qn + r$ and $b = q'n + r'$ with remainders between 0 and $n-1$, then $n \mid a - b$ exactly when $n \mid r - r'$, and since $|r - r'| < n$ this means $r = r'$.

Congruence modulo $n$ is an [equivalence relation](../logic-and-proof/equivalence-relations-and-partial-orders.md), so it splits the integers into classes. There are $n$ of them, one for each remainder $0, 1, \dots, n-1$. The set of classes is written $\mathbb{Z}/n\mathbb{Z}$, or $\mathbb{Z}_n$. We name a class by its remainder and write $a \bmod n$ for the remainder itself. Note the two uses of the word: "$\equiv \pmod n$" is a relation between numbers, "$\bmod$" is an operation that returns a number.

## Sums and products respect congruence

**Theorem.** If $a \equiv a'$ and $b \equiv b' \pmod n$, then $a + b \equiv a' + b'$, $a - b \equiv a' - b'$ and $ab \equiv a'b' \pmod n$.

*Proof.* Write $a = a' + kn$ and $b = b' + ln$. Then $a \pm b = a' \pm b' + (k \pm l)n$, and

$$
ab = a'b' + (a'l + b'k + kln)\,n . \qquad \square
$$

So in a long computation of sums and products any intermediate result can be replaced by its remainder. For example, to find $47\cdot 38 + 95$ modulo 9, use $47 \equiv 2$, $38 \equiv 2$ and $95 \equiv 5$, which gives $2\cdot 2 + 5 = 9 \equiv 0$. The full value is $1881 = 9\cdot 209$, in agreement.

A power is a repeated product, so $a \equiv a'$ also gives $a^k \equiv (a')^k$ for $k \ge 0$. Since $10 \equiv 1 \pmod 9$, every power of 10 is congruent to 1, and a decimal number is congruent modulo 9 to the sum of its digits. That is the old test for divisibility by 9: $1 + 8 + 8 + 1 = 18$. In the same way $10 \equiv -1 \pmod{11}$, so modulo 11 the digits are added with alternating signs, starting from the units: $1 - 8 + 8 - 1 = 0$, and indeed $1881 = 11\cdot 171$.

## Inverses

An **inverse** of $a$ modulo $n$ is an integer $x$ with $ax \equiv 1 \pmod n$. It does the job of $1/a$: to divide by $a$, multiply by $x$. For $n = 10$, the inverse of 3 is 7, because $21 \equiv 1$. The number 4 has none, because $4x$ is even and never ends in 1.

**Theorem.** The integer $a$ has an inverse modulo $n$ if and only if $\gcd(a, n) = 1$. The inverse is unique modulo $n$.

*Proof.* If $ax \equiv 1$, then $ax - 1 = kn$, so $1 = ax - kn$. Any common divisor of $a$ and $n$ divides the right side, hence divides 1. Conversely, if $\gcd(a, n) = 1$, Bézout's identity gives $sa + tn = 1$, so $sa \equiv 1$ and $s$ is an inverse. If $x$ and $y$ are both inverses, then $x \equiv x(ay) = (xa)y \equiv y$. $\square$

The proof tells how to compute it: run the extended [Euclidean algorithm](euclidean-algorithm.md) and keep the coefficient of $a$.

**Example.** Find the inverse of 17 modulo 60. The divisions are $60 = 3\cdot 17 + 9$, $17 = 1\cdot 9 + 8$ and $9 = 1\cdot 8 + 1$. Working back,

$$
1 = 9 - 8 = 2\cdot 9 - 17 = 2\cdot(60 - 3\cdot 17) - 17 = 2\cdot 60 - 7\cdot 17 .
$$

So the inverse is $-7 \equiv 53$. Check: $17\cdot 53 = 901 = 15\cdot 60 + 1$.

When $n$ is a prime $p$, every $a$ not divisible by $p$ is coprime to $p$. Then every non-zero class has an inverse, and all four operations work as they do for fractions. For composite $n$ they do not, and the product of two non-zero classes may even be zero, as in $4\cdot 5 = 20 \equiv 0 \pmod{10}$.

## Linear congruences

The figure compares multiplication by 3 and by 4 modulo 10.

![Multiplication by 3 and by 4 on the residues modulo 10. Since 3 is coprime to 10, the map on the left hits each residue once and can be undone. On the right only the even residues, shaded, are reached, each from two values of x; the thick arrows show the two solutions 4 and 9 of 4x ≡ 6.](../../../figures/discrete-mathematics/number-theory/multiplication-mod-ten.svg)

To solve $ax \equiv b \pmod n$, let $g = \gcd(a, n)$. The congruence says $ax - b$ is a multiple of $n$, that is, $ax + ny = b$ for some integer $y$. This has a solution only if $g \mid b$. In that case divide everything by $g$:

$$
\frac{a}{g}\,x \equiv \frac{b}{g} \pmod{\frac{n}{g}} .
$$

Now $a/g$ and $n/g$ are coprime, so there is one solution $x_0$ modulo $n/g$. Modulo $n$ it splits into the $g$ solutions $x_0, x_0 + n/g, \dots, x_0 + (g-1)n/g$.

For $4x \equiv 6 \pmod{10}$ we have $g = 2$, which divides 6. The reduced congruence is $2x \equiv 3 \pmod 5$. The inverse of 2 modulo 5 is 3, so $x \equiv 9 \equiv 4 \pmod 5$, and the solutions modulo 10 are 4 and 9. Indeed $16 \equiv 36 \equiv 6$. The congruence $4x \equiv 7 \pmod{10}$ has no solution. With 3 in place of 4 there is always exactly one: $3x \equiv 7$ gives $x \equiv 7\cdot 7 = 49 \equiv 9$.

The same argument gives the **cancellation rule**: from $ca \equiv cb \pmod n$ one may conclude $a \equiv b \pmod{n/\gcd(c, n)}$, and modulo the full $n$ only if $c$ is coprime to $n$.

## Fast exponentiation

Cryptography needs powers such as $a^e \bmod n$ with exponents of hundreds of digits. Multiplying $e$ times is hopeless. Writing $e$ in binary helps, because the powers $a, a^2, a^4, a^8, \dots$ are obtained by squaring again and again, and $a^e$ is the product of those that correspond to the ones in the binary form of $e$.

Take $7^{41} \bmod 23$, with $41 = 32 + 8 + 1$. Reducing at each step,

$$
7^2 = 49 \equiv 3,\quad 7^4 \equiv 9,\quad 7^8 \equiv 81 \equiv 12,\quad 7^{16} \equiv 144 \equiv 6,\quad 7^{32} \equiv 36 \equiv 13 .
$$

So $7^{41} = 7^{32}\cdot 7^8\cdot 7 \equiv 13\cdot 12\cdot 7$. Since $12\cdot 7 = 84 \equiv 15$ and $15\cdot 13 = 195 \equiv 11$, the result is 11. That took 5 squarings and 2 products instead of 40 multiplications.

```python
def power(a, e, n):
    result, square = 1 % n, a % n
    while e > 0:
        if e % 2 == 1:
            result = result * square % n
        square = square * square % n
        e //= 2
    return result

print(power(7, 41, 23), pow(7, 41, 23), pow(17, -1, 60))
```

```output
11 11 53
```

The loop keeps the quantity $\text{result}\cdot\text{square}^e \bmod n$ unchanged: for odd $e$ one factor moves into the result, and then $\text{square}^{e}$ with even $e$ equals $(\text{square}^2)^{e/2}$. It starts as $a^e$ and ends, with $e = 0$, as the result. The number of rounds is the number of binary digits of $e$, which is $\lfloor\log_2 e\rfloor + 1$ for $e \ge 1$, with at most two multiplications in each. All numbers stay below $n^2$. Python's built-in `pow` does the same job and, from version 3.8, also finds inverses.

## Common mistakes

**Reducing the exponent.** The theorem on sums and products does not cover exponents. Modulo 5 we have $6 \equiv 1$, but $2^6 = 64 \equiv 4$ while $2^1 = 2$. Exponents follow a different modulus, described by Euler's theorem.

**Cancelling a factor that is not coprime to $n$.** From $4\cdot 4 \equiv 4\cdot 9 \pmod{10}$ it does not follow that $4 \equiv 9 \pmod{10}$, only that $4 \equiv 9 \pmod 5$.

**Negative remainders in programs.** On this page remainders lie between 0 and $n - 1$, and Python's `%` agrees for a positive modulus: `-7 % 3` is 2. In C the same expression is $-1$, because division truncates towards zero. Adding $n$ to a negative result repairs it.

**Comparing sizes.** Classes have no useful order. The statement $8 > 1$ becomes meaningless modulo 7, where 8 and 1 are the same class.

## Where this leads

The powers of $a$ modulo $n$ eventually repeat; Fermat's little theorem and Euler's theorem say more about the period, and RSA is built on them. The Chinese remainder theorem reassembles a number from its remainders for several moduli. Arithmetic modulo a prime is the simplest finite field. In computing, hash functions map keys to table positions by a remainder, and unsigned 32-bit integers in C work modulo $2^{32}$.
