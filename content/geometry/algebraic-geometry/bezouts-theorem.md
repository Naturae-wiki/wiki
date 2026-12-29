---
id: geometry/algebraic-geometry/bezouts-theorem
title: "Bézout's theorem"
summary: "Two plane curves of degrees m and n meet in mn points, counted properly."
prerequisites: [geometry/algebraic-geometry/projective-varieties]
tags: [algebraic-geometry, plane-curves, intersection-theory]
aliases: [Teorema di Bézout, Molteplicità di intersezione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/alg-geom/bezout.tex: Bézout's theorem over the complex numbers by Hilbert functions and exact sequences, bound for plane curves. Local multiplicities: derived on the page."
---

Two lines meet in one point, a line and a conic in two, two conics in four. The pattern is that the number of common points is the product of the degrees. To make it a theorem, three kinds of missing points must be recovered: those with complex coordinates, those at infinity, and those that have merged because the curves touch. After that, the count is always the same.

## Statement and multiplicity

Let $K$ be an algebraically closed field, and let $F,G\in K[x,y,z]$ be homogeneous of degrees $m,n\ge1$. They define two curves in the [projective plane](projective-varieties.md).

The multiplicity of a common point $P$ is measured by algebra. Choose a chart containing $P$, with affine coordinates in which $P=(0,0)$, and let $f,g$ be the polynomials of the two curves there. Let $\mathcal O_P$ be the ring of fractions $a/b$ of polynomials with $b(P)\neq0$, a [localisation](../../abstract-algebra/rings/localisation-of-rings.md). The **intersection multiplicity** is
$$
I_P(F,G)=\dim_K \mathcal O_P/(f,g).
$$
It counts the functions near $P$ that remain independent once both equations are imposed. For the parabola $f=y-x^2$ and the line $g=y$, the quotient has basis $1,x$, because $y=0$ and $x^2=0$. The multiplicity is $2$, as a tangency deserves. It equals $1$ exactly when both curves are smooth at $P$ with different tangents, a fact we quote.

**Theorem (Bézout).** If $F$ and $G$ have no common factor of positive degree, their curves have finitely many common points, and
$$
\sum_P I_P(F,G)=mn .
$$

## Proof, first half: a dimension count

**Finitely many points.** Consider the chart $z=1$, with $f=F(x,y,1)$ and $g=G(x,y,1)$. These have no common factor, since homogenising it would give one of $F$ and $G$. By Gauss's lemma for [polynomials](../../abstract-algebra/rings/polynomial-rings.md) with coefficients in $K[x]$, they have no common factor of positive degree in $y$ in $K(x)[y]$ either. There a combination of them is $1$; clearing denominators, $af+bg=r(x)\neq0$. So the common points have finitely many $x$-coordinates, and by symmetry finitely many $y$-coordinates. The other charts are treated in the same way.

As $K$ is infinite, we can choose a line avoiding these finitely many points, and change coordinates so that it is $z=0$. **From now on no common point is at infinity.** In particular $z$ divides neither $F$ nor $G$: if $z$ divided $F$, the points where $G$ meets the line $z=0$ would be common.

**The graded count.** Let $S=K[x,y,z]$, let $S_d$ be its part of degree $d$ (zero for $d<0$), and $R=S/(F,G)$ with parts $R_d$. The sequence
$$
0\to S_{d-m-n}\xrightarrow{\ C\mapsto(-GC,\,FC)\ }S_{d-m}\oplus S_{d-n}\xrightarrow{\ (A,B)\mapsto AF+BG\ }S_d\to R_d\to0
$$
is exact. The one point needing an argument is the middle. If $AF=-BG$, then $F$ divides $B$, because $S$ has unique factorisation and $F,G$ have no common factor. So $B=FC$ and $A=-GC$. Since $\dim S_d=\binom{d+2}2$, for $d\ge m+n$ we get
$$
\dim R_d=\binom{d+2}2-\binom{d-m+2}2-\binom{d-n+2}2+\binom{d-m-n+2}2=mn .
$$
To verify the last step, write $q(u)=\binom{u+2}2=\tfrac12(u^2+3u+2)$. The alternating sum $q(d)-q(d-m)-q(d-n)+q(d-m-n)$ kills constant and linear terms, and on $u^2$ it gives $2mn$.

## Proof, second half: back to the points

**Multiplication by $z$ is injective on $R$.** Let $zH=AF+BG$ with homogeneous $A,B$, and denote by a subscript $0$ the result of setting $z=0$. Then $A_0F_0=-B_0G_0$ in $K[x,y]$. Neither $F_0$ nor $G_0$ is zero, and they have no common factor: such a factor would be homogeneous in two variables, so it would have a zero, which would be a common point at infinity. As above, $B_0=F_0C$ and $A_0=-G_0C$ for some $C\in K[x,y]$. Replace $A$ by $A'=A+GC$ and $B$ by $B'=B-FC$. The sum $A'F+B'G$ is still $zH$, but now $A'$ and $B'$ vanish for $z=0$, so both are divisible by $z$. Cancelling $z$ gives $H\in(F,G)$.

For $d\ge m+n$ the map $z\colon R_d\to R_{d+1}$ is thus an injection between spaces of dimension $mn$, hence an isomorphism.

**The affine ring has dimension $mn$.** Let $Q=K[x,y]/(f,g)$, fix $d\ge m+n$, and send $H\in R_d$ to $H(x,y,1)\in Q$.

- *Injective.* If $H(x,y,1)=af+bg$, homogenise: for some $k$, $z^kH\in(F,G)$. This uses that $F,G$ are the homogenisations of $f,g$, as $z$ does not divide them. By injectivity of $z$, $H=0$ in $R$.
- *Surjective.* A polynomial $h$ is $H(x,y,1)$ for a homogeneous $H$ of some degree $e\ge d$. In $R_e$ we have $H=z^{e-d}H'$ with $H'\in R_d$, and $H'$ has the same image as $H$.

So $\dim_KQ=mn$.

**Splitting over the points.** By [Hilbert's Nullstellensatz](hilberts-nullstellensatz.md) the maximal ideals of $Q$ correspond to the common points of $f$ and $g$. A ring of finite dimension over a field is the product of its localisations at its maximal ideals; this standard structure theorem we quote. Here the localisation at $P$ is $\mathcal O_P/(f,g)$. Therefore $mn=\dim Q=\sum_PI_P(F,G)$. $\blacksquare$

## Worked example: a parabola and circles

Over $\mathbb C$ take the parabola $y=x^2$ and the circle $x^2+(y-1)^2=1$, that is $x^2+y^2=2y$. Substituting $y=x^2$,
$$
x^2+x^4-2x^2=x^2(x^2-1)=0 .
$$
The points $(1,1)$ and $(-1,1)$ are simple. At the origin the ring is that of fractions in $x$ modulo $x^2(x^2-1)$; there $x^2-1$ is invertible, so the ring is $\mathbb C[x]/(x^2)$ and the multiplicity is $2$. At infinity the parabola has the point $(0:1:0)$, which is not on the circle. The total is $2+1+1=4=2\cdot2$.

For the smaller circle $x^2+(y-\tfrac12)^2=\tfrac14$, that is $x^2+y^2=y$, the same substitution gives $x^4=0$. All four intersections have merged at the origin.

![The parabola $y=x^2$ with two circles through the origin. The larger circle meets it at $(\pm1,1)$ and, with multiplicity 2, at the origin; the smaller one meets it at the origin alone, with multiplicity 4](../../../figures/geometry/algebraic-geometry/parabola-and-circles.svg)

And two circles? The circles $x^2+y^2=1$ and $(x-1)^2+y^2=1$ show two points, $(\tfrac12,\pm\tfrac{\sqrt3}2)$. The homogeneous equations are $x^2+y^2=z^2$ and $x^2+y^2-2xz=0$, and for $z=0$ both reduce to $x^2+y^2=0$. So the other two are $(1:\uI:0)$ and $(1:-\uI:0)$, which lie on every circle. Concentric circles $x^2+y^2=1$ and $x^2+y^2=4$ have no affine common point, even over $\mathbb C$. They meet at the same two points at infinity, with multiplicity $2$ each, by the symmetry $y\mapsto-y$ and the total of $4$.

## A consequence: conics through five points

**Corollary.** If two curves of degrees $m$ and $n$ have more than $mn$ common points, their equations have a common factor.

**Proposition.** Through five distinct points, no four on a line, passes at most one conic.

*Proof.* Two conics sharing five points have a common factor, since $5>4$. If the equations are not proportional, the common factor is a line $L$, and the conics are $L\cup M$ and $L\cup M'$ with different lines $M\neq M'$. A common point outside $L$ lies on both $M$ and $M'$, so there is at most one. Then at least four of the points are on $L$, against the hypothesis. $\blacksquare$

At least one conic exists, because a conic has six coefficients and five points impose five linear conditions.

## Common mistakes and where it leads

- **Dropping the hypothesis on common factors.** The curves $xy=0$ and $xz=0$ share the line $x=0$, hence infinitely many points.
- **Counting real points.** Over $\mathbb R$ the product $mn$ is an upper bound for the number of distinct common points, if there is no common factor. It need not be reached.
- **Equating multiplicity with tangency.** Multiplicity above $1$ also occurs when one curve is singular: the cusp $y^2=x^3$ and the line $y=x$, which is not tangent to it, meet with multiplicity $2$ at the origin, since $x^2-x^3=x^2(1-x)$.

Applied to a curve and its partial derivatives, the theorem bounds singular points and computes the [genus](algebraic-curves-and-genus.md). It is also behind the addition of points on [elliptic curves](../../number-theory/algebraic-number-theory/elliptic-curves.md), where a line meets a cubic in three points.
