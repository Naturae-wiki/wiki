---
id: number-theory/arithmetic/diophantine-equations
title: "Diophantine equations"
summary: "Equations to be solved in integers, from linear ones and Pythagorean triples to proofs that no solution exists."
prerequisites: [discrete-mathematics/number-theory/euclidean-algorithm, discrete-mathematics/number-theory/modular-arithmetic]
tags: [number-theory, integers, equations]
aliases: ["equazioni diofantee", "terne pitagoriche", "discesa infinita"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Diophantine equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diophantine_equation"
    license: "CC-BY-SA-4.0"
    note: "Linear case, Pythagorean triples through the point (-1, 0), modular obstructions, infinite descent, Hilbert's tenth problem and its dates"
---

A circle has infinitely many points, but we may ask for something more delicate: which of them have coordinates that are fractions? A right triangle can have any two legs, but when are all three sides whole numbers? Questions like these turn an ordinary equation into an arithmetic problem. Allowing integers and nothing else removes most of the solutions, sometimes all of them, and what is left depends on divisibility rather than on size. This page shows the main tools for finding every solution, and the main tools for proving that there is none.

## What is being asked

A *Diophantine equation* is a polynomial equation with integer coefficients, in one or more unknowns, whose solutions are sought in the integers. There are three natural questions: does a solution exist, are there finitely many, and can all of them be described?

The linear case has a complete answer. For integers $a,b$, not both zero, the equation $ax+by=c$ has an integer solution exactly when $\gcd(a,b)$ divides $c$. The [Euclidean algorithm](../../discrete-mathematics/number-theory/euclidean-algorithm.md) finds one solution, and the others follow by adding multiples of a fixed step. The page on [linear Diophantine equations](../../discrete-mathematics/number-theory/linear-diophantine-equations.md) has the proof.

Beyond degree one there is no uniform recipe, but factoring often helps. Take $x^2-y^2=45$ with $x,y>0$. The left side is $(x-y)(x+y)$, a product of two positive integers, the first smaller than the second. The possible pairs are $(1,45)$, $(3,15)$ and $(5,9)$. Half the sum gives $x$ and half the difference gives $y$, so the solutions are $(23,22)$, $(9,6)$ and $(7,2)$. The list is complete, because an integer has finitely many divisors.

## Pythagorean triples

A triple of positive integers with $x^2+y^2=z^2$ is *primitive* if no integer greater than $1$ divides all three. Every triple is a multiple of a primitive one, so primitive triples are enough.

In a primitive triple $x$ and $y$ are not both even, since $z$ would then be even too. They are not both odd either: an odd square is $1$ modulo $4$, so the sum would be $2$ modulo $4$, and no square is. Hence exactly one of them is even, and we may call it $y$.

**Theorem.** The primitive triples with $y$ even are exactly
$$
x=m^2-n^2,\qquad y=2mn,\qquad z=m^2+n^2,
$$
where $m>n>0$ are coprime integers of opposite parity. Each triple comes from one pair $(m,n)$.

*Proof.* Let $(x,y,z)$ be primitive with $y$ even. Then $x$ and $z$ are odd, and
$$
\left(\frac y2\right)^2=\frac{z+x}2\cdot\frac{z-x}2 .
$$
Both factors are positive integers. A prime dividing both would divide their sum $z$ and their difference $x$, hence also $y^2=z^2-x^2$ and $y$, against primitivity. So the factors are coprime. In the factorisation of a square every prime has an even exponent, and here each prime occurs in one factor alone. Each factor is therefore a square:
$$
\frac{z+x}2=m^2,\qquad \frac{z-x}2=n^2,\qquad m>n>0 .
$$
Adding, subtracting and multiplying give the three formulas. The numbers $m,n$ are coprime because their squares are, and they have opposite parity because $m^2+n^2=z$ is odd. They are determined by $x$ and $z$.

Conversely, take $m,n$ as in the statement. The identity $(m^2-n^2)^2+(2mn)^2=(m^2+n^2)^2$ holds by expansion. If a prime $p$ divided all three numbers, it would be odd, because $m^2+n^2$ is odd. It would divide $z+x=2m^2$ and $z-x=2n^2$, hence both $m$ and $n$, which is impossible. $\blacksquare$

| $m,n$ | $x$ | $y$ | $z$ |
|---|---|---|---|
| $2,1$ | $3$ | $4$ | $5$ |
| $3,2$ | $5$ | $12$ | $13$ |
| $4,1$ | $15$ | $8$ | $17$ |
| $4,3$ | $7$ | $24$ | $25$ |
| $5,2$ | $21$ | $20$ | $29$ |

The parity hypothesis matters: $m=3$, $n=1$ gives $(8,6,10)$, a genuine triple but not a primitive one.

## The same triples from geometry

Dividing by $z^2$ turns a triple into a point with rational coordinates on the unit circle $X^2+Y^2=1$. One such point is obvious, $(-1,0)$. Draw the line of slope $t$ through it, $Y=t(X+1)$. Substituting,
$$
(X+1)\bigl[(X-1)+t^2(X+1)\bigr]=0,
$$
so the second intersection is
$$
X=\frac{1-t^2}{1+t^2},\qquad Y=\frac{2t}{1+t^2}.
$$
If $t$ is rational, the point is rational. If the point is rational and different from $(-1,0)$, the slope $t=Y/(X+1)$ is rational. With $t=n/m$ the formulas of the theorem reappear. For $t=\tfrac12$ we get $\left(\tfrac35,\tfrac45\right)$.

![Lines through $(-1,0)$ with rational slope $t$ meet the unit circle again at rational points, and each gives a Pythagorean triple.](../../../figures/number-theory/arithmetic/rational-points-circle.svg)

The method works for a non-degenerate conic with rational coefficients as soon as one rational point is known. (A degenerate one can behave differently: $X^2=2Y^2$, a pair of lines, has the origin as its one rational point.) It does not supply the first point, and some conics have none, as we now see.

## Proving that there is no solution

If an equation has an integer solution, it has one modulo every $n$. Turning this around, a contradiction in [modular arithmetic](../../discrete-mathematics/number-theory/modular-arithmetic.md) excludes solutions. For example $x^2+y^2=4k+3$ is impossible for every integer $k$: squares are $0$ or $1$ modulo $4$, so a sum of two is $0$, $1$ or $2$.

A second tool is *infinite descent*: from any solution construct a smaller one of the same kind. Positive integers cannot decrease for ever, so there was no solution to begin with.

**Theorem.** The only integer solution of $x^2+y^2=3z^2$ is $x=y=z=0$.

*Proof.* Suppose there is another solution. Then $z\neq0$, since $z=0$ forces $x=y=0$. Choose one with $|z|$ as small as possible. Modulo $3$ the squares are $0$ and $1$, and $x^2+y^2\equiv0$ is possible only if both squares are $0$. So $3$ divides $x$ and $y$, and $9$ divides $3z^2$. Then $3$ divides $z^2$, hence $z$. Now $(x/3,y/3,z/3)$ is a solution with a smaller nonzero third entry, a contradiction. $\blacksquare$

Consequently the circle $X^2+Y^2=3$ has no rational point at all. The coefficient is essential: $x^2+y^2=2z^2$ has the solution $(1,7,5)$, since $1+49=50$. Descent also settles the exponent four in [Fermat's last theorem](../algebraic-number-theory/fermats-last-theorem.md).

## Limits of the methods

A congruence can disprove, but passing every congruence test proves nothing. The equation $(2x-1)(3x-1)=0$ has no integer solution. Yet it has a solution modulo every $n$. Write $n=2^am$ with $m$ odd. Then $2$ is invertible modulo $m$ and $3$ is invertible modulo $2^a$, and the [Chinese remainder theorem](../../discrete-mathematics/number-theory/chinese-remainder-theorem.md) gives an $x$ with $2x\equiv1$ modulo $m$ and $3x\equiv1$ modulo $2^a$. The product is then divisible by $n$.

In 1900 Hilbert asked, as the tenth of his problems, for a procedure deciding whether any given Diophantine equation has an integer solution. In 1970 Yuri Matiyasevich, building on work of Martin Davis, Hilary Putnam and Julia Robinson, completed the proof that no such algorithm exists. The proof, not given here, connects these equations with the [halting problem](../../theory-of-computation/computability/halting-problem.md).

## Common mistakes and where it leads

- Checking small numbers and concluding that there is no solution. The smallest positive solution can be enormous, as [Pell's equation](pells-equation.md) shows with coefficient $61$.
- Confusing integer and rational solutions. For an equation in which all terms have the same degree, clearing denominators passes from one to the other. In general it does not: $2x=1$ has a rational solution and no integer one.
- Splitting a square into square factors without checking that the factors are coprime. For instance $36=2\cdot18$.

The questions continue with [sums of squares](sums-of-squares.md), and with cubic equations, whose rational points on [elliptic curves](../algebraic-number-theory/elliptic-curves.md) can again be combined by drawing lines.
