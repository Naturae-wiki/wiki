---
id: number-theory/arithmetic/quadratic-residues
title: "Quadratic residues"
summary: "Which remainders are squares, the Legendre symbol and Euler's criterion."
prerequisites: [number-theory/arithmetic/primitive-roots]
tags: [number-theory, congruences, legendre-symbol]
aliases: [residui quadratici, simbolo di Legendre, criterio di Eulero]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Quadratic residue"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quadratic_residue"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition, the count modulo an odd prime, products of residues, the cases of -1 and 2, and the warnings on composite moduli and the Jacobi symbol."
---

Among ordinary integers, squares are rare: 1, 4, 9, 16 and so on, further and further apart. Modulo an odd prime the picture is different. Exactly half of the non-zero remainders are squares, and they are scattered with no evident pattern. Modulo 7, for example, 2 is a square, because $3^2 = 9$ leaves remainder 2, whereas 3 is not. Deciding which remainders are squares looks as if it required a search through all possible roots. It does not: raising the number to a single power gives the answer.

## Definition and count

Let $p$ be an odd prime and $a$ an integer not divisible by $p$. We call $a$ a **quadratic residue** modulo $p$ if $x^2 \equiv a \pmod p$ has a solution, and a **quadratic non-residue** otherwise. The property depends on $a$ modulo $p$ alone. The number 0 is a square too, but it is kept apart.

**Proposition.** There are $\frac{p-1}2$ quadratic residues modulo $p$ and as many non-residues. Each residue has exactly two square roots, $x$ and $-x$.

*Proof.* If $x^2 \equiv y^2$, then $p$ divides $(x-y)(x+y)$, so $p$ divides one of the factors and $y \equiv \pm x$. For $x \not\equiv 0$ the numbers $x$ and $-x$ are different, because $2x \not\equiv 0$ for odd $p$. So squaring sends the $p-1$ non-zero remainders two by two onto the residues. $\square$

It follows that the residues are $1^2, 2^2, \dots, \left(\frac{p-1}2\right)^2$. For $p = 11$ they are $1, 4, 9, 16, 25$, that is $1, 3, 4, 5, 9$.

There is a second description. Let $g$ be a [primitive root](primitive-roots.md) modulo $p$ and write $a \equiv g^i$. If $i = 2j$ is even, $a \equiv (g^j)^2$ is a residue. The $\frac{p-1}2$ even exponents between 0 and $p-2$ already give $\frac{p-1}2$ residues, so there are no others: *the residues are the powers of $g$ with even exponent*.

## Euler's criterion

The **Legendre symbol** records the answer as a sign. For an odd prime $p$ and any integer $a$,

$$
\left(\frac ap\right) = \begin{cases} \phantom{-}1 & \text{if } a \text{ is a quadratic residue modulo } p,\\ -1 & \text{if } a \text{ is a non-residue},\\ \phantom{-}0 & \text{if } p \mid a. \end{cases}
$$

**Theorem (Euler's criterion).** For an odd prime $p$ and any integer $a$,

$$
\left(\frac ap\right) \equiv a^{(p-1)/2} \pmod p .
$$

*Proof.* If $p \mid a$ both sides are 0. Otherwise write $a \equiv g^i$ with $g$ a primitive root, and put $b = a^{(p-1)/2}$. Then $b^2 = a^{p-1} \equiv 1$ by Fermat's theorem, so $p$ divides $(b-1)(b+1)$ and $b \equiv \pm 1$. Now $b \equiv g^{i(p-1)/2}$ is congruent to 1 exactly when the order $p-1$ of $g$ divides $i\,\frac{p-1}2$, that is, when $i$ is even. By the description above, this happens exactly when $a$ is a residue. In the other case $b \equiv -1$. $\square$

**Example.** Is 13 a square modulo 23? The exponent is 11. We have $13^2 = 169 \equiv 8$, $13^4 \equiv 64 \equiv -5$, $13^8 \equiv 25 \equiv 2$, so $13^{11} = 13^8\cdot 13^2\cdot 13 \equiv 2\cdot 8\cdot 13 = 208 = 9\cdot 23 + 1 \equiv 1$. Yes. Is 5? Here $5^2 \equiv 2$, $5^{10} \equiv 32 \equiv 9$ and $5^{11} \equiv 45 \equiv -1$. No.

By repeated squaring the power takes a number of multiplications proportional to the number of digits of $p$, so the criterion is practical for primes with hundreds of digits.

## Products, and the case of −1

**Corollary.** For all integers $a$ and $b$, $\left(\frac{ab}p\right) = \left(\frac ap\right)\left(\frac bp\right)$.

*Proof.* Both sides are congruent to $(ab)^{(p-1)/2}$ modulo $p$. They lie in $\{-1, 0, 1\}$, and two different numbers in this set differ by 1 or 2, which $p \ge 3$ does not divide. So they are equal. $\square$

In particular the product of two non-residues is a residue: modulo 7, $3\cdot 5 = 15 \equiv 1$. Another consequence is that the smallest positive non-residue is always a prime number. If it were a product of two smaller factors greater than 1, both factors would be residues, and so would their product. Modulo 23 the numbers 1, 2, 3 and 4 are residues and the first non-residue is 5.

**Corollary.** $-1$ is a quadratic residue modulo $p$ if $p \equiv 1 \pmod 4$, and a non-residue if $p \equiv 3 \pmod 4$.

*Proof.* By the criterion the symbol is $(-1)^{(p-1)/2}$ (again, congruent signs are equal), and $\frac{p-1}2$ is even exactly when $p \equiv 1 \pmod 4$. $\square$

For $p = 13$, indeed, $5^2 = 25 \equiv -1$. By the product rule, $a$ and $-a$ are of the same kind if $p \equiv 1 \pmod 4$ and of opposite kinds if $p \equiv 3 \pmod 4$. In the figure this appears as a row that is symmetric about its centre, or one in which reflection exchanges the two colours.

![Quadratic residues (filled) and non-residues (empty) among 1, ..., p - 1, each row centred. The rows of 5, 13 and 17 are symmetric. In the rows of 3, 7, 11, 19 and 23 reflection exchanges filled and empty.](../../../figures/number-theory/arithmetic/residue-rows.svg)

**An application: there are infinitely many primes of the form $4k+1$.** Given any finite list $p_1, \dots, p_r$ of such primes, put $N = (2p_1\cdots p_r)^2 + 1$ and let $q$ be a prime factor of $N$. It is odd and different from every $p_i$, as $N$ leaves remainder 1 on division by 2 and by $p_i$. And $-1 \equiv (2p_1\cdots p_r)^2 \pmod q$ is a square, so $q \equiv 1 \pmod 4$. The list was not complete.

## Solving quadratic equations

Modulo an odd prime $p$, with $p \nmid a$, the equation $ax^2 + bx + c \equiv 0$ can be multiplied by the invertible number $4a$ and becomes

$$
(2ax + b)^2 \equiv b^2 - 4ac \pmod p .
$$

So the number of solutions is $1 + \left(\frac{D}{p}\right)$, with $D = b^2 - 4ac$: two, one or none, as for real equations, with "is a square" in place of "is positive".

**Example.** For $x^2 + 3x + 1$ we have $D = 5$. Modulo 23 there is no solution, by the calculation above. Modulo 11, $5 \equiv 4^2$, so $2x \equiv -3 \pm 4$, that is $2x \equiv 1$ or $2x \equiv -7 \equiv 4$, and $x \equiv 6$ or $x \equiv 2$. Check: $36 + 18 + 1 = 55$ and $4 + 6 + 1 = 11$.

Euler's criterion says that a root exists without giving it. When $p \equiv 3 \pmod 4$ a root of a residue $a$ is $x = a^{(p+1)/4}$, because $x^2 = a^{(p+1)/2} = a\cdot a^{(p-1)/2} \equiv a$. For $a = 13$ and $p = 23$ this gives $13^6 = 13^4\cdot 13^2 \equiv -40 \equiv 6$, and $6^2 = 36 \equiv 13$. For $p \equiv 1 \pmod 4$ this formula is not available and other methods are needed.

## Common mistakes

**Using the criterion for a composite modulus.** Modulo 15, $2^7 = 128 \equiv 8$, which is neither 1 nor $-1$. If $n = p_1\cdots p_r$ is a product of different odd primes and $\gcd(a,n) = 1$, then $a$ is a square modulo $n$ exactly when it is a square modulo each $p_i$, by the [Chinese remainder theorem](../../discrete-mathematics/number-theory/chinese-remainder-theorem.md).

**Multiplying the symbols and reading the product as an answer.** The product $\left(\frac 23\right)\left(\frac 25\right) = (-1)(-1) = 1$ is called the Jacobi symbol of 2 modulo 15, yet 2 is not a square modulo 15, since it is not one modulo 3. A Jacobi symbol equal to $-1$ does prove that there is no root; the value 1 proves nothing when the modulus is composite.

**Taking the symbol for a fraction.** $\left(\frac ap\right)$ is not $a$ divided by $p$, and $a$ may be replaced by any number congruent to it modulo $p$.

## Where this leads

So far the prime was fixed and $a$ varied. The deeper question fixes $a$: for which odd primes $p$ is 5 a square? The answer turns out to depend on the remainder of $p$ modulo 5, and this is an instance of [quadratic reciprocity](quadratic-reciprocity.md). The case of $-1$ decides which primes are [sums of two squares](sums-of-squares.md), and Euler's criterion used as a test on numbers not known to be prime leads to methods of [primality testing](../../discrete-mathematics/number-theory/primality-testing.md).
