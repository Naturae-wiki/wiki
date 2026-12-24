---
id: number-theory/arithmetic/irrational-and-transcendental-numbers
title: "Irrational and transcendental numbers"
summary: "Proofs that the square root of two and e are irrational, and Liouville's numbers that solve no polynomial equation."
prerequisites: [calculus/functions-and-numbers/real-numbers, calculus/series/taylor-series]
tags: [irrational-numbers, transcendental-numbers, diophantine-approximation]
aliases: ["numeri irrazionali", "numeri trascendenti", "numeri di Liouville"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-real-nums.tex: square root of 2 not rational, algebraic numbers and their countability (exercise). The proofs for e and Liouville numbers are given on this page, not checked against a source"
---

Fractions can come as close as we like to any number on the line, yet they miss most of it. The diagonal of a unit square is one of the numbers they miss. Some missed numbers are still tame, because they solve a polynomial equation with integer coefficients, as the diagonal solves $x^2=2$. Others solve no such equation. A single idea runs through the proofs on this page: a positive integer cannot be smaller than one. If a number were too simple, some positive integer would be squeezed below one, and that is impossible.

## Definitions

A [real number](../../calculus/functions-and-numbers/real-numbers.md) is *rational* if it equals $a/b$ with integers $a,b$ and $b\ne0$; otherwise it is *irrational*. A real number is *algebraic* if it is a root of a nonzero polynomial with integer coefficients. Its *degree* is the smallest degree of such a polynomial. A real number that is not algebraic is *transcendental*.

A rational $a/b$ is a root of $bx-a$, so the rational numbers are exactly the algebraic numbers of degree one. Every transcendental number is therefore irrational, but not conversely: $\sqrt2$ is irrational and algebraic of degree two.

## The square root of two

**Theorem.** No rational number has square $2$.

*Proof.* Suppose $(a/b)^2=2$ with $a,b$ positive integers and $b$ as small as possible. Since $1<a/b<2$, the integer $a-b$ satisfies $0<a-b<b$. Using $a^2=2b^2$,
$$
\frac{2b-a}{a-b}=\frac{b(2b-a)}{b(a-b)}=\frac{a^2-ab}{b(a-b)}=\frac{a(a-b)}{b(a-b)}=\frac ab .
$$
So $a/b$ is also a fraction with the smaller positive denominator $a-b$, which contradicts the choice of $b$. $\blacksquare$

The familiar proof by parity works as well: in lowest terms $a^2=2b^2$ makes $a$ even, then $b$ even, a contradiction. A useful check is to try the argument on $4$ in place of $2$. If $a^2=4b^2$, then $a$ is even, say $a=2c$, and $c^2=b^2$. No conclusion about $b$ follows, as it should be, because $\sqrt4$ is rational.

## The number e

By its [Taylor series](../../calculus/series/taylor-series.md), $e=\sum_{n=0}^\infty\frac1{n!}$.

**Theorem.** The number $e$ is irrational.

*Proof.* Suppose $e=a/b$ with positive integers $a,b$. Define
$$
N=b!\left(e-\sum_{n=0}^{b}\frac1{n!}\right).
$$
Here $b!\,e=a\,(b-1)!$ is an integer, and $b!/n!$ is an integer for $n\le b$, so $N$ is an integer. On the other hand,
$$
N=\sum_{n=b+1}^\infty\frac{b!}{n!}=\frac1{b+1}+\frac1{(b+1)(b+2)}+\cdots .
$$
All terms are positive, so $N>0$. The term with $n=b+m$ is a product of $m$ factors, each at most $1/(b+1)$, and from the second term on it is strictly smaller than $1/(b+1)^m$. Comparing with a geometric series,
$$
N<\sum_{m=1}^\infty\frac1{(b+1)^m}=\frac1b\le1 .
$$
An integer strictly between $0$ and $1$ does not exist. $\blacksquare$

For $b=4$ the partial sum is $65/24$, and $24e-65\approx0.2388$. It lies between $0$ and $\tfrac14$, as the estimate says.

The proof works because the factorials grow fast: multiplying by $b!$ clears many denominators while leaving a tiny tail. The slower series $\sum_{n\ge1}2^{-n}=1$ shows that an infinite sum of fractions may well be rational.

## Liouville's inequality

An algebraic number cannot be approximated too well by fractions, relative to their denominators.

**Theorem.** Let $\alpha$ be a real algebraic number of degree $d$. There is a constant $c>0$ such that for all integers $p$ and $q\ge1$ with $p/q\neq\alpha$,
$$
\left|\alpha-\frac pq\right|\ge\frac{c}{q^d}.
$$

*Proof.* Let $P$ be a polynomial of degree $d$ with integer coefficients and $P(\alpha)=0$. Suppose first that $d\ge2$. Then $P$ has no rational root: if $P(r)=0$ with $r$ rational, then $P(x)=(x-r)Q(x)$, where $Q$ has rational coefficients. As $\alpha\neq r$, we would get $Q(\alpha)=0$, and clearing denominators would give an integer polynomial of degree $d-1$ with root $\alpha$. This contradicts the definition of $d$.

So $P(p/q)\ne0$. The number $q^dP(p/q)$ is a nonzero integer, hence $|P(p/q)|\ge q^{-d}$. If $|\alpha-p/q|\ge1$, any $c\le1$ will do. Otherwise let $M>0$ be an upper bound for $|P'|$ on $[\alpha-1,\alpha+1]$. By the [mean value theorem](../../calculus/derivatives/mean-value-theorem.md),
$$
\frac1{q^d}\le\left|P\!\left(\frac pq\right)-P(\alpha)\right|\le M\left|\frac pq-\alpha\right| .
$$
Take $c=\min(1,1/M)$. If $d=1$, then $\alpha=a/b$ with $b\ge1$, and $|a/b-p/q|=|aq-bp|/(bq)\ge1/(bq)$, so $c=1/b$ works. $\blacksquare$

For $\sqrt2$ take $P=x^2-2$ and the fraction $17/12$. Here $17^2-2\cdot12^2=1$, the smallest possible positive integer, and
$$
\frac{17}{12}-\sqrt2=\frac{1}{12^2\,(17/12+\sqrt2)}\approx0.002453 .
$$
Multiplied by $12^2$ this is about $0.353$, well away from zero.

## A transcendental number written down

Let
$$
\lambda=\sum_{n=1}^\infty10^{-n!}=0.110001000000000000000001\ldots
$$
with digit $1$ in the places $1,2,6,24,120,\dots$ and $0$ elsewhere.

**Theorem.** The number $\lambda$ is transcendental.

*Proof.* Cut the sum after $k$ terms. The result is a fraction $p_k/q_k$ with $q_k=10^{k!}$. The remainder is positive, and its decimal digits are $0$ and $1$ starting from place $(k+1)!$, so
$$
0<\lambda-\frac{p_k}{q_k}<2\cdot10^{-(k+1)!}=2\,q_k^{-(k+1)} .
$$
If $\lambda$ were algebraic of degree $d$, Liouville's inequality would give a fixed $c>0$ with $c\,q_k^{-d}<2q_k^{-(k+1)}$ for all $k$, that is, $c<2\,q_k^{\,d-k-1}$. For $k\ge d$ the right side is at most $2/q_k$, which tends to zero. This is a contradiction. $\blacksquare$

For $k=3$ the fraction is $110001/10^6$ and the error is about $10^{-24}$, the fourth power of $1/q_3$. No quadratic irrational allows this for arbitrarily large denominators.

![Accuracy of approximating fractions against the size of the denominator. Fractions for the square root of two (blue) follow a line of slope $2$. For the truncations of $\lambda$ (red) the lines joining the origin to the three squares have slopes $2$, $3$, $4$.](../../../figures/number-theory/arithmetic/liouville-approximation.svg)

A number that can be approximated within $q^{-n}$ by a fraction with denominator $q\ge2$, different from itself, for every $n$, is called a *Liouville number*. The same argument shows that all of them are transcendental: $c\,q^{-d}\le q^{-n}$ would give $2^{n-d}\le q^{n-d}\le1/c$ for every $n\ge d$, which is false for large $n$.

## Common mistakes and where it leads

- **"Irrational means transcendental."** The number $\sqrt2$ is a counterexample.
- **"Irrational plus irrational is irrational."** The sum of $\sqrt2$ and $2-\sqrt2$ is $2$.
- **Trusting decimals.** No finite list of digits decides whether a number is rational. A proof must use the definition of the number.
- **Reading Liouville's criterion backwards.** Very good approximations imply transcendence, but a transcendental number need not have them. The number $e$ is transcendental and is not a Liouville number; both facts need proofs beyond this page.

Transcendental numbers are in fact the rule. There are countably many integer polynomials, each nonzero one with finitely many roots, so the algebraic numbers are countable while the real numbers are not. This proves existence without exhibiting an example. The algebraic side continues with [field extensions](../../abstract-algebra/fields-and-galois-theory/field-extensions.md), and degrees explain why some [ruler and compass constructions](../../abstract-algebra/fields-and-galois-theory/ruler-and-compass-constructions.md) are impossible.
