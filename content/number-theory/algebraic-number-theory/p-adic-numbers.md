---
id: number-theory/algebraic-number-theory/p-adic-numbers
title: "p-adic numbers"
summary: "Completing the rationals so that high powers of a prime are small, and lifting solutions with Hensel's lemma."
prerequisites: [discrete-mathematics/number-theory/modular-arithmetic, real-analysis/metric-spaces/complete-metric-spaces]
tags: [number-theory, p-adic-numbers, completion]
aliases: [Numeri p-adici, Interi p-adici, Lemma di Hensel]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/calculus/p-adic.tex: p-adic integers, base p expansion, absolute value, ultrametric inequality, series, completeness"
  - title: "Hensel's lemma"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hensel%27s_lemma"
    license: "CC-BY-SA-4.0"
    note: "Unique lifting of a simple root to every power of the modulus; square roots in the p-adic integers for odd p"
---

Suppose we want to solve an equation in whole numbers and we look at it modulo $7$, then modulo $49$, then modulo $343$. Each step gives a finer picture. If we decide that two numbers are close when their difference is divisible by a high power of $7$, then a chain of better and better solutions is a sequence that converges. Its limit may not be a rational number, just as the decimal approximations of $\sqrt2$ have no rational limit. Filling the gaps gives a new number system, the $7$-adic numbers, and there is one for every prime.

## A new size for the rationals

Fix a prime $p$. Every rational $x\ne0$ can be written $x=p^k\frac ab$ with $k,a,b\in\mathbb Z$ and $a,b$ not divisible by $p$. The exponent $k$ is determined by $x$; it is the **valuation** $v_p(x)$. The **$p$-adic absolute value** is

$$
|x|_p=p^{-v_p(x)},\qquad |0|_p=0 .
$$

For example $|50|_5=1/25$, $|3/10|_5=5$ and $|7|_5=1$.

**Proposition.** For all rationals $x,y$: $|xy|_p=|x|_p|y|_p$ and $|x+y|_p\le\max(|x|_p,|y|_p)$. If $|x|_p\ne|y|_p$, the second relation is an equality.

*Proof.* If $x$ or $y$ is $0$ everything is clear. Let $x=p^ka/b$ and $y=p^lc/d$ as above with $k\le l$. Then $xy=p^{k+l}ac/(bd)$, and $p$ divides neither $ac$ nor $bd$. Also

$$
x+y=p^k\,\frac{ad+p^{l-k}bc}{bd}.
$$

The numerator is an integer and $p\nmid bd$, so $v_p(x+y)\ge k$ or $x+y=0$. If $l>k$, the numerator is not divisible by $p$, and $v_p(x+y)=k$. $\blacksquare$

The inequality is stronger than the triangle inequality, so $d(x,y)=|x-y|_p$ is a distance on $\mathbb Q$. It is called *ultrametric*. One consequence is that every point of a disc is a centre of it: if $|b-a|_p\le r$, then $|x-a|_p\le r$ and $|x-b|_p\le r$ say the same thing.

## Completing

The rationals are not complete for this distance: for $p=7$ we shall meet a Cauchy sequence whose limit would be a square root of $2$. The field $\mathbb Q_p$ of **$p$-adic numbers** is the [completion](../../real-analysis/metric-spaces/complete-metric-spaces.md) of $\mathbb Q$ for $|\cdot|_p$. Sums and products extend by taking limits: if $x_n\to x$ and $y_n\to y$, the sequences $x_n+y_n$ and $x_ny_n$ are Cauchy, since for instance

$$
|x_ny_n-x_my_m|_p\le\max\big(|x_n|_p|y_n-y_m|_p,\ |y_m|_p|x_n-x_m|_p\big)
$$

and Cauchy sequences are bounded. The absolute value extends too, and the proposition remains true. If $x\neq0$, then $|x_n-x|_p<|x|_p$ for large $n$, so $|x_n|_p=|x|_p$ by the equality case. Hence the values of $|\cdot|_p$ on $\mathbb Q_p$ are still $0$ and powers of $p$. Moreover $|1/x_n-1/x_m|_p=|x_m-x_n|_p/|x|_p^2$ for large $n,m$, so inverses exist and $\mathbb Q_p$ is a field.

The **$p$-adic integers** are $\mathbb Z_p=\{x\in\mathbb Q_p:|x|_p\le1\}$. By the proposition they form a ring. For $x,y\in\mathbb Z_p$ we write $x\equiv y\pmod{p^n}$ when $|x-y|_p\le p^{-n}$, that is, when $x-y\in p^n\mathbb Z_p$.

**Theorem.** Every $x\in\mathbb Z_p$ is, in exactly one way, a sum

$$
x=\sum_{k=0}^\infty a_kp^k,\qquad a_k\in\{0,1,\dots,p-1\},
$$

and every such series converges in $\mathbb Z_p$.

*Proof.* The partial sums $s_n=\sum_{k<n}a_kp^k$ satisfy $|s_m-s_n|_p\le p^{-n}$ for $m\geq n$, so they are Cauchy and converge, to an element with absolute value at most $1$.

Now let $x\in\mathbb Z_p$ and $n\ge1$. Choose a rational $r$ with $|x-r|_p\le p^{-n}$. Then $|r|_p\le1$, so $r=a/b$ with $p\nmid b$. By [modular arithmetic](../../discrete-mathematics/number-theory/modular-arithmetic.md), $b$ is invertible modulo $p^n$, so an integer $c$ satisfies $bc\equiv a\pmod{p^n}$, and $|r-c|_p=|a-bc|_p\le p^{-n}$. Hence $x\equiv c\pmod{p^n}$. There is exactly one such $c$ with $0\le c<p^n$, because two integers congruent to $x$ are congruent to each other; call it $c_n$. Since $c_{n+1}\equiv c_n\pmod{p^n}$, the base $p$ digits of $c_{n+1}$ extend those of $c_n$. They define the $a_k$, with $s_n=c_n\to x$. Any expansion of $x$ has $s_n\equiv x\pmod{p^n}$ and $0\le s_n<p^n$, so $s_n=c_n$, and the digits are unique. $\blacksquare$

![The $3$-adic integers. The three large discs are the classes modulo $3$, the nine small ones the classes modulo $9$. Two numbers are close when they share many discs: $1$ is nearer to $10$ than to $2$.](../../../figures/number-theory/algebraic-number-theory/three-adic-integers-as-nested-discs.svg)

For instance $-1=\sum_k(p-1)p^k$: adding $1$ to the partial sum $p^n-1$ gives $p^n$, which tends to $0$. A general element of $\mathbb Q_p$ becomes a $p$-adic integer after multiplication by a power of $p$, so it has an expansion with finitely many negative powers.

## Hensel's lemma

**Theorem.** Let $f$ be a polynomial with coefficients in $\mathbb Z_p$, and let $a\in\mathbb Z_p$ satisfy

$$
f(a)\equiv0\pmod p,\qquad f'(a)\not\equiv0\pmod p .
$$

Then there is exactly one $\alpha\in\mathbb Z_p$ with $f(\alpha)=0$ and $\alpha\equiv a\pmod p$.

*Proof.* Expanding powers of $x+h$ gives, for $x,h\in\mathbb Z_p$,

$$
f(x+h)=f(x)+f'(x)h+h^2g(x,h),\qquad g(x,h)\in\mathbb Z_p .
$$

Put $a_1=a$. Suppose $a_n\equiv a\pmod p$ and $f(a_n)\equiv0\pmod{p^n}$. Then $f'(a_n)\equiv f'(a)\not\equiv0\pmod p$, so $|f'(a_n)|_p=1$ and $h=-f(a_n)/f'(a_n)$ lies in $p^n\mathbb Z_p$. Let $a_{n+1}=a_n+h$. The first two terms of the expansion cancel, so $f(a_{n+1})=h^2g$ is divisible by $p^{2n}$, hence by $p^{n+1}$. By induction $|a_{n+1}-a_n|_p\le p^{-n}$. By the ultrametric inequality $(a_n)$ is Cauchy; let $\alpha$ be its limit. Then $\alpha\equiv a\pmod p$. Polynomials are continuous, so $f(\alpha)=\lim f(a_n)=0$.

For uniqueness, let $\beta=\alpha+h$ be another root with $|h|_p<1$, $h\neq0$. Then $0=f'(\alpha)h+h^2g$, so $f'(\alpha)=-hg$ would be divisible by $p$, a contradiction. $\blacksquare$

The recipe is Newton's method. The number of correct digits at least doubles at each step.

## Worked example: a square root of 2

Take $p=7$ and $f(x)=x^2-2$. Since $3^2-2=7$ and $f'(3)=6$, the lemma applies with $a=3$. Finding one digit at a time:

| Modulus | Root | Check |
| --- | --- | --- |
| $7$ | $3$ | $3^2-2=7$ |
| $7^2$ | $10=3+1\cdot7$ | $10^2-2=2\cdot7^2$ |
| $7^3$ | $108=10+2\cdot7^2$ | $108^2-2=34\cdot7^3$ |
| $7^4$ | $2166=108+6\cdot7^3$ | $2166^2-2=1954\cdot7^4$ |

So $\mathbb Q_7$ contains $\alpha=3+1\cdot7+2\cdot7^2+6\cdot7^3+\cdots$ with $\alpha^2=2$. The other root, $-\alpha$, is the one congruent to $4$. The sequence $3,10,108,\dots$ is Cauchy in $\mathbb Q$ but has no rational limit, because $\sqrt2$ is irrational.

**Without the hypothesis.** In $\mathbb Q_5$ the number $2$ has no square root. A root would have absolute value $1$, and the squares modulo $5$ are $0,1,4$. The condition on $f'$ matters as well. For $p=2$ and $f=x^2-3$ we have $f(1)\equiv0\pmod2$ but $f'(1)=2\equiv0$. There is no root in $\mathbb Z_2$, since $3$ is not a square modulo $4$. Yet $x^2-p^2$ has the root $p$ although $f'(p)=2p\equiv0$: when the condition fails, the lemma is silent, and either outcome is possible.

## Common mistakes

- Reading size the usual way. In $\mathbb Q_p$ the powers $p^n$ tend to $0$ and $p^{-n}$ is large.
- Confusing $\mathbb Z_p$ with $\mathbb Z/p\mathbb Z$. The first is infinite and contains $\mathbb Z$; the second is its quotient by $p\mathbb Z_p$.
- Trusting real convergence tests. In $\mathbb Q_p$ a series converges if and only if its terms tend to $0$: by the ultrametric inequality a block of consecutive terms is no larger than its largest term.
- Ordering $p$-adic numbers. No order compatible with sums and products exists, because some negative integer is a square, while squares are not negative in an ordered field. For odd $p$, Hensel's lemma for $x^2-(1-p)$ at $a=1$ makes $1-p$ a square. For $p=2$, the lemma for $y^2+y+2$ at $a=0$ gives a root $y$, and $(1+2y)^2=1+4(y^2+y)=-7$.

## Where it leads

An integer polynomial equation with an integer solution has one in $\mathbb R$ and in every $\mathbb Z_p$. This gives a first test for [Diophantine equations](../arithmetic/diophantine-equations.md). For odd $p$, Hensel's lemma turns [quadratic residues](../arithmetic/quadratic-residues.md) modulo $p$ into squares in $\mathbb Z_p$. The same completion, carried out with prime ideals, can be applied to [algebraic number fields](algebraic-number-fields.md).
