---
id: number-theory/algebraic-number-theory/fermats-last-theorem
title: "Fermat's last theorem"
summary: "No nonzero whole numbers satisfy the equation beyond exponent two: descent for exponent four and the road through elliptic curves."
prerequisites: [number-theory/algebraic-number-theory/elliptic-curves, number-theory/algebraic-number-theory/ideal-class-group]
tags: [fermats-last-theorem, infinite-descent, elliptic-curves]
aliases: ["ultimo teorema di Fermat", "discesa infinita"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Fermat's Last Theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fermat%27s_Last_Theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked the statement, that exponent 4 was settled by descent, Kummer and regular primes, and the roles and dates of Frey, Serre, Ribet, Wiles and Taylor"
---

A square can be split into two squares: $9+16=25$. Can a cube be split into two cubes, or a fourth power into two fourth powers? Fermat claimed that it cannot, for any power beyond the second. The question needs nothing more than multiplication to be understood, yet the answer took until the 1990s. This page proves the case of exponent four completely, by showing that any solution would give a smaller one. It then describes, without proof, how a solution for a larger exponent would create an elliptic curve that cannot exist.

## The statement and two reductions

**Theorem.** If $n\ge3$ is an integer, there are no positive integers $a,b,c$ with
$$
a^n+b^n=c^n .
$$

It is enough to treat $n=4$ and $n$ an odd prime. Indeed, every $n\ge3$ is divisible by $4$ or by an odd prime. If $n=km$, then a solution for $n$ gives $(a^k)^m+(b^k)^m=(c^k)^m$, a solution for $m$.

We may also suppose that $a,b,c$ have no common factor. If a prime divides two of them, then its $n$-th power divides the $n$-th power of the third, so it divides the third too and can be cancelled from all.

## Exponent four by descent

We prove a stronger statement, with a square on the right in place of a fourth power. The method is *infinite descent*, a form of [proof by contradiction](../../discrete-mathematics/logic-and-proof/methods-of-proof.md): a solution would produce another with smaller positive integers, and this cannot go on for ever.

**Lemma.** Let $X,Y,Z$ be positive integers with $X^2+Y^2=Z^2$, no common factor, and $Y$ even. Then there are coprime positive integers $m>n$, of opposite parity, with
$$
X=m^2-n^2,\qquad Y=2mn,\qquad Z=m^2+n^2 .
$$

*Proof.* As above, no prime divides two of the three numbers, so $X$ and $Z$ are odd. Put $r=(Z+X)/2$ and $s=(Z-X)/2$, which are positive integers. A common prime factor of $r,s$ would divide $r+s=Z$ and $r-s=X$, so $r,s$ are coprime. Moreover $rs=(Z^2-X^2)/4=(Y/2)^2$. Two coprime positive integers whose product is a square are both squares, so $r=m^2$ and $s=n^2$, with $m>n$ coprime. This gives the formulas, and since $X=m^2-n^2$ is odd, $m$ and $n$ have opposite parity. $\blacksquare$

**Theorem (Fermat).** There are no positive integers with $x^4+y^4=z^2$.

*Proof.* Suppose there are, and choose a solution with $z$ as small as possible. If a prime $p$ divided both $x$ and $y$, then $p^4$ would divide $z^2$, so $p^2$ would divide $z$, and $(x/p,\,y/p,\,z/p^2)$ would be a smaller solution. So $x,y$ are coprime. They are not both odd, since then $z^2$ would leave remainder $2$ on division by $4$, which no square does. By symmetry let $y$ be even and $x$ odd.

Apply the lemma to $(x^2)^2+(y^2)^2=z^2$. There are coprime $m>n>0$ with
$$
x^2=m^2-n^2,\qquad y^2=2mn,\qquad z=m^2+n^2 .
$$
The first equation reads $x^2+n^2=m^2$, again with no common factor and with $x$ odd. As before, $x$ and $n$ cannot both be odd, so $n$ is even and $m$ is odd. The lemma applies a second time: there are coprime $r,s>0$ with
$$
n=2rs,\qquad m=r^2+s^2 .
$$
Then $y^2=2mn=4rs\,m$, that is
$$
\left(\frac y2\right)^2=r\,s\,(r^2+s^2).
$$
The factors $r$, $s$ and $r^2+s^2$ are coprime in pairs, because $r$ and $s$ are. Their product is a square, so each is a square: $r=u^2$, $s=v^2$ and $m=w^2$. Therefore
$$
u^4+v^4=w^2 ,
$$
another solution in positive integers. But $w\le w^2=m<m^2+n^2=z$, which contradicts the choice of $z$. $\blacksquare$

If $a^4+b^4=c^4$, then $a^4+b^4=(c^2)^2$, so exponent four is settled. Direct search agrees: no pair $x,y<600$ makes $x^4+y^4$ a square.

![In the first quadrant, the curves with exponents 2, 3 and 4. The marked points on the circle come from Pythagorean triples; on the other two curves the theorem leaves only the end points as rational points of this arc.](../../../figures/number-theory/algebraic-number-theory/fermat-curves.svg)

The figure restates the problem. Dividing by $c^n$, a solution is a point with positive rational coordinates on $x^n+y^n=1$. The circle has infinitely many. The curves with larger $n$ pass through the same region and avoid all of them.

## The same result on an elliptic curve

The theorem just proved determines all the rational points of one [elliptic curve](elliptic-curves.md), $Y^2=X^3-4X$.

Suppose $(X,Y)$ is a rational point with $Y\neq0$. Then $X\ne0$, and we set $t=Y/(2X)$ and $s=X/2-t^2$. The equation of the curve, divided by $X$, gives $X^2-4=Y^2/X=4t^2X$. Hence
$$
s^2=\frac{X^2}{4}-t^2X+t^4=1+t^4 .
$$
Here $t$ is a nonzero rational number. Write $|t|=x/y$ with positive integers: then $x^4+y^4=(y^2s)^2$. The number $y^2s$ is rational with integer square, so it is an integer, and it is not zero. This contradicts Fermat's theorem.

So the rational points are $(0,0)$, $(2,0)$, $(-2,0)$ and the point $O$ at infinity. Each of the first three equals its own opposite, so the group is $\mathbb Z/2\oplus\mathbb Z/2$, with rank zero. A statement about fourth powers has become a statement about the group of a cubic curve.

## Odd exponents: factorisation

For an odd prime $p$, let $\zeta$ be a primitive $p$-th root of unity. In the [cyclotomic field](../../abstract-algebra/fields-and-galois-theory/cyclotomic-fields.md) generated by $\zeta$ the left side splits into linear factors:
$$
a^p+b^p=(a+b)(a+\zeta b)(a+\zeta^2b)\cdots(a+\zeta^{p-1}b).
$$
One would like to repeat the argument of the lemma: coprime factors whose product is a $p$-th power are $p$-th powers, up to units. That step uses [unique factorisation](../../abstract-algebra/rings/unique-factorisation-domains.md), which can fail for these numbers. It survives for ideals, so the factors generate ideals that are $p$-th powers, apart from a possible common factor above $p$.

To return from ideals to numbers one needs to know that an ideal whose $p$-th power is principal is itself principal. This holds when $p$ does not divide the order of the [ideal class group](ideal-class-group.md) of this field. Such primes are called *regular*, and Kummer proved Fermat's theorem for all of them. His proof needs further work with units, which we omit. The smallest irregular prime is $37$, so this argument alone does not cover every exponent.

## Odd exponents: the road through elliptic curves

Suppose $a^p+b^p=c^p$ with $p\ge5$ prime and no common factor. In 1984 Frey drew attention to the curve
$$
y^2=x(x-a^p)(x+b^p).
$$
Its three roots are $0$, $a^p$, $-b^p$, and their differences are, up to sign, $a^p$, $b^p$ and $a^p+b^p=c^p$. The discriminant is $16$ times the square of the product of the differences, namely
$$
\Delta=16\,(abc)^{2p}.
$$
Apart from the factor $16$ this is a perfect $2p$-th power, which is very unusual. The proof turns "unusual" into "impossible" in two steps, neither proved here:

- **Ribet's theorem (1986).** Building on work of Serre, Ribet showed that a curve arising in this way from a solution could not be *modular*. Modular means, roughly, that the numbers of points of the curve modulo the various primes are encoded in the coefficients of a single highly symmetric function, a modular form.
- **Wiles's theorem.** Every semistable elliptic curve over $\mathbb Q$ is modular. Semistable is a condition on how the curve degenerates modulo primes, and Frey's curve satisfies it after a suitable choice of order and signs for $a,b,c$. Wiles announced a proof in 1993. A gap was found, and it was repaired with Richard Taylor; the papers appeared in 1995.

Frey's curve would be both modular and not modular. So there is no solution for $p\ge5$. The remaining exponent $3$ is covered by Kummer's theorem, since $3$ is a regular prime.

## Checks and common mistakes

**A convincing near miss.** On a pocket calculator $1782^{12}+1841^{12}$ and $1922^{12}$ agree in the first nine digits. Their relative difference is about $3\cdot10^{-10}$, but they are not equal: the first is odd and the second is even.

**Forgetting where the numbers live.** The theorem concerns ordinary integers, and equivalently rational numbers. In the larger ring of numbers $u+v\sqrt2$ with integer $u,v$ there is the solution
$$
\bigl(18+17\sqrt2\bigr)^3+\bigl(18-17\sqrt2\bigr)^3=2\bigl(18^3+3\cdot18\cdot578\bigr)=74088=42^3 .
$$

**Descent without a strict decrease.** The proof for exponent four works because $w<z$ was checked. A new solution that is not smaller proves nothing: for $x^2+y^2=z^2$ one also finds solutions from other solutions, and there are infinitely many.

**Overstating exponent four.** That case settles all multiples of $4$, but not $n=3$, $5$ or $6$.

The method of descent reappears in the proof of Mordell's theorem, and in the study of other [Diophantine equations](../arithmetic/diophantine-equations.md).
