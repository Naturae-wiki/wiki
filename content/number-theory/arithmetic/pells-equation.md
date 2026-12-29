---
id: number-theory/arithmetic/pells-equation
title: "Pell's equation"
summary: "Infinitely many integer solutions of x squared minus d y squared equals one, all from a single smallest one."
prerequisites: [number-theory/arithmetic/continued-fractions, number-theory/arithmetic/diophantine-equations]
tags: [number-theory, diophantine-equations, quadratic-irrationals]
aliases: ["equazione di Pell", "equazione di Pell-Fermat"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pell's equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pell%27s_equation"
    license: "CC-BY-SA-4.0"
    note: "Existence for non-square coefficient, fundamental solution by continued fractions, powers, negative equation, case 61, naming"
---

A square number can be one more than twice another square: $9=2\cdot4+1$ and $289=2\cdot144+1$. Does this happen again, and how often? The answer is infinitely often, and the examples are not scattered at random. The first one generates all the others by repeated multiplication, once we agree to multiply numbers that contain a square root. The same is true with $2$ replaced by any positive integer that is not a square, although the first example may be surprisingly large.

## The equation and its multiplication

Let $d$ be a positive integer that is not a perfect square. *Pell's equation* is
$$
x^2-dy^2=1,
$$
to be solved in integers. The solutions $(\pm1,0)$ are called trivial. Signs do not matter, so we look for *positive* solutions, those with $x>0$ and $y>0$.

If $d=m^2$ were a square, the equation would read $(x-my)(x+my)=1$. Both factors would be $1$ or both $-1$, giving $y=0$. That is why squares are excluded.

Attach to the pair $(x,y)$ the number $\xi=x+y\sqrt d$. Because $\sqrt d$ is irrational, $\xi$ determines $x$ and $y$. Let $\xi'=x-y\sqrt d$, and call
$$
N(\xi)=\xi\xi'=x^2-dy^2
$$
the *norm*. For two such numbers, expanding shows $(\xi\eta)'=\xi'\eta'$, hence $N(\xi\eta)=N(\xi)N(\eta)$. Solutions of Pell's equation are the numbers of norm $1$. So the product of two solutions is a solution, and the inverse of $\xi$ is $\xi'$, again a solution.

## A nontrivial solution exists

**Theorem 1.** If $d>0$ is not a square, Pell's equation has a positive solution.

*Proof.* The [continued fraction](continued-fractions.md) of the irrational number $\sqrt d$ has infinitely many convergents $p/q$, with $p,q$ positive and $|p-q\sqrt d|<1/q$. For each of them $p+q\sqrt d<2q\sqrt d+1/q$, so
$$
|p^2-dq^2|<\frac1q\left(2q\sqrt d+\frac1q\right)\le2\sqrt d+1 .
$$
The integers $p^2-dq^2$ therefore take finitely many values, and some value $k$ occurs infinitely often. It is not zero, since $\sqrt d$ is irrational. Among these infinitely many pairs, two different ones, $(p,q)$ and $(r,s)$, agree modulo $|k|$ in both entries, because there are finitely many pairs of remainders. Compute
$$
(p+q\sqrt d)(r-s\sqrt d)=X+Y\sqrt d,\qquad X=pr-dqs,\quad Y=qr-ps .
$$
Modulo $|k|$ we have $X\equiv p^2-dq^2=k\equiv0$ and $Y\equiv qp-pq=0$. So $X/k$ and $Y/k$ are integers. The norm of $X+Y\sqrt d$ is $k\cdot k$, hence
$$
\left(\frac Xk\right)^2-d\left(\frac Yk\right)^2=1 .
$$
If $Y$ were zero, then $p/q=r/s$, so $(p,q)=\lambda(r,s)$ with $\lambda>0$. Equal norms force $\lambda^2=1$, so the pairs would coincide, a contradiction. Thus $Y\ne0$, and also $X\neq0$. Taking absolute values gives a positive solution. $\blacksquare$

The proof can be followed on a small case. For $d=7$ the convergents $3/1$ and $45/17$ of $\sqrt7$ both have norm $k=2$, since $9-7=2$ and $2025-2023=2$. All four entries are odd, so the two pairs agree modulo $2$. With $(p,q)=(45,17)$ and $(r,s)=(3,1)$ we find $X=135-119=16$ and $Y=51-45=6$. Dividing by $2$ gives $(8,3)$, and indeed $64-7\cdot9=1$. The argument shows that a solution exists, but it does not promise that the one it finds is the smallest.

## All solutions come from one

Among positive solutions a larger $y$ goes with a larger $x$. The one with the smallest $y$ is the *fundamental solution* $(x_1,y_1)$. Write $\varepsilon=x_1+y_1\sqrt d$.

**Theorem 2.** The positive solutions are exactly the pairs $(x_n,y_n)$ defined by $x_n+y_n\sqrt d=\varepsilon^n$, for $n=1,2,3,\ldots$

*Proof.* Each $\varepsilon^n$ has norm $1$ and positive coefficients, so it is a positive solution. Conversely, let $\eta=x+y\sqrt d$ come from a positive solution. Then $\eta\ge\varepsilon>1$, and the powers of $\varepsilon$ grow without bound, so $\varepsilon^n\le\eta<\varepsilon^{n+1}$ for some $n\ge1$. Put
$$
\delta=\eta\,\varepsilon^{-n}=\eta\,(x_1-y_1\sqrt d)^n=a+b\sqrt d .
$$
Here $a,b$ are integers, $N(\delta)=1$ and $1\le\delta<\varepsilon$. Suppose $\delta>1$. Then $\delta'=1/\delta$ lies between $0$ and $1$. From $2a=\delta+\delta'>0$ and $2b\sqrt d=\delta-\delta'>0$ we see that $(a,b)$ is a positive solution. So $b\ge y_1$ and $a\ge x_1$, which gives $\delta\ge\varepsilon$, a contradiction. Hence $\delta=1$ and $\eta=\varepsilon^n$. $\blacksquare$

Multiplying by $\varepsilon$ once more yields the recurrence
$$
x_{n+1}=x_1x_n+dy_1y_n,\qquad y_{n+1}=y_1x_n+x_1y_n .
$$
For $d=2$ the fundamental solution is $(3,2)$, and the next ones are $(17,12)$, $(99,70)$ and $(577,408)$. Check: $577^2=332929$ and $2\cdot408^2=332928$. The solutions grow like powers of $3+2\sqrt2\approx5.83$, so they become rare quickly. They also give excellent fractions for $\sqrt2$: $577/408$ is too large by about $2\cdot10^{-6}$.

![Integer points on $x^2-2y^2=1$ (red) and on $x^2-2y^2=-1$ (blue, dashed). Both curves approach the line $x=y\sqrt2$, which contains no integer point except the origin.](../../../figures/number-theory/arithmetic/pell-hyperbola.svg)

## Finding the fundamental solution

One could try $y=1,2,3,\ldots$ until $dy^2+1$ is a square, but continued fractions are much faster, for the following reason.

**Theorem 3.** If $(x,y)$ is a positive solution, then $x/y$ is a convergent of $\sqrt d$.

*Proof.* From $(x-y\sqrt d)(x+y\sqrt d)=1$ and $x>y\sqrt d$,
$$
0<\frac xy-\sqrt d=\frac1{y(x+y\sqrt d)}<\frac1{2y^2\sqrt d}<\frac1{2y^2} .
$$
Choose a convergent $p_n/q_n$ with $q_n\le y<q_{n+1}$. By the best approximation property, $|q_n\sqrt d-p_n|\le|y\sqrt d-x|<1/(2y)$. If $x/y\ne p_n/q_n$, the two fractions differ by at least $1/(yq_n)$, so
$$
\frac1{yq_n}\le\left|\frac xy-\sqrt d\right|+\left|\sqrt d-\frac{p_n}{q_n}\right|<\frac1{2y^2}+\frac1{2yq_n} .
$$
This gives $1/q_n<1/y$, that is $y<q_n$, a contradiction. $\blacksquare$

A solution is in lowest terms, so it appears as a pair $(p_n,q_n)$. The recipe is to compute convergents and stop at the first one of norm $1$. For $d=7$, $\sqrt7=[2;1,1,1,4,\ldots]$ and

| convergent | $2/1$ | $3/1$ | $5/2$ | $8/3$ |
|---|---|---|---|---|
| $p^2-7q^2$ | $-3$ | $2$ | $-3$ | $1$ |

The fundamental solution is $(8,3)$, and the next is $(8+3\sqrt7)^2=127+48\sqrt7$.

The size of the answer varies wildly with $d$. For $d=60$ it is $(31,4)$, for $d=62$ it is $(63,8)$, but for $d=61$ it is
$$
x_1=1766319049,\qquad y_1=226153980 .
$$
Bhaskara II already had this solution in the twelfth century. Pell's name comes from a mistaken attribution by Euler.

## An application: square triangular numbers

When is a triangular number $n(n+1)/2$ a perfect square $m^2$? Multiply by $8$ and add $1$:
$$
(2n+1)^2-8m^2=1 .
$$
This is Pell's equation with $d=8$, whose fundamental solution is $(3,1)$. Every solution has $x$ odd, because $x^2=8m^2+1$, so every positive solution gives an $n$. The solutions $(3,1),(17,6),(99,35)$ give $n=1,8,49$ and the squares $1,36,1225$. Indeed $49\cdot50/2=1225=35^2$.

## The negative equation, and common mistakes

The equation $x^2-dy^2=-1$ may have no solution. For $d=3$ it would make $x^2\equiv2$ modulo $3$, which is impossible. For $d=2$ it has $(1,1)$, and $(1+\sqrt2)^2=3+2\sqrt2$ recovers the fundamental solution of the positive equation. A theorem not proved here says that it is solvable exactly when the period of the continued fraction of $\sqrt d$ has odd length.

- Squaring the entries is not a way to get new solutions: $(3^2,2^2)=(9,4)$ gives $81-32=49$. It is the number $3+2\sqrt2$ that must be squared.
- A search that finds nothing up to a million proves nothing, as $d=61$ shows. Theorem 1 guarantees a solution.
- Theorem 2 concerns the right-hand side $1$. For $x^2-dy^2=k$ there may be none, or several families.

Pell's equation is a case among [Diophantine equations](diophantine-equations.md) in which an infinite solution set is fully described. In the language of [algebraic number fields](../algebraic-number-theory/algebraic-number-fields.md), it describes the units of norm $1$ in the ring of numbers $x+y\sqrt d$ with $x,y$ integers; the [Gaussian integers](../algebraic-number-theory/gaussian-integers.md), where $d$ is replaced by $-1$, have just four units.
