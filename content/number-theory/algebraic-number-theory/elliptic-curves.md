---
id: number-theory/algebraic-number-theory/elliptic-curves
title: "Elliptic curves"
summary: "Cubic curves whose points form a group, their rational points and Mordell's theorem."
prerequisites: [number-theory/arithmetic/diophantine-equations, abstract-algebra/groups/finitely-generated-abelian-groups]
tags: [elliptic-curves, rational-points, group-law]
aliases: ["curve ellittiche", "teorema di Mordell", "legge di gruppo su una cubica"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Elliptic curve"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Elliptic_curve"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition, the chord and tangent law, the two parts of the proof of the Mordell-Weil theorem and Mazur's list of torsion groups"
---

Draw a line through two points of a cubic curve whose equation has rational coefficients. It usually meets the curve a third time, and if the first two points have rational coordinates, so does the third. This simple remark turns a few known solutions of an equation into many others. After one reflection it does more: it is an addition, and the points of the curve form a commutative group. An elliptic curve is a smooth cubic seen with this group on it, and the search for its rational points becomes a question about the structure of a group.

## The curve and its point at infinity

Let $a,b$ be rational numbers with $4a^3+27b^2\neq0$. The *elliptic curve* $E$ given by
$$
y^2=x^3+ax+b
$$
consists of the solutions $(x,y)$ together with one extra point $O$, the *point at infinity*, which we regard as lying on every vertical line. We write $E(\mathbb Q)$ for the set of points with rational coordinates, with $O$ included, and $E(\mathbb R)$ for the real points.

The condition on $a,b$ says that the curve is smooth. At $O$ it always is, as projective coordinates show; we check the other points. Such a point of the curve is singular when both partial derivatives of $y^2-f(x)$ vanish, where $f(x)=x^3+ax+b$. This means $y=0$ and $f'(x)=0$, and then $f(x)=0$ as well, so $x$ is a double root of $f$. A cubic of this form has a repeated root exactly when $4a^3+27b^2=0$. The number $\Delta=-16(4a^3+27b^2)$ is called the *discriminant* of the equation.

Despite the name, the curve is not an ellipse. The word comes from the integrals that measure the length of an ellipse, which are treated under [elliptic integrals](../../differential-equations/special-functions/elliptic-integrals-and-functions.md).

## Adding points

Write $-P=(x,-y)$ for the reflection of $P=(x,y)$, and $-O=O$. The sum is defined by one rule: **three points of the curve on a line, counted with multiplicity, have sum $O$**. In detail, $P+O=P$ and $P+(-P)=O$. In the remaining cases take the line through $P$ and $Q$, or the tangent at $P$ if $P=Q$. It meets the curve at a third point $R$, and $P+Q=-R$.

We derive the formulas. Let $P=(x_1,y_1)$ and $Q=(x_2,y_2)$ with $Q\neq-P$. The slope of the line is
$$
m=\frac{y_2-y_1}{x_2-x_1}\ \text{ if }x_1\neq x_2,\qquad m=\frac{3x_1^2+a}{2y_1}\ \text{ if }P=Q .
$$
The second value comes from differentiating $y^2=f(x)$, and $y_1\neq0$ there because $P\neq-P$. Put $y=y_1+m(x-x_1)$ into the equation of the curve:
$$
x^3+ax+b-\bigl(y_1+m(x-x_1)\bigr)^2=0 .
$$
This is a monic cubic in $x$ whose coefficient of $x^2$ is $-m^2$, so its three roots have sum $m^2$. Two of the roots are $x_1$ and $x_2$. When $P=Q$ the number $x_1$ is a double root, because the derivative of the left side at $x_1$ is $f'(x_1)-2y_1m=0$. The third root and the sum are therefore
$$
x_3=m^2-x_1-x_2,\qquad P+Q=\bigl(x_3,\,-y_1-m(x_3-x_1)\bigr).
$$

If $a$, $b$ and the coordinates of $P,Q$ are rational, every number here is rational, so $E(\mathbb Q)$ is closed under addition. The rule is symmetric in $P$ and $Q$, has $O$ as identity, and gives each point an inverse. The remaining axiom, $(P+Q)+S=P+(Q+S)$, is true but is not proved here. It can be checked by a long calculation with the formulas, or deduced from theorems on the intersections of cubic curves.

## A worked example

Take $y^2=x^3+17$, with $P=(-2,3)$ and $Q=(-1,4)$. Indeed $-8+17=9$ and $-1+17=16$. The slope is $m=1$, so $x_3=1+2+1=4$, and the line $y=x+5$ reaches height $9$ there. Hence the third point is $R=(4,9)$, with $81=64+17$, and $P+Q=(4,-9)$.

![The curve of the example. The line through P and Q meets it again at R, and the reflection of R in the horizontal axis is the sum P + Q.](../../../figures/number-theory/algebraic-number-theory/elliptic-curve-chord-law.svg)

To double $P$, use the tangent: $m=3\cdot4/(2\cdot3)=2$, so $x_3=4+4=8$ and the tangent has height $3+2\cdot10=23$. Thus $2P=(8,-23)$, and $23^2=529=512+17$. Adding $P$ again gives
$$
3P=\left(\tfrac{19}{25},\tfrac{522}{125}\right),\qquad
4P=\left(\tfrac{752}{529},-\tfrac{54239}{12167}\right).
$$
Integer points have led to fractions, whose size grows quickly: the numerator of the $x$-coordinate of $12P$ already has 29 digits.

Does the list $P,2P,3P,\dots$ ever return to $O$? A theorem of Mazur says that a rational point of finite order has order at most $12$. Computing with exact fractions, one finds that none of $P,2P,\dots,12P$ is $O$. So $P$ has infinite order, and the equation $y^2=x^3+17$ has infinitely many rational solutions, produced from a single one.

## Mordell's theorem

**Theorem (Mordell).** For every elliptic curve over $\mathbb Q$ the group $E(\mathbb Q)$ is finitely generated.

By the [structure theorem](../../abstract-algebra/groups/finitely-generated-abelian-groups.md) it follows that
$$
E(\mathbb Q)\cong\mathbb Z^r\oplus T,
$$
with $T$ a finite group, the *torsion subgroup*, and $r\ge0$ an integer called the *rank*. In plain words, finitely many rational points yield all the others by drawing chords and tangents.

The proof has an arithmetic part, which we only state, and an algebraic part, which we prove. For $x=p/q$ in lowest terms, let $h(P)=\log\max(|p|,|q|)$ be the *height* of a point $P$ with that $x$-coordinate, and $h(O)=0$. The arithmetic part says that the following hold for $G=E(\mathbb Q)$:

1. for each $Q\in G$ there is a constant $c_Q$ with $h(P+Q)\le2h(P)+c_Q$ for all $P$;
2. there is a constant $c$ with $h(2P)\ge4h(P)-c$ for all $P$;
3. for each bound $B$, only finitely many $P$ have $h(P)\le B$;
4. the quotient $G/2G$ is finite.

The third is clear, since there are finitely many fractions of bounded height and at most two points for each $x$. The first two come from the addition formulas. The fourth is the hard step.

**Descent lemma.** An abelian group $G$ with a function $h\ge0$ satisfying 1 to 4 is finitely generated.

*Proof.* Let $Q_1,\dots,Q_k$ represent the classes of $G/2G$, and let $C$ be the largest of the constants $c_{-Q_i}$. Given $P\in G$, choose $Q_i$ in its class, so that $P=Q_i+2P_1$ for some $P_1\in G$. By 2 and then 1,
$$
h(P_1)\le\frac{h(2P_1)+c}{4}=\frac{h(P-Q_i)+c}{4}\le\frac{h(P)}2+\frac{C+c}4 .
$$
Treat $P_1$ in the same way to get $P_2$, and so on. Applying the inequality $n$ times gives
$$
h(P_n)\le\frac{h(P)}{2^n}+\frac{C+c}{4}\left(1+\frac12+\frac14+\cdots\right)=\frac{h(P)}{2^n}+\frac{C+c}{2}.
$$
For $n$ large, $h(P_n)\le B$ with $B=1+(C+c)/2$. Going back through the equations, $P$ is a sum of integer multiples of $Q_1,\dots,Q_k$ and $P_n$. So $G$ is generated by the $Q_i$ and the points of height at most $B$, a finite set by 3. $\blacksquare$

This is a form of Fermat's infinite descent: from each point one passes to a simpler one until the supply of simple points is exhausted. The argument does not give a method for finding generators, because no way of computing representatives of $G/2G$ has been supplied.

## Why smoothness matters

Drop the condition on the discriminant and take $y^2=x^3$, which is singular at the origin. Its other points are $(t^{-2},t^{-3})$ with $t=x/y\neq0$, and we let $t=0$ stand for $O$. A line $y=mx+k$ that misses the origin meets the curve where $kt^3+mt-1=0$. There is no term in $t^2$, so the three roots satisfy $t_1+t_2+t_3=0$. The same chord rule is thus ordinary addition of the parameters $t$, and the rational nonsingular points form the group $(\mathbb Q,+)$. This group is not finitely generated, since finitely many fractions have a common denominator and so do all their integer combinations. Mordell's theorem fails for this singular cubic.

## Common mistakes and where it leads

**Forgetting the reflection.** The third point on the line is $-(P+Q)$, not $P+Q$. Without the reflection the operation has no identity in general and is not associative.

**Adding coordinates.** In the example $P+Q=(4,-9)$, while the coordinates add to $(-3,7)$, which is not on the curve.

**Confusing rational with integer points.** The multiples of $P$ above are rational points, but already $3P$ and $4P$ are not integral. The integer solutions of a [Diophantine equation](../arithmetic/diophantine-equations.md) form a different, harder set, with no group structure of this kind.

The same formulas work over [finite fields](../../discrete-mathematics/number-theory/finite-fields.md) of characteristic other than $2$ and $3$, where the group is finite. Elliptic curves also carry the modern proof of [Fermat's last theorem](fermats-last-theorem.md). In geometry they are the smooth curves of genus one with a chosen point, among the [algebraic curves](../../geometry/algebraic-geometry/algebraic-curves-and-genus.md).
