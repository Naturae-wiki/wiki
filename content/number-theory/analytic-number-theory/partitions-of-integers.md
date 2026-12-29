---
id: number-theory/analytic-number-theory/partitions-of-integers
title: "Partitions of integers"
summary: "The ways to write a number as a sum, Euler's identities, the pentagonal number theorem and how fast the count grows."
prerequisites: [discrete-mathematics/combinatorics/counting-with-generating-functions]
tags: [number-theory, combinatorics, generating-functions]
aliases: ["partizioni di un intero", "teorema dei numeri pentagonali"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Integer partition"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Integer_partition"
    license: "CC-BY-SA-4.0"
    note: "Definition, values of p(n), conjugates, odd and distinct parts, exponential growth in the root of n, congruence mod 5; not the exact asymptotic constant"
---

Four coins of the same kind can be arranged in piles in five ways: one pile of four, three and one, two and two, two and two single ones, or four single ones. The order of the piles does not matter, only their sizes. Counting such arrangements looks like a children's game, and for small numbers it is. But no simple closed formula is known for the count, which reaches 190,569,292 for a hundred coins. What makes the subject remarkable is that infinite products of polynomials control it exactly.

## Partitions and their diagrams

A *partition* of an integer $n\ge0$ is a finite list of positive integers $\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_r$ with sum $n$. The $\lambda_i$ are its *parts*. The number of partitions of $n$ is written $p(n)$, and $p(0)=1$, for the empty list. The first values are

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $p(n)$ | 1 | 1 | 2 | 3 | 5 | 7 | 11 | 15 | 22 | 30 | 42 |

A partition can be drawn as a *Ferrers diagram*: a row of $\lambda_1$ dots, below it a row of $\lambda_2$ dots, and so on, aligned on the left. Reading the columns instead of the rows gives another partition of $n$, the *conjugate*. For $4+3+1$ the columns have $3,2,2,1$ dots.

Conjugating twice returns to the start, so it is a bijection. The number of parts becomes the largest part. This proves, without calculation, that *the partitions of $n$ into exactly $k$ parts are as many as those whose largest part is $k$*. For $n=5$, $k=2$ the two families are $4+1,\ 3+2$ and $2+2+1,\ 2+1+1+1$.

## The generating function

Collect all the values in one [generating function](../../discrete-mathematics/combinatorics/counting-with-generating-functions.md), $P(x)=\sum_{n\ge0}p(n)x^n$.

**Theorem (Euler).**
$$
P(x)=\prod_{k=1}^\infty\frac1{1-x^k} .
$$

*Proof.* Each factor is a geometric series, $1/(1-x^k)=1+x^k+x^{2k}+\cdots$. Choosing the term $x^{m_kk}$ in the $k$-th factor means using the part $k$ exactly $m_k$ times. A choice contributes $x^n$ when $\sum_kkm_k=n$, and such choices correspond one to one to the partitions of $n$. The infinite product makes sense for formal power series, because the coefficient of $x^n$ involves the factors with $k\le n$ and no others. $\blacksquare$

Restrictions on the parts become changes in the product. With distinct parts each $k$ is used at most once, and the product is $\prod(1+x^k)$. With odd parts, just the odd factors remain.

**Theorem (Euler).** For every $n$, the partitions of $n$ into distinct parts are as many as those into odd parts.

*Proof.* Since $1+x^k=(1-x^{2k})/(1-x^k)$,
$$
\prod_{k\ge1}(1+x^k)=\frac{\prod_{k\ge1}(1-x^{2k})}{\prod_{k\ge1}(1-x^k)}=\prod_{k\ \mathrm{odd}}\frac1{1-x^k} .
$$
The numerator cancels exactly the factors with even exponent in the denominator. $\blacksquare$

For $n=8$ there are six of each kind. The distinct ones are $8$, $7+1$, $6+2$, $5+3$, $5+2+1$, $4+3+1$. The odd ones are $7+1$, $5+3$, $5+1+1+1$, $3+3+1+1$, $3+1+1+1+1+1$ and eight ones. The two lists overlap, but they are different.

## The pentagonal number theorem

The reciprocal of $P(x)$ is $\prod(1-x^k)$. Multiplying out one expects a mess, but almost everything cancels:
$$
\prod_{k\ge1}(1-x^k)=1-x-x^2+x^5+x^7-x^{12}-x^{15}+\cdots
$$

**Theorem (Euler).**
$$
\prod_{k=1}^\infty(1-x^k)=1+\sum_{m=1}^\infty(-1)^m\left(x^{m(3m-1)/2}+x^{m(3m+1)/2}\right).
$$

*Proof.* Expanding the product, each partition of $n$ into $r$ distinct parts contributes $(-1)^rx^n$. So the coefficient of $x^n$ is the number of such partitions with $r$ even minus the number with $r$ odd. For $n\ge1$ we pair partitions with $r$ even and partitions with $r$ odd, leaving out very few.

Let $\lambda_1>\cdots>\lambda_r$ be a partition of $n$ into distinct parts. Let $s=\lambda_r$ be the smallest part, and let $t$ be the length of the longest run $\lambda_1,\lambda_1-1,\ldots,\lambda_1-t+1$ of consecutive parts starting from the largest.

- *Move A, if $s\le t$:* remove the smallest part and add $1$ to each of the $s$ largest parts.
- *Move B, if $s>t$:* subtract $1$ from each of the $t$ largest parts and add a new smallest part equal to $t$.

Both keep the sum $n$ and change $r$ by one. When are they impossible? Move A needs $s$ parts besides the smallest. It fails only if $r-1<s$, and as $s\le t\le r$ this means $s=t=r$. The parts are then $r,r+1,\ldots,2r-1$, with sum $r(3r-1)/2$. Move B leaves distinct parts unless the smallest part itself is reduced to $t$ or below. That requires $t=r$ and $s-1\le t$, so $s=r+1$. The parts are then $r+1,\ldots,2r$, with sum $r(3r+1)/2$.

The moves undo each other. After A, the $s$ raised parts form a run of exactly $s$, because the next part, if any, is now at least two smaller. The new smallest part is greater than $s$, so B is called for. It is possible: if exactly $s$ parts are left, the smallest was larger than $s$ and has been raised, so it is at least $s+2$. After B, the smallest part is $t$ and the run at the top still has length at least $t$, so A is called for. It is possible, because $t\le r$ parts remain besides the new one.

So all partitions into distinct parts cancel in pairs, except one with $m$ parts when $n=m(3m-1)/2$ or $n=m(3m+1)/2$. It contributes $(-1)^m$. These numbers are all different as $m$ varies, since $m(3m-1)/2<m(3m+1)/2<(m+1)(3m+2)/2$. $\blacksquare$

![Move A applied to $7+6+4+3+2$: the smallest row (red) has two dots, which are placed at the ends of the two longest rows. The result is $8+7+4+3$, and move B goes back.](../../../figures/number-theory/analytic-number-theory/franklin-move.svg)

The exponents $m(3m-1)/2=1,5,12,\ldots$ are the pentagonal numbers, which give the theorem its name.

## Computing the values

Multiply $P(x)$ by its reciprocal and compare coefficients of $x^n$ for $n\ge1$:
$$
p(n)=p(n-1)+p(n-2)-p(n-5)-p(n-7)+p(n-12)+p(n-15)-\cdots
$$
where $p$ of a negative number is $0$. This [recurrence](../../discrete-mathematics/combinatorics/recurrence-relations.md) has about $2\sqrt{2n/3}$ terms instead of $n$. From the table,
$$
p(10)=p(9)+p(8)-p(5)-p(3)=30+22-7-3=42 .
$$

## How fast the count grows

**Theorem.** For every $n\ge1$, $\;p(n)<e^{\pi\sqrt{2n/3}}$.

*Proof.* Let $0<x<1$. The product converges, because $\sum x^k$ does. The partial sum $\sum_{n\le N}p(n)x^n$ is at most the product of the factors with $k\le N$, so the series converges too, and Euler's identity holds for the numbers as well as for the formal series. All terms are positive, so $p(n)x^n<P(x)$. Put $x=e^{-u}$ with $u>0$. Expanding each logarithm and summing over $k$ first,
$$
\ln P(x)=\sum_{k\ge1}\sum_{m\ge1}\frac{x^{km}}m=\sum_{m\ge1}\frac1m\cdot\frac1{e^{mu}-1}<\sum_{m\ge1}\frac1{m^2u}=\frac{\pi^2}{6u} .
$$
We used $e^{mu}-1>mu$ and $\sum1/m^2=\pi^2/6$. Hence $\ln p(n)<nu+\pi^2/(6u)$. The right side is smallest for $u=\pi/\sqrt{6n}$, where both terms equal $\pi\sqrt{n/6}$. Their sum is $2\pi\sqrt{n/6}=\pi\sqrt{2n/3}$. $\blacksquare$

The exponent is the right one. The Hardy–Ramanujan formula, which we do not prove, says that
$$
p(n)\sim\frac1{4n\sqrt3}\,e^{\pi\sqrt{2n/3}} ,
$$
meaning that the ratio tends to $1$. At $n=100$ it gives about $1.993\cdot10^8$, some $4.6\%$ above the true value. So $p(n)$ grows faster than any power of $n$ but slower than any exponential $c^n$ with $c>1$.

## Common mistakes and where it leads

- Counting order. The sums $3+1$ and $1+3$ are one partition. Ordered sums, called compositions, are far more numerous: $2^{n-1}$ for $n\ge1$, so $8$ for $n=4$ against $5$ partitions.
- Guessing from the first values. The numbers $2,3,5,7,11$ are prime, but the next one is $15$.
- Forgetting $p(0)=1$ in the recurrence. Already $p(2)=p(1)+p(0)$ needs it.

Partitions also have unexpected divisibility: $p(5k+4)$ is always a multiple of $5$, as $p(4)=5$ and $p(9)=30$ illustrate. This is one of Ramanujan's congruences, not proved here. Partitions classify the [finite abelian groups](../../abstract-algebra/groups/finitely-generated-abelian-groups.md) of prime power order: for a prime $q$ there are $p(n)$ of order $q^n$. The turning of a sum into a product returns in the [Riemann zeta function](riemann-zeta-function.md), where the product runs over primes.
