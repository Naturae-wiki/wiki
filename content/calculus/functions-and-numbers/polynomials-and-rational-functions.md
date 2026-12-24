---
id: calculus/functions-and-numbers/polynomials-and-rational-functions
title: "Polynomials and rational functions"
summary: "Sums of powers and their quotients: roots, factors, long division, asymptotes and behaviour far from the origin."
prerequisites: [calculus/functions-and-numbers/functions-and-graphs]
tags: [polynomials, rational-functions, asymptotes]
aliases: ["Polinomi e funzioni razionali", "Divisione tra polinomi", "Teorema di Ruffini"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Prelude to Calculus"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/prep"
    license: "CC-BY-SA-4.0"
    note: "sec-poly-polynomials, sec-poly-rational, sec-poly-rational-features: number of zeros, long-range behaviour, asymptotes, holes"
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/H113/ring-intro.tex, digression on division: a root a gives the factor x - a by long division"
---

Polynomials are the functions that can be computed with additions and multiplications alone. Allow one division and you get the rational functions, the quotients of two polynomials. They play in algebra the part that integers and fractions play in arithmetic, and the comparison is close: polynomials have division with remainder, can be split into factors, and a "fraction" of polynomials has a whole part and a proper part. This analogy explains both features seen on their graphs. Factors tell where the graph meets the axis or shoots off to infinity, and the whole part tells what it looks like far from the origin.

## Polynomials, degree and long division

A **polynomial** with real coefficients is a function

$$
p(x)=a_nx^n+a_{n-1}x^{n-1}+\dots+a_1x+a_0 ,
$$

with $a_0,\dots,a_n$ real. If $a_n\neq0$, the **degree** is $\deg p=n$ and $a_n$ is the **leading coefficient**. The zero polynomial has no degree in this convention. When two nonzero polynomials are multiplied the leading terms multiply, and the product of two nonzero numbers is not zero, so $\deg(pq)=\deg p+\deg q$.

**Theorem (division with remainder).** Let $p$ and $d$ be polynomials with $d\neq0$. There are unique polynomials $q$ (quotient) and $r$ (remainder) with

$$
p=dq+r,\qquad r=0\ \text{ or }\ \deg r<\deg d .
$$

**Proof.** *Existence.* If $p=0$ or $\deg p<\deg d$, take $q=0$ and $r=p$. Otherwise use induction on $n=\deg p$, assuming the claim for smaller degrees. Let $d$ have degree $m\le n$ and leading coefficient $b$, and let $a$ be the leading coefficient of $p$. The polynomial

$$
p_1(x)=p(x)-\frac ab\,x^{n-m}d(x)
$$

has no term in $x^n$, because the two leading terms cancel. So $p_1$ is zero or has degree below $n$, and $p_1=dq_1+r$ with $r$ as required. Hence $p=d\left(\frac ab x^{n-m}+q_1\right)+r$.

*Uniqueness.* If $p=dq+r=dq'+r'$, then $d(q-q')=r'-r$. If $q\neq q'$, the left side has degree at least $\deg d$, while the right side is zero or has degree less than $\deg d$, which is impossible. So $q=q'$, and then $r=r'$. $\blacksquare$

The existence proof is the long division algorithm: cancel the leading term, and repeat with what is left.

## Roots and factors

A **root** (or zero) of $p$ is a number $c$ with $p(c)=0$. Divide $p$ by $x-c$. The remainder has degree less than $1$, so it is a constant $r$, and $p(x)=(x-c)q(x)+r$. Putting $x=c$ gives $r=p(c)$. Therefore:

**Factor theorem.** $p(c)=0$ if and only if $p(x)=(x-c)q(x)$ for some polynomial $q$.

**Corollary.** A polynomial of degree $n$ has at most $n$ distinct roots.

*Proof.* For $n=0$ the polynomial is a nonzero constant and has no roots. Let $n\ge1$, and assume the claim for degree $n-1$. If $p$ has no root we are done. If $c$ is a root, write $p=(x-c)q$ with $\deg q=n-1$. A root $c'\neq c$ satisfies $(c'-c)q(c')=0$, so $q(c')=0$. There are at most $n-1$ such numbers, and with $c$ at most $n$. $\blacksquare$

In particular a polynomial with some nonzero coefficient is not the zero function. Applied to the difference of two polynomials, this shows that the values of $p$ determine its coefficients, so that degree and leading coefficient are well defined.

The bound may not be reached: $x^2+1$ has no real root. Over the [complex numbers](complex-numbers.md) every polynomial of degree $n\ge1$ splits into $n$ linear factors; that is the fundamental theorem of algebra, which is not proved here. A root has **multiplicity** $k$ if $(x-c)^k$ divides $p$ but $(x-c)^{k+1}$ does not. The graph crosses the axis at $c$ when $k$ is odd, and touches it without crossing when $k$ is even, because near $c$ the other factor keeps its sign.

When the coefficients are integers there is a short list of candidates. If $u/v$ in lowest terms is a root, then multiplying $p(u/v)=0$ by $v^n$ gives

$$
a_nu^n+a_{n-1}u^{n-1}v+\dots+a_1uv^{n-1}+a_0v^n=0 .
$$

All terms but the last contain $u$, so $u$ divides $a_0v^n$, and hence $a_0$, as $u$ and $v$ have no common factor. In the same way $v$ divides $a_n$.

**Example.** Let $p(x)=2x^3-3x^2-11x+6$. Rational roots have numerator dividing $6$ and denominator dividing $2$. Trying $3$: $54-27-33+6=0$. Long division by $x-3$ removes $2x^3-6x^2$, then $3x^2-9x$, then $-2x+6$, with remainder $0$:

$$
p(x)=(x-3)(2x^2+3x-2)=(x-3)(2x-1)(x+2) .
$$

The roots are $-2$, $\tfrac12$ and $3$. *Check:* the product of the constant terms is $(-3)(-1)(2)=6$, which is $p(0)$, and $p(1)=2-3-11+6=-6=(-2)(1)(3)$.

## Behaviour far from the origin

Take out the leading term. For $x\neq0$,

$$
p(x)=a_nx^n\left(1+\frac{a_{n-1}}{a_nx}+\dots+\frac{a_0}{a_nx^n}\right),
$$

and the bracket tends to $1$ as $|x|\to\infty$, since each fraction tends to $0$. So a polynomial of positive degree behaves at large $|x|$ like its leading term. For even $n$ the two ends go the same way; for odd $n$ they go opposite ways.

A **rational function** is $R(x)=p(x)/d(x)$ with polynomials $p$ and $d\neq0$, defined where $d(x)\neq0$. Let $p$ be nonzero with leading term $ax^n$ and $d$ have leading term $bx^m$. Doing the same in numerator and denominator shows that $R(x)$ behaves like $\frac ab x^{n-m}$:

- if $n<m$, then $R(x)\to0$, and $y=0$ is a horizontal asymptote;
- if $n=m$, then $R(x)\to a/b$, and $y=a/b$ is a horizontal asymptote;
- if $n>m$, then $|R(x)|\to\infty$, and there is no horizontal asymptote.

Division sharpens the last case. Writing $p=dq+r$ gives $R=q+r/d$, where $r/d\to0$ because $r=0$ or $\deg r<\deg d$. The graph of $R$ approaches that of the quotient $q$; if $q$ has degree $1$, this is a **slant asymptote**.

## Poles, holes and a complete graph

Near a point $c$ with $d(c)=0$ there are two typical cases. If $p(c)\neq0$, the denominator becomes arbitrarily small while the numerator does not, so $|R(x)|\to\infty$ and $x=c$ is a **vertical asymptote**. If $p(c)=0$ too, cancel the common factors $x-c$ first: when the denominator has no such factor left, the graph has only a hole. For example $(x^2-1)/(x-1)$ equals $x+1$ for $x\neq1$, with the point $(1,2)$ missing.

**Example.** Let

$$
R(x)=\frac{x^2-x-2}{x-1}=\frac{(x+1)(x-2)}{x-1}.
$$

The zeros are $-1$ and $2$. The numerator at $1$ is $-2\neq0$, so $x=1$ is a vertical asymptote. Since $x^2-x-2=(x-1)x-2$,

$$
R(x)=x-\frac{2}{x-1},
$$

and $y=x$ is a slant asymptote. The correction $-2/(x-1)$ is negative for $x>1$ and positive for $x<1$, so the graph lies below the line on the right and above it on the left. *Check:* directly $R(3)=4/2=2$, and by the second form $3-1=2$. At $x=101$ the distance from the line is $2/100=0.02$.

![Graph of $R(x)=x-2/(x-1)$. It crosses the axis at $-1$ and $2$ (dots), leaves the picture along the vertical asymptote $x=1$, and approaches the slant asymptote $y=x$ on both sides.](../../../figures/calculus/functions-and-numbers/rational-function-asymptotes.svg)

## Common mistakes and where it leads

- **Putting a vertical asymptote at each zero of the denominator.** Common factors must be cancelled first, as the hole above shows.
- **Believing that a graph cannot cross its asymptote.** It cannot meet a vertical one, where $R$ is undefined, but $x/(x^2+1)$ has the asymptote $y=0$ and crosses it at $x=0$.
- **Dividing an equation by a factor that may vanish.** From $x^2=3x$, dividing by $x$ loses the root $0$.
- **Forgetting that multiplying by $d(x)$ can reverse an inequality.** To solve $R(x)>0$, study the signs of the factors: here $R>0$ for $-1<x<1$ and for $x>2$.

The limits used informally here are made precise in [Limits of functions](../limits-and-continuity/limits-of-functions.md). Division with remainder is the first step in [Integration of rational functions](../integrals/integration-of-rational-functions.md), and polynomials return as approximations of other functions in [Taylor's theorem](../derivatives/taylors-theorem.md) and [Interpolation](../../numerical-analysis/core-algorithms/interpolation.md). The algebra, with coefficients from other systems, continues in [Polynomial rings](../../abstract-algebra/rings/polynomial-rings.md); the graphical language comes from [Functions and graphs](functions-and-graphs.md).
