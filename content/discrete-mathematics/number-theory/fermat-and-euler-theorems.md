---
id: discrete-mathematics/number-theory/fermat-and-euler-theorems
title: Fermat's little theorem and Euler's theorem
summary: Powers of a number coprime to n repeat modulo n with a period that divides Euler's totient of n, the fact behind RSA.
prerequisites: [discrete-mathematics/number-theory/modular-arithmetic]
tags: [number-theory, congruences, cryptography]
aliases: [piccolo teorema di Fermat, teorema di Eulero, funzione di Eulero]
references:
  - title: "Euler's totient function"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/phi-function.md
    license: CC-BY-SA-4.0
    note: Checked the formulas for the totient, both theorems, the reduction of exponents and that the order divides the totient.
  - title: "Modular Multiplicative Inverse"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/module-inverse.md
    license: CC-BY-SA-4.0
    note: Checked the inverse as a power, with exponent p - 2 for a prime modulus and phi(m) - 1 in general.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The last digits of the powers of 3 are 3, 9, 7, 1, 3, 9, 7, 1, and so on for ever. There are only ten possible last digits, so some repetition is unavoidable. What is less obvious is that a multiple of the cycle length can be written down without computing any power. If $a$ has no factor in common with $n$, the powers of $a$ modulo $n$ return to 1 after a number of steps that depends on $n$ alone. That number is easy to compute from the factorisation of $n$, and for large $n$ no practical way of finding it without the factors is known. The RSA cryptosystem rests on this.

## Fermat's little theorem

**Theorem.** If $p$ is prime and $a$ is an integer not divisible by $p$, then

$$
a^{p-1} \equiv 1 \pmod p .
$$

*Proof.* Consider the non-zero residues $1, 2, \dots, p-1$ and multiply each by $a$. None of the products is divisible by $p$, because $p$ is prime and divides neither factor. No two of them are congruent: if $ax \equiv ay$, multiplying by the [inverse](modular-arithmetic.md) of $a$ gives $x \equiv y$. So the products $a, 2a, \dots, (p-1)a$ are, modulo $p$, the numbers $1, \dots, p-1$ in some other order. Multiplying all of them together,

$$
a^{p-1}\cdot (1\cdot 2\cdots (p-1)) \equiv 1\cdot 2\cdots (p-1) \pmod p .
$$

The product $1\cdot 2\cdots(p-1)$ is not divisible by $p$, so it can be cancelled. $\square$

With $p = 7$ and $a = 3$ the products $3, 6, 9, 12, 15, 18$ reduce to $3, 6, 2, 5, 1, 4$: each non-zero residue once. And $3^6 = 729 = 7\cdot 104 + 1$.

Multiplying by $a$ gives the equivalent form $a^p \equiv a \pmod p$, which is true for every integer $a$, since both sides are 0 when $p \mid a$.

## Euler's totient

For a composite modulus the proof breaks where it cancels, because not every non-zero residue has an inverse. The remedy is to keep only those that do. **Euler's totient** $\varphi(n)$ is the number of integers from 1 to $n$ that are coprime to $n$. For $n = 15$ they are $1, 2, 4, 7, 8, 11, 13, 14$, so $\varphi(15) = 8$.

For a prime, $\varphi(p) = p - 1$. For a prime power, the numbers up to $p^k$ that are *not* coprime to it are the $p^{k-1}$ multiples of $p$, so

$$
\varphi(p^k) = p^k - p^{k-1} .
$$

For a product of two different primes, remove from $1, \dots, pq$ the $q$ multiples of $p$ and the $p$ multiples of $q$. The number $pq$ has been removed twice, so

$$
\varphi(pq) = pq - p - q + 1 = (p-1)(q-1) .
$$

This is a case of a general rule: $\varphi(mn) = \varphi(m)\varphi(n)$ whenever $m$ and $n$ are coprime. It follows from the [Chinese remainder theorem](chinese-remainder-theorem.md) and lets us compute $\varphi$ from any factorisation. For example $\varphi(360) = \varphi(8)\,\varphi(9)\,\varphi(5) = 4\cdot 6\cdot 4 = 96$.

## Euler's theorem

**Theorem.** If $\gcd(a, n) = 1$, then $a^{\varphi(n)} \equiv 1 \pmod n$.

*Proof.* Let $r_1, \dots, r_k$ with $k = \varphi(n)$ be the residues coprime to $n$. A product of two numbers coprime to $n$ is coprime to $n$, so each $a r_i$ is congruent to one of the $r_j$. As before, different $i$ give different $j$, because $a$ has an inverse. So multiplication by $a$ only permutes the list, and

$$
a^k\, r_1 r_2 \cdots r_k \equiv r_1 r_2 \cdots r_k \pmod n .
$$

Each $r_i$ has an inverse, so the common factor cancels. $\square$

For prime $n$ this is Fermat's theorem again. For $n = 10$ we have $\varphi(10) = 4$, which explains the cycle of the last digits: $3^4 = 81$.

## The exact period

The **order** of $a$ modulo $n$ is the smallest $d \ge 1$ with $a^d \equiv 1 \pmod n$. By Euler's theorem it exists if $\gcd(a, n) = 1$. If the powers of $a$ are written in a row, they repeat with period exactly $d$: they return to 1 after $d$ steps, and an earlier repetition $a^i \equiv a^j$ with $0 \le i < j < d$ would give $a^{j-i} \equiv 1$ after cancelling $a^i$, against the choice of $d$.

**The order divides $\varphi(n)$.** Divide: $\varphi(n) = qd + r$ with $0 \le r < d$. Then $1 \equiv a^{\varphi(n)} = (a^d)^q a^r \equiv a^r$. Since $r < d$ and $d$ is the smallest positive exponent that gives 1, $r = 0$. The same division shows more generally that $a^m \equiv 1$ exactly when $d \mid m$.

The figure shows this for $n = 15$ and $a = 2$. The order of 2 is 4, a proper divisor of $\varphi(15) = 8$. The eight residues coprime to 15 fall into two cycles of equal length. That is no accident: starting from any coprime $x$, the sequence $x, 2x, 4x, \dots$ returns to $x$ when $2^m x \equiv x$, that is, when $2^m \equiv 1$. All such cycles have length $d$ and together they contain $\varphi(n)$ numbers, which is a second proof of the divisibility.

![Multiplication by 2 on the residues modulo 15. The eight residues coprime to 15, drawn as white circles, form two cycles of length 4, so the order of 2 divides 8. The others, shaded, form cycles of length 4, 2 and 1 and never reach the number 1.](../../../figures/discrete-mathematics/number-theory/doubling-mod-fifteen.svg)

## Reducing exponents

If $\gcd(a, n) = 1$ and $e \equiv f \pmod{\varphi(n)}$, with $e, f \ge 0$, then $a^e \equiv a^f \pmod n$. Indeed, if $e = f + k\varphi(n)$ with $k \ge 0$, then $a^e = a^f (a^{\varphi(n)})^k \equiv a^f$. So bases are reduced modulo $n$ and exponents modulo $\varphi(n)$.

**Example.** Find the last two digits of $7^{2026}$. Here $n = 100$ and $\varphi(100) = \varphi(4)\varphi(25) = 2\cdot 20 = 40$. Since $2026 = 50\cdot 40 + 26$, we need $7^{26}$. Now $7^2 = 49$ and $7^4 = 2401 \equiv 1$, so the order of 7 is 4 (which divides 40), and $26 = 6\cdot 4 + 2$. The answer is 49.

The theorem also gives inverses: $a\cdot a^{\varphi(n) - 1} \equiv 1$, so $a^{\varphi(n)-1}$ is the inverse of $a$, and $a^{p-2}$ for a prime modulus $p$. The inverse of 3 modulo 7 is $3^5 = 243 \equiv 5$, and $3\cdot 5 = 15 \equiv 1$.

## Why RSA works

Let $n = pq$ with two different primes, and choose $e$ and $d$ with $ed \equiv 1 \pmod{\varphi(n)}$. A message is a number $m$ with $0 \le m < n$. It is encrypted as $c = m^e \bmod n$ and decrypted as $c^d \bmod n$.

**Claim.** $m^{ed} \equiv m \pmod n$ for every $m$.

*Proof.* Write $ed = 1 + k(p-1)(q-1)$. Modulo $p$ there are two cases. If $p \mid m$, both sides are 0. Otherwise $m^{ed} = m\,(m^{p-1})^{k(q-1)} \equiv m$ by Fermat. So $p$ divides $m^{ed} - m$, and in the same way so does $q$. Two different primes that divide a number both appear in its factorisation, hence $pq$ divides it. $\square$

Euler's theorem alone would cover only the $m$ coprime to $n$; working with the two primes covers all.

**Example with small numbers.** Take $p = 3$, $q = 11$, $n = 33$ and $\varphi(n) = 20$. With $e = 3$ we need $d = 7$, as $21 \equiv 1 \pmod{20}$. The message $m = 4$ becomes $4^3 = 64 \equiv 31$. To decrypt, $31 \equiv -2$ and $(-2)^7 = -128 = -4\cdot 33 + 4$, which gives back 4.

```python
from math import gcd

def phi(n):
    return sum(1 for x in range(1, n + 1) if gcd(x, n) == 1)

def order(a, n):
    k, x = 1, a % n
    while x != 1:
        x, k = x * a % n, k + 1
    return k

print(phi(15), [order(a, 15) for a in range(1, 15) if gcd(a, 15) == 1])
print(phi(360), pow(7, 2026, 100))
print(all(pow(pow(m, 3, 33), 7, 33) == m for m in range(33)))
```

```output
8 [1, 4, 2, 4, 4, 2, 4, 2]
96 49
True
```

Anyone may know $n$ and $e$. Whoever knows $p$ and $q$ finds $\varphi(n)$ and then $d$ with the extended Euclidean algorithm. For primes of many hundreds of digits, no efficient way of getting $\varphi(n)$ from $n$ alone on an ordinary computer is publicly known. In fact knowing $\varphi(n)$ reveals the factors, since $p + q = n + 1 - \varphi(n)$ and $pq = n$ determine $p$ and $q$ through a quadratic equation. (Counting coprime numbers one by one, as `phi` does above, is useless for such sizes.) A secure system also needs random padding of the message, which is outside this page.

## Common mistakes

**Forgetting the condition.** Euler's theorem needs $\gcd(a, n) = 1$. For $a = 2$ and $n = 10$, $2^4 = 16 \equiv 6$, not 1. No positive power of an $a$ that shares a factor with $n > 1$ is ever congruent to 1.

**Taking $\varphi(n)$ for the order.** It is a multiple of the order. Modulo 15 no residue has order 8: the listing above shows only 1, 2 and 4.

**Reducing the exponent modulo $n$.** Modulo 7, $3^7 \equiv 3$, whereas reducing the exponent 7 to 0 would give 1.

**Using the converse of Fermat's theorem.** From $a^{n-1} \equiv 1 \pmod n$ it does not follow that $n$ is prime. We have $4^{14} = (4^2)^7 \equiv 1 \pmod{15}$, although 15 is composite.

## Where this leads

The last point can still be turned to use. If $a^{n-1} \not\equiv 1 \pmod n$ for some $a$ not divisible by $n$, then $n$ is certainly composite, even though no factor has been found. This is the starting point of [primality testing](primality-testing.md). In the language of groups, the residues coprime to $n$ form a group of $\varphi(n)$ elements under multiplication. The two cycles of white circles in the figure are the cosets of the subgroup generated by 2, and that the order divides $\varphi(n)$ is a case of Lagrange's theorem.
