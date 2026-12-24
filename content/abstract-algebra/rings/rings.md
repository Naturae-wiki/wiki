---
id: abstract-algebra/rings/rings
title: "Rings"
summary: "Sets with addition and multiplication, zero divisors, units, integral domains and fields of fractions."
prerequisites: [algebra/group-theory/groups-and-subgroups]
tags: [ring-theory, integral-domains, fields]
aliases: [Anelli, Domini di integrità, Campo delle frazioni]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapters 'Rings and ideals' and 'Flavors of rings' (H113/ring-intro.tex, ring-flavors.tex): definition, units, zero divisors, domains, field of fractions."
---

The integers can be added, subtracted and multiplied, but not always divided. The same is true of polynomials, of square matrices and of the hours on a clock. A ring is the common structure behind these examples: a set with an addition that behaves as well as possible and a multiplication of which much less is asked. The interest lies in what multiplication may fail to do. Some elements have an inverse and others do not; in some rings two nonzero elements multiply to zero, so that one can no longer cancel. This page sorts rings by these properties and shows how to repair the lack of division, as one does when passing from the integers to the rational numbers.

## Definition and first rules

A **ring** is a set $R$ with two operations $+$ and $\cdot$ such that

1. $(R,+)$ is an abelian [group](../../algebra/group-theory/groups-and-subgroups.md), with identity $0$;
2. multiplication is associative and has an identity $1$, meaning $1\cdot a=a\cdot1=a$ for all $a \in R$;
3. multiplication distributes over addition: $a(b+c)=ab+ac$ and $(a+b)c=ac+bc$ for all $a,b,c \in R$.

The ring is **commutative** if $ab=ba$ for all $a,b$. Some authors do not require the element $1$; here it is part of the definition.

Examples: $\mathbb Z$, $\mathbb Q$, $\mathbb R$, $\mathbb C$; the integers modulo $n$, written $\mathbb Z/n$; the polynomials $R[x]$ with coefficients in a ring $R$; the Gaussian integers $\mathbb Z[i]=\{a+bi: a,b\in\mathbb Z\}$. These are commutative (the polynomials when $R$ is). The $n\times n$ real matrices form a ring that is not commutative for $n\ge2$.

Two familiar rules follow from the axioms.

- $a\cdot0=0$. Indeed $a\cdot0=a(0+0)=a\cdot0+a\cdot0$; subtract $a\cdot0$ from both sides.
- $(-1)a=-a$. Indeed $a+(-1)a=(1+(-1))a=0\cdot a=0$, where $0\cdot a=0$ is proved as above, with the other distributive law.

If $1=0$, then $a=1\cdot a=0\cdot a=0$ for every $a$, so $R$ has a single element, the **zero ring**. Every other ring has $1\ne0$.

From here on, rings are commutative.

## Units and zero divisors

An element $u\in R$ is a **unit** if there is $v\in R$ with $uv=1$. The inverse is unique: if $uv=uw=1$, then $v=v(uw)=(vu)w=w$. The units form a group under multiplication, written $R^\times$, because the inverse of $uu'$ is $u^{-1}u'^{-1}$.

A nonzero element $a\in R$ is a **zero divisor** if there is $b\neq0$ with $ab=0$. A unit cannot be a zero divisor: if $ub=0$, multiply by $u^{-1}$ to get $b=0$.

**Proposition.** Let $n\ge2$ and let $a$ be an integer not divisible by $n$, with $d=\gcd(a,n)$. In $\mathbb Z/n$, the class of $a$ is a unit if $d=1$ and a zero divisor if $d>1$.

*Proof.* If $d=1$, Bézout's identity gives integers $x,y$ with $ax+ny=1$, so $ax\equiv1 \pmod n$. If $d>1$, put $b=n/d$. Then $0<b<n$, so $b\not\equiv0$, while $ab=(a/d)\,n\equiv0\pmod n$. $\blacksquare$

**Example: $\mathbb Z/12$.** The numbers coprime to $12$ are $1,5,7,11$, and they are the units. Each is its own inverse: $25$, $49$ and $121$ all leave remainder $1$. The zero divisors are $2,3,4,6,8,9,10$; for instance $8\cdot9=72=6\cdot12\equiv0$.

![Multiplication in $\mathbb Z/12$, without the row and column of 0. Red squares mark products equal to 0, blue squares products equal to 1. No row contains both colours: a unit is never a zero divisor.](../../../figures/abstract-algebra/rings/multiplication-modulo-twelve.svg)

This has consequences for equations. In $\mathbb Z/12$ the equation $x^2=1$ has the four solutions $1,5,7,11$. The usual argument, $(x-1)(x+1)=0$ and so one factor is zero, breaks down: for $x=5$ the factors are $4$ and $6$, neither of them zero, with product $24\equiv0$.

In an infinite ring there can be a middle ground. In $\mathbb Z$ the element $2$ is neither a unit nor a zero divisor.

## Integral domains and fields

A commutative ring is an **integral domain** if $1\neq0$ and it has no zero divisors: $ab=0$ implies $a=0$ or $b=0$. It is a **field** if $1\ne0$ and every nonzero element is a unit. Since units are not zero divisors, every field is an integral domain. The converse fails, as $\mathbb Z$ shows.

**Cancellation.** In an integral domain, if $ac=bc$ and $c\neq0$, then $a=b$. In fact $(a-b)c=0$ and $c\ne0$, so $a-b=0$. In $\mathbb Z/12$ this is false: $2\cdot6\equiv4\cdot6\equiv0$, but $2\not\equiv4$.

**Theorem.** A finite integral domain is a field.

*Proof.* Let $R$ be a finite integral domain and $a\ne0$. The map $R\to R$, $x\mapsto ax$, is injective by cancellation. An injective map from a finite set to itself is surjective, so some $x$ has $ax=1$. $\blacksquare$

Finiteness matters: in $\mathbb Z$ the map $x\mapsto2x$ is injective and misses $1$. Combining the theorem with the proposition, $\mathbb Z/n$ is a field exactly when $n$ is prime, and otherwise (for $n\geq 2$) it is not even an integral domain.

If $R$ is an integral domain, so is $R[x]$: the product of leading terms $ax^m$ and $bx^k$ is $abx^{m+k}$ with $ab\neq0$, so a product of nonzero polynomials is not zero. The [polynomial rings](polynomial-rings.md) are therefore domains that are not fields, since $x$ has no inverse.

## The field of fractions

An integral domain that lacks inverses can be placed inside a field that has them, by copying the construction of $\mathbb Q$ from $\mathbb Z$.

Let $R$ be an integral domain and let $S$ be the set of pairs $(a,b)$ with $a,b\in R$ and $b\neq0$. Declare

$$
(a,b)\sim(c,d)\quad\text{when}\quad ad=bc .
$$

This is an [equivalence relation](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md). Reflexivity and symmetry follow from commutativity. For transitivity, let $ad=bc$ and $cf=de$. Then

$$
(af)d=(ad)f=(bc)f=b(cf)=b(de)=(be)d ,
$$

and since $d\neq0$ we may cancel it: $af=be$. This is where the absence of zero divisors is used.

Write $\frac ab$ for the class of $(a,b)$ and define

$$
\frac ab+\frac cd=\frac{ad+bc}{bd},\qquad \frac ab\cdot\frac cd=\frac{ac}{bd}.
$$

The denominators are not zero, again because $R$ is a domain. The results do not depend on the representatives. Suppose $\frac ab=\frac{a'}{b'}$, that is $ab'=ba'$. For the sum we need $(ad+bc)b'd=bd(a'd+b'c)$: the left side is $ab'd^2+bb'cd$, the right side is $ba'd^2+bb'cd$, and they agree. For the product we need $ac\,b'd=bd\,a'c$, which is $ab'=ba'$ multiplied by $cd$. By commutativity the same holds for the second fraction.

The ring axioms are now verified by the computations known for ordinary fractions, with $0=\frac01$ and $1=\frac11$. If $\frac ab\neq0$, then $a\neq0$, and $\frac ba$ is its inverse. So we have a field, the **field of fractions** $\operatorname{Frac}(R)$. The map $a\mapsto\frac a1$ respects sums and products and is injective, since $\frac a1=\frac c1$ means $a=c$. Hence $R$ sits inside $\operatorname{Frac}(R)$.

For $R=\mathbb Z$ we get $\mathbb Q$. For $R=\mathbb R[x]$ we get the rational functions. For $R=\mathbb Z[i]$ we get $\{p+qi:p,q\in\mathbb Q\}$; for example

$$
\frac{1}{2+i}=\frac{2-i}{(2+i)(2-i)}=\frac{2-i}{5}=\frac25-\frac15i .
$$

If $R$ is already a field, nothing new appears, because $\frac ab=\frac{ab^{-1}}1$.

## Common mistakes

- **Cancelling without checking.** From $ac=bc$ one gets $a=b$ if $c$ is neither zero nor a zero divisor, not merely if $c\neq0$.
- **Taking "not a unit" to mean "zero divisor".** It is true in $\mathbb Z/n$ for nonzero classes and false in $\mathbb Z$.
- **Counting roots as if in a field.** A quadratic can have more than two roots, as $x^2=1$ does modulo $12$.
- **Forming fractions in a ring with zero divisors.** The relation above can then fail to be transitive. In $\mathbb Z/12$ we have $(3,1)\sim(0,4)$, because $3\cdot4\equiv0=1\cdot0$, and $(0,4)\sim(0,1)$, but $(3,1)\not\sim(0,1)$, because $3\not\equiv0$. The remedy is [localisation](localisation-of-rings.md), which uses a modified relation.

## Where it leads

The substructures by which one divides a ring are studied in [ideals and quotient rings](ideals-and-quotient-rings.md), which produce new fields from old rings. Arithmetic with primes in general domains leads to *unique factorisation domains*. Dropping commutativity while keeping division gives the [quaternions](quaternions.md).
