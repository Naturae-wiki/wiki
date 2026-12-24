---
id: abstract-algebra/rings/localisation-of-rings
title: "Localisation of rings"
summary: "Making chosen elements invertible, local rings, and studying a ring one prime at a time."
prerequisites: [abstract-algebra/rings/ideals-and-quotient-rings]
tags: [rings, ideals, commutative-algebra]
aliases: [Localizzazione di un anello, Anello locale, Anello di frazioni]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/alg-geom/localization.tex: definition, need for the extra factor, localisation at an element and at a prime, prime ideals."
---

The rational numbers are built from the integers by allowing every nonzero denominator. Localisation does the same with a chosen set of denominators. We may allow just the powers of $2$, or every integer not divisible by $5$. The more denominators we allow, the simpler the ring becomes, because each new unit removes some ideals. Choosing the denominators well lets us look at a ring "near one prime" and forget the rest.

Rings here are commutative with $1$.

## Construction

A subset $S$ of a ring $A$ is **multiplicative** if $1\in S$ and $st\in S$ whenever $s,t\in S$. On the pairs $(a,s)$ with $a\in A$ and $s\in S$ put
$$
(a,s)\sim(b,t)\quad\Longleftrightarrow\quad u(at-bs)=0\ \text{ for some }u\in S .
$$
Reflexivity and symmetry are immediate. For transitivity, let $u(at-bs)=0$ and $v(bw-ct)=0$ with $u,v\in S$, where the third pair is $(c,w)$. Multiply the first equation by $vw$ and the second by $us$, then add. The terms in $b$ cancel and leave
$$
uvt\,(aw-cs)=0 ,
$$
with $uvt\in S$. So $(a,s)\sim(c,w)$.

The class of $(a,s)$ is written $a/s$, and the set of classes is the **localisation** $S^{-1}A$. The operations are the usual ones,
$$
\frac as+\frac bt=\frac{at+bs}{st},\qquad \frac as\cdot\frac bt=\frac{ab}{st}.
$$
They do not depend on the representatives. If $u(as'-a's)=0$, then multiplying by $t^2$ gives $u\big((at+bs)s't-(a't+bs')st\big)=0$, so the sums agree, and multiplying by $bt$ gives $u(ab\,s't-a'b\,st)=0$, so the products agree. The second fraction is treated in the same way. The [ring](rings.md) axioms then follow from the same computations as for ordinary fractions.

The map $\iota(a)=a/1$ is a ring homomorphism, and $\iota(s)$ is a unit for $s\in S$, with inverse $1/s$. By definition $a/1=0$ exactly when $ua=0$ for some $u\in S$. So $\iota$ is injective when $S$ contains no zero divisors and not $0$, for instance if $A$ is an integral domain and $0\notin S$. In that case the factor $u$ can be omitted.

**Universal property.** If $f\colon A\to B$ is a ring homomorphism that sends every element of $S$ to a unit, there is exactly one homomorphism $g\colon S^{-1}A\to B$ with $g\circ\iota=f$.

*Proof.* Such a $g$ must satisfy $g(a/s)=f(a)f(s)^{-1}$, which gives uniqueness. The formula is well defined: $u(at-bs)=0$ implies $f(u)\big(f(a)f(t)-f(b)f(s)\big)=0$, and $f(u)$ is a unit. It respects sums and products by direct substitution. $\blacksquare$

## Two standard choices

**Inverting one element.** For $f\in A$ take $S=\{1,f,f^2,\dots\}$. The result is written $A[1/f]$. For example $\mathbb Z[1/6]$ consists of the rationals whose reduced denominators have no prime factors other than $2$ and $3$, such as $5/12=15/36$.

**Localising at a prime.** Let $\mathfrak p$ be a prime [ideal](ideals-and-quotient-rings.md). Its complement $S=A\setminus\mathfrak p$ is multiplicative, precisely because $\mathfrak p$ is prime. The result is written $A_{\mathfrak p}$. Thus $\mathbb Z_{(5)}$ is the ring of rationals $m/n$ with $5\nmid n$. If $A$ is an integral domain, localising at $(0)$ gives its field of fractions.

The two notations are nearly opposite: in $A[1/f]$ the element $f$ becomes invertible, while in $A_{\mathfrak p}$ the elements of $\mathfrak p$ are the ones that do not.

## Prime ideals and local rings

**Theorem.** The maps $\mathfrak q\mapsto S^{-1}\mathfrak q=\{a/s: a\in\mathfrak q,\ s\in S\}$ and $\mathfrak Q\mapsto\iota^{-1}(\mathfrak Q)$ are inverse bijections between the prime ideals of $A$ that do not meet $S$ and the prime ideals of $S^{-1}A$.

*Proof.* Let $\mathfrak q$ be prime with $\mathfrak q\cap S=\varnothing$. The set $S^{-1}\mathfrak q$ is an ideal by the formulas for sums and products. First we show that $a/s\in S^{-1}\mathfrak q$ forces $a\in\mathfrak q$. If $a/s=b/t$ with $b\in\mathfrak q$, then $uta=ubs\in\mathfrak q$ for some $u\in S$; as $ut\in S$ is not in $\mathfrak q$, we get $a\in\mathfrak q$. Hence $1/1\notin S^{-1}\mathfrak q$, and if $(a/s)(b/t)\in S^{-1}\mathfrak q$ then $ab\in\mathfrak q$, so one of the two factors is in $S^{-1}\mathfrak q$. Thus $S^{-1}\mathfrak q$ is prime, and its preimage in $A$ is $\mathfrak q$.

Conversely, let $\mathfrak Q$ be prime in $S^{-1}A$. Its preimage $\mathfrak q$ is prime, and it does not meet $S$ because $\mathfrak Q$ contains no units. Since $s/1$ is a unit, $a/s\in\mathfrak Q$ exactly when $a/1\in\mathfrak Q$, that is, when $a\in\mathfrak q$. So $\mathfrak Q=S^{-1}\mathfrak q$. $\blacksquare$

The primes of $A[1/f]$ are therefore those of $A$ not containing $f$, and the primes of $A_{\mathfrak p}$ are those contained in $\mathfrak p$.

![Prime ideals that survive in two localisations of the integers. Filled dots survive; crosses mark primes that become the whole ring](../../../figures/abstract-algebra/rings/primes-of-localisations.svg)

A ring is **local** if it has exactly one maximal ideal. The ring $A_{\mathfrak p}$ is local, with maximal ideal $\mathfrak m=S^{-1}\mathfrak p$. Indeed, if $a/s\notin\mathfrak m$ then $a\notin\mathfrak p$, so $a\in S$ and $a/s$ has the inverse $s/a$. A proper ideal contains no units, so it lies inside $\mathfrak m$.

## Worked example: integers modulo 12

Let $A=\mathbb Z/12$ and $\mathfrak p=(2)$, so $S=\{1,3,5,7,9,11\}$. An element $a$ becomes $0$ if $ua=0$ for some odd $u$. Since $3\cdot4=12$, the elements $0,4,8$ die. No others do: if $12\mid ua$ with $u$ odd, then $4\mid a$. Hence $\iota$ has kernel $(4)$ and embeds $A/(4)\cong\mathbb Z/4$. In $\mathbb Z/4$ the odd classes are already units, so every fraction $a/s$ equals the image of an element of $A$. We conclude
$$
(\mathbb Z/12)_{(2)}\cong\mathbb Z/4 .
$$
In the same way $(\mathbb Z/12)_{(3)}\cong\mathbb Z/3$. Localising here made the ring *smaller*: it kept the part of $12=4\cdot3$ belonging to the chosen prime.

The example also shows why $u$ appears in the definition. The rule "$at=bs$" without $u$ would give $0/1=0/3$ and $0/3=4/1$ (as $0\cdot1=4\cdot3$), but not $0/1=4/1$, so it would not be transitive.

## From local to global

Localisation is useful because information can be put back together.

**Proposition.** If the image of $a\in A$ is zero in $A_{\mathfrak m}$ for every maximal ideal $\mathfrak m$, then $a=0$.

*Proof.* The set $I=\{r\in A: ra=0\}$ is an ideal. For each maximal $\mathfrak m$, $a/1=0$ in $A_{\mathfrak m}$ gives some $u\notin\mathfrak m$ with $ua=0$, so $I\not\subseteq\mathfrak m$. Every proper ideal is contained in a maximal one (in general this uses Zorn's lemma), so $I=A$. Then $1\in I$ and $a=0$. $\blacksquare$

For $\mathbb Z/12$ this says that a class vanishing in both $\mathbb Z/4$ and $\mathbb Z/3$ is zero. A single prime would not be enough, since $4$ already vanishes at $(2)$. Many proofs follow this pattern: a statement about $A$ is reduced to the same statement about each local ring, where every element outside the maximal ideal can be divided by.

## Common mistakes and where it leads

- **Assuming that $A$ sits inside $S^{-1}A$.** This fails when $S$ contains zero divisors, as above. If $0\in S$, the localisation is the zero ring.
- **Confusing $\mathbb Z_{(5)}$ with $\mathbb Z/5$ or with $\mathbb Z[1/5]$.** In the first, $5$ is a nonzero nonunit; in the second it is zero; in the third it is a unit.
- **Thinking a local ring has one prime ideal.** It has one *maximal* ideal; $\mathbb Z_{(5)}$ has the primes $(0)$ and $(5)$.

Localisation of a [Noetherian ring](noetherian-rings.md) is Noetherian: if $a/s$ lies in an ideal $J$ of $S^{-1}A$, so does $a/1$, hence generators of $\iota^{-1}(J)$ also generate $J$. Rational functions defined near a point form a local ring: for $\mathbb C[x]$ and the prime $(x-c)$ one obtains the quotients of [polynomials](polynomial-rings.md) whose denominator is not zero at $c$. This picture gives the construction its name and leads to *algebraic geometry*.
