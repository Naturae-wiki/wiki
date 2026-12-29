---
id: abstract-algebra/modules-and-categories/adjoint-functors
title: "Adjoint functors"
summary: "Pairs of functors such as free and forgetful, with units, counits and the preservation of limits."
prerequisites: [abstract-algebra/modules-and-categories/universal-properties-and-limits, abstract-algebra/modules-and-categories/yoneda-lemma]
tags: [categories, functors, adjunctions]
aliases: [Funtori aggiunti, Aggiunzione, Unità e counità]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Adjoint functors"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Adjoint_functors"
    license: "CC-BY-SA-4.0"
    note: "Hom-set and unit-counit definitions and their equivalence, triangle identities, free groups, uniqueness, preservation of limits, tensor-hom. Compared in words; formulas derived here."
---

A linear map out of a vector space can be prescribed freely on a basis: choose any function from the basis to the target, and it extends in one way. So linear maps out of a "free" space are the same as plain functions out of a set. Two functors are at work, one that builds the free space and one that forgets the linear structure. They are not inverse to each other, but each answers questions about the other. This relation is called an adjunction, and it appears in many places where one construction is the most economical solution to a problem posed by another.

## Definition

Let $\mathcal C$ and $\mathcal D$ be locally small [categories](categories-and-functors.md), with functors $F\colon\mathcal C\to\mathcal D$ and $G\colon\mathcal D\to\mathcal C$. We say that $F$ is **left adjoint** to $G$, and $G$ **right adjoint** to $F$, written $F\dashv G$, if there are bijections
$$
\Phi_{X,Y}\colon\mathrm{Hom}_{\mathcal D}(FX,Y)\to\mathrm{Hom}_{\mathcal C}(X,GY)
$$
for all $X$ in $\mathcal C$ and $Y$ in $\mathcal D$, natural in both variables. Naturality means that for $f\colon X'\to X$, $h\colon FX\to Y$ and $k\colon Y\to Y'$
$$
\Phi(k\circ h\circ Ff)=Gk\circ\Phi(h)\circ f .\qquad(1)
$$

In the opening example, $\mathcal C$ is the category of sets, $\mathcal D$ that of [vector spaces](../../algebra/linear-algebra/vector-spaces.md) over a field $k$, $FX$ is the space with basis $X$, and $GV$ is the set of vectors of $V$. The bijection restricts a linear map to the basis. A numerical check: over $\mathbb F_2$, with $X$ of $3$ elements and $V$ of dimension $2$, there are $2^{2\cdot3}=64$ matrices and $4^3=64$ functions.

Other pairs have the same form. The [free group](../groups/free-groups-and-presentations.md) on a set is left adjoint to forgetting the group structure. For a fixed set $S$, the functor $X\mapsto X\times S$ is left adjoint to $Y\mapsto Y^S$, because a function of two variables is a function whose values are functions. The analogue for modules over a commutative ring makes $-\otimes M$ left adjoint to $\mathrm{Hom}(M,-)$; see [tensor products](tensor-products-of-modules.md).

## Unit and counit

Put identities into the bijection. The **unit** and the **counit** are
$$
\eta_X=\Phi(\mathrm{id}_{FX})\colon X\to GFX,\qquad \varepsilon_Y=\Phi^{-1}(\mathrm{id}_{GY})\colon FGY\to Y .
$$
For vector spaces, $\eta_X$ includes the basis into the set of vectors, and $\varepsilon_V$ takes a formal combination of vectors of $V$ and computes it.

**Theorem.** If $F\dashv G$, then $\eta$ and $\varepsilon$ are natural, and
$$
\varepsilon_{FX}\circ F\eta_X=\mathrm{id}_{FX},\qquad G\varepsilon_Y\circ\eta_{GY}=\mathrm{id}_{GY}.\qquad(2)
$$
Conversely, natural transformations $\eta\colon\mathrm{id}\to GF$ and $\varepsilon\colon FG\to\mathrm{id}$ that satisfy (2) define an adjunction $F\dashv G$ by $\Phi(h)=Gh\circ\eta_X$.

*Proof.* Suppose $F\dashv G$. By (1), for $h\colon FX\to Y$ and $g\colon X\to GY$,
$$
\Phi(h)=\Phi(h\circ\mathrm{id}_{FX})=Gh\circ\eta_X,\qquad \Phi(\varepsilon_Y\circ Fg)=\Phi(\varepsilon_Y)\circ g=g,
$$
so $\Phi^{-1}(g)=\varepsilon_Y\circ Fg$. For $f\colon X'\to X$, compute $\Phi(Ff)$ in two ways: the formula gives $GFf\circ\eta_{X'}$, and (1) with $h=\mathrm{id}_{FX}$ gives $\eta_X\circ f$. So $\eta$ is natural. For $k\colon Y\to Y'$, (1) gives $\Phi(k\circ\varepsilon_Y)=Gk$, and the formula for the inverse gives $\Phi^{-1}(Gk)=\varepsilon_{Y'}\circ FGk$. So $k\circ\varepsilon_Y=\varepsilon_{Y'}\circ FGk$, and $\varepsilon$ is natural. Finally
$$
\mathrm{id}_{FX}=\Phi^{-1}(\eta_X)=\varepsilon_{FX}\circ F\eta_X,\qquad \mathrm{id}_{GY}=\Phi(\varepsilon_Y)=G\varepsilon_Y\circ\eta_{GY}.
$$

Conversely, let $\Phi(h)=Gh\circ\eta_X$ and $\Psi(g)=\varepsilon_Y\circ Fg$. Naturality of $\varepsilon$, then (2), gives
$$
\Psi(\Phi(h))=\varepsilon_Y\circ FGh\circ F\eta_X=h\circ\varepsilon_{FX}\circ F\eta_X=h .
$$
Naturality of $\eta$, then (2), gives
$$
\Phi(\Psi(g))=G\varepsilon_Y\circ GFg\circ\eta_X=G\varepsilon_Y\circ\eta_{GY}\circ g=g .
$$
So $\Phi$ is a bijection. It satisfies (1), since $G(k\circ h\circ Ff)\circ\eta_{X'}=Gk\circ Gh\circ GFf\circ\eta_{X'}=Gk\circ Gh\circ\eta_X\circ f$. $\blacksquare$

The equations (2) are called the **triangle identities**. An adjoint is also unique: if $G$ and $G'$ are both right adjoint to $F$, then $\mathrm{Hom}(X,GY)$ and $\mathrm{Hom}(X,G'Y)$ are both in natural bijection with $\mathrm{Hom}(FX,Y)$, and the [Yoneda lemma](yoneda-lemma.md) gives $GY\cong G'Y$.

## Right adjoints preserve limits

**Theorem.** Let $F\dashv G$, and let $(L,\lambda_j)$ be a [limit](universal-properties-and-limits.md) of a diagram $D\colon J\to\mathcal D$. Then $(GL,G\lambda_j)$ is a limit of $G\circ D$. Dually, left adjoints preserve colimits.

*Proof.* Applying $G$ to the equations $D(u)\lambda_i=\lambda_j$ shows that $(GL,G\lambda_j)$ is a cone. Let $a_j\colon X\to GD_j$ be any cone, and put $b_j=\Phi^{-1}(a_j)\colon FX\to D_j$. For $u\colon i\to j$, (1) gives $\Phi(D(u)b_i)=GD(u)\circ a_i=a_j$, so $D(u)b_i=b_j$, and the $b_j$ form a cone over $D$. Hence there is exactly one $b\colon FX\to L$ with $\lambda_jb=b_j$ for all $j$.

An arrow $a\colon X\to GL$ can be written as $\Phi(b')$ for exactly one $b'$, and $G\lambda_j\circ a=\Phi(\lambda_jb')$ by (1). This equals $a_j$ for all $j$ exactly when $\lambda_jb'=b_j$ for all $j$, that is, when $b'=b$. So exactly one $a$ works. The dual statement is this one in the opposite categories, where left and right are exchanged. $\blacksquare$

This explains why the underlying set of a product of groups is the product of the underlying sets, and why the kernel of a linear map is computed on elements. The theorem says nothing about colimits under a right adjoint. For two planes over $\mathbb F_2$, the coproduct $V\oplus W$ has $16$ vectors, while the disjoint union of the two underlying sets has $8$ elements.

## Worked example: rounding

An ordered set is a category with one arrow $x\to y$ when $x\le y$. Functors are the order-preserving maps, limits are infima and colimits are suprema. Let $i\colon\mathbb Z\to\mathbb R$ be the inclusion. For $x\in\mathbb R$ and $n\in\mathbb Z$,
$$
\lceil x\rceil\le n\iff x\le n,\qquad\qquad n\le x\iff n\le\lfloor x\rfloor .
$$
So $\lceil\ \rceil\dashv i\dashv\lfloor\ \rfloor$: rounding up is the left adjoint of the inclusion, and rounding down is the right adjoint. The unit of the first adjunction says $x\le\lceil x\rceil$, and the counit of the second says $\lfloor x\rfloor\le x$. At $x=2.4$ these read $2.4\le3$ and $2\le2.4$.

![Rounding up and rounding down as the two adjoints of the inclusion of the integers in the reals. At x = 2.4 the arrows show the unit, up to 3, and the counit, from 2](../../../figures/abstract-algebra/modules-and-categories/rounding-as-adjoints.svg)

Now test the theorem. The floor is a right adjoint, so it preserves infima that exist: $\lfloor\min(2.4,3.7)\rfloor=2=\min(2,3)$. It need not preserve suprema. For $x_n=1-\tfrac1n$ with $n\ge1$, the supremum is $1$ and its floor is $1$, but every $\lfloor x_n\rfloor$ equals $0$. By the theorem, the floor therefore has no right adjoint: if it had one, it would be a left adjoint and preserve suprema.

## Common mistakes and where it leads

- **Treating adjoint functors as inverses.** Applying $F$ and then $G$ need not return $X$: the set of vectors of a free space over $\mathbb F_2$ on $3$ elements has $8$ elements.
- **Exchanging left and right.** In $\mathrm{Hom}(FX,Y)$ the left adjoint stands on the left. Left adjoints preserve colimits, right adjoints preserve limits.
- **Assuming that an adjoint exists.** Forgetting the field structure has no left adjoint into fields: a free field on the empty set would have a homomorphism to every field, and no field maps to both $\mathbb F_2$ and $\mathbb F_3$.
- **Checking bijections without naturality.** Equal numbers of arrows, as in the count above, support the claim but do not prove it.

Preservation of colimits is the reason why tensoring keeps cokernels, and so sends right [exact sequences](exact-sequences.md) to right exact sequences. It need not keep kernels: multiplication by $2$ on $\mathbb Z$ is injective, but after tensoring with $\mathbb Z/2$ it becomes zero. Measuring this failure is the starting point of *homological algebra*.
