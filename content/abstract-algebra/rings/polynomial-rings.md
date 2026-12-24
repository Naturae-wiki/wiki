---
id: abstract-algebra/rings/polynomial-rings
title: "Polynomial rings"
summary: "Polynomials as algebraic objects: division, roots, Gauss's lemma and tests for irreducibility."
prerequisites: [abstract-algebra/rings/ideals-and-quotient-rings]
tags: [rings, polynomials]
aliases: [Anelli di polinomi, Lemma di Gauss, Criterio di Eisenstein]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Gauss's lemma (polynomials)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gauss%27s_lemma_(polynomials)"
    license: "CC-BY-SA-4.0"
    note: "Checked content, primitive polynomials, both forms of Gauss's lemma and the failure over a ring without unique factorisation."
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/H113/ring-intro.tex: definition of the polynomial ring, factor theorem, extra roots modulo 8."
---

In calculus a polynomial is a function: put in a number, get out a number. In algebra it is a finite list of coefficients, together with rules for adding and multiplying such lists. The change of view pays off at once. Polynomials over a field can be divided with remainder, exactly as integers can, and so they inherit much of the arithmetic of the integers: common divisors, "prime" polynomials, and factorisations. The hard practical question is then how to tell whether a given polynomial can be factored at all.

## Definition and degree

Let $R$ be a commutative [ring](rings.md) with $1$. The **polynomial ring** $R[x]$ is the set of expressions
$$
f=a_0+a_1x+\dots+a_nx^n,\qquad a_i\in R,
$$
where two expressions are equal when all their coefficients agree. Sums are taken coefficient by coefficient, and the coefficient of $x^m$ in a product $fg$ is $\sum_{i+j=m}a_ib_j$. If $a_n\neq0$, then $n$ is the **degree** of $f$ and $a_n$ its **leading coefficient**; the zero polynomial has no degree.

A polynomial is not the same thing as its function. Over the field $\mathbb F_2$ with two elements, $x^2+x$ is not the zero polynomial, yet it takes the value $0$ at both $0$ and $1$.

If $R$ is an integral domain, the leading coefficient of $fg$ is $a_nb_m\neq0$, so $\deg(fg)=\deg f+\deg g$. Hence $R[x]$ is again an integral domain, and its units are the units of $R$. Without that hypothesis degrees can drop: modulo $4$ we have $(2x+1)^2=1$.

## Division and roots

**Theorem.** Let $f,g\in R[x]$, where the leading coefficient $b$ of $g$ is a unit of $R$. There are unique $q,r\in R[x]$ with $f=qg+r$ and either $r=0$ or $\deg r<\deg g$.

*Proof.* Let $m=\deg g$. For existence, use induction on $\deg f$. If $f=0$ or $\deg f<m$, take $q=0$ and $r=f$. Otherwise let $f$ have leading term $ax^n$ with $n\ge m$. The polynomial $f_1=f-ab^{-1}x^{n-m}g$ has no term in $x^n$, so it is zero or of smaller degree, and by induction $f_1=q_1g+r$. Then $f=(ab^{-1}x^{n-m}+q_1)g+r$.

For uniqueness, suppose $qg+r=q'g+r'$. Then $(q-q')g=r'-r$. If $q\neq q'$, the left side has degree at least $m$, because $b$ is a unit and cannot kill the leading coefficient of $q-q'$. The right side is zero or of degree less than $m$, a contradiction. So $q=q'$ and $r=r'$. $\blacksquare$

For example, dividing $2x^4-3x^3+x+5$ by $x^2-2x+3$ gives $q=2x^2+x-4$ and $r=-10x+17$. At $x=1$ the dividend is $5$ and $qg+r=(-1)(2)+7=5$, as it should be.

Divide $f$ by $x-c$: the remainder is a constant, and evaluating at $c$ shows that it is $f(c)$. So $x-c$ divides $f$ exactly when $f(c)=0$. This is the **factor theorem**.

**Corollary.** Over an integral domain, a nonzero polynomial of degree $n$ has at most $n$ distinct roots.

*Proof.* Use induction on $n$; a nonzero constant has no roots. If $f(c)=0$, write $f=(x-c)h$ with $\deg h=n-1$. A root $d\neq c$ satisfies $(d-c)h(d)=0$, and since there are no zero divisors $h(d)=0$. By induction $h$ has at most $n-1$ roots. $\blacksquare$

The hypothesis matters: modulo $8$ the polynomial $x^2-1$ has the four roots $1,3,5,7$.

![Values of $x^2-1$ modulo 7, a field, and modulo 8, which has zero divisors: two roots on the left, four on the right](../../../figures/abstract-algebra/rings/roots-mod-7-and-8.svg)

Division has a consequence for [ideals](ideals-and-quotient-rings.md). If $K$ is a field, every ideal $I$ of $K[x]$ is principal. The zero ideal is $(0)$. Otherwise choose $g\neq0$ in $I$ of least degree; for $f\in I$ the remainder $r=f-qg$ lies in $I$, so it must be $0$, and $I=(g)$.

## Gauss's lemma

A nonconstant polynomial over a field is **irreducible** if it is not a product of two polynomials of smaller degree. Testing this over $\mathbb Q$ seems to involve infinitely many possible fractions. Gauss's lemma says that integers are enough.

The **content** $c(f)$ of a nonzero $f\in\mathbb Z[x]$ is the greatest common divisor of its coefficients, and $f$ is **primitive** if $c(f)=1$.

**Lemma (Gauss).** The product of two primitive polynomials in $\mathbb Z[x]$ is primitive.

*Proof.* Suppose a prime $p$ divides every coefficient of $gh$. Reduce the coefficients modulo $p$: then $\bar g\,\bar h=0$ in $\mathbb F_p[x]$. This ring is an integral domain, so $\bar g=0$ or $\bar h=0$. Thus $p$ divides all the coefficients of $g$ or of $h$, which contradicts primitivity. $\blacksquare$

**Theorem.** If $f\in\mathbb Z[x]$ is a product $gh$ of polynomials of positive degree in $\mathbb Q[x]$, it is also a product of polynomials of the same degrees in $\mathbb Z[x]$.

*Proof.* Clearing denominators and extracting common factors, write $g=\alpha g_0$ and $h=\beta h_0$ with $g_0,h_0$ primitive and $\alpha,\beta$ positive rationals. Let $\alpha\beta=m/n$ in lowest terms. Then $nf=m\,g_0h_0$. Taking contents and using the lemma, $n\,c(f)=m$. So $\alpha\beta=c(f)$ is an integer, and $f=(c(f)g_0)\,h_0$. $\blacksquare$

The same argument works with $\mathbb Z$ replaced by any *unique factorisation domain* and $\mathbb Q$ by its field of fractions.

## Tests for irreducibility

Let $f=a_nx^n+\dots+a_0\in\mathbb Z[x]$ have degree $n\ge1$.

- **Low degree.** Over a field, a polynomial of degree $2$ or $3$ is irreducible exactly when it has no root there, because any proper factorisation contains a linear factor.
- **Reduction.** If a prime $p$ does not divide $a_n$ and $f$ is irreducible modulo $p$, then $f$ is irreducible over $\mathbb Q$. Indeed, a factorisation $f=gh$ in $\mathbb Z[x]$ would survive modulo $p$ with the same degrees, since $p$ divides neither leading coefficient.
- **Eisenstein's criterion.** If a prime $p$ divides $a_0,\dots,a_{n-1}$, does not divide $a_n$, and $p^2$ does not divide $a_0$, then $f$ is irreducible over $\mathbb Q$.

*Proof of the criterion.* Suppose $f=gh$ in $\mathbb Z[x]$ with positive degrees, where $g=\sum b_ix^i$ and $h=\sum c_jx^j$. As $a_0=b_0c_0$ is divisible by $p$ but not by $p^2$, exactly one factor is divisible by $p$; say $p\mid b_0$ and $p\nmid c_0$. The leading coefficient of $g$ is not divisible by $p$, so there is a least index $m$ with $p\nmid b_m$, and $1\le m\le\deg g<n$. In
$$
a_m=b_mc_0+b_{m-1}c_1+\dots+b_0c_m
$$
(with $c_j=0$ beyond the degree of $h$) every term after the first is divisible by $p$, and the first is not. So $p\nmid a_m$, a contradiction. $\blacksquare$

**Worked examples.** Take $f=x^3+2x^2+4x+1$. Modulo $2$ it becomes $x^3+1$, which has the root $1$, so the prime $2$ tells us nothing. Modulo $3$ the values at $0,1,2$ are $1,2,1$. There is no root, so $f$ is irreducible modulo $3$, and hence over $\mathbb Q$.

For $\Phi=x^4+x^3+x^2+x+1$ no prime divides the lower coefficients. But $\Phi=(x^5-1)/(x-1)$, and substituting $x+1$ for $x$ gives
$$
\frac{(x+1)^5-1}{x}=x^4+5x^3+10x^2+10x+5.
$$
Eisenstein applies with $p=5$. A factorisation of $\Phi$ would give one of the shifted polynomial, so $\Phi$ is irreducible too.

## Common mistakes and where it leads

- *"No rational roots, so irreducible."* This fails from degree $4$ on: $x^4+4=(x^2+2x+2)(x^2-2x+2)$ has no real roots at all.
- *"Reducible modulo $p$, so reducible."* The reduction test works in one direction. The polynomial $x^3+2x^2+4x+1$ above is already a counterexample with $p=2$.
- *Forgetting constants.* The polynomial $2x+2$ is irreducible over $\mathbb Q$, but in $\mathbb Z[x]$ it factors as $2(x+1)$, and $2$ is not a unit there.
- *Dividing when the leading coefficient is not a unit.* In $\mathbb Z[x]$ one cannot divide $x$ by $2$ with a remainder of smaller degree. In fact the ideal $(2,x)$ of $\mathbb Z[x]$ is not principal.

When $f$ is irreducible over a field $K$, the quotient $K[x]/(f)$ is a field containing a root of $f$; this is the starting point of [field extensions](../fields-and-galois-theory/field-extensions.md). Adjoining one variable after another, as in $R[x][y]$, gives polynomial rings in many variables, whose ideals are studied through [Noetherian rings](noetherian-rings.md).
