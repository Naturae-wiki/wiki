---
id: discrete-mathematics/number-theory/euclidean-algorithm
title: Euclidean algorithm
summary: Finding the greatest common divisor by repeated remainders, with Bézout coefficients and the number of steps needed.
prerequisites: [discrete-mathematics/number-theory/divisibility-and-prime-numbers]
tags: [number-theory, algorithms, greatest-common-divisor]
aliases: [algoritmo di Euclide, massimo comun divisore, identità di Bézout]
references:
  - title: "Euclidean algorithm for computing the greatest common divisor"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/euclid-algorithm.md
    license: CC-BY-SA-4.0
    note: Checked the rule for the remainder, Lamé's theorem with consecutive Fibonacci numbers as worst case, and the formula for the lcm.
  - title: "Extended Euclidean Algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/extended-euclid-algorithm.md
    license: CC-BY-SA-4.0
    note: Checked the iterative computation of the coefficients and its invariants.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

What is the largest square tile that covers a floor of 414 by 162 centimetres exactly, without cutting? The side must divide both numbers, so we want their greatest common divisor. One could factor both numbers and compare the lists of primes, but no fast method is known for factoring large numbers. The Euclidean algorithm avoids factoring. It replaces the pair of numbers by a smaller pair with the same common divisors, over and over, until the answer is in plain view. It appears in Euclid's *Elements*, from about 300 BC, and is still the standard method.

## The greatest common divisor

Let $a$ and $b$ be integers, not both zero. A common divisor of $a$ and $b$ is an integer that divides both. There are finitely many, since a divisor of a non-zero number is no larger than that number in absolute value, and 1 is one of them. The largest is the **greatest common divisor** $\gcd(a, b)$. If it equals 1, the numbers are **coprime**. For $a > 0$ we have $\gcd(a, 0) = a$, because every integer divides 0.

The algorithm rests on one fact. Divide $a$ by $b > 0$ with [remainder](divisibility-and-prime-numbers.md), $a = qb + r$ with $0 \le r < b$. Then

$$
\gcd(a, b) = \gcd(b, r) .
$$

To see why, let $d$ divide $a$ and $b$. Then $d$ divides $a - qb = r$. Conversely, if $d$ divides $b$ and $r$, it divides $qb + r = a$. So the pairs $(a, b)$ and $(b, r)$ have exactly the same common divisors, and in particular the same largest one.

## The algorithm on an example

Repeat the replacement until the second number is 0; the first is then the answer. For the floor:

$$
\begin{aligned}
414 &= 2\cdot 162 + 90\\
162 &= 1\cdot 90 + 72\\
90 &= 1\cdot 72 + 18\\
72 &= 4\cdot 18 + 0
\end{aligned}
$$

The last non-zero remainder is 18, so $\gcd(414, 162) = \gcd(18, 0) = 18$. The factorisations confirm it: $414 = 2\cdot 3^2\cdot 23$ and $162 = 2\cdot 3^4$ share $2\cdot 3^2 = 18$.

The divisions can be seen on the floor itself. Cut off the largest possible squares, then do the same with the rectangle that is left, until nothing remains. The number of squares of each size is a quotient, and the side of the last square is the greatest common divisor.

![A rectangle of 414 by 162 cut greedily into squares. The numbers of squares, 2, 1, 1 and 4, are the quotients of the four divisions, and the smallest side, 18, is the greatest common divisor.](../../../figures/discrete-mathematics/number-theory/euclid-squares.svg)

The procedure must stop, because the remainders are non-negative integers and each is smaller than the one before. It does not matter which number is written first: if $a < b$, the first division has quotient 0 and exchanges them.

## Bézout coefficients

**Theorem (Bézout's identity).** If $a, b \ge 0$ are not both zero, there are integers $s$ and $t$ with

$$
\gcd(a, b) = sa + tb .
$$

*Proof.* We show that every number appearing in the algorithm is a combination of $a$ and $b$ with integer coefficients. The first two are: $a = 1\cdot a + 0\cdot b$ and $b = 0\cdot a + 1\cdot b$. If two consecutive ones are $r' = s'a + t'b$ and $r = sa + tb$, the next is

$$
r' - qr = (s' - qs)\,a + (t' - qt)\,b ,
$$

again a combination. The greatest common divisor is one of these numbers. $\square$

The proof is also a method, the **extended Euclidean algorithm**: carry $s$ and $t$ along with each remainder and update them by the same rule. For 414 and 162:

| $r$ | $q$ | $s$ | $t$ |
|---|---|---|---|
| 414 | | 1 | 0 |
| 162 | 2 | 0 | 1 |
| 90 | 1 | 1 | −2 |
| 72 | 1 | −1 | 3 |
| 18 | 4 | 2 | −5 |

Each new row is the row two above minus $q$ times the row above, where $q$ is the quotient written in the row above. The last line says $18 = 2\cdot 414 - 5\cdot 162 = 828 - 810$.

```python
def extended_gcd(a, b):
    s0, t0, s1, t1 = 1, 0, 0, 1
    while b != 0:
        q = a // b
        a, b = b, a - q * b
        s0, s1 = s1, s0 - q * s1
        t0, t1 = t1, t0 - q * t1
    return a, s0, t0

print(extended_gcd(414, 162))
```

```output
(18, 2, -5)
```

The coefficients are not unique. Adding $162/18 = 9$ to $s$ and subtracting $414/18 = 23$ from $t$ changes nothing in the sum, so $11\cdot 414 - 28\cdot 162 = 18$ as well.

## What the identity gives

Bézout's identity is often more useful than the number $\gcd(a, b)$ alone.

First, every common divisor of $a$ and $b$ divides $sa + tb$, so it divides the greatest one. "Greatest" can thus be read in the sense of divisibility, not only of size.

Second, the equation $ax + by = c$ has a solution in integers exactly when $g = \gcd(a, b)$ divides $c$. The left side is always a multiple of $g$, so the condition is necessary; and if $c = kg$, then $x = ks$, $y = kt$ is a solution. With notes of 414 and 162 units one could pay 36, giving change, but never 20.

Third, **if $d \mid ab$ and $\gcd(d, a) = 1$, then $d \mid b$.** Write $1 = sd + ta$ and multiply by $b$: $b = sdb + tab$. Both terms are divisible by $d$. For a prime $d$ this is Euclid's lemma, proved here without unique factorisation.

The least common multiple of two positive integers follows too: $\operatorname{lcm}(a, b) = ab/\gcd(a, b)$. For each prime, the gcd takes the smaller of the two exponents and the lcm the larger, and the two add up to the exponent in $ab$. So $\operatorname{lcm}(414, 162) = 414\cdot 162/18 = 3726$.

## How many divisions are needed

The remainders shrink fast. If $a \ge b > 0$, then $a \bmod b < a/2$: when $b \le a/2$ the remainder is below $b$, and when $b > a/2$ the quotient is 1 and the remainder is $a - b < a/2$. So each number is less than half the one two places before it, and the number of divisions grows at most like the logarithm of the smaller number.

The exact worst case is known. Let $F_1 = F_2 = 1$ and $F_{k+2} = F_{k+1} + F_k$ be the Fibonacci numbers.

**Theorem (Lamé).** If $a > b \ge 1$ and the algorithm makes $k$ divisions, then $a \ge F_{k+2}$ and $b \ge F_{k+1}$.

*Proof.* For $k = 1$: $b \ge 1 = F_2$ and $a \ge 2 = F_3$. Let $k \ge 2$. The first division leads to the pair $(b, r)$ with $b > r \ge 1$, which needs $k - 1$ divisions. By induction $b \ge F_{k+1}$ and $r \ge F_k$. The quotient is at least 1, so $a \ge b + r \ge F_{k+1} + F_k = F_{k+2}$. $\square$

Consecutive Fibonacci numbers reach the limit, since all their quotients are 1 until the last. For instance $(8, 5) \to (5, 3) \to (3, 2) \to (2, 1) \to (1, 0)$ takes four divisions, and $8 = F_6$, $5 = F_5$.

Since $F_{k+1} \ge \varphi^{k-1}$ with $\varphi = (1+\sqrt5)/2$ (by induction, using $\varphi^2 = \varphi + 1$), it follows that $k \le 1 + \log_\varphi b$. As $\log_\varphi 10 \approx 4.785 < 5$, **for $a > b$ the number of divisions is at most five times the number of decimal digits of $b$.** For $b < 100$ the limit of 10 is reached, by $144$ and $89$. Two numbers of 300 digits need at most 1500 divisions, whereas their factorisation may be out of reach.

## Common mistakes

**Returning the wrong number.** The answer is the last non-zero remainder, not the last quotient and not the final 0. If the very first division leaves 0, as for 12 and 4, there is no such remainder, and the answer is the divisor, 4.

**Confusing coprime with prime.** The numbers 8 and 9 are coprime, although neither is prime.

**Reading more into $sa + tb = c$ than it says.** Such an equation shows only that $\gcd(a, b)$ divides $c$. It proves $\gcd(a, b) = c$ if $c = 1$, or if $c$ is also known to be a positive common divisor.

**Overflow and sign.** In a language with fixed-size integers, compute the lcm as $(a/g)\cdot b$ and not $(a\cdot b)/g$, because the product may not fit. With negative inputs the result may come out negative, depending on how the language defines the remainder; take absolute values first.

## Where this leads

In modular arithmetic the Bézout coefficients become inverses: they are what allows division by $a$ when only remainders are kept. The same coefficients combine remainders in the Chinese remainder theorem and produce the private key in RSA. The method also works for polynomials with coefficients in a field, with the degree in place of the size.
