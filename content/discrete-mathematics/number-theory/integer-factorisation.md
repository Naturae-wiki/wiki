---
id: discrete-mathematics/number-theory/integer-factorisation
title: Integer factorisation
summary: Splitting a number into primes, from trial division to Pollard's rho and the idea of sieves.
prerequisites: [discrete-mathematics/number-theory/primality-testing, algorithms-and-data-structures/foundations/analysis-of-algorithms]
tags: [number-theory, algorithms, cryptography]
aliases: [fattorizzazione di interi, scomposizione in fattori primi, integer factorization]
references:
  - title: "Integer factorization"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/factorization.md
    license: CC-BY-SA-4.0
    note: Checked trial division, Fermat's method, and Pollard's rho with its birthday estimate and Floyd's cycle finding.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Multiplying two primes is quick, even when they have hundreds of digits. Going back, from the product to the primes, has no known efficient method on ordinary computers. Every integer greater than 1 has a unique factorisation into primes, so the answer exists and is easy to check; the difficulty is finding it. This page follows three ideas, each faster than the one before on large inputs: try the divisors in order, wait for a collision, and combine many small coincidences.

## The problem and how to measure it

Given an integer $n > 1$, find its prime factors. It is enough to be able to split a composite number into two smaller factors. A [primality test](primality-testing.md) says quickly whether $n$ is prime; if it is not, split it and repeat on the parts. A number $n$ has at most $\log_2 n$ prime factors counted with multiplicity, because each is at least 2, so few splits are needed.

The size of the input is the number of digits of $n$, not $n$ itself. In binary that is about $b = \log_2 n$ bits. An algorithm that takes $\sqrt n$ steps takes $2^{b/2}$ steps, which is exponential in the length of the input. Adding two bits to $n$ doubles its work. This is the measure used in [analysis of algorithms](../../algorithms-and-data-structures/foundations/analysis-of-algorithms.md), and it explains why a loop that looks harmless is hopeless for a number of 600 digits.

Knowing that $n$ is composite does not reveal a factor. A Fermat or Miller-Rabin test shows that $n$ breaks a law that all primes obey, and in general nothing more.

## Trial division

If $n$ is composite, write $n = ab$ with $1 < a \le b$. Then $a^2 \le ab = n$, so some divisor is at most $\sqrt n$. Dividing by $2, 3, 4, \dots$ up to $\sqrt n$ therefore either finds a divisor or proves that $n$ is prime. The first divisor found is automatically prime, since any smaller factor of it would have been found earlier.

The worst case is a prime, or a product of two primes of similar size, and costs about $\sqrt n$ divisions. Skipping even numbers halves that, and dividing by primes only saves a factor of about $\ln \sqrt n$, but neither changes the exponential growth. Trial division remains the right first step, since many numbers have a small factor: half of all integers are even, and a third of them are multiples of 3.

## Pollard's rho: waiting for a collision

Let $p$ be an unknown prime factor of $n$. Suppose we hold two numbers $x$ and $y$ that differ modulo $n$ but agree modulo $p$. Then $p$ divides $x - y$ and $n$ does not, so

$$
g = \gcd(x - y, n)
$$

is a divisor of $n$ with $p \le g < n$: a proper factor, found by the [Euclidean algorithm](euclidean-algorithm.md) without knowing $p$.

To get such pairs, iterate a simple function such as $f(x) = (x^2 + 1) \bmod n$ from a start $x_0$. Since $p$ divides $n$, the remainders $x_i \bmod p$ follow the same rule modulo $p$. They live in a set of only $p$ values, so some value must repeat, and from then on they go round a cycle. Drawn as a path with a tail and a loop, the sequence looks like the letter $\rho$.

How soon does it repeat? If the values behaved like random draws from $p$ possibilities, $k$ of them would form about $k^2/2$ pairs, each agreeing with probability $1/p$. A collision becomes likely when $k$ is around $\sqrt p$. This is the birthday paradox. The sequence is not random, so the estimate is a heuristic that agrees well with practice, not a proof. For a composite $n$ the smallest prime factor satisfies $p \le \sqrt n$, which gives about $n^{1/4}$ steps.

We cannot see the cycle modulo $p$, so we use Floyd's trick: a slow walker takes one step while a fast one takes two. After $i$ rounds they stand at $x_i$ and $x_{2i}$. As soon as $i$ is past the tail and a multiple of the cycle length, the two agree modulo $p$, and the gcd shows it. Only two numbers are stored.

## Worked example: 8051

Take $n = 8051$, $f(x) = (x^2 + 1) \bmod 8051$ and $x_0 = 2$. The sequence is

$$
2,\; 5,\; 26,\; 677,\; 7474,\; 2839,\; 871, \dots
$$

| $i$ | $x_i$ | $x_{2i}$ | difference | gcd with 8051 |
|---|---|---|---|---|
| 1 | 5 | 26 | 21 | 1 |
| 2 | 26 | 7474 | 7448 | 1 |
| 3 | 677 | 871 | 194 | 97 |

Three rounds give $8051 = 97 \cdot 83$, whereas trial division would have tried every divisor up to 83. The figure shows why it was round 3: modulo 97 the sequence is $2, 5, 26, 95, 5, \dots$, a tail of length 1 and a cycle of length 3. Modulo 83 the walk is longer, so the two factors were not caught at the same moment.

![The sequence x → x² + 1 from the worked example, starting at 2 and reduced modulo each prime factor of 8051. Modulo 97 it enters a cycle of length 3 after one step, so the slow and fast walkers meet there first, in round 3.](../../../figures/discrete-mathematics/number-theory/integer-factorisation.svg)

```python
from math import gcd

def rho(n, x0=2, c=1):
    slow = fast = x0
    while True:
        slow = (slow * slow + c) % n
        fast = (fast * fast + c) % n
        fast = (fast * fast + c) % n
        g = gcd(slow - fast, n)
        if g == n:
            return None        # failed: try another c or x0
        if g > 1:
            return g

print(rho(8051), rho(10403), rho(25), rho(25, c=2))
```

```output
97 101 None 5
```

A return value of `None` means that the two walkers met modulo $n$ itself before any proper factor showed. The cure is another constant $c$ or another start, once trial division has removed the factors of 2 (for $n = 4$ no choice works). On a prime $n$ the function always ends that way, which is why the primality test must come first.

## Two squares, and the idea of sieves

Another route starts from an identity. If $x^2 \equiv y^2 \pmod n$, then $n$ divides $(x - y)(x + y)$. If in addition $x \not\equiv \pm y \pmod n$, then $n$ divides neither factor, so $\gcd(x - y, n)$ is a proper divisor. Fermat's method looks for $x^2 - n$ to be a perfect square directly, which is quick when the two factors of $n$ are close together and slow otherwise.

Sieve methods build the square from pieces. Take $n = 1649$ and compute $x^2 - n$ just above $\sqrt n \approx 40.6$:

$$
41^2 - 1649 = 32 = 2^5, \qquad 42^2 - 1649 = 115 = 5\cdot 23, \qquad 43^2 - 1649 = 200 = 2^3 \cdot 5^2.
$$

None is a square, but $32 \cdot 200 = 2^8 \cdot 5^2 = 80^2$ is. So $(41 \cdot 43)^2 \equiv 80^2 \pmod{1649}$, and $41 \cdot 43 = 1763 \equiv 114$. Then $\gcd(114 - 80, 1649) = \gcd(34, 1649) = 17$, and $1649 = 17 \cdot 97$.

In general one collects values whose prime factors are all small, records which exponents are odd as a vector of zeros and ones, and finds a subset of vectors that adds to zero modulo 2. Having more vectors than primes in the list guarantees such a subset, by linear algebra. If the resulting $x$ and $y$ happen to satisfy $x \equiv \pm y$, the congruence is useless and another subset is tried. The values divisible by a small prime sit at regular intervals of $x$, so they can be marked by a sieve instead of tested one by one, hence the name quadratic sieve. The number field sieve refines the idea and is the fastest known classical method for large general numbers. Both run in time that grows more slowly than any fixed power of $n$, but faster than any fixed power of its number of digits.

## Common mistakes and limits

It is wrong to call $O(\sqrt n)$ polynomial time for this problem: it is polynomial in the value, exponential in the length. It is also wrong to say that factoring has been proved hard. No polynomial-time classical algorithm is known, and no proof excludes one. On a quantum computer, Shor's algorithm would factor in polynomial time.

The running time of rho depends on the smallest prime factor, so a small factor of a long number is easy to find, while a product of two large random primes of equal length resists it. That is the kind of number used in the RSA cryptosystem, whose security needs factoring to stay out of reach.
