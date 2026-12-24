---
id: abstract-algebra/fields-and-galois-theory/field-extensions
title: "Field extensions"
summary: "Enlarging a field by a root of a polynomial, the degree of an extension, algebraic and transcendental elements."
prerequisites: [abstract-algebra/rings/polynomial-rings, algebra/linear-algebra/bases-and-dimension]
tags: [algebra, fields]
aliases: [Estensioni di campi, Estensioni algebriche, Grado di un'estensione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/alg-NT/numfield.tex (minimal polynomial, basis of powers) and tex/alg-NT/galois.tex (extension, degree, multiplicativity)"
---

The rational numbers contain no square root of 2. We can add one, but a field must stay closed under the four operations, so adding one number forces us to add many others: its multiples, its sums with rationals, the inverses of those sums. How large does the result become? The useful answer comes from linear algebra: the bigger field is a vector space over the smaller one, and we can count its dimension. That single integer already decides some classical problems.

## Extensions and their degree

If $F$ and $K$ are fields and $F\subseteq K$ with the same operations, we say that $K$ is an **extension** of $F$ and write $K/F$ (this is not a quotient). Elements of $K$ can be added together and multiplied by elements of $F$, so $K$ is a vector space over $F$. Its [dimension](../../algebra/linear-algebra/bases-and-dimension.md) is the **degree** $[K:F]$, and the extension is **finite** when the degree is finite.

For example $[\mathbb{C}:\mathbb{R}]=2$, with basis $1,\uI$, by the definition of the [complex numbers](../../calculus/functions-and-numbers/complex-numbers.md).

For $\alpha\in K$, the symbol $F(\alpha)$ denotes the smallest subfield of $K$ containing $F$ and $\alpha$. The symbol $F[\alpha]$ denotes the set of polynomial expressions $g(\alpha)$ with $g\in F[x]$, where division is not mentioned.

The element $\alpha$ is **algebraic** over $F$ if $g(\alpha)=0$ for some nonzero $g\in F[x]$, and **transcendental** over $F$ otherwise. The base field matters: $\uI$ has degree 2 over $\mathbb{R}$ but degree 1 over $\mathbb{C}$.

## The minimal polynomial

Let $\alpha$ be algebraic over $F$. Among the nonzero polynomials that vanish at $\alpha$, choose a monic one of least degree and call it $p$: this is the **minimal polynomial** of $\alpha$ over $F$.

**It divides every polynomial that vanishes at $\alpha$.** Let $g(\alpha)=0$. [Division with remainder](../rings/polynomial-rings.md) gives $g=qp+r$ with $r=0$ or $\deg r<\deg p$. Setting $x=\alpha$ gives $r(\alpha)=0$, so $r=0$ by the choice of $p$. In particular $p$ is unique, since two such monic polynomials divide each other.

**It is irreducible.** If $p=ab$, then $a(\alpha)b(\alpha)=0$ in a field, so one factor, say $a$, vanishes at $\alpha$. Then $p$ divides $a$, and $b$ is a constant.

Conversely, a monic irreducible polynomial that vanishes at $\alpha$ is divisible by $p$, hence equals $p$. This is how minimal polynomials are found in practice.

## Adjoining one algebraic element

**Theorem.** Let $\alpha\in K$ be algebraic over $F$ with minimal polynomial $p$ of degree $n$. Then $F(\alpha)=F[\alpha]$, and $1,\alpha,\dots,\alpha^{n-1}$ is a basis of it over $F$. In particular $[F(\alpha):F]=n$.

*Proof.* The powers span $F[\alpha]$: given $g(\alpha)$, divide $g=qp+r$, so that $g(\alpha)=r(\alpha)$ with $r=0$ or $\deg r<n$. They are linearly independent: a nontrivial relation would be a nonzero polynomial of degree below $n$ vanishing at $\alpha$.

It remains to show that $F[\alpha]$ is a field, that is, that nonzero elements have inverses in it. Let $g(\alpha)\neq 0$. Then $p$ does not divide $g$, and since $p$ is irreducible the greatest common divisor of $p$ and $g$ is 1. The Euclidean algorithm gives $u,v\in F[x]$ with $ug+vp=1$. At $x=\alpha$ this reads $u(\alpha)g(\alpha)=1$. So $F[\alpha]$ is a field; it contains $F$ and $\alpha$, and it lies inside every field that does, so it equals $F(\alpha)$. $\blacksquare$

The same argument builds roots out of nothing. If $p\in F[x]$ is irreducible, no bigger field being given, the [quotient ring](../rings/ideals-and-quotient-rings.md) $F[x]/(p)$ is a field, again because $ug+vp=1$. The class of $x$ in it is a root of $p$.

### An inverse computed

Let $\alpha=\sqrt[3]{2}$. The polynomial $x^3-2$ has no rational root (candidates: $\pm1,\pm2$), and a cubic without roots in $F$ is irreducible over $F$. So $\mathbb{Q}(\alpha)$ has basis $1,\alpha,\alpha^2$. To invert $1+\alpha$, use $1+\alpha^3=(1+\alpha)(1-\alpha+\alpha^2)$, whose left side is 3:

$$
\frac{1}{1+\alpha}=\frac{1-\alpha+\alpha^2}{3}.
$$

Check with decimals: $\alpha\approx1.25992$ and $\alpha^2\approx1.58740$, so the right side is $1.32748/3\approx0.44249$, and $1/2.25992\approx0.44249$.

## The tower law

**Theorem.** Let $F\subseteq K\subseteq L$ be fields with $[K:F]=m$ and $[L:K]=n$ finite. Then $[L:F]=mn$.

*Proof.* Let $a_1,\dots,a_m$ be a basis of $K/F$ and $b_1,\dots,b_n$ a basis of $L/K$. We show that the $mn$ products $a_ib_j$ form a basis of $L/F$.

They span: any $y\in L$ is $\sum_j k_jb_j$ with $k_j\in K$, and each $k_j=\sum_i c_{ij}a_i$ with $c_{ij}\in F$, so $y=\sum_{i,j}c_{ij}a_ib_j$.

They are independent: if $\sum_{i,j}c_{ij}a_ib_j=0$, then $\sum_j\bigl(\sum_i c_{ij}a_i\bigr)b_j=0$. The $b_j$ are independent over $K$, so each inner sum is 0. The $a_i$ are independent over $F$, so each $c_{ij}$ is 0. $\blacksquare$

Therefore the degree of an intermediate field divides the total degree. For instance $\sqrt2\notin\mathbb{Q}(\sqrt[3]{2})$, because 2 does not divide 3.

### Two square roots

Take $K=\mathbb{Q}(\sqrt2,\sqrt3)$. First $[\mathbb{Q}(\sqrt2):\mathbb{Q}]=2$. Is $\sqrt3=a+b\sqrt2$ possible with $a,b$ rational? Squaring gives $3=a^2+2b^2+2ab\sqrt2$, so $ab=0$. Then either $3=a^2$ or $3=2b^2$, and neither has a rational solution. So $x^2-3$ stays irreducible over $\mathbb{Q}(\sqrt2)$, and $[K:\mathbb{Q}]=2\cdot2=4$.

![Fields between $\mathbb{Q}$ and $\mathbb{Q}(\sqrt2,\sqrt3)$. Each line is an extension of degree 2; along every path the degrees multiply to 4.](../../../figures/abstract-algebra/fields-and-galois-theory/field-tower-two-square-roots.svg)

One element is enough to generate $K$. Put $\gamma=\sqrt2+\sqrt3$. Then $\gamma^2=5+2\sqrt6$ and $(\gamma^2-5)^2=24$, so $\gamma$ is a root of $x^4-10x^2+1$. Moreover $1/\gamma=\sqrt3-\sqrt2$, so $\sqrt3=(\gamma+1/\gamma)/2$ and $\sqrt2=(\gamma-1/\gamma)/2$ lie in $\mathbb{Q}(\gamma)$. Hence $\mathbb{Q}(\gamma)=K$ has degree 4, and the quartic is the minimal polynomial of $\gamma$.

## Algebraic and transcendental

**A finite extension is algebraic.** If $[K:F]=n$ and $\alpha\in K$, the $n+1$ elements $1,\alpha,\dots,\alpha^n$ are linearly dependent over $F$, and the dependence relation is a nonzero polynomial vanishing at $\alpha$.

This gives a fact that is awkward to prove by hand: *if $\alpha$ and $\beta$ are algebraic over $F$, so are $\alpha+\beta$, $\alpha\beta$ and, for $\alpha\ne0$, $1/\alpha$.* Indeed $\beta$ is algebraic over $F(\alpha)$ too, so $F(\alpha,\beta)$ is finite over $F$ by the tower law, and it contains all these elements. So the elements of $K$ algebraic over $F$ form a field.

The converse of the first statement fails. The field of all algebraic numbers in $\mathbb{C}$ is algebraic over $\mathbb{Q}$, but it contains $\sqrt[n]{2}$ for every $n$. The minimal polynomial of $\sqrt[n]2$ is $x^n-2$ (Eisenstein's criterion at the prime 2), so the degree cannot be finite.

If $\alpha$ is transcendental, no nonzero polynomial vanishes at $\alpha$, so all its powers are independent and $[F(\alpha):F]$ is infinite. Here $F[\alpha]$ behaves exactly like the polynomial ring $F[x]$: it is not a field, and $F(\alpha)$ is a copy of the field of rational functions.

Transcendental real numbers exist by counting. There are countably many polynomials with rational coefficients, each nonzero one with finitely many roots, so algebraic numbers are countable, while the real numbers are [not countable](../../mathematical-logic/set-theory/cardinal-numbers.md). Showing that a particular number such as $\pi$ is transcendental is much harder, and is not done here.

## Common mistakes

- Reading the degree off any polynomial that vanishes at $\alpha$. The number $\sqrt2$ is a root of $x^4-4=(x^2-2)(x^2+2)$, yet its degree is 2. Irreducibility must be checked.
- Taking $\mathbb{Q}(\sqrt[3]2)$ to be the numbers $a+b\sqrt[3]2$. The square of $\sqrt[3]{2}$ is not of that form.
- Assuming that degrees of generators multiply. The inequality $[F(\alpha,\beta):F]\le[F(\alpha):F]\,[F(\beta):F]$ can be strict: $\mathbb{Q}(\sqrt2,\sqrt8)=\mathbb{Q}(\sqrt2)$.

## Where it leads

Degrees alone show that some [ruler and compass constructions](ruler-and-compass-constructions.md) are impossible. Adjoining every root of a polynomial instead of one gives [splitting fields](splitting-fields.md), whose symmetries are the subject of [Galois theory](galois-theory.md).
