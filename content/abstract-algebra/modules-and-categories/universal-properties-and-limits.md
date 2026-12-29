---
id: abstract-algebra/modules-and-categories/universal-properties-and-limits
title: "Universal properties and limits"
summary: "Defining products, kernels and gluings by the maps they admit rather than by their elements."
prerequisites: [abstract-algebra/modules-and-categories/categories-and-functors]
tags: [categories, limits, universal-properties]
aliases: [Proprietà universale, Limite di un diagramma, Prodotto fibrato]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/cats/categories.tex (terminal objects, products, uniqueness) and tex/cats/limits.tex (equalisers, kernels, general limits as universal cones)."
---

To give a function into a product of two sets is to give two functions, one into each factor. This sentence does not mention ordered pairs, yet it determines the product up to a unique renaming. A universal property is a description of this kind: it says which maps an object receives (or sends out) and leaves open what the object is made of. The same sentence then makes sense for groups, rings, spaces or numbers, and one proof covers all of them.

We use the language of [categories and functors](categories-and-functors.md).

## Products

Let $X$ and $Y$ be objects of a category $\mathcal C$. A **product** of $X$ and $Y$ is an object $P$ with arrows $p\colon P\to X$ and $q\colon P\to Y$ such that, for every object $A$ and every pair of arrows $a\colon A\to X$, $b\colon A\to Y$, there is exactly one arrow $h\colon A\to P$ with
$$
p\circ h=a,\qquad q\circ h=b .
$$

For sets, groups, rings and modules the usual product with its two projections has this property: the only possible choice is $h(t)=(a(t),b(t))$, and it is a homomorphism when $a$ and $b$ are. For topological spaces the [product topology](../../topology/general-topology/subspaces-products-and-quotients.md) is the one that makes the statement true.

Other categories give less expected answers. Take the positive integers, with one arrow $m\to n$ when $m$ divides $n$. A product of $12$ and $18$ is a number $P$ dividing both, such that every common divisor of $12$ and $18$ divides $P$. So $P=6$, the greatest common divisor.

A product need not exist. In the category of fields, a product of $\mathbb F_2$ and $\mathbb F_3$ would be a field with homomorphisms to both. In it $1+1=0$ and $1+1+1=0$ would both hold, because field homomorphisms are injective. Then $1=0$, which is impossible in a field.

## Limits of diagrams

Products ask for maps to several objects. Often we also want these maps to be compatible with some given arrows.

Let $J$ be a small category, meaning that its arrows form a set. A **diagram** of shape $J$ in $\mathcal C$ is a functor $D\colon J\to\mathcal C$; write $D_j$ for its objects. A **cone** over $D$ with vertex $A$ is a family of arrows $a_j\colon A\to D_j$, one for each object $j$, with
$$
D(u)\circ a_i=a_j\qquad\text{for every arrow }u\colon i\to j\text{ of }J .
$$
A **limit** of $D$ is a cone $(L,\lambda_j)$ such that every cone $(A,a_j)$ has exactly one arrow $h\colon A\to L$ with $\lambda_j\circ h=a_j$ for all $j$.

**Theorem (uniqueness).** If $(L,\lambda_j)$ and $(L',\lambda'_j)$ are both limits of $D$, there is exactly one isomorphism $h\colon L\to L'$ with $\lambda'_j\circ h=\lambda_j$ for all $j$.

*Proof.* Since $L'$ is a limit and $(L,\lambda_j)$ is a cone, there is exactly one arrow $h$ with $\lambda'_j h=\lambda_j$. Exchanging the roles gives $k\colon L'\to L$ with $\lambda_jk=\lambda'_j$. Then $\lambda_j(kh)=\lambda'_jh=\lambda_j$ for every $j$. The identity of $L$ also satisfies $\lambda_j\circ\mathrm{id}_L=\lambda_j$. The limit property of $L$, applied to its own cone, allows one such arrow, so $kh=\mathrm{id}_L$. In the same way $hk=\mathrm{id}_{L'}$. $\blacksquare$

The common shapes have their own names.

- **Product:** $J$ has objects and no arrows other than identities. If $J$ is empty, a limit is a **terminal object**, one that receives exactly one arrow from each object.
- **Equaliser** of $f,g\colon X\to Y$: the universal arrow $e\colon E\to X$ with $fe=ge$. For sets, $E=\{x:f(x)=g(x)\}$. For groups or [modules](modules.md), the equaliser of $f$ and the trivial map is the **kernel** of $f$ with its inclusion.
- **Pullback** of $f\colon X\to Z$ and $g\colon Y\to Z$: the universal object with maps to $X$ and $Y$ that agree in $Z$. For sets it is $X\times_ZY=\{(x,y):f(x)=g(y)\}$.

Pullbacks describe gluing. Let $U$ and $V$ be open sets of a space, and write $C(W)$ for the continuous real functions on $W$. A pair $f\in C(U)$, $g\in C(V)$ with the same restriction to $U\cap V$ comes from exactly one function on $U\cup V$, and that function is continuous because continuity can be checked near each point. Hence $C(U\cup V)$ is the pullback of the two restriction maps to $C(U\cap V)$.

## Building every limit from two kinds

**Theorem.** If $\mathcal C$ has equalisers and products of all families indexed by sets, then every diagram $D\colon J\to\mathcal C$ with $J$ small has a limit.

*Proof.* Form two products: $P=\prod_jD_j$ over the objects of $J$, with projections $\pi_j$, and $Q=\prod_{u}D_{t(u)}$ over the arrows $u\colon s(u)\to t(u)$ of $J$. By the property of $Q$, there are arrows $\sigma,\tau\colon P\to Q$ whose components at $u$ are
$$
\sigma_u=\pi_{t(u)},\qquad \tau_u=D(u)\circ\pi_{s(u)} .
$$
Let $e\colon L\to P$ be the equaliser of $\sigma$ and $\tau$, and put $\lambda_j=\pi_j e$. The equality $\sigma e=\tau e$ says, component by component, that $\lambda_{t(u)}=D(u)\lambda_{s(u)}$. So $(L,\lambda_j)$ is a cone.

Now let $(A,a_j)$ be any cone. There is exactly one $a\colon A\to P$ with $\pi_ja=a_j$. The cone condition $a_{t(u)}=D(u)a_{s(u)}$ says exactly that $\sigma a=\tau a$. So there is exactly one $h\colon A\to L$ with $eh=a$, and this equation is equivalent to $\lambda_jh=a_j$ for all $j$. $\blacksquare$

In the category of sets the proof gives a formula: the limit is the set of families $(x_j)$ with $x_j\in D_j$ and $D(u)(x_i)=x_j$ for each arrow $u\colon i\to j$. The same subset works for groups, rings and modules, since the conditions are preserved by the operations.

## Worked example: a pullback of cyclic groups

Let $f\colon\mathbb Z/4\to\mathbb Z/2$ and $g\colon\mathbb Z/6\to\mathbb Z/2$ be reduction modulo $2$. Their pullback is
$$
P=\{(a,b)\in\mathbb Z/4\times\mathbb Z/6:\ a\equiv b\pmod 2\}.
$$
There are $4$ choices of $a$ and then $3$ of $b$, so $P$ has $12$ elements.

The reductions $\mathbb Z/12\to\mathbb Z/4$ and $\mathbb Z/12\to\mathbb Z/6$ agree modulo $2$, so the universal property gives a homomorphism $h\colon\mathbb Z/12\to P$, namely $n\mapsto(n\bmod4,\ n\bmod6)$. If $h(n)=0$, then $n$ is divisible by $4$ and by $6$, hence by $12$. So $h$ is injective, and as both sides have $12$ elements it is an isomorphism.

![The pullback of the example inside the product with 24 elements. Each filled square carries the class n modulo 12 that maps to it; the empty squares have a and b of different parity](../../../figures/abstract-algebra/modules-and-categories/pullback-of-cyclic-groups.svg)

As a check, take $(3,5)$, a pair of odd classes. The number $11$ leaves remainder $3$ on division by $4$ and $5$ on division by $6$, as required. The pair $(1,2)$ has mixed parity, and no integer solves $n\equiv1\pmod4$, $n\equiv2\pmod6$.

## Colimits

Reversing every arrow gives the dual notions. A **colimit** of $D$ is a limit of the same diagram read in the opposite category: arrows $D_j\to L$, compatible with the diagram, through which every other compatible family factors in exactly one way. The uniqueness theorem holds without a new proof.

Coproducts, cokernels and pushouts are colimits. For sets, groups, rings and modules, limits are all built on the same underlying set, but colimits often look different from one of these categories to the next. The coproduct of two sets is their disjoint union. The coproduct of two abelian groups, among abelian groups, is $A\oplus B$. Among all groups, the coproduct of $\mathbb Z$ and $\mathbb Z$ is the [free group](../groups/free-groups-and-presentations.md) on two generators, which is not abelian. For commutative rings it is the [tensor product](tensor-products-of-modules.md) over $\mathbb Z$.

## Common mistakes and where it leads

- **Forgetting the arrows.** A limit is an object *with* its maps $\lambda_j$. The set $\mathbb N$ is a product of $\mathbb N$ and $\mathbb N$ for a suitable pair of maps, but not with two identity maps: no $h$ would then give two different functions $a$ and $b$.
- **Dropping "exactly one".** If existence of $h$ is kept and uniqueness is not required, a set larger than $X\times Y$ that maps onto it also qualifies, and the uniqueness theorem fails.
- **Taking a universal property as a proof of existence.** It identifies the object if there is one. A construction is still needed, as the example of fields shows.

The quotient of a ring by an [ideal](../rings/ideals-and-quotient-rings.md) and the [localisation of a ring](../rings/localisation-of-rings.md) are also characterised by maps out of them. The [Yoneda lemma](yoneda-lemma.md) explains why the maps are enough, and [adjoint functors](adjoint-functors.md) treat whole families of universal properties at once.
