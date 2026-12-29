---
id: number-theory/arithmetic/primitive-roots
title: "Primitive roots"
summary: "Numbers whose powers give every invertible remainder, which moduli have them, and discrete logarithms."
prerequisites: [discrete-mathematics/number-theory/fermat-and-euler-theorems]
tags: [number-theory, congruences, discrete-logarithm]
aliases: [radici primitive, generatori modulo n, logaritmo discreto]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Primitive root modulo n"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Primitive_root_modulo_n"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition, the index, the list of moduli that have primitive roots, the test by prime factors of the totient and the lifting from p to its powers."
---

Take the powers of 3 modulo 7: they run through 3, 2, 6, 4, 5, 1, and every non-zero remainder has appeared. The powers of 2 modulo 7 are 2, 4, 1, and then they repeat, so half of the remainders are missed. A number like 3, whose powers reach everything they possibly could, is called a primitive root. When there is one, multiplication modulo $n$ becomes addition of exponents, just as logarithms turn products into sums. Not every modulus has a primitive root, and the list of those that do is short and exact.

## Definition and the test

Let $n \ge 1$ and $\gcd(g,n) = 1$. The order of $g$ modulo $n$ is the smallest $d \ge 1$ with $g^d \equiv 1 \pmod n$. By [Euler's theorem](../../discrete-mathematics/number-theory/fermat-and-euler-theorems.md) it divides $\varphi(n)$, the number of invertible remainders. The number $g$ is a **primitive root modulo $n$** if its order is exactly $\varphi(n)$. Since the powers $1, g, \dots, g^{d-1}$ are distinct when $d$ is the order, this is the same as saying that every invertible remainder is a power of $g$. In the language of [groups](../../algebra/group-theory/groups-and-subgroups.md), the invertible remainders form a cyclic group, and $g$ generates it.

**Test.** If $\gcd(g,n) = 1$, then $g$ is a primitive root if and only if $g^{\varphi(n)/q} \not\equiv 1 \pmod n$ for every prime $q$ dividing $\varphi(n)$.

*Proof.* If the order is $\varphi(n)$, no smaller positive exponent gives 1. Conversely, suppose the order $d$ is a proper divisor of $\varphi(n)$. Some prime $q$ divides $\varphi(n)/d$, so $d$ divides $\varphi(n)/q$, and $g^{\varphi(n)/q} \equiv 1$. $\square$

**Example.** For $n = 41$ we have $\varphi(41) = 40 = 2^3\cdot 5$, so only the exponents 20 and 8 matter. The number 1 has order 1. Since $2^{10} = 1024 \equiv -1$, $2^{20} \equiv 1$ and 2 fails. Since $3^4 = 81 \equiv -1$, $3^8 \equiv 1$ and 3 fails. The number 4 is $2^2$, so $4^{20} \equiv 1$, and 4 fails too. For 5, $5^4 = 625 \equiv 10$, then $5^8 \equiv 100 \equiv 18$, $5^{16} \equiv 324 \equiv -4$ and $5^{20} \equiv -40 \equiv 1$: it fails. For 6, $6^2 \equiv -5$, $6^4 \equiv 25$, $6^8 \equiv 625 \equiv 10$, $6^{16} \equiv 100 \equiv 18$ and $6^{20} \equiv 18\cdot 25 = 450 \equiv -1$. Neither $6^8$ nor $6^{20}$ is 1, so 6 is the smallest primitive root modulo 41.

## Every prime has primitive roots

**Theorem.** Let $p$ be prime. For every divisor $d$ of $p-1$ there are exactly $\varphi(d)$ residues of order $d$ modulo $p$. In particular there are $\varphi(p-1) \ge 1$ primitive roots.

*Proof.* We use the fact that a polynomial of degree $d$ with leading coefficient 1 has at most $d$ roots modulo a prime. It is proved by induction. Degree 0 has no roots. If $c$ is a root of $f$, division by $x - c$ gives $f(x) \equiv (x-c)h(x)$ with $h$ of degree $d-1$; any other root $b$ satisfies $(b-c)h(b)\equiv 0$ with $b - c$ invertible, so $b$ is a root of $h$.

Let $\psi(d)$ be the number of residues of order $d$, for $d \mid p-1$. Suppose there is at least one, $a$. The $d$ powers $1, a, \dots, a^{d-1}$ are distinct and are all roots of $x^d - 1$, so they are all its roots. Every residue of order $d$ is a root of it too, hence a power $a^k$ with $0 \le k < d$. The order of $a^k$ is $d/\gcd(k,d)$, because $a^{km} \equiv 1$ exactly when $d \mid km$, that is, when $d/\gcd(k,d)$ divides $m$. It equals $d$ exactly when $\gcd(k,d) = 1$. So $\psi(d)$ is either 0 or $\varphi(d)$.

Each of the $p-1$ non-zero residues has some order dividing $p-1$. Using the identity $\sum_{d\mid m}\varphi(d) = m$, proved among the [arithmetic functions](arithmetic-functions.md),

$$
p - 1 = \sum_{d\mid p-1}\psi(d) \le \sum_{d\mid p-1}\varphi(d) = p-1 .
$$

Equality forces $\psi(d) = \varphi(d)$ for every $d$. $\square$

Modulo 41 there are therefore $\varphi(40) = 16$ primitive roots. The proof counts them without producing one; finding one is a matter of trying small numbers with the test.

## Which moduli have primitive roots

**Theorem.** A primitive root modulo $n$ exists if and only if $n$ is $1$, $2$, $4$, $p^k$ or $2p^k$, with $p$ an odd prime and $k \ge 1$.

*Proof that the others have none.* Suppose first that $n = uv$ with $\gcd(u,v) = 1$ and $u, v > 2$. Then $\varphi(u)$ and $\varphi(v)$ are both even, because the residues coprime to $u$ pair off as $x$ and $u - x$. Put $m = \varphi(u)\varphi(v)/2$, a multiple of both $\varphi(u)$ and $\varphi(v)$. For every $a$ coprime to $n$, $a^m \equiv 1$ modulo $u$ and modulo $v$, hence modulo $n$. As $m = \varphi(n)/2$, no order reaches $\varphi(n)$. The numbers that cannot be split in this way are the listed ones and $2^k$ with $k \ge 3$.

For those, every odd $a$ satisfies $a^{2^{k-2}} \equiv 1 \pmod{2^k}$. For $k = 3$ this is $a^2 \equiv 1 \pmod 8$, true for 1, 3, 5, 7. If $a^{2^{k-2}} = 1 + 2^k t$, squaring gives $1 + 2^{k+1}t + 2^{2k}t^2 \equiv 1 \pmod{2^{k+1}}$, the case $k+1$. Since $\varphi(2^k) = 2^{k-1}$, there is no primitive root.

*Proof that the listed ones do.* For 1, 2 and 4, take $g = 1, 1, 3$. Let $p$ be odd and $g$ a primitive root modulo $p$. We may assume $g^{p-1} \not\equiv 1 \pmod{p^2}$: otherwise replace $g$ by $g + p$, since

$$
(g+p)^{p-1} \equiv g^{p-1} + (p-1)g^{p-2}p \equiv 1 - p\,g^{p-2} \not\equiv 1 \pmod{p^2}.
$$

We claim that for every $j \ge 1$

$$
g^{(p-1)p^{j-1}} = 1 + p^j t_j \quad\text{with } p \nmid t_j .
$$

For $j = 1$ this is the assumption together with Fermat's theorem. If it holds for $j$, raise it to the power $p$:

$$
(1 + p^j t_j)^p = 1 + p^{j+1}t_j + \binom p2 p^{2j}t_j^2 + \sum_{i=3}^{p}\binom pi p^{ij}t_j^i .
$$

As $p$ is odd, $p$ divides $\binom p2$, so the third term is divisible by $p^{2j+1}$; the remaining ones are divisible by $p^{3j}$. Both exponents are at least $j+2$, so the result is $1 + p^{j+1}t_{j+1}$ with $t_{j+1} \equiv t_j \pmod p$.

Now let $d$ be the order of $g$ modulo $p^k$. It divides $(p-1)p^{k-1}$, and it is a multiple of $p-1$, because $g^d \equiv 1$ also modulo $p$. So $d = (p-1)p^i$ with $0 \le i \le k-1$. If $i < k-1$, the claim gives $g^d = 1 + p^{i+1}t_{i+1} \not\equiv 1 \pmod{p^k}$, a contradiction. Hence $d = \varphi(p^k)$.

For $2p^k$, choose the odd one of $g$ and $g + p^k$. It is invertible modulo $2p^k$, and its order there is at least its order modulo $p^k$, which is $\varphi(p^k) = \varphi(2p^k)$. $\square$

The replacement step is sometimes needed: 14 is a primitive root modulo 29, yet $14^{28} \equiv 1 \pmod{841}$, so 14 is not one modulo $29^2$, while $14 + 29 = 43$ is.

## Discrete logarithms

Fix a primitive root $g$ modulo $n$. For each $a$ coprime to $n$ there is exactly one $i$ with $0 \le i < \varphi(n)$ and $g^i \equiv a$. It is the **index** or **discrete logarithm** of $a$ to the base $g$. Since $g^i g^j = g^{i+j}$, indices add modulo $\varphi(n)$ when numbers multiply. For $n = 13$ and $g = 2$:

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $2^i$ | 1 | 2 | 4 | 8 | 3 | 6 | 12 | 11 | 9 | 5 | 10 | 7 |

![The residues 1 to 12 modulo 13 placed around a circle by their index to the base 2. Left: multiplying by 2 moves one place and visits all of them. Right: multiplying by 3, whose index is 4, moves four places, so the residues split into four triangles.](../../../figures/number-theory/arithmetic/index-circle-thirteen.svg)

**Example.** Solve $x^8 \equiv 3 \pmod{13}$. If $x$ has index $i$, the equation says $8i \equiv 4 \pmod{12}$, that is $2i \equiv 1 \pmod 3$, so $i \equiv 2 \pmod 3$. The indices are 2, 5, 8, 11 and the solutions $x = 4, 6, 9, 7$. Check: $4^2 \equiv 3$, so $4^8 \equiv 3^4 = 81 \equiv 3$. By contrast $x^8 \equiv 2$ requires $8i \equiv 1 \pmod{12}$, impossible because $8i$ and 12 are even.

Computing $g^i$ is fast by repeated squaring. Going back from $g^i$ to $i$ has no known efficient general method on ordinary computers for well-chosen large primes, and [Diffie–Hellman key exchange](../../cryptography/public-key-cryptography/diffie-hellman-key-exchange.md) relies on this.

## Common mistakes

**Testing only one exponent.** Modulo 41, $3^{20} = 3^{16}\cdot 3^4 \equiv 1\cdot(-1) = -1$, so 3 passes the test for $q = 2$, but it fails for $q = 5$. All the primes dividing $\varphi(n)$ must be tried.

**Reducing indices modulo $n$.** They live modulo $\varphi(n)$: in the table, $2^{12} \equiv 1$, while $2^{13} \equiv 2$.

**Expecting a primitive root for every modulus.** Modulo 8 the squares of 1, 3, 5, 7 are all 1, so no order exceeds 2, although $\varphi(8) = 4$. Modulo 15 no order exceeds 4, although $\varphi(15) = 8$.

## Where this leads

For an odd prime, the squares are the residues of even index, which is the quickest way into [quadratic residues](quadratic-residues.md). The same counting proof works in any [finite field](../../discrete-mathematics/number-theory/finite-fields.md): its non-zero elements form a cyclic group.
