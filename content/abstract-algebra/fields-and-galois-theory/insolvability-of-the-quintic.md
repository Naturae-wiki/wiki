---
id: abstract-algebra/fields-and-galois-theory/insolvability-of-the-quintic
title: "Insolvability of the quintic"
summary: "No formula with radicals solves every equation of degree five, because its Galois group is not solvable."
prerequisites: [abstract-algebra/fields-and-galois-theory/galois-theory, abstract-algebra/groups/solvable-and-simple-groups]
tags: [algebra, fields, groups]
aliases: [Teorema di Abel-Ruffini, Equazione di quinto grado, Risolubilità per radicali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Abel–Ruffini theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Abel%E2%80%93Ruffini_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement, criterion with solvable groups, towers of cyclic extensions, what the theorem does not say, dates of Ruffini and Abel"
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/complex-ana/quintic.tex: meaning of a quintic formula, derived series, role of the non-solvable group S5"
---

The quadratic formula finds the roots of a second-degree equation with the four operations and a square root. Similar formulas, longer and with cube roots, exist for degrees three and four. For degree five there is none, and the reason is not a lack of ingenuity. Extracting a root is an operation with a very orderly kind of symmetry. However we combine such operations, the symmetries we can obtain are built from commutative pieces. The roots of some equations of degree five have a symmetry group that cannot be taken apart in this way.

Ruffini gave an incomplete proof in 1799, and Abel a proof in 1824. The argument below uses Galois groups, and it does more than exclude a general formula: it produces a specific equation whose roots cannot be written with radicals.

## What "solvable by radicals" means

Let $F$ be a field of characteristic zero; for us $F=\mathbb{Q}$. An extension $L/F$ is **radical** if there is a chain

$$
F=F_0\subseteq F_1\subseteq\dots\subseteq F_r=L,\qquad F_i=F_{i-1}(a_i),\quad a_i^{n_i}\in F_{i-1},
$$

with integers $n_i\ge1$. Each step adds an $n_i$-th root of something already available. A polynomial $f\in F[x]$ is **solvable by radicals** if its [splitting field](splitting-fields.md) is contained in a radical extension of $F$. This makes precise the idea that every root can be written with elements of $F$, the four operations and radicals, nested as deeply as we like.

Recall that a finite group $G$ is [solvable](../groups/solvable-and-simple-groups.md) if there is a chain $G=G_0\supseteq G_1\supseteq\dots\supseteq G_r=1$ in which each $G_i$ is normal in $G_{i-1}$ with abelian quotient $G_{i-1}/G_i$. Quotients of solvable groups are solvable.

## Radicals give solvable groups

**Theorem (Galois).** Let $F$ have characteristic zero, and let $f\in F[x]$ be solvable by radicals. Then the Galois group of the splitting field of $f$ over $F$ is solvable.

*Proof.* Let $K$ be the splitting field of $f$ and $L\supseteq K$ a radical extension as above.

*Step 1: we may take $L/F$ Galois.* Let $\tilde L$ be the splitting field over $F$ of the product of the distinct minimal polynomials of $a_1,\dots,a_r$, taken over a field containing $L$. In characteristic zero this product has no repeated roots, so $\tilde L/F$ is Galois, and its elements $\sigma(a_i)$, with $\sigma$ in its Galois group, generate it. Adjoin first all the $\sigma(a_1)$, then all the $\sigma(a_2)$, and so on. Since $\sigma(a_i)^{n_i}=\sigma(a_i^{n_i})$ lies in $F(\sigma(a_1),\dots,\sigma(a_{i-1}))$, every step is a radical step. We replace $L$ by $\tilde L$.

*Step 2: add roots of unity at the start.* Let $N$ be a common multiple of the exponents $n_i$, let $\zeta$ be a primitive $N$-th root of unity, and $M=L(\zeta)$. If $L$ is the splitting field of $g$, then $M$ is that of $g\cdot(x^N-1)$, or equally of the product of the distinct irreducible factors of this polynomial, which has no repeated roots in characteristic zero. So $M/F$ is Galois too. Consider the chain

$$
F\subseteq F(\zeta)\subseteq F(\zeta,a_1)\subseteq F(\zeta,a_1,a_2)\subseteq\dots\subseteq M .
$$

*Step 3: each step is Galois with an abelian group.* For the first, an automorphism of $F(\zeta)/F$ sends $\zeta$ to some $\zeta^k$, and two such maps commute: both compositions give $\zeta^{kl}$. For the others, let $E$ be a field of the chain containing $\zeta$, and $E(a)$ the next one, with $a^n\in E$, $a\neq0$ and $n$ dividing $N$. The roots of $x^n-a^n$ are $a\eta$ with $\eta^n=1$. Every $\eta$ is a power of $\zeta$, so lies in $E$. Hence $E(a)$ is the splitting field of $x^n-a^n$. An automorphism is determined by $\sigma(a)=\eta_\sigma a$, and since $\eta_\sigma,\eta_\tau\in E$ are fixed, $\sigma\tau(a)=\eta_\sigma\eta_\tau a=\tau\sigma(a)$.

*Step 4: translate.* By the [fundamental theorem](galois-theory.md) the chain of fields corresponds to a chain of subgroups from $\operatorname{Gal}(M/F)$ down to 1. Each is normal in the previous one, and the quotient is the abelian group of the corresponding step. So $\operatorname{Gal}(M/F)$ is solvable. As $K/F$ is Galois, $\operatorname{Gal}(K/F)$ is a quotient of $\operatorname{Gal}(M/F)$, and is solvable. $\blacksquare$

The converse also holds in characteristic zero: a solvable group implies solvability by radicals. We do not prove it here, and the rest of the page does not use it.

## The group of permutations of five objects is not solvable

Suppose $H$ is a subgroup of $S_5$ containing all the 3-cycles, and $N$ is normal in $H$ with $H/N$ abelian. We claim that $N$ too contains all the 3-cycles. Given distinct $a,b,c$, call $d,e$ the other two symbols, and put $\sigma=(a\,b\,d)$, $\tau=(a\,c\,e)$. Composing from right to left,

$$
\sigma\tau\sigma^{-1}\tau^{-1}=(a\,b\,c).
$$

Indeed $a\mapsto e\mapsto e\mapsto a\mapsto b$, then $b\mapsto b\mapsto a\mapsto c\mapsto c$ and $c\mapsto a\mapsto d\mapsto d\mapsto a$, while $d\mapsto d\mapsto b\mapsto b\mapsto d$ and $e\mapsto c\mapsto c\mapsto e\mapsto e$. In the abelian quotient $H/N$ this product becomes trivial, so $(a\,b\,c)\in N$.

Starting from $S_5$ and going down a chain with abelian quotients, every term contains all the 3-cycles. The chain never reaches the trivial group, so $S_5$ is not solvable. The choice of $d$ and $e$ used five symbols, and with four the argument is not available. In fact $S_4$ is solvable, in agreement with the formula for quartics.

## An equation that radicals cannot solve

Let $f=x^5-4x+2$ over $\mathbb{Q}$, with splitting field $K\subset\mathbb{C}$ and group $G$, seen as a group of permutations of the five roots.

**It is irreducible.** The prime 2 divides all the coefficients except the leading one, and 4 does not divide the constant term, so Eisenstein's criterion applies.

**$G$ contains a 5-cycle.** If $\alpha$ is a root, $[\mathbb{Q}(\alpha):\mathbb{Q}]=5$ divides $[K:\mathbb{Q}]=|G|$. By Cauchy's theorem $G$ has an element of order 5, and in $S_5$ these are the 5-cycles.

**Exactly three roots are real.** The values

$$
f(-2)=-22,\quad f(0)=2,\quad f(1)=-1,\quad f(2)=26
$$

change sign three times, so there are at least three real roots. The derivative $5x^4-4$ has two real zeros, so by Rolle's theorem there are at most three. Numerically they are $-1.5185$, $0.5085$ and $1.2436$, and the other two are $-0.1168\pm1.4385\,\uI$. As a check, the five add up to 0, the coefficient of $x^4$ with its sign changed.

**$G$ contains a transposition.** Complex conjugation maps $K$ to itself, fixes the three real roots and exchanges the other two.

![Left: the graph of $x^5-4x+2$ crosses the axis three times. Right: the five roots in the complex plane; complex conjugation exchanges only the two that are not real.](../../../figures/abstract-algebra/fields-and-galois-theory/quintic-with-three-real-roots.svg)

**Hence $G=S_5$.** Number the roots so that the transposition is $(1\,2)$. Some power of the 5-cycle sends 1 to 2, and it is again a 5-cycle; number the remaining roots so that it is $c=(1\,2\,3\,4\,5)$. Then $c(1\,2)c^{-1}=(2\,3)$, and in the same way we get $(3\,4)$ and $(4\,5)$. Exchanges of neighbours generate all permutations.

Since $S_5$ is not solvable, $x^5-4x+2$ is not solvable by radicals. In particular no formula built from the coefficients with the four operations and radicals can give the roots of every quintic. The same follows for each degree $n\ge5$: the equation $x^{n-5}(x^5-4x+2)=0$ is not solvable by radicals.

## What the theorem does not say

- **Some quintics are solvable.** The equation $x^5-2=0$ has the roots $\sqrt[5]2\,\zeta^k$ with $\zeta$ a fifth root of unity. Its splitting field has degree $5\cdot4=20$, since the coprime numbers 5 and 4 both divide the degree, which is at most 20. The group has order 20, not 120, and is solvable.
- **The roots exist.** They are complex numbers, and we computed them above to four decimals. What is missing is an expression of a given kind.
- **Not every irreducible quintic behaves like the example.** The equation $x^5-2=0$ is irreducible too, and has one real root. The step with the transposition needs exactly two non-real roots.
- **Other functions may succeed.** The theorem concerns radicals, not every conceivable formula.

## Where it leads

The same pattern, translating a chain of permitted operations into a chain of fields and then of groups, also settles [ruler and compass constructions](ruler-and-compass-constructions.md), where square roots are the permitted ones. A natural next topic is the study of *cyclotomic fields*, whose groups are abelian.
