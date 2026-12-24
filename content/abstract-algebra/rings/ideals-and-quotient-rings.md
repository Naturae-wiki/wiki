---
id: abstract-algebra/rings/ideals-and-quotient-rings
title: "Ideals and quotient rings"
summary: "Subsets that absorb multiplication, the rings they define, and prime and maximal ideals."
prerequisites: [abstract-algebra/rings/rings, abstract-algebra/groups/quotient-groups-and-homomorphisms]
tags: [ring-theory, ideals, quotient-rings]
aliases: [Ideali e anelli quoziente, Ideali primi e massimali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapters 'Rings and ideals' and 'Flavors of rings' (H113/ring-intro.tex, ring-flavors.tex): ideals, quotient rings, prime and maximal ideals and their quotients."
---

Computing modulo $5$ means deciding that $5$ counts as zero. Once that is decided, every multiple of $5$ must count as zero too, and so must sums of such multiples. The same game can be played in any ring: pick some elements and declare them to be zero. The set of everything that is then forced to vanish is called an ideal, and the ring that remains is the quotient. Even better, a property of the ideal can be read from the quotient and vice versa. Ideals of one kind give rings in which cancellation works, and ideals of a stricter kind give fields.

Throughout, rings are commutative with $1$, as on the page about [rings](rings.md).

## Homomorphisms and ideals

A **ring homomorphism** $\varphi\colon R\to S$ is a map with $\varphi(a+b)=\varphi(a)+\varphi(b)$, $\varphi(ab)=\varphi(a)\varphi(b)$ and $\varphi(1)=1$. Its **kernel** is $\ker\varphi=\{a\in R:\varphi(a)=0\}$. The kernel is closed under addition, and if $a\in\ker\varphi$ and $r\in R$ is arbitrary, then $\varphi(ra)=\varphi(r)\cdot0=0$, so $ra\in\ker\varphi$. This suggests the definition.

An **ideal** of $R$ is a nonempty subset $I\subseteq R$ such that

- if $a,b\in I$, then $a+b\in I$;
- if $a\in I$ and $r\in R$, then $ra\in I$.

Taking $r=-1$ and $r=0$ shows that $I$ is a subgroup of $(R,+)$. The second condition is stronger than closure under multiplication, since $r$ is any element of $R$.

Given $x_1,\dots,x_k\in R$, the set $(x_1,\dots,x_k)=\{r_1x_1+\dots+r_kx_k:r_i\in R\}$ is an ideal, the smallest containing the $x_i$. An ideal $(x)$ with one generator is **principal**.

If an ideal contains a unit $u$, it contains $u^{-1}u=1$, hence every $r=r\cdot1$, and it is all of $R$. So a field has just two ideals, $(0)$ and itself.

**Every ideal of $\mathbb Z$ is principal.** Let $I\neq(0)$, and let $n$ be the least positive element of $I$; there is one, because $I$ contains $-a$ with $a$. For $a\in I$ divide: $a=qn+r$ with $0\le r<n$. Then $r=a-qn\in I$, and since $n$ is least, $r=0$. So $I=(n)$. For example $(12,18)=(6)$, because $6=18-12$ and both numbers are multiples of $6$.

## The quotient ring

Let $I$ be an ideal of $R$. Since $I$ is a subgroup of an abelian group, the [quotient group](../groups/quotient-groups-and-homomorphisms.md) $R/I$ exists; its elements are the cosets $a+I$, and $a+I=b+I$ means $a-b\in I$.

**Theorem.** The rule $(a+I)(b+I)=ab+I$ is well defined and makes $R/I$ a commutative ring. The projection $\pi\colon R\to R/I$, $\pi(a)=a+I$, is a surjective homomorphism with kernel $I$.

*Proof.* Let $a+I=a'+I$ and $b+I=b'+I$, so $a'=a+s$ and $b'=b+t$ with $s,t\in I$. Then

$$
a'b'-ab=at+sb+st ,
$$

and each of the three terms is in $I$ because $I$ absorbs multiplication. So $a'b'+I=ab+I$. Associativity, commutativity and distributivity pass from $R$ to the cosets, for instance $(a+I)\bigl((b+I)+(c+I)\bigr)=a(b+c)+I=(ab+I)+(ac+I)$, and the identity is $1+I$. The map $\pi$ respects the operations by definition, and $\pi(a)=0$ means $a\in I$. $\blacksquare$

So ideals are exactly the kernels of ring homomorphisms.

**First isomorphism theorem.** If $\varphi\colon R\to S$ is a homomorphism, then $a+\ker\varphi\mapsto\varphi(a)$ is an isomorphism from $R/\ker\varphi$ to the image of $\varphi$. Indeed $\varphi(a)=\varphi(b)$ holds if and only if $a-b\in\ker\varphi$, so the map is well defined and injective; it respects sums, products and $1$ because $\varphi$ does.

## Worked example: a quotient of the Gaussian integers

Take $R=\mathbb Z[i]$ and $I=(2+i)$. In the quotient, $2+i=0$, so $i$ should behave like $-2$, which is $3$ modulo $5$. Accordingly, define

$$
\varphi\colon\mathbb Z[i]\to\mathbb Z/5,\qquad \varphi(a+bi)=a+3b \bmod 5 .
$$

It respects sums and $1$. For products, $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$ goes to $ac-bd+3(ad+bc)$, while $(a+3b)(c+3d)=ac+9bd+3(ad+bc)$; these agree modulo $5$ because $9\equiv-1$. The map is surjective, since $\varphi(a)=a$ for integers $a$.

*The kernel is $I$.* First, $\varphi(2+i)=5\equiv0$, so $I\subseteq\ker\varphi$. Conversely, let $a+3b=5k$. Then

$$
a+bi=b(2+i)+(a-2b),\qquad a-2b=5k-5b=5(k-b),
$$

and $5=(2+i)(2-i)\in I$. Both terms are in $I$. Hence $\mathbb Z[i]/(2+i)\cong\mathbb Z/5$, a field with five elements.

A numerical check: $(1+i)(2+3i)=-1+5i$. The factors go to $4$ and $11\equiv1$, with product $4$; and $-1+15=14\equiv4$.

![The Gaussian integers near 0. Red points form the ideal $(2+i)$; each point carries its class in $\mathbb Z/5$. The shaded square, of area 5, repeats across the plane, one square for each element of the ideal.](../../../figures/abstract-algebra/rings/gaussian-ideal-lattice.svg)

## Prime and maximal ideals

An ideal $P\ne R$ is **prime** if $ab\in P$ implies $a\in P$ or $b\in P$. An ideal $M\neq R$ is **maximal** if no ideal lies strictly between $M$ and $R$.

**Theorem.** Let $I$ be an ideal of $R$.

1. $I$ is prime if and only if $R/I$ is an integral domain.
2. $I$ is maximal if and only if $R/I$ is a field.

*Proof.* In both cases $I\ne R$ corresponds to $1\neq0$ in $R/I$.

(1) The product $(a+I)(b+I)$ is zero exactly when $ab\in I$, and a coset $a+I$ is zero exactly when $a\in I$. So "a product is zero only if a factor is" translates into "$ab\in I$ only if $a\in I$ or $b\in I$".

(2) Let $I$ be maximal and $a\notin I$. The set $\{ra+s:r\in R,s\in I\}$ is an ideal containing $I$ and also $a$, so it is $R$. Thus $1=ra+s$ for some $r\in R$, $s\in I$, and $(r+I)(a+I)=1+I$: every nonzero coset is a unit. Conversely, let $R/I$ be a field and let $J$ be an ideal with $I\subsetneq J$. Take $a\in J$ with $a\notin I$. There is $r$ with $ra+I=1+I$, so $1-ra\in I\subseteq J$, and $1=(1-ra)+ra\in J$. Hence $J=R$. $\blacksquare$

Since fields are integral domains, every maximal ideal is prime. The converse is false, as a table for $\mathbb Z[x]$ shows.

| Ideal | Quotient | Type |
| --- | --- | --- |
| $(x)$ | $\mathbb Z$ | prime, not maximal |
| $(x,5)$ | $\mathbb Z/5$ | maximal |
| $(x,6)$ | $\mathbb Z/6$ | not prime |

The first row comes from the homomorphism $p\mapsto p(0)$, whose kernel is the set of multiples of $x$; the other two from $p\mapsto p(0)$ reduced modulo $5$ or $6$. The ideal $(x,6)$ fails to be prime because $2\cdot3$ belongs to it while neither $2$ nor $3$ does, which matches the zero divisors $2$ and $3$ of the quotient. In $\mathbb Z$ itself, $(n)$ with $n\geq 1$ is maximal exactly when $n$ is prime, and $(0)$ is prime but not maximal. The theorem builds fields: $\mathbb R[x]/(x^2+1)\cong\mathbb C$ through $p\mapsto p(i)$, a method developed under [polynomial rings](polynomial-rings.md).

## Common mistakes

- **Taking a subring for an ideal.** $\mathbb Z$ is closed under both operations inside $\mathbb Q$, but $\frac12\cdot1\notin\mathbb Z$, so it is not an ideal. The product rule on cosets then fails: $0$ and $1$ lie in the same coset of $\mathbb Z$, yet multiplied by $\frac12$ they give $0$ and $\frac12$, which do not.
- **Assuming that a prime number generates a prime ideal in a larger ring.** In $\mathbb Z[i]$ we have $(2+i)(2-i)=5\in(5)$ with neither factor in $(5)$, so $(5)$ is not prime there.
- **Expecting one generator to suffice.** In $\mathbb Z[x]$ the ideal $(2,x)$ is not principal. A generator would divide $2$, so it would be a constant $\pm1$ or $\pm2$; $\pm2$ does not divide $x$, and $\pm1$ is not in the ideal, whose elements have even constant term.

## Where it leads

Rings in which each ideal has finitely many generators are the [Noetherian rings](noetherian-rings.md). Quotients by maximal ideals generated by a polynomial produce [field extensions](../fields-and-galois-theory/field-extensions.md). Prime ideals become the points of a space in *algebraic geometry*.
