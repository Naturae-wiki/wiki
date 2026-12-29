---
id: abstract-algebra/modules-and-categories/categories-and-functors
title: "Categories and functors"
summary: "Objects and arrows as a common language, with functors between categories and natural transformations between functors."
prerequisites: [abstract-algebra/groups/quotient-groups-and-homomorphisms, abstract-algebra/modules-and-categories/modules]
tags: [algebra, category-theory]
aliases: [Categorie e funtori, Trasformazioni naturali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/cats/categories.tex (categories, isomorphisms, posets, groups as categories) and tex/cats/functors.tex (functors, the centre as a non-functor, natural transformations)"
---

Groups come with homomorphisms, vector spaces with linear maps, topological spaces with continuous maps. In each case the maps can be composed, and "being the same" means having maps in both directions that undo each other. Category theory keeps just this much: objects, arrows, composition. The gain is that constructions leading from one kind of object to another can be described too, and that a statement proved about arrows holds in all these settings at once.

## Categories

A **category** $\mathcal C$ consists of

- a collection of **objects**;
- for each pair of objects $X,Y$ a set $\operatorname{Hom}(X,Y)$ of **arrows** (or morphisms) $f\colon X\to Y$;
- a **composition**, which assigns to $f\colon X\to Y$ and $g\colon Y\to Z$ an arrow $g\circ f\colon X\to Z$;
- for each object $X$ an **identity** arrow $\mathrm{id}_X\colon X\to X$;

such that $h\circ(g\circ f)=(h\circ g)\circ f$ whenever the composites exist, and $f\circ\mathrm{id}_X=f=\mathrm{id}_Y\circ f$ for every $f\colon X\to Y$. We say "collection" of objects because, for instance, there is no set of all sets.

Some categories have structured sets as objects and structure-preserving maps as arrows: $\mathbf{Set}$ (sets, functions), $\mathbf{Grp}$ (groups, [homomorphisms](../groups/quotient-groups-and-homomorphisms.md)), $\mathbf{CRing}$ (commutative rings), $\mathbf{Top}$ (topological spaces, continuous maps), and $R\text{-}\mathbf{Mod}$ ([modules](modules.md) over a commutative ring $R$).

Arrows need not be functions, however.

- **An ordered set.** Take the positive integers as objects, with one arrow $a\to b$ when $a$ divides $b$, and none otherwise. Composition exists because divisibility is transitive, and identities because $a\mid a$.
- **A group.** Take a single object $*$ and one arrow $*\to*$ for each element of a group $G$, with the product as composition. The category axioms are the associative law and the unit law.

## Isomorphisms

An arrow $f\colon X\to Y$ is an **isomorphism** if there is $g\colon Y\to X$ with $g\circ f=\mathrm{id}_X$ and $f\circ g=\mathrm{id}_Y$. Such a $g$ is unique: if $g'$ is another, then $g'=g'\circ(f\circ g)=(g'\circ f)\circ g=g$.

In $\mathbf{Grp}$ and $R\text{-}\mathbf{Mod}$ this agrees with "bijective homomorphism", since the inverse function is automatically a homomorphism. In $\mathbf{Top}$ it does not agree with "bijective arrow". The map $[0,1)\to S^1$, $t\mapsto(\cos2\pi t,\sin2\pi t)$, is continuous and bijective, but its inverse jumps at $(1,0)$. In the divisibility category two distinct integers are never isomorphic, because $a\mid b$ and $b\mid a$ force $a=b$ among positive integers. In the category of a group every arrow is an isomorphism; that is what inverses mean.

## Functors

A **functor** $F\colon\mathcal C\to\mathcal D$ assigns to each object $X$ of $\mathcal C$ an object $F(X)$ of $\mathcal D$, and to each arrow $f\colon X\to Y$ an arrow $F(f)\colon F(X)\to F(Y)$, so that

$$
F(\mathrm{id}_X)=\mathrm{id}_{F(X)},\qquad F(g\circ f)=F(g)\circ F(f).
$$

- **Forgetful.** $\mathbf{Grp}\to\mathbf{Set}$ sends a group to its underlying set and a homomorphism to itself as a function.
- **Free.** $\mathbf{Set}\to R\text{-}\mathbf{Mod}$ sends a set $S$ to the free module with basis $S$, and a function $S\to T$ to the linear map that extends it.
- **Matrices.** For fixed $n$, $GL_n\colon\mathbf{CRing}\to\mathbf{Grp}$ sends $R$ to the group of invertible $n\times n$ matrices over $R$, and $\varphi\colon R\to S$ to the map that applies $\varphi$ to each entry. Matrix products are made of sums and products of entries, so this is a homomorphism.
- **From a group.** A functor from the one-object category of $G$ to $\mathbf{Set}$ is a set $A=F(*)$ with a map $F(g)\colon A\to A$ for each $g$, such that $F(1)=\mathrm{id}$ and $F(gh)=F(g)F(h)$. This is an [action](../groups/group-actions.md) of $G$ on $A$.

Some constructions reverse arrows. A linear map $T\colon V\to W$ gives a map of [dual spaces](../../algebra/linear-algebra/dual-spaces.md) in the opposite direction, $T^*\colon W^*\to V^*$, $\psi\mapsto\psi\circ T$, and $(S\circ T)^*=T^*\circ S^*$. An assignment of this kind is a **contravariant functor**.

**Proposition.** If $f\colon X\to Y$ is an isomorphism in $\mathcal C$, then $F(f)$ is an isomorphism in $\mathcal D$.

*Proof.* Let $g$ be the inverse of $f$. Then $F(g)\circ F(f)=F(g\circ f)=F(\mathrm{id}_X)=\mathrm{id}_{F(X)}$, and $F(f)\circ F(g)=\mathrm{id}_{F(Y)}$ in the same way. $\blacksquare$

Read backwards, this is a tool: if $F(X)\not\cong F(Y)$, then $X\not\cong Y$. With the [fundamental group](../../topology/algebraic-topology/fundamental-group.md) as $F$ (on spaces with a base point), a topological question becomes an algebraic one. The converse fails: $\mathbb Z/4$ and $\mathbb Z/2\times\mathbb Z/2$ have isomorphic underlying sets, but are not isomorphic groups.

### The centre is not a functor

The centre $Z(G)$ is a group attached to each group $G$, yet no functor $F\colon\mathbf{Grp}\to\mathbf{Grp}$ has $F(G)=Z(G)$ for all $G$. Let $i\colon S_2\to S_3$ be the inclusion and $\sigma\colon S_3\to S_2$ the sign, with $S_2$ identified with $\{\pm1\}$. Then $\sigma\circ i=\mathrm{id}$, so $F(\sigma)\circ F(i)$ would be the identity of $Z(S_2)=S_2$, which has two elements. But it would pass through $Z(S_3)=\{1\}$, so it would be constant. This is a contradiction. Assigning objects to objects is not enough; arrows must follow.

## Natural transformations

Let $F,G\colon\mathcal C\to\mathcal D$ be functors. A **natural transformation** $\eta\colon F\to G$ is a family of arrows $\eta_X\colon F(X)\to G(X)$, one for each object $X$ of $\mathcal C$, such that for every arrow $f\colon X\to Y$

$$
G(f)\circ\eta_X=\eta_Y\circ F(f).
$$

If every $\eta_X$ is an isomorphism, $\eta$ is a **natural isomorphism**.

**Example: the determinant.** Let $R^\times$ be the group of units of $R$. Both $GL_2$ and $R\mapsto R^\times$ are functors $\mathbf{CRing}\to\mathbf{Grp}$, and $\det_R\colon GL_2(R)\to R^\times$ is a homomorphism. Naturality says that applying $\varphi$ to the entries and then taking the determinant gives $\varphi$ of the determinant. This holds because $ad-bc$ is built from ring operations.

With numbers, let $\varphi\colon\mathbb Z/12\to\mathbb Z/4$ be reduction modulo 4 and $A=\begin{pmatrix}1&2\\3&1\end{pmatrix}$. Over $\mathbb Z/12$, $\det A=1-6=-5=7$, a unit since $7\cdot7=49=1$. Reducing, $7$ becomes $3$. In the other order, the entries of $A$ are unchanged modulo 4, and $\det A=-5=3$ in $\mathbb Z/4$. The two paths agree.

![The naturality square of the determinant for reduction from $\mathbb Z/12$ to $\mathbb Z/4$. Both paths take the matrix with rows 1, 2 and 3, 1 to the unit 3.](../../../figures/abstract-algebra/modules-and-categories/determinant-naturality-square.svg)

**Example: the double dual.** For a real vector space $V$ define $\eta_V\colon V\to V^{**}$ by $\eta_V(v)(\varphi)=\varphi(v)$. For $T\colon V\to W$, $v\in V$ and $\psi\in W^*$,

$$
\bigl(T^{**}\eta_V(v)\bigr)(\psi)=\eta_V(v)(\psi\circ T)=\psi(Tv)=\eta_W(Tv)(\psi),
$$

so $\eta$ is natural. On finite-dimensional spaces it is a natural isomorphism: a vector $v\neq0$ is part of a basis, so some $\varphi$ has $\varphi(v)=1$; hence $\eta_V$ is injective, and $\dim V^{**}=\dim V$.

A finite-dimensional $V$ is also isomorphic to $V^*$, as the dimensions agree, but here choices are unavoidable. Suppose we had isomorphisms $\theta_V\colon V\to V^*$ compatible with all isomorphisms $T\colon V\to W$, meaning $T^*\circ\theta_W\circ T=\theta_V$. For $W=V\neq0$ and $T=2\,\mathrm{id}$ this gives $4\theta_V=\theta_V$, so $\theta_V=0$, which is impossible.

## Common mistakes

- **Describing a functor by its objects alone.** The action on arrows is where a construction can fail, as the centre shows.
- **Calling an isomorphism natural because it looks simple.** The word refers to a family of maps and a commuting square, to be checked for every arrow.
- **Expecting functors to preserve injectivity.** The inclusion $2\mathbb Z\to\mathbb Z$ becomes the zero map after a [tensor product](tensor-products-of-modules.md) with $\mathbb Z/2$. Isomorphisms are preserved; other properties need an argument.

## Where it leads

Describing an object by the arrows into or out of it leads to [universal properties and limits](universal-properties-and-limits.md). The functors $\operatorname{Hom}(X,-)$ are studied by the [Yoneda lemma](yoneda-lemma.md), and pairs of functors like "free" and "forgetful" are [adjoint](adjoint-functors.md).
