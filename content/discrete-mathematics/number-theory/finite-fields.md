---
id: discrete-mathematics/number-theory/finite-fields
title: Finite fields
summary: Fields with a prime power number of elements, built from polynomials modulo an irreducible one, used in codes and ciphers.
prerequisites: [discrete-mathematics/number-theory/modular-arithmetic, algebra/group-theory/finite-groups]
tags: [number-theory, algebra, cryptography]
aliases: [campi finiti, campi di Galois, Galois fields]
references:
  - title: "Finite field"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Finite_field
    license: CC-BY-SA-4.0
    note: Checked existence and uniqueness for each prime power, the identity x^q = x, the cyclic multiplicative group, subfields, Frobenius and the uses in codes.
  - title: "RISC-V Instruction Set Manual: Vector Cryptography"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/zvk.adoc
    license: CC-BY-4.0
    note: Checked the AES doubling step with the constant 0x1b and the GHASH polynomial for the field with 2^128 elements.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Computers store data in blocks of bits, and it would be convenient to calculate with blocks as we do with fractions: add, subtract, multiply, and divide by anything except zero, with every result again a block of the same size. Ordinary integers modulo $2^8 = 256$ do not allow this, because even numbers have no inverse there. A different multiplication does. The trick is to read the bits as the coefficients of a polynomial and to calculate modulo a fixed polynomial that plays the part of a prime number.

## Definition and first examples

A **field** is a set with an addition and a multiplication such that

- the elements form an abelian [group](../../algebra/group-theory/finite-groups.md) under addition, with identity 0;
- the elements other than 0 form an abelian group under multiplication, with identity 1;
- multiplication distributes over addition, $a(b + c) = ab + ac$.

The rational and the real numbers are infinite fields. If $p$ is prime, every non-zero residue modulo $p$ [has an inverse](modular-arithmetic.md), so the residues form a field with $p$ elements, written $\mathbb F_p$ or $\mathrm{GF}(p)$. In a field, a product of non-zero elements is never zero, because the non-zero elements are closed under multiplication. The integers modulo 4 fail this test, since $2\cdot 2 = 0$. Nevertheless there is a field with 4 elements. It is just not $\mathbb Z/4\mathbb Z$.

## The number of elements is a prime power

**Theorem.** A finite field has $p^n$ elements for some prime $p$ and some $n \ge 1$.

*Proof.* Add 1 to itself repeatedly. Since the field is finite, the sums $1, 1+1, \dots$ eventually reach 0; let $p$ be the smallest number of ones whose sum is 0. If $p = rs$ with $r, s < p$, the sum of $r$ ones times the sum of $s$ ones would be 0 with neither factor 0, which is impossible in a field. So $p$ is prime. It is called the **characteristic**. The sums of ones behave as the residues modulo $p$ and form a copy of $\mathbb F_p$ inside the field.

Now take a non-zero element $e_1$. Its multiples $c_1 e_1$ with $c_1 \in \mathbb F_p$ are $p$ different elements. If they are not the whole field, take $e_2$ outside. The $p^2$ combinations $c_1 e_1 + c_2 e_2$ are all different: if two agreed, subtracting would give $d_2 e_2 = d_1 e_1$ with $d_1$ and $d_2$ not both zero. If $d_2 \ne 0$, dividing by it would express $e_2$ as a multiple of $e_1$, and if $d_2 = 0$ then $d_1 e_1 = 0$ with $d_1 \neq 0$. Both are impossible. Continue in this way with $e_3$ and so on. Each step multiplies the number of elements reached by $p$, and the process stops when it reaches the whole field. $\square$

So there is no field with 6, 10 or 12 elements. Conversely, for every prime power $q = p^n$ there is a field with $q$ elements, and any two of them differ only in the names of their elements. We quote this result without proof and write $\mathbb F_q$ for the field.

## Construction from polynomials

Consider polynomials with coefficients in $\mathbb F_p$. They can be added, multiplied and divided with remainder, as integers can. Fix a polynomial $f$ of degree $n \ge 1$ that is **irreducible**: it is not a product of two polynomials of lower degree. The elements of the new field are the remainders on division by $f$, that is, the $p^n$ polynomials

$$
c_{n-1}x^{n-1} + \dots + c_1 x + c_0, \qquad c_i \in \mathbb F_p .
$$

Addition is addition of coefficients modulo $p$. To multiply, multiply the polynomials and take the remainder modulo $f$.

All the rules of a field are inherited from ordinary polynomial arithmetic, except the existence of inverses, which needs $f$ to be irreducible. Let $a \ne 0$ have degree less than $n$. A common divisor of $a$ and $f$ divides $f$, so it is a constant or a constant multiple of $f$; the latter has too high a degree to divide $a$. So the greatest common divisor is 1, and the extended Euclidean algorithm, applied to polynomials, gives $s$ and $t$ with $sa + tf = 1$. Then $sa \equiv 1$ modulo $f$, and the remainder of $s$ is the inverse of $a$. This is the proof used for integers modulo a prime, word for word.

If $f$ factors as $gh$, then $g$ and $h$ are non-zero elements with product 0, and the construction does not give a field.

## The field with 8 elements

Take $p = 2$ and $f = x^3 + x + 1$. A polynomial of degree 3 that factors has a factor of degree 1, hence a root. But $f(0) = 1$ and $f(1) = 1 + 1 + 1 = 1$ modulo 2, so $f$ is irreducible. The elements are the 8 polynomials of degree at most 2, which we write as three bits: $x^2 + 1$ is 101.

In characteristic 2, addition is bitwise exclusive or, and subtraction is the same operation as addition. The rule for reduction comes from $f = 0$: replace $x^3$ by $x + 1$, and so $x^4$ by $x^2 + x$.

**Example.** Multiply $101$ by $110$:

$$
(x^2+1)(x^2+x) = x^4 + x^3 + x^2 + x \equiv (x^2 + x) + (x + 1) + x^2 + x = x + 1 .
$$

The terms $x^2$ cancel in pairs, and of the three terms $x$ one remains. The product is 011.

Multiplying repeatedly by $x$ gives all the non-zero elements, as the right part of the figure shows: $x^0, \dots, x^6$ are different and $x^7 = 1$. With this list, multiplication reduces to adding exponents modulo 7. Here $101 = x^6$ and $110 = x^4$, so the product is $x^{10} = x^3 = 011$, as before. The inverse of $x^5 = 111$ is $x^2 = 100$.

![On the left, multiplication modulo 4 compared with multiplication in the field with 4 elements, written as bits with x² = x + 1: only in the second table does every row except the first contain a 1. On the right, the powers of x in the field with 8 elements pass through all seven non-zero elements and return to 001.](../../../figures/discrete-mathematics/number-theory/small-finite-fields.svg)

The same procedure in code works for any $n$ with $p = 2$. An integer holds the coefficients as bits, and `f` includes the leading term.

```python
def multiply(a, b, f, n):
    result = 0
    while b:
        if b & 1:
            result ^= a          # add a
        b >>= 1
        a <<= 1                  # a times x
        if a >> n:
            a ^= f               # subtract f
    return result

print(format(multiply(0b101, 0b110, 0b1011, 3), "03b"))
powers = [1]
for _ in range(7):
    powers.append(multiply(powers[-1], 0b010, 0b1011, 3))
print(*[format(a, "03b") for a in powers])
print(hex(multiply(0x57, 0x83, 0x11B, 8)))
```

```output
011
001 010 100 011 110 111 101 001
0xc1
```

The last line multiplies two bytes in the field used by the AES cipher, where $f = x^8 + x^4 + x^3 + x + 1$ is written in hexadecimal as 11B.

## The multiplicative group is cyclic

The $q - 1$ non-zero elements form a group. By Lagrange's theorem the order of each element divides $q - 1$, so

$$
a^{q-1} = 1 \quad (a \ne 0), \qquad\text{and}\qquad a^q = a \quad \text{for every } a \in \mathbb F_q .
$$

For $q = p$ this is Fermat's little theorem. It also gives the inverse as a power, $a^{-1} = a^{q-2}$.

**Theorem.** Some element has order exactly $q - 1$, so its powers are all the non-zero elements. Such an element is called **primitive**.

*Proof.* Over a field, a polynomial of degree $d$ has at most $d$ roots, since each root splits off a linear factor. Suppose $a$ has order $d$. Its powers $1, a, \dots, a^{d-1}$ are $d$ different roots of $x^d - 1$, so there are no other roots. Any element of order $d$ is thus among them. The power $a^k$ has order $d$ exactly when $\gcd(k, d) = 1$, so there are $\varphi(d)$ elements of order $d$, where $\varphi(d)$ counts the numbers from 1 to $d$ coprime to $d$. For each divisor $d$ of $N = q - 1$ the number of elements of order $d$ is therefore 0 or $\varphi(d)$, and these numbers add up to $N$. But the sum of $\varphi(d)$ over all divisors is also $N$: reduce the fractions $1/N, 2/N, \dots, N/N$ to lowest terms, and exactly $\varphi(d)$ of them have denominator $d$. So no count can be 0. In particular there are $\varphi(N) \ge 1$ elements of order $N$. $\square$

In $\mathbb F_8$ the group has 7 elements, a prime number, so each element other than 0 and 1 is primitive. In $\mathbb F_{16}$ only $\varphi(15) = 8$ of the 15 non-zero elements are.

## Powers of p and subfields

In characteristic $p$ the binomial formula collapses:

$$
(a + b)^p = a^p + b^p ,
$$

because for $0 < k < p$ the coefficient $\binom pk = \frac{p!}{k!\,(p-k)!}$ is divisible by $p$: the prime divides the numerator and not the denominator. In characteristic 2, squaring a sum squares each term. In $\mathbb F_8$, for example, $(x + 1)^2 = x^2 + 1$.

A field $\mathbb F_{p^n}$ contains a field with $p^m$ elements exactly when $m$ divides $n$. One direction follows from the counting above, with the smaller field in place of $\mathbb F_p$: the size of the larger field must be a power of the size of the smaller. The other direction we quote without proof. So $\mathbb F_8$ does not contain $\mathbb F_4$, although 4 divides 8.

## Common mistakes

**Taking $\mathbb F_{p^n}$ for the integers modulo $p^n$.** They agree only for $n = 1$. In $\mathbb F_8$ we have $1 + 1 = 0$, whereas modulo 8 it is 2.

**Testing irreducibility by looking for roots.** This is enough in degrees 2 and 3 only. Over $\mathbb F_2$, $x^4 + x^2 + 1 = (x^2 + x + 1)^2$ has no root and still factors.

**Assuming that $x$ is primitive.** For the AES polynomial it is not: there $x$ has order 51, not 255. Irreducibility of $f$ guarantees a field, not that the powers of $x$ run through it.

## Uses

Reed-Solomon codes treat blocks of data as values of a polynomial over a finite field, often $\mathbb F_{256}$, and correct errors by using the fact that a non-zero polynomial of low degree has few roots. AES works on bytes as elements of $\mathbb F_{256}$, and the GCM mode of encryption multiplies in $\mathbb F_{2^{128}}$ with the polynomial $x^{128} + x^7 + x^2 + x + 1$. Large fields $\mathbb F_p$ carry the Diffie-Hellman exchange, which relies on the difficulty of recovering the exponent $k$ from $g^k$, and the coordinates of the points of elliptic curves.
