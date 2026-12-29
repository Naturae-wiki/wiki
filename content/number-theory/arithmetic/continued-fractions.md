---
id: number-theory/arithmetic/continued-fractions
title: "Continued fractions"
summary: "Expansions of real numbers that give their best rational approximations."
prerequisites: [discrete-mathematics/number-theory/euclidean-algorithm, calculus/limits-and-continuity/limits-of-sequences]
tags: [number-theory, diophantine-approximation, real-numbers]
aliases: ["frazioni continue", "ridotte di una frazione continua"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Simple continued fraction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Simple_continued_fraction"
    license: "CC-BY-SA-4.0"
    note: "Recurrence, gap between convergents, best approximations of both kinds, periodic expansions and quadratic irrationals, expansion of pi"
---

Decimals approximate a number by fractions with denominators $10,100,1000$, a choice that reflects our ten fingers and not the number. Is there a way to let the number itself choose its denominators? There is: take away the whole part, turn the remainder upside down, and repeat. The whole parts found along the way encode the number, and stopping early gives fractions that no fraction with a smaller denominator can beat. This is how $\pi$ leads to $22/7$ and $355/113$.

## The expansion

Let $\alpha$ be a real number. Put $\alpha_0=\alpha$ and $a_0=\lfloor\alpha_0\rfloor$, the largest integer not exceeding $\alpha_0$. As long as $\alpha_n$ is not an integer, set
$$
\alpha_{n+1}=\frac1{\alpha_n-a_n},\qquad a_{n+1}=\lfloor\alpha_{n+1}\rfloor .
$$
Since $0<\alpha_n-a_n<1$, we have $\alpha_{n+1}>1$, so $a_1,a_2,\ldots$ are positive integers; $a_0$ may be zero or negative. We write
$$
[a_0;a_1,a_2,\ldots,a_n]=a_0+\cfrac1{a_1+\cfrac1{a_2+\cdots+\cfrac1{a_n}}} .
$$
By construction $\alpha=[a_0;a_1,\ldots,a_n,\alpha_{n+1}]$, where the last entry is a real number.

For a fraction this is the [Euclidean algorithm](../../discrete-mathematics/number-theory/euclidean-algorithm.md). The divisions $67=2\cdot29+9$, $29=3\cdot9+2$, $9=4\cdot2+1$, $2=2\cdot1$ have quotients $2,3,4,2$, and $67/29=[2;3,4,2]$. The algorithm ends for every rational number. Conversely, a finite expression with integer entries is rational. So the process goes on for ever exactly when $\alpha$ is irrational.

## Convergents

The fraction obtained by stopping at $a_n$ is the $n$-th *convergent*. It need not be recomputed from the bottom up. Define
$$
p_n=a_np_{n-1}+p_{n-2},\qquad q_n=a_nq_{n-1}+q_{n-2},
$$
starting from $p_{-2}=0$, $p_{-1}=1$, $q_{-2}=1$, $q_{-1}=0$.

**Lemma 1.** For $n\ge1$ and real $t>0$,
$$
[a_0;a_1,\ldots,a_{n-1},t]=\frac{t\,p_{n-1}+p_{n-2}}{t\,q_{n-1}+q_{n-2}} .
$$

*Proof.* For $n=1$ the right side is $(ta_0+1)/t=a_0+1/t$. Assume the formula for $n$. Then $[a_0;\ldots,a_n,t]$ is $[a_0;\ldots,a_{n-1},s]$ with $s=a_n+1/t$, so it equals
$$
\frac{(a_n+1/t)p_{n-1}+p_{n-2}}{(a_n+1/t)q_{n-1}+q_{n-2}}=\frac{p_n+p_{n-1}/t}{q_n+q_{n-1}/t}=\frac{tp_n+p_{n-1}}{tq_n+q_{n-1}} . \qquad\blacksquare
$$

With $t=a_n$ the lemma says that the $n$-th convergent is $p_n/q_n$.

**Lemma 2.** For $n\ge0$, $p_nq_{n-1}-p_{n-1}q_n=(-1)^{n-1}$.

*Proof.* For $n=0$ the left side is $a_0\cdot0-1\cdot1=-1$. For $n\ge1$, inserting the recurrences, the terms with $a_n$ cancel and
$$
p_nq_{n-1}-p_{n-1}q_n=-(p_{n-1}q_{n-2}-p_{n-2}q_{n-1}),
$$
so the sign alternates. $\blacksquare$

A common divisor of $p_n$ and $q_n$ divides $\pm1$, so convergents are automatically in lowest terms.

## How close they are

**Theorem.** If $\alpha$ is irrational, then for $n\ge0$
$$
\alpha-\frac{p_n}{q_n}=\frac{(-1)^n}{q_n(\alpha_{n+1}q_n+q_{n-1})},\qquad
\left|\alpha-\frac{p_n}{q_n}\right|<\frac1{q_nq_{n+1}},
$$
and $p_n/q_n\to\alpha$.

*Proof.* Lemma 1 with $t=\alpha_{n+1}$ gives $\alpha=(\alpha_{n+1}p_n+p_{n-1})/(\alpha_{n+1}q_n+q_{n-1})$. Subtracting $p_n/q_n$, the numerator over the common denominator is $p_{n-1}q_n-p_nq_{n-1}=(-1)^n$. As $\alpha_{n+1}>a_{n+1}$, the bracket exceeds $a_{n+1}q_n+q_{n-1}=q_{n+1}$. Finally $q_0=1$, $q_1\ge1$ and $q_{n+1}\ge q_n+q_{n-1}$, so the denominators increase without bound, and the error tends to zero in the sense of [limits of sequences](../../calculus/limits-and-continuity/limits-of-sequences.md). $\blacksquare$

The errors alternate in sign: even convergents lie below $\alpha$, odd ones above. Two consecutive convergents therefore enclose $\alpha$, which gives a guaranteed interval without knowing the number in advance: from $3/2$ and $7/5$ we learn that $\sqrt2$ lies between $1.4$ and $1.5$.

## Best approximations

**Theorem.** Let $\alpha$ be irrational, $n\ge0$, and let $p,q$ be integers with $1\le q<q_{n+1}$. Then
$$
|q\alpha-p|\ge|q_n\alpha-p_n|,
$$
with equality only for $p=p_n$, $q=q_n$.

*Proof.* Consider the system $p=up_n+vp_{n+1}$, $q=uq_n+vq_{n+1}$. Its determinant is $\pm1$ by Lemma 2, so $u,v$ are integers. If $v=0$, then $q=uq_n>0$ gives $u\ge1$, and $|q\alpha-p|=u|q_n\alpha-p_n|$; equality needs $u=1$.

Let $v\ne0$. If $u=0$, then $q=vq_{n+1}\ge q_{n+1}$, excluded. If $u,v$ were both positive, $q$ would exceed $q_{n+1}$; if both negative, $q$ would be negative. So they have opposite signs. The numbers $q_n\alpha-p_n$ and $q_{n+1}\alpha-p_{n+1}$ also have opposite signs, so in
$$
q\alpha-p=u(q_n\alpha-p_n)+v(q_{n+1}\alpha-p_{n+1})
$$
the two terms have the same sign. Their absolute values add, and the sum is greater than $|q_n\alpha-p_n|$. $\blacksquare$

**Corollary.** For $n\ge1$, a fraction $p/q\ne p_n/q_n$ with $1\le q\le q_n$ is strictly farther from $\alpha$ than $p_n/q_n$. Indeed $q_n<q_{n+1}$, so the theorem applies, and dividing $|q\alpha-p|>|q_n\alpha-p_n|$ by $q\le q_n$ keeps the inequality.

The case $n=0$ is a real exception: for $\alpha=\sqrt3$ the convergent $1/1$ is worse than $2/1$.

## What the entries say

The error formula also shows how good each convergent is relative to its denominator. We know that $a_{n+1}<\alpha_{n+1}<a_{n+1}+1$ and, for $n\ge0$, that $0\le q_{n-1}\le q_n$. Inserting these bounds,
$$
\frac1{(a_{n+1}+2)\,q_n^2}<\left|\alpha-\frac{p_n}{q_n}\right|<\frac1{a_{n+1}\,q_n^2} .
$$
So a large entry means that the convergent just before it is unusually accurate, and small entries mean that no convergent is much better than its denominator squared promises.

The extreme case has every entry equal to $1$. The number $\varphi=[1;1,1,\ldots]$ satisfies $\varphi=1+1/\varphi$, so it is the golden ratio $(1+\sqrt5)/2$. Its convergents $1,\,2,\,3/2,\,5/3,\,8/5,\,13/8$ are ratios of consecutive Fibonacci numbers. For $13/8$ the error is about $0.00697$, and multiplied by $8^2$ it is about $0.446$. The estimate above allows anything between $1/3$ and $1$. In this sense the golden ratio is the hardest number to approximate by fractions.

## Worked examples

For $\pi$ the algorithm gives $a_0,\ldots,a_4=3,7,15,1,292$. The recurrence produces
$$
\frac31,\quad\frac{22}7,\quad\frac{333}{106},\quad\frac{355}{113},\quad\frac{103993}{33102}.
$$
The large entry $292$ announces that the convergent before it is very good. The bound of the first theorem is $1/(113\cdot33102)\approx2.673\cdot10^{-7}$, and the true error of $355/113$ is about $2.668\cdot10^{-7}$. Six decimal digits are bought with a three-digit denominator.

![Distance from $q\pi$ to the nearest integer for $q$ up to $120$. The new minima, in red, occur at the denominators of the convergents, $1$, $7$, $106$ and $113$.](../../../figures/number-theory/arithmetic/pi-best-approximations.svg)

For $\sqrt2$ no decimals are needed. Since $\sqrt2-1=1/(\sqrt2+1)$ and $\sqrt2+1=2+(\sqrt2-1)$, the same remainder returns for ever, and $\sqrt2=[1;2,2,2,\ldots]$. The convergents are $1,\,3/2,\,7/5,\,17/12,\,41/29$.

This is a case of a general fact: an infinite expansion is periodic from some point on exactly when the number is a quadratic irrational, an irrational root of a quadratic equation with integer coefficients. One direction is short. If a number $\beta$ has a purely periodic expansion of period $n$, then Lemma 1 with $t=\beta$ gives $\beta(\beta q_{n-1}+q_{n-2})=\beta p_{n-1}+p_{n-2}$, a quadratic equation. A finite initial block changes $\beta$ by a fractional linear map with integer coefficients, which keeps it quadratic. The converse is not proved here.

## Common mistakes and where it leads

- Believing that every good approximation is a convergent. The fraction $13/4$ is closer to $\pi$ than any fraction with denominator $1$, $2$ or $3$, but it is not a convergent. What characterises convergents, apart from the exception at $n=0$, is the stronger comparison of $|q\alpha-p|$.
- Rounding to the nearest integer instead of taking the floor. This gives a different expansion, for which the formulas above need changes.
- Computing many entries from a rounded decimal. The error grows at each inversion, and the later entries belong to the rounded number.
- Forgetting that rational numbers have two finite forms, since $[2;3,4,2]=[2;3,4,1,1]$. The algorithm gives the first.

The size of the entries measures how well a number can be approximated, a theme continued in [irrational and transcendental numbers](irrational-and-transcendental-numbers.md). Among the convergents of $\sqrt d$ are all the positive solutions of [Pell's equation](pells-equation.md), one of the classical [Diophantine equations](diophantine-equations.md).
