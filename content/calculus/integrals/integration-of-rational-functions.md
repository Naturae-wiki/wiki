---
id: calculus/integrals/integration-of-rational-functions
title: "Integration of rational functions"
summary: "Partial fractions, which reduce any quotient of polynomials to logarithms, arctangents and rational terms."
prerequisites: [calculus/integrals/integration-by-substitution, calculus/functions-and-numbers/polynomials-and-rational-functions, calculus/functions-and-numbers/inverse-trigonometric-functions]
tags: [integrals, partial-fractions, rational-functions]
aliases: [Integrazione delle funzioni razionali, Fratti semplici]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Calculus, section 5.5: Other options for finding algebraic antiderivatives"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/active-calculus-single-mbx"
    license: "CC-BY-SA-4.0"
    note: "File source/sec-5-5-other-opt.xml: long division first, the four basic forms, completing the square, and that they suffice for every rational function."
---

Adding fractions hides information. The sum of $1/x$ and $1/(x+1)$ is $(2x+1)/(x^2+x)$, and the single fraction no longer shows that its antiderivative is a sum of two logarithms. Partial fractions run the addition backwards: they break a complicated quotient of polynomials into simple pieces, each with a power of a single factor in the denominator. Each piece can be integrated by a [substitution](integration-by-substitution.md), so the method works for every quotient of polynomials whose denominator has been factored.

## The decomposition theorem

Let $P$ and $Q$ be [polynomials](../functions-and-numbers/polynomials-and-rational-functions.md) with real coefficients, $Q$ not constant. If $\deg P\ge\deg Q$, divide first: $P=SQ+P_0$ with $\deg P_0<\deg Q$ (or $P_0=0$), so $P/Q=S+P_0/Q$. The polynomial $S$ is easy to integrate. What remains is a *proper* fraction.

**Theorem.** Let $\deg P<\deg Q$ and suppose that $Q$ is a product of powers of distinct factors, each either linear, $x-a$, or quadratic without real roots, $q(x)=x^2+bx+c$ with $b^2<4c$, times a constant. Then $P/Q$ is a sum of terms of the forms

$$
\frac{A}{(x-a)^j}\quad(1\le j\le m),\qquad \frac{Bx+C}{q(x)^j}\quad(1\le j\le m),
$$

where $A,B,C$ are real constants, a different set for each term, and $m$ is the exponent of the factor in $Q$.

Every real polynomial of positive degree has such a factorization. That follows from the fundamental theorem of algebra, which we use without proof.

**Proof.** We use induction on $\deg Q$, removing one term at a time.

*A linear factor.* Write $Q=(x-a)^mT$ with $T(a)\ne0$, and put $A=P(a)/T(a)$. The polynomial $P-AT$ vanishes at $a$, so $P-AT=(x-a)P_1$ for some polynomial $P_1$. Dividing by $Q$,

$$
\frac PQ=\frac{A}{(x-a)^m}+\frac{P_1}{(x-a)^{m-1}T}.
$$

The last fraction is a difference of two fractions that tend to $0$ at infinity, so it tends to $0$ too and is proper (or zero). Its denominator has degree $\deg Q-1$.

*A quadratic factor.* Write $Q=q^mT$ where $q$ does not divide $T$. Let $z=h+\uI k$, with $k\neq0$, be a [complex](../functions-and-numbers/complex-numbers.md) root of $q$; the other root is $\bar z$. Then $T(z)\ne0$: otherwise $T(\bar z)=\overline{T(z)}=0$ as well, and $(x-z)(x-\bar z)=q$ would divide $T$. Since $k\ne0$, the number $w=P(z)/T(z)$ can be written as $Bz+C$ with real $B,C$: take $B=\operatorname{Im}w/k$ and $C=\operatorname{Re}w-Bh$. The real polynomial $P-(Bx+C)T$ vanishes at $z$, hence also at $\bar z$, so it equals $q\,P_1$, and

$$
\frac PQ=\frac{Bx+C}{q^m}+\frac{P_1}{q^{m-1}T}.
$$

Again the last fraction is proper, with a denominator of smaller degree. Repeating the two steps lowers the degree until the denominator is constant; a proper fraction with constant denominator is zero, and the process stops. $\blacksquare$

## Finding the constants in practice

The proof is also a recipe, but there are quicker ways to organize the work. Write the decomposition with unknown constants, one term for every power of every factor, and multiply both sides by $Q$. The result is an equality between two polynomials. It holds for every $x$, so it can be used in two ways.

- **Choose convenient values of $x$.** At a root of $Q$ most terms vanish. For $5x=A(x+1)+B(x-2)$, which comes from $5x/\big((x-2)(x+1)\big)$, the value $x=2$ gives $10=3A$ and $x=-1$ gives $-5=-3B$. Hence $A=\tfrac{10}3$ and $B=\tfrac53$.
- **Compare coefficients.** Equal polynomials have equal coefficients, so each power of $x$ gives one linear equation. In the same example the powers give $A+B=5$ and $A-2B=0$, with the same solution.

The first way is fastest for simple real roots; the second always gives enough equations. The number of unknowns equals $\deg Q$, which is also the number of coefficients of a numerator of degree less than $\deg Q$. The theorem says that this square linear system has a solution for every numerator, and a square system with that property has exactly one solution. So the constants are unique, and any correct way of finding them leads to the same decomposition.

A quick check at the end costs little: substitute one value of $x$ that has not been used, and compare the two sides.

## Integrating each piece

For a linear factor, on any interval that does not contain $a$,

$$
\int\frac{\dd x}{x-a}=\ln|x-a|+K,\qquad \int\frac{\dd x}{(x-a)^j}=-\frac{1}{(j-1)(x-a)^{j-1}}+K\quad(j\ge2).
$$

For a quadratic factor, complete the square: $q(x)=(x-h)^2+k^2$ with $h=-b/2$ and $k=\sqrt{c-b^2/4}>0$. With $t=x-h$ the numerator $Bx+C$ becomes $Bt+D$, where $D=Bh+C$. The part with $Bt$ is a substitution $u=t^2+k^2$, which gives $\tfrac B2\ln(t^2+k^2)$ for $j=1$ and $-\tfrac{B}{2(j-1)}(t^2+k^2)^{1-j}$ for $j\ge2$. The part with $D$ needs

$$
I_j=\int\frac{\dd t}{(t^2+k^2)^j},\qquad I_1=\frac1k\arctan\frac tk+K,
$$

where the [arctangent](../functions-and-numbers/inverse-trigonometric-functions.md) appears. Higher powers follow from a derivative:

$$
\frac{\dd}{\dd t}\,\frac{t}{(t^2+k^2)^j}=\frac{1}{(t^2+k^2)^j}-\frac{2j\,t^2}{(t^2+k^2)^{j+1}}
=\frac{1-2j}{(t^2+k^2)^j}+\frac{2jk^2}{(t^2+k^2)^{j+1}},
$$

using $t^2=(t^2+k^2)-k^2$. Integrating and solving for the last term,

$$
I_{j+1}=\frac{t}{2jk^2(t^2+k^2)^j}+\frac{2j-1}{2jk^2}\,I_j .
$$

So an antiderivative of a rational function is a rational function plus constant multiples of logarithms and arctangents, with some of these parts possibly absent.

## A worked example

Take

$$
R(x)=\frac{x^3+4x^2+13x+5}{x(x^2+2x+5)} .
$$

The degrees are equal, so divide: the denominator is $x^3+2x^2+5x$, the quotient is $1$ and the remainder is $2x^2+8x+5$. The quadratic has discriminant $4-20<0$. Set

$$
\frac{2x^2+8x+5}{x(x^2+2x+5)}=\frac Ax+\frac{Bx+C}{x^2+2x+5}.
$$

The rule of the proof gives $A=5/5=1$. Then $2x^2+8x+5-(x^2+2x+5)=x^2+6x=x(x+6)$, so $B=1$ and $C=6$. Writing $x+6=(x+1)+5$ and $x^2+2x+5=(x+1)^2+2^2$,

$$
\int R\,\dd x=x+\ln|x|+\tfrac12\ln(x^2+2x+5)+\tfrac52\arctan\frac{x+1}{2}+K .
$$

Between $1$ and $3$ this gives $2+\ln3+\tfrac12\ln\tfrac{20}{8}+\tfrac52\left(\arctan2-\tfrac\pi4\right)\approx4.3611$, and direct numerical integration of $R$ returns the same value.

## A repeated factor

For $f(x)=4x/\big((x-1)^2(x^2+1)\big)$ the coefficient over $(x-1)^2$ is $4/(1+1)=2$. Subtracting, $4x-2(x^2+1)=-2(x-1)^2$, so the factor $(x-1)^2$ cancels completely:

$$
\frac{4x}{(x-1)^2(x^2+1)}=\frac{2}{(x-1)^2}-\frac{2}{x^2+1}.
$$

![The function $f(x)=4x/((x-1)^2(x^2+1))$ and its two partial fractions. Near the pole at $x=1$ the first fraction dominates; the second stays between $-2$ and $0$.](../../../figures/calculus/integrals/partial-fractions-of-a-rational-function.svg)

The term $A/(x-1)$ that the theorem allows has coefficient $0$ here, so no logarithm appears. An antiderivative on either side of $1$ is $-2/(x-1)-2\arctan x$. From $2$ to $3$ it gives $1-2(\arctan3-\arctan2)\approx0.7162$, again in agreement with numerical integration.

## Common mistakes and where this leads

- **Forgetting to divide.** Without the division, the constants cannot exist: a sum of proper fractions tends to $0$ at infinity, while $R$ above tends to $1$.
- **Too few terms.** A factor $(x-a)^2$ needs both $A_1/(x-a)$ and $A_2/(x-a)^2$. For example $x/(x-1)^2=1/(x-1)+1/(x-1)^2$. An irreducible quadratic needs a numerator $Bx+C$, not just a constant.
- **Integrating across a pole.** The formulas hold on intervals without zeros of $Q$. Using $-2/(x-1)$ to evaluate the integral of $2/(x-1)^2$ from $0$ to $2$ would give $-4$, a negative number for a positive function. That integral is an [improper integral](improper-integrals.md) and diverges.
- **Expecting exact factors.** The method assumes the roots of $Q$ are known. For a general denominator of high degree they may have to be found numerically.

Several other integrals become rational after a substitution, for example those of rational expressions in $\sin x$ and $\cos x$ with $t=\tan(x/2)$. The same decomposition inverts a [Laplace transform](../../analysis/fourier-analysis-and-transforms/laplace-transform.md) that is a quotient of polynomials. In complex analysis the coefficient of $1/(x-a)$ is the residue at $a$, the quantity used in the [residue theorem](../../analysis/complex-analysis/residue-theorem.md).
