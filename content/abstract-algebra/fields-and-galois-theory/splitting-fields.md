---
id: abstract-algebra/fields-and-galois-theory/splitting-fields
title: "Splitting fields"
summary: "The smallest field in which a polynomial factors completely, separability and algebraic closure."
prerequisites: [abstract-algebra/fields-and-galois-theory/field-extensions]
tags: [algebra, fields]
aliases: [Campo di spezzamento, Campo di riducibilità completa, Chiusura algebrica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/alg-NT/galois.tex (splitting fields, degree up to n!, separability, algebraic closure) and finite-field.tex (roots of x^q - x)"
---

Adjoining one root of a polynomial does not always bring in the others. The field generated over the rationals by the real cube root of 2 consists of real numbers, so it cannot contain the two complex cube roots of 2. If we want a field in which the polynomial breaks up into linear factors, we have to continue until all the roots are there, and then stop. The result is the splitting field. It exists for every polynomial, it is essentially unique, and it is the natural stage for the symmetries of the roots.

## Definition and existence

Let $F$ be a field and $f\in F[x]$ of degree $n\ge1$. An extension $K/F$ is a **splitting field** of $f$ over $F$ if

1. $f=c(x-\alpha_1)\cdots(x-\alpha_n)$ with $c\in F$ and $\alpha_1,\dots,\alpha_n\in K$ (we say that $f$ *splits* in $K$);
2. $K=F(\alpha_1,\dots,\alpha_n)$, so nothing superfluous has been added.

**Theorem (existence).** Every $f\in F[x]$ of degree $n\ge1$ has a splitting field $K$, with $[K:F]\le n!$.

*Proof.* By induction on $n$. For $n=1$ take $K=F$. For $n>1$ let $p$ be an irreducible factor of $f$. As shown for [field extensions](field-extensions.md), the ring $F[x]/(p)$ is a field containing a root $\alpha_1$ of $p$, and $[F(\alpha_1):F]=\deg p\le n$. Over $F(\alpha_1)$ we can write $f=(x-\alpha_1)g$ with $\deg g=n-1$. By induction $g$ has a splitting field $K$ over $F(\alpha_1)$, of degree at most $(n-1)!$. Then $K$ is generated over $F$ by all the roots of $f$, and by the tower law $[K:F]\le n\cdot(n-1)!=n!$. $\blacksquare$

## Two examples in the complex plane

**Three cube roots.** Let $f=x^3-2$ over $\mathbb{Q}$, with $\alpha=\sqrt[3]2$ and $\omega=(-1+\uI\sqrt3)/2$. The roots are $\alpha,\omega\alpha,\omega^2\alpha$, and the splitting field is $K=\mathbb{Q}(\alpha,\omega)$, because $\omega$ is the quotient of two roots. Now $[\mathbb{Q}(\alpha):\mathbb{Q}]=3$. The number $\omega$ is a root of $x^2+x+1$ and is not real, so it has degree 2 over the real field $\mathbb{Q}(\alpha)$. Therefore $[K:\mathbb{Q}]=6=3!$, the largest value allowed by the theorem.

**Four fourth roots of minus one.** Let $f=x^4+1$. One root is $\zeta=(1+\uI)/\sqrt2$, and the others are $\zeta^3,\zeta^5,\zeta^7$. So a single root brings in the rest, and the splitting field is $\mathbb{Q}(\zeta)$. It contains $\zeta^2=\uI$ and $\zeta+\zeta^{-1}=\sqrt2$, hence $\mathbb{Q}(\zeta)=\mathbb{Q}(\sqrt2,\uI)$. Its degree is $2\cdot2=4$, since $\uI$ is not in the real field $\mathbb{Q}(\sqrt2)$. This is much less than $4!=24$.

![Roots in the complex plane. Left: for $x^3-2$ the real root generates a real field, which misses the other two. Right: for $x^4+1$ every root is a power of $\zeta$.](../../../figures/abstract-algebra/fields-and-galois-theory/roots-and-splitting-fields.svg)

The base field matters. Over $\mathbb{R}$ the splitting field of $x^3-2$ is $\mathbb{C}$, of degree 2.

## Uniqueness

The proof of existence involved choices: which factor, which root. They do not affect the result.

**Lemma.** Let $\varphi:F\to F'$ be an isomorphism of fields, $p\in F[x]$ irreducible and $p'$ the polynomial obtained by applying $\varphi$ to its coefficients. If $\alpha$ is a root of $p$ in some extension of $F$ and $\beta$ a root of $p'$ in some extension of $F'$, there is exactly one isomorphism $F(\alpha)\to F'(\beta)$ extending $\varphi$ and sending $\alpha$ to $\beta$.

*Proof.* Every element of $F(\alpha)$ is $g(\alpha)$ with $g\in F[x]$, so the map must be $g(\alpha)\mapsto g'(\beta)$, which gives uniqueness. It is well defined: if $g(\alpha)=h(\alpha)$, then $p$ divides $g-h$, so $p'$ divides $g'-h'$ and $g'(\beta)=h'(\beta)$. It respects sums and products. It is injective by the same argument run backwards, and surjective because every element of $F'(\beta)$ is a polynomial in $\beta$. $\blacksquare$

**Theorem (uniqueness).** Let $K$ be a splitting field of $f$ over $F$, and $K'$ a splitting field of $f'$ over $F'$, where $f'$ corresponds to $f$ under $\varphi$. Then $\varphi$ extends to an isomorphism $K\to K'$.

*Proof.* Induction on $[K:F]$. If the degree is 1, then $f$ splits in $F$, so $f'$ splits in $F'$ and $K'=F'$. Otherwise $f$ has an irreducible factor $p$ of degree at least 2. Pick a root $\alpha\in K$ of $p$ and a root $\beta\in K'$ of $p'$. By the lemma $\varphi$ extends to $F(\alpha)\to F'(\beta)$. Now $K$ is a splitting field of $f$ over $F(\alpha)$, with smaller degree, and similarly for $K'$, so the induction hypothesis applies. $\blacksquare$

With $F=F'$ and $\varphi$ the identity, two splitting fields of $f$ are isomorphic by a map that fixes $F$. With $K=K'$ too, the freedom in choosing $\beta$ produces automorphisms of $K$; counting them is the first step of [Galois theory](galois-theory.md).

## Separability

A polynomial is **separable** if it has no repeated root in its splitting field. The test needs no roots. Define the derivative formally, by $(x^k)'=kx^{k-1}$.

**Criterion.** A nonzero $f\in F[x]$ is separable if and only if $f$ and $f'$ have no common factor of positive degree.

*Proof.* If $\alpha$ is a repeated root, $f=(x-\alpha)^2g$ and $f'=2(x-\alpha)g+(x-\alpha)^2g'$, so $f'(\alpha)=0$. The minimal polynomial of $\alpha$ over $F$ divides both. Conversely, a common factor has a root $\alpha$ in some extension. Write $f=(x-\alpha)h$. Then $f'=h+(x-\alpha)h'$, and $f'(\alpha)=0$ gives $h(\alpha)=0$, so $\alpha$ is repeated. $\blacksquare$

**In characteristic zero every irreducible polynomial is separable**: $f'$ is nonzero and has degree lower than $f$, so an irreducible $f$ cannot share a factor with it.

In characteristic $p$ the derivative can vanish identically, and the statement fails. Let $F=\mathbb{F}_p(t)$ be the field of rational functions over the integers modulo $p$, and $f=x^p-t$. If $s$ is a root, then $f=x^p-s^p=(x-s)^p$, because the intermediate binomial coefficients are divisible by $p$. All the roots coincide. Yet $f$ is irreducible: a monic factor of degree $k$ with $0<k<p$ would be $(x-s)^k$, whose coefficient $-ks$ would lie in $F$, and so would $s$. But $t$ is not a $p$-th power in $F$, since comparing degrees in $a(t)^p=t\,b(t)^p$ gives a multiple of $p$ equal to a multiple of $p$ plus 1.

A useful case where the criterion succeeds: for $q=p^n$, the polynomial $x^q-x$ over $\mathbb{F}_p$ has derivative $-1$, hence $q$ distinct roots. They form a field with $q$ elements, its splitting field.

## Algebraic closure

Instead of one polynomial at a time we may want to split them all. A field $E$ is **algebraically closed** if every nonconstant polynomial in $E[x]$ has a root in $E$, and then, dividing repeatedly by linear factors, every such polynomial splits. An **algebraic closure** of $F$ is an algebraically closed field that is algebraic over $F$.

Every field has an algebraic closure, unique up to an isomorphism fixing $F$. We do not prove this; the general proof uses a form of the axiom of choice. The field $\mathbb{C}$ is an algebraic closure of $\mathbb{R}$, by the fundamental theorem of algebra. It is not one of $\mathbb{Q}$, because it contains transcendental numbers; the algebraic numbers in $\mathbb{C}$ are.

## Common mistakes

- Taking $F(\alpha)$, with one root, for the splitting field. It works for quadratics, and for $x^4+1$, but not for $x^3-2$.
- Reading $n!$ as the degree. It is an upper bound, reached for $x^3-2$ and not for $x^4+1$.
- Speaking of *the* roots before saying in which field. For $\mathbb{Q}$ we can use $\mathbb{C}$; over $\mathbb{F}_p$ the roots live in a field that must be built.
- Confusing "irreducible" with "separable". Over $\mathbb{Q}$, the polynomial $x^2(x-1)$ is neither, and $x^2-1$ is separable and reducible; over $\mathbb{F}_p(t)$, $x^p-t$ is irreducible and inseparable.

## Where it leads

Splitting fields of separable polynomials are exactly the finite extensions covered by the [fundamental theorem of Galois theory](galois-theory.md). Whether their roots can be written with radicals is the question behind the [insolvability of the quintic](insolvability-of-the-quintic.md). Splitting a characteristic polynomial is also what makes the [Jordan normal form](../../algebra/linear-algebra/jordan-normal-form.md) available.
