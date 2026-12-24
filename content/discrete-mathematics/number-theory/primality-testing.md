---
id: discrete-mathematics/number-theory/primality-testing
title: Primality testing
summary: Deciding whether a number is prime without factoring it, from trial division to the Miller-Rabin test.
prerequisites: [discrete-mathematics/number-theory/fermat-and-euler-theorems]
tags: [number-theory, algorithms, randomised-algorithms]
aliases: [test di primalità, test di Miller-Rabin, test di Fermat]
references:
  - title: "Primality tests"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/primality_tests.md
    license: CC-BY-SA-4.0
    note: Checked trial division, the Fermat and Miller-Rabin tests, the bound of one quarter, Carmichael numbers, the smallest composite passing bases 2, 3, 5, 7, and the 64-bit bases.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To show that a number is composite it seems natural to exhibit a factor. For a number of 300 digits that may be hopeless, yet a computer can tell within a moment whether such a number is composite. It does so by looking for a different kind of evidence. Prime numbers obey certain laws, such as Fermat's little theorem. If a number breaks one of them, it is not prime, even though nobody knows a factor. The reverse conclusion needs more care: a number that obeys the law in a few trials might be a composite in disguise. The art lies in choosing a law that composites cannot obey too often.

## Trial division

If $n > 1$ is composite, then $n = ab$ with $1 < a \le b$, so $a^2 \le n$. Hence $n$ is prime exactly when no integer $d$ with $2 \le d \le \sqrt n$ divides it. For 221 the candidates end at 14, and $221 = 13\cdot 17$ is caught by the last prime among them.

The method is certain and finds a factor, but it is slow. The size of the input is the number of digits of $n$, not $n$ itself. For a number of $b$ bits the loop may run up to about $2^{b/2}$ times. At 64 bits that is some $4\times 10^9$ divisions, and each further pair of bits doubles the work. Trial division by a few small primes remains useful as a first step, since it removes most composites at once.

## The Fermat test

By [Fermat's theorem](fermat-and-euler-theorems.md), if $n$ is prime then $a^{n-1} \equiv 1 \pmod n$ for every $a$ from 1 to $n-1$. So choose such an $a$, the **base**, and compute $a^{n-1} \bmod n$ by [repeated squaring](modular-arithmetic.md). If the result is not 1, $n$ is composite and $a$ is a **Fermat witness**. If it is 1, nothing is proved. When $n$ is composite in spite of the result 1, $a$ is called a **Fermat liar**.

For $n = 91 = 7\cdot 13$ the base 2 is a witness: $2^{90} \equiv 64$. The base 3 is a liar, because $3^6 = 729 = 8\cdot 91 + 1$ and 6 divides 90.

**If a composite $n$ has one witness coprime to it, at least half of the bases are witnesses.** Let $w$ be that witness and let $a_1, \dots, a_k$ be all the liars. Each product $w a_i$ is a witness, because $(wa_i)^{n-1} \equiv w^{n-1}\cdot 1 \not\equiv 1$. The products are different modulo $n$, since $w$ has an inverse. So there are at least as many witnesses as liars.

The trouble is the condition. A **Carmichael number** is a composite $n$ for which every base coprime to $n$ is a liar. The smallest is $561 = 3\cdot 11\cdot 17$. If $a$ is coprime to 561, then $a^2 \equiv 1 \pmod 3$, $a^{10} \equiv 1 \pmod{11}$ and $a^{16} \equiv 1 \pmod{17}$. Since 2, 10 and 16 all divide 560, $a^{560} - 1$ is divisible by 3, 11 and 17, hence by 561. For a Carmichael number whose prime factors are all large, a random base is almost certain to be a liar, and repeating the Fermat test does not help.

## Square roots of one

A second law of primes closes the gap.

**Lemma.** If $p$ is prime and $x^2 \equiv 1 \pmod p$, then $x \equiv 1$ or $x \equiv -1 \pmod p$.

*Proof.* $p$ divides $x^2 - 1 = (x-1)(x+1)$, and a prime that divides a product divides one of the factors. $\square$

For a composite modulus there may be other square roots of 1. Modulo 15, for instance, $4^2 = 16 \equiv 1$. Finding such a root proves that the modulus is composite.

## The Miller-Rabin test

Let $n > 2$ be odd and write $n - 1 = 2^s d$ with $d$ odd, so $s \ge 1$. For a base $a$ consider the chain

$$
a^d,\; a^{2d},\; a^{4d},\; \dots,\; a^{2^s d} = a^{n-1} \pmod n ,
$$

in which each term is the square of the one before. If $n$ is prime, the last term is 1. Go back along the chain from the end. As long as the terms are 1, the term before is a square root of 1 and so is 1 or $-1$. So one of two things happens: all terms are 1, or the last term different from 1 is $-1$. In other words, if $n$ is prime and does not divide $a$, then

$$
a^d \equiv 1 \pmod n \qquad\text{or}\qquad a^{2^r d} \equiv -1 \pmod n \ \text{ for some } 0 \le r < s .
$$

If neither holds, $n$ is composite, and $a$ is a **witness**. If one holds for a composite $n$, $a$ is a **strong liar**.

**Example.** For $n = 41$ we have $40 = 2^3\cdot 5$. With base 3, $3^5 = 243 \equiv 38$, and squaring gives $9$, then $81 \equiv 40 \equiv -1$. The test is passed, as it must be, since 41 is prime.

For $n = 561$ we have $560 = 2^4\cdot 35$. With base 2 the chain is 263, 166, 67, 1, 1. The last term is 1, so the Fermat test is fooled. But 1 is preceded by 67, which is neither 1 nor $560 \equiv -1$. So 561 is composite. As a bonus, $67^2 - 1 = 66\cdot 68$ is divisible by 561 although neither factor is, and $\gcd(66, 561) = 33$ is a proper factor.

![Above, the chains of successive squares for 41 with base 3 and for 561 with base 2. The first reaches 1 through −1, as it must for a prime; the second reaches 1 from 67, which proves that 561 is composite. Below, the share of bases from 1 to n − 1 that are liars: large for the Fermat test on Carmichael numbers, never above one quarter for the Miller-Rabin test.](../../../figures/discrete-mathematics/number-theory/miller-rabin-chains.svg)

```python
import random

def is_witness(a, n):
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return False
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return False
    return True

def probably_prime(n, rounds=40):
    if n < 4:
        return n in (2, 3)
    if n % 2 == 0:
        return False
    return not any(is_witness(random.randrange(2, n - 1), n) for _ in range(rounds))

print([n for n in range(2, 60) if probably_prime(n)])
print(probably_prime(561), probably_prime(2**127 - 1), probably_prime(2**127 + 1))
print(sum(not is_witness(a, 561) for a in range(1, 561)))
```

```output
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]
False True False
10
```

Of the 560 bases, only 10 are strong liars for 561, whereas 320 are Fermat liars.

## How reliable is it?

There is no analogue of Carmichael numbers for this test. A theorem, which we quote without proof, says that for an odd composite $n \ge 9$ at most one quarter of the bases from 1 to $n - 1$ are strong liars. For $n = 9$ the quarter is reached: the liars are 1 and 8. For most composites the share is far smaller.

If the bases are chosen at random and independently, a composite number survives $k$ rounds with probability at most $4^{-k}$. For $k = 40$ this is below $10^{-24}$. The error is one-sided: a prime always passes, and the answer "composite" is always right.

The cost is modest. One round takes at most $2\log_2 n$ modular multiplications, up to rounding. For a number of 1024 bits that is about two thousand multiplications, against up to about $2^{512}$ trial divisions.

For numbers of limited size, exhaustive computation has shown that a few fixed bases leave no composite undetected. The bases 2, 3, 5 and 7 are enough for all $n$ below $3{,}215{,}031{,}751 = 151\cdot 751\cdot 28351$, the smallest composite that passes all four, and the first twelve primes, 2 to 37, are enough for all 64-bit numbers. (A base divisible by $n$ is skipped.) Within these ranges the test is a proof.

## Certainty and practice

There are also methods that settle the question for numbers of any size with no probability of error. The AKS algorithm, which we only mention, does it in time polynomial in the number of digits, without randomness and without unproved assumptions. It is mainly of theoretical interest, because Miller-Rabin is much faster and its error can be made as small as desired. When a proof is needed, other algorithms produce a certificate that anyone can check quickly.

The main use of the test is to *find* large primes for cryptography. Near $n$, about one number in $\ln n$ is prime. For 1024 bits $\ln n \approx 710$, so among random odd numbers of that size about one in 355 is prime. One draws random odd numbers, discards those with small factors, and tests the rest until one passes.

## Common mistakes

**Reading "passed" as "prime with probability $1 - 4^{-k}$".** The bound concerns the chance that a given composite passes. The chance that a number which passed is composite also depends on how common primes are among the numbers tested.

**Relying on fixed bases for arbitrary input.** The number $2047 = 23\cdot 89$ is composite and passes with base 2. Someone who knows the fixed bases of a program may construct a composite that passes them all. Against an adversary the bases must be random.

**Confusing primality with factoring.** The tests say that a number is composite and usually give no factor. No comparably fast method of factoring on ordinary computers is publicly known, and RSA depends on this difference: primes are easy to find, and their product is hard to take apart.

**Checking only the last term.** A program that computes $a^{n-1}$ in one call has the Fermat test. The squarings at the end have to be inspected one by one.
