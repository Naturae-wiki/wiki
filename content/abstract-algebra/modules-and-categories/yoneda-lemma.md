---
id: abstract-algebra/modules-and-categories/yoneda-lemma
title: "Yoneda lemma"
summary: "An object is determined by the arrows into it, stated and proved."
prerequisites: [abstract-algebra/modules-and-categories/categories-and-functors]
tags: [categories, functors, representable-functors]
aliases: [Lemma di Yoneda, Immersione di Yoneda, Funtore rappresentabile]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/cats/functors.tex, section on the Yoneda lemma: statement, full faithfulness, isomorphic objects, representing the forgetful functor of groups."
---

Suppose an object is hidden from us, but we may send probes into it: for every other object we learn the set of arrows from it to the hidden one, and how these sets change when the probe changes. The Yoneda lemma says that this information determines the object up to isomorphism. The reason is short. Among the probes is the object itself, and its identity arrow already contains everything.

## Representable functors

Let $\mathcal C$ be a locally small [category](categories-and-functors.md), meaning that the arrows $X\to Y$ form a set $\mathrm{Hom}(X,Y)$ for all objects $X,Y$. Fix an object $A$. Define a functor $H_A\colon\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ by
$$
H_A(X)=\mathrm{Hom}(X,A),\qquad H_A(f)(g)=g\circ f\quad\text{for }f\colon X'\to X,\ g\colon X\to A .
$$
It is contravariant: an arrow $X'\to X$ turns arrows out of $X$ into arrows out of $X'$.

Let $F\colon\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ be any functor. A **natural transformation** $\alpha\colon H_A\to F$ is a family of functions $\alpha_X\colon H_A(X)\to F(X)$, one for each object, such that for every $f\colon X'\to X$ and every $g\colon X\to A$
$$
\alpha_{X'}(g\circ f)=F(f)\big(\alpha_X(g)\big).
$$
Write $\mathrm{Nat}(H_A,F)$ for the collection of these. The functor $F$ is **representable** if it is naturally isomorphic to some $H_A$.

## Statement and proof

**Theorem (Yoneda lemma).** Let $\mathcal C$ be locally small, $A$ an object of $\mathcal C$ and $F\colon\mathcal C^{\mathrm{op}}\to\mathbf{Set}$ a functor. The map
$$
\Theta\colon\mathrm{Nat}(H_A,F)\to F(A),\qquad \Theta(\alpha)=\alpha_A(\mathrm{id}_A)
$$
is a bijection. Its inverse sends $x\in F(A)$ to the transformation $\alpha^x$ with $\alpha^x_X(g)=F(g)(x)$ for $g\colon X\to A$. The bijection is natural in $A$ and in $F$.

*Proof.* **The family $\alpha^x$ is natural.** For $f\colon X'\to X$ and $g\colon X\to A$, contravariance gives $F(g\circ f)=F(f)\circ F(g)$. Hence
$$
\alpha^x_{X'}(g\circ f)=F(g\circ f)(x)=F(f)\big(F(g)(x)\big)=F(f)\big(\alpha^x_X(g)\big).
$$

**From $x$ and back.** We have $\Theta(\alpha^x)=F(\mathrm{id}_A)(x)=x$, because a functor preserves identities.

**From $\alpha$ and back.** Let $\alpha$ be natural and put $x=\alpha_A(\mathrm{id}_A)$. Take any $g\colon X\to A$ and use the naturality condition with $g$ as the arrow between probes and $\mathrm{id}_A$ as the element:
$$
\alpha_X(g)=\alpha_X(\mathrm{id}_A\circ g)=F(g)\big(\alpha_A(\mathrm{id}_A)\big)=F(g)(x)=\alpha^x_X(g).
$$
So $\alpha=\alpha^x$, and $\Theta$ is a bijection.

**Naturality in $F$.** If $\varphi\colon F\to G$ is natural, then $\Theta(\varphi\circ\alpha)=\varphi_A(\alpha_A(\mathrm{id}_A))=\varphi_A(\Theta(\alpha))$.

**Naturality in $A$.** An arrow $u\colon A'\to A$ gives $H_u\colon H_{A'}\to H_A$, $g\mapsto u\circ g$. Then
$$
\Theta(\alpha\circ H_u)=\alpha_{A'}(u\circ\mathrm{id}_{A'})=\alpha_{A'}(u)=F(u)\big(\Theta(\alpha)\big),
$$
where the last step is the formula just proved. $\blacksquare$

In particular $\mathrm{Nat}(H_A,F)$ is a set, which was not clear from its definition when $\mathcal C$ has a proper class of objects.

## An object is determined by the arrows into it

**Corollary.** For objects $A,B$, every natural transformation $H_A\to H_B$ has the form $H_u\colon g\mapsto u\circ g$ for exactly one arrow $u\colon A\to B$. If $H_A$ and $H_B$ are naturally isomorphic, then $A$ and $B$ are isomorphic.

*Proof.* Apply the lemma with $F=H_B$. Elements of $F(A)$ are arrows $u\colon A\to B$, and $\alpha^u_X(g)=H_B(g)(u)=u\circ g$. This is the first claim.

Now let $\varphi\colon H_A\to H_B$ be a natural isomorphism with inverse $\psi$. Write $\varphi=H_u$ and $\psi=H_v$. Then $H_{v\circ u}=H_v\circ H_u$ is the identity of $H_A$, which is also $H_{\mathrm{id}_A}$. By uniqueness $v\circ u=\mathrm{id}_A$, and in the same way $u\circ v=\mathrm{id}_B$. $\blacksquare$

The assignment $A\mapsto H_A$ is therefore a copy of $\mathcal C$ inside the category of functors $\mathcal C^{\mathrm{op}}\to\mathbf{Set}$. It is called the **Yoneda embedding**.

Naturality cannot be dropped. In the category whose two objects are the groups $\mathbb Z$ and $\mathbb Z^2$, with all homomorphisms, each of the four sets of arrows is countably infinite. So $\mathrm{Hom}(X,\mathbb Z)$ and $\mathrm{Hom}(X,\mathbb Z^2)$ are in bijection for each $X$, but $\mathbb Z$ and $\mathbb Z^2$ are not isomorphic. The bijections cannot be chosen compatibly.

Applying everything to the opposite category gives the covariant form: for $F\colon\mathcal C\to\mathbf{Set}$, natural transformations $\mathrm{Hom}(A,-)\to F$ correspond to elements of $F(A)$.

## Worked example: a group as a category

Let $G$ be a group, regarded as a category with one object $\bullet$ whose arrows are the elements of $G$. A functor $F\colon G^{\mathrm{op}}\to\mathbf{Set}$ is a set with a right [action](../groups/group-actions.md) of $G$, and natural transformations are the equivariant functions. The functor $H_\bullet$ is $G$ itself, with $g$ acting by $h\mapsto hg$. The lemma says that an equivariant function $G\to F$ is fixed by the image of the identity, which can be any element.

Take $G=\mathbb Z/4$, written additively, acting on $F=\{p,q,r\}$ so that the generator $1$ exchanges $p$ and $q$ and fixes $r$. There are $3^4=81$ functions $G\to F$. The equivariant ones are $3$, one for each element of $F$:
$$
(0,1,2,3)\mapsto(p,q,p,q),\qquad (q,p,q,p),\qquad (r,r,r,r).
$$

![The equivariant map determined by sending 0 to p. The generator moves each point along the grey arrows, and fixes r, so the images of 1, 2 and 3 are forced](../../../figures/abstract-algebra/modules-and-categories/equivariant-map-from-identity.svg)

Taking $F=H_\bullet$ for a general $G$, the equivariant functions $G\to G$ are the left multiplications $h\mapsto ah$, one for each $a\in G$. They are bijections, and composing them multiplies the elements $a$. So $G$ is isomorphic to a group of permutations of the set $G$. This is Cayley's theorem, and the Yoneda embedding extends it from groups to categories.

## Natural operations are elements

The covariant form classifies operations that exist in all examples at once. Let $R^\times$ be the set of units of a commutative ring $R$. Which functions $R^\times\to R^\times$ can be defined for all commutative rings, compatibly with every ring homomorphism?

A homomorphism $\mathbb Z[t,t^{-1}]\to R$ is determined by the image of $t$, which can be any unit. So $R\mapsto R^\times$ is represented by $A=\mathbb Z[t,t^{-1}]$, and the operations correspond to the units of $A$. If $fg=1$ in $A$, compare the terms of highest and of lowest degree. Since $\mathbb Z$ has no zero divisors, the highest degrees of $f$ and $g$ add to $0$, and so do the lowest ones. This forces each of $f$ and $g$ to have a single term, with coefficient $\pm1$. The units are $\pm t^n$ with $n\in\mathbb Z$, so the natural operations are
$$
u\mapsto u^n\quad\text{and}\quad u\mapsto-u^n .
$$
A rule such as "send $1$ to $1$ and every other unit to $-1$" is defined for each ring, but it is not compatible with homomorphisms. The unit $5$ of $\mathbb Z[1/5]$ would go to $-1$. Its image in $\mathbb Z/4$ is $1$, which goes to $1$, and $-1\neq1$ in $\mathbb Z/4$.

## Common mistakes and where it leads

- **Reading the lemma as a statement about objects only.** The corollary compares objects; the lemma concerns any functor $F$, representable or not, as in the example with three elements.
- **Mixing the variances.** Arrows *into* $A$ give a contravariant functor. For covariant $F$ one must use arrows *out of* $A$.
- **Comparing the sets $\mathrm{Hom}(X,A)$ one at a time.** Bijections must be compatible with all arrows between the probes.

A representable functor comes with a distinguished element, the image of the identity. This is what a [universal property](universal-properties-and-limits.md) provides: a product of $X$ and $Y$ represents the functor $A\mapsto\mathrm{Hom}(A,X)\times\mathrm{Hom}(A,Y)$, and its distinguished element is the pair of projections. The corollary then gives uniqueness up to isomorphism. The same argument shows that [adjoint functors](adjoint-functors.md) are unique, and in geometry a [scheme](../../geometry/algebraic-geometry/schemes.md) is often described by the maps into it.
