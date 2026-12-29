---
id: number-theory/arithmetic/arithmetic-functions
title: "Arithmetic functions"
summary: "Divisor counts and sums, Euler's totient, multiplicativity and Möbius inversion."
prerequisites: [discrete-mathematics/number-theory/fermat-and-euler-theorems]
tags: [number-theory, divisors, multiplicative-functions]
aliases: [funzioni aritmetiche, funzioni moltiplicative, formula di inversione di Möbius]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Arithmetic function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Arithmetic_function"
    license: "CC-BY-SA-4.0"
    note: "Checked the definitions of multiplicative and completely multiplicative functions, divisor count and totient. Formulas not visible there: the identities are proved here."
---

How many divisors does a number have? What do they add up to? How many smaller numbers share no factor with it? Each question attaches a value to every positive integer, and the values jump about: 59 has 2 divisors, 60 has 12, 61 has 2 again. The disorder disappears once the number is factorised. For these functions the value at a product of coprime parts is the product of the values at the parts, so it is enough to understand powers of a single prime. A second idea, Möbius inversion, undoes a sum over divisors, much as taking differences undoes a running total.

## Definitions

An **arithmetic function** is a function $f$ from the positive integers to the complex numbers. Four examples are used throughout, where $d \mid n$ under a sum means that $d$ runs over the positive divisors of $n$:

- the number of divisors, $\tau(n) = \sum_{d\mid n} 1$;
- the sum of the divisors, $\sigma(n) = \sum_{d \mid n} d$;
- Euler's totient $\varphi(n)$, the number of integers from 1 to $n$ coprime to $n$, met with the [theorems of Fermat and Euler](../../discrete-mathematics/number-theory/fermat-and-euler-theorems.md);
- the **Möbius function** $\mu(n)$, equal to $1$ for $n = 1$, to $(-1)^r$ if $n$ is a product of $r$ different primes, and to $0$ if the square of some prime divides $n$.

So $\tau(12) = 6$, $\sigma(12) = 1+2+3+4+6+12 = 28$, $\varphi(12) = 4$ and $\mu(12) = 0$, while $\mu(30) = -1$.

A function $f$ is **multiplicative** if $f(1) = 1$ and $f(mn) = f(m) f(n)$ whenever $\gcd(m,n) = 1$. It is **completely multiplicative** if the equality holds for all $m$ and $n$. By [unique factorisation](../../discrete-mathematics/number-theory/divisibility-and-prime-numbers.md), a multiplicative function is fixed by its values at prime powers:

$$
n = p_1^{a_1}\cdots p_r^{a_r} \quad\Longrightarrow\quad f(n) = f(p_1^{a_1})\cdots f(p_r^{a_r}) .
$$

The function $\mu$ is multiplicative. If $m$ and $n$ are coprime and either is divisible by the square of a prime, so is $mn$, and both sides are 0. Conversely a prime square dividing $mn$ divides one of the two factors. If neither has a square factor, the primes of $mn$ are those of $m$ together with those of $n$, without overlap, and the signs multiply. That $\varphi$ is multiplicative follows from the [Chinese remainder theorem](../../discrete-mathematics/number-theory/chinese-remainder-theorem.md).

## Sums over divisors

**Theorem.** If $f$ is multiplicative, so is $F(n) = \sum_{d\mid n} f(d)$.

*Proof.* First, $F(1) = f(1) = 1$. Let $\gcd(m,n) = 1$. Each divisor $d$ of $mn$ can be written in exactly one way as $d = ab$ with $a \mid m$ and $b \mid n$: the primes of $d$ that divide $m$ go into $a$, the others into $b$. Conversely each such product divides $mn$. Moreover $a$ and $b$ are coprime, so $f(ab) = f(a)f(b)$. Therefore

$$
F(mn) = \sum_{a \mid m}\,\sum_{b\mid n} f(a) f(b) = \Bigl(\sum_{a\mid m} f(a)\Bigr)\Bigl(\sum_{b\mid n} f(b)\Bigr) = F(m)F(n) . \qquad\square
$$

Taking $f(n) = 1$ and $f(n) = n$ shows that $\tau$ and $\sigma$ are multiplicative. The divisors of $p^a$ are $1, p, \dots, p^a$, so

$$
\tau(p^a) = a+1, \qquad \sigma(p^a) = 1 + p + \dots + p^a = \frac{p^{a+1}-1}{p-1} .
$$

**Example.** For $360 = 2^3\cdot 3^2\cdot 5$ we get $\tau(360) = 4\cdot 3\cdot 2 = 24$ and $\sigma(360) = 15\cdot 13\cdot 6 = 1170$. No list of divisors was needed. Similarly $\sigma(28) = \sigma(4)\sigma(7) = 7\cdot 8 = 56 = 2\cdot 28$: the divisors of 28 other than 28 itself add up to 28, which is what is meant by a *perfect* number.

The same calculation explains where 28 comes from. Suppose that $q = 2^k - 1$ is prime, with $k \ge 2$, and let $n = 2^{k-1}q$. The two factors are coprime, so $\sigma(n) = (2^k - 1)(q + 1) = q\cdot 2^k = 2n$, and $n$ is perfect. The values $k = 2, 3, 5$ give 6, 28 and 496. For $k = 4$ the number $2^4 - 1 = 15$ is not prime, and indeed $n = 8\cdot 15 = 120$ has $\sigma(120) = 15\cdot 4\cdot 6 = 360$, which is three times $n$ instead of twice.

## The totient adds up to n

**Theorem.** For every $n \ge 1$, $\displaystyle\sum_{d\mid n}\varphi(d) = n$.

*Proof.* Write the $n$ fractions $\frac1n, \frac2n, \dots, \frac nn$ in lowest terms. Each denominator is a divisor $d$ of $n$. The fractions with denominator $d$ are the $\frac bd$ with $1 \le b \le d$ and $\gcd(b,d) = 1$, and all of these occur, because $\frac bd = \frac{b(n/d)}{n}$. So there are $\varphi(d)$ of them. Counting all the fractions gives $n$. $\square$

The figure shows the case $n = 12$. The rows contain $1, 1, 2, 2, 2, 4$ points, and $1+1+2+2+2+4 = 12$.

![The fractions k/12 for k from 1 to 12, sorted by their denominator d in lowest terms. The row of d contains as many points as there are numbers up to d coprime to d, and each column contains one point.](../../../figures/number-theory/arithmetic/totient-sum-twelve.svg)

## Möbius inversion

The theorem on divisor sums also evaluates the sum of $\mu$. The function $\sum_{d\mid n}\mu(d)$ is multiplicative, and at $p^a$ with $a \ge 1$ it equals $\mu(1) + \mu(p) + 0 + \dots + 0 = 1 - 1 = 0$. Hence

$$
\sum_{d\mid n}\mu(d) = \begin{cases} 1 & \text{if } n = 1,\\ 0 & \text{if } n > 1. \end{cases}
$$

**Theorem (Möbius inversion).** Let $f$ and $F$ be arithmetic functions. Then

$$
F(n) = \sum_{d\mid n} f(d) \ \text{ for all } n
\qquad\Longleftrightarrow\qquad
f(n) = \sum_{d\mid n}\mu(d)\, F\!\left(\frac nd\right) \ \text{ for all } n .
$$

*Proof.* Assume the first formula. Insert it in the right-hand side of the second:

$$
\sum_{d\mid n}\mu(d)\sum_{e \mid n/d} f(e) = \sum_{e\mid n} f(e) \sum_{d\mid n/e}\mu(d) .
$$

The order of summation could be exchanged because both sides run over the pairs $(d,e)$ with $de \mid n$. The inner sum on the right is 0 unless $n/e = 1$, so what remains is $f(n)$.

Now assume the second formula. Replacing $d$ by $n/d$, it reads $f(n) = \sum_{d\mid n}\mu(n/d)F(d)$. Then

$$
\sum_{d \mid n} f(d) = \sum_{d\mid n}\,\sum_{e\mid d}\mu\!\left(\frac de\right)F(e) = \sum_{e\mid n}F(e)\sum_{c\mid n/e}\mu(c) = F(n),
$$

where $d = ce$. $\square$

Neither function has to be multiplicative. Applied to $\sum_{d \mid n}\varphi(d) = n$, the theorem gives

$$
\varphi(n) = \sum_{d\mid n}\mu(d)\,\frac nd = n\prod_{p\mid n}\left(1 - \frac1p\right).
$$

The last step expands the product over the primes dividing $n$: choosing $-\frac1p$ from some factors and 1 from the others produces $\mu(d)/d$ for each square-free divisor $d$. For $n = 12$ the sum is $12 - 6 - 4 + 2 = 4$, as found by counting. It is an instance of [inclusion and exclusion](../../discrete-mathematics/combinatorics/inclusion-exclusion-and-pigeonhole.md).

## A counting example

Call a word in the letters 0 and 1 *primitive* if it is not a shorter word repeated: 011011 is not primitive, 011010 is. How many of the 64 words of length 6 are primitive?

Each word of length $n$ is the repetition of exactly one primitive word, whose length $d$ divides $n$. To see this, note that a word repeats a block of length $d \mid n$ exactly when moving its last $d$ letters to the front leaves it unchanged. If this happens for $d$ and for $d'$, it happens for $\gcd(d,d')$, a combination of the two with integer coefficients. So the smallest such $d$ divides all the others; its block is primitive, and the block of any other $d'$ is a repetition of it. If $A(d)$ counts the primitive words of length $d$, then $\sum_{d\mid n}A(d) = 2^n$, and inversion gives $A(n) = \sum_{d\mid n}\mu(d)2^{n/d}$. For $n = 6$,

$$
A(6) = 2^6 - 2^3 - 2^2 + 2^1 = 54 .
$$

To check it, count the others directly. The words that repeat a block of length 3 are 8, those that repeat a block of length 2 are 4, and 000000 and 111111 are in both lists: $8 + 4 - 2 = 10$, and $64 - 10 = 54$.

## Common mistakes

**Dropping coprimality.** Multiplicative does not mean completely multiplicative. We have $\varphi(4) = 2$, but $\varphi(2)\varphi(2) = 1$; and $\tau(4) = 3$, not $\tau(2)^2 = 4$.

**Reading $\mu(n) = 0$ as "n is prime" or the reverse.** For a prime, $\mu(p) = -1$. The value 0 signals a repeated prime factor.

**Inverting a single identity.** To recover $f(n)$ the sum formula must hold at $n$ and at all its divisors. Knowing $F(12)$ alone does not determine $f(12)$.

## Where this leads

The identity $\sum_{d\mid n}\varphi(d) = n$ is the counting step in the proof that every prime has [primitive roots](primitive-roots.md). The operation $\sum_{d\mid n} f(d)g(n/d)$, behind every formula above, is called Dirichlet convolution. Where the series $\sum f(n)n^{-s}$ and $\sum g(n)n^{-s}$ converge absolutely, it corresponds to multiplying them, which connects the subject to the [Riemann zeta function](../analytic-number-theory/riemann-zeta-function.md).
