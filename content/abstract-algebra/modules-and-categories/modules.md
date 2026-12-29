---
id: abstract-algebra/modules-and-categories/modules
title: "Modules"
summary: "Vector spaces over a ring instead of a field, free modules, torsion and what no longer works."
prerequisites: [abstract-algebra/rings/ideals-and-quotient-rings, algebra/linear-algebra/bases-and-dimension]
tags: [algebra, modules]
aliases: [Moduli su un anello, Moduli liberi, Torsione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/linalg/vector-space.tex: module axioms, abelian groups as Z-modules, direct sums, free modules and rank, sets 2 and 2,3 in Z. Torsion is not covered there."
---

In a vector space we add vectors and multiply them by numbers, and the numbers form a field. Many objects can be added and multiplied by something more modest. The elements of an abelian group can be multiplied by integers; vectors in the plane can be multiplied by polynomials in a fixed matrix. A module is what remains of a vector space when the scalars are allowed to form a ring. The axioms look the same, but we lose division by scalars, and with it the guarantee that a basis exists.

## Definition and first examples

Let $R$ be a commutative ring with $1\neq0$. An **$R$-module** is an abelian group $(M,+)$ with a multiplication $R\times M\to M$, $(r,m)\mapsto rm$, such that for all $r,s\in R$ and $m,n\in M$

$$
r(m+n)=rm+rn,\qquad (r+s)m=rm+sm,\qquad (rs)m=r(sm),\qquad 1m=m.
$$

- **Fields.** If $R$ is a field, this is the definition of a vector space.
- **Integers.** A $\mathbb Z$-module is the same thing as an abelian group. The axioms force $3m=m+m+m$ and $(-1)m=-m$, so the multiplication carries no extra information.
- **Polynomials.** Let $V$ be a vector space over a field $k$ and $T\colon V\to V$ a linear map. Setting $p(x)\cdot v=p(T)v$ makes $V$ a $k[x]$-module. Conversely, a $k[x]$-module is a vector space together with the linear map "multiply by $x$".
- **The ring itself.** $R$ is a module over itself, and so is the set $R^n$ of columns with $n$ entries.

A **submodule** is a subgroup closed under multiplication by $R$. The submodules of $R$ are exactly its [ideals](../rings/ideals-and-quotient-rings.md), and those of the $k[x]$-module above are the subspaces $W$ with $T(W)\subseteq W$.

A **homomorphism** is a map $f\colon M\to N$ with $f(m+n)=f(m)+f(n)$ and $f(rm)=rf(m)$. If $N\subseteq M$ is a submodule, the quotient group $M/N$ is a module with $r(m+N)=rm+N$. This is well defined: if $m-m'\in N$, then $rm-rm'=r(m-m')\in N$. No condition like normality is needed, because $(M,+)$ is abelian; every submodule is therefore a kernel, namely that of $M\to M/N$.

## Free modules and rank

A family of elements of $M$ is a **basis** if every element of $M$ is a linear combination of finitely many of them, with coefficients that are uniquely determined. A module with a basis is **free**. If the basis has $n$ elements, then $M\cong R^n$, and $n$ is called the **rank**. This number needs a justification, since the usual proof for [vector spaces](../../algebra/linear-algebra/bases-and-dimension.md) divides by scalars.

**Theorem.** If $R^m\cong R^n$ as modules over a commutative ring $R\neq0$, then $m=n$.

*Proof.* Let $\mathfrak m$ be a maximal ideal of $R$ (one exists by Zorn's lemma), so that $k=R/\mathfrak m$ is a field. For a module $M$, let $\mathfrak mM$ be the submodule of finite sums $\sum a_im_i$ with $a_i\in\mathfrak m$, $m_i\in M$. Elements of $\mathfrak m$ act as zero on $M/\mathfrak mM$, so this quotient is a vector space over $k$.

An isomorphism $f\colon M\to N$ sends $\mathfrak mM$ onto $\mathfrak mN$, hence induces an isomorphism of $k$-vector spaces $M/\mathfrak mM\cong N/\mathfrak mN$. For $M=R^m$, the submodule $\mathfrak mR^m$ consists of the columns with all entries in $\mathfrak m$, so $M/\mathfrak mM\cong k^m$. Therefore $k^m\cong k^n$, and $m=n$ by the theorem on dimension. $\blacksquare$

**Which $n$ elements form a basis of $R^n$?** Put them in the columns of a matrix $A$. They form a basis if and only if $\det A$ is a unit of $R$. If they do, each standard vector is a combination of the columns, so $AB=I$ for some matrix $B$ over $R$, and $\det A\det B=1$. Conversely, the identity $A\operatorname{adj}A=(\operatorname{adj}A)A=(\det A)I$ holds over any commutative ring. When $\det A$ is a unit, $A$ is therefore invertible, and $Ax=y$ has exactly one solution $x$ for every $y$.

## Torsion

An element $m$ is a **torsion element** if $rm=0$ for some $r\in R$ that is not a zero divisor (in particular $r\neq0$). In a vector space the zero vector is the unique torsion element. In $\mathbb Z/6$, as a $\mathbb Z$-module, every element is torsion, since $6m=0$.

**Proposition.** The torsion elements form a submodule $\operatorname{tors}M$. If $M$ is free, $\operatorname{tors}M=0$.

*Proof.* If $rm=0$ and $sn=0$ with $r,s$ not zero divisors, then $rs$ is not a zero divisor either, and $rs(m+n)=s(rm)+r(sn)=0$. Also $r(am)=a(rm)=0$ for every $a\in R$, and $0$ is torsion because $1\cdot0=0$. Now let $M$ have a basis $(e_i)$ and let $r\sum a_ie_i=0$. Uniqueness of coefficients gives $ra_i=0$, so $a_i=0$ for every $i$. $\blacksquare$

The condition on $r$ matters. Suppose we asked merely for $r\neq0$, and take $R=\mathbb Z/6$ as a module over itself. Then $2$ and $3$ would be torsion, because $3\cdot2=2\cdot3=0$, but their difference $3-2=1$ would not. Over an integral domain the two versions agree.

Having no torsion does not make a module free. In the $\mathbb Z$-module $\mathbb Q$, two nonzero fractions $\frac ab$ and $\frac cd$ satisfy $(bc)\frac ab-(ad)\frac cd=ac-ac=0$, with nonzero integer coefficients $bc$ and $ad$, so a basis could have at most one element. But $\mathbb Q$ is not $\mathbb Zq$ for any $q$, since $q/2$ is missing. For *finitely generated* modules over $\mathbb Z$, torsion-free does imply free, by the [classification of finitely generated abelian groups](../groups/finitely-generated-abelian-groups.md).

## Worked example: a submodule of finite index

In $\mathbb Z^2$ take $u=(2,1)$ and $v=(1,3)$, and let $N=\{au+bv:a,b\in\mathbb Z\}$. The determinant is $2\cdot3-1\cdot1=5\neq0$, so $u,v$ are linearly independent and $N$ is free of rank 2. Since 5 is not a unit of $\mathbb Z$, they are not a basis of $\mathbb Z^2$.

What is $\mathbb Z^2/N$? Consider $f\colon\mathbb Z^2\to\mathbb Z/5$, $f(x,y)=x-2y \bmod 5$. It is surjective, with $f(u)=0$ and $f(v)=-5=0$, so $N\subseteq\ker f$. Conversely, if $x=2y+5t$ with $t\in\mathbb Z$, then

$$
(x,y)=(y+3t)\,u-t\,v,
$$

as the two coordinates confirm: $2(y+3t)-t=2y+5t$ and $(y+3t)-3t=y$. Hence $N=\ker f$ and $\mathbb Z^2/N\cong\mathbb Z/5$. So the quotient of a free module by a free submodule of the *same rank* need not be zero; here it is a torsion module with 5 elements.

![The submodule $N$ of $\mathbb Z^2$ generated by $u$ and $v$ (filled dots). Each integer point carries its class $x-2y$ modulo 5; the parallelogram has area 5, the number of classes.](../../../figures/abstract-algebra/modules-and-categories/submodule-index-five.svg)

## What no longer works

- **A module may have no basis.** $\mathbb Z/5$ has torsion, so it is not free.
- **Independent sets may not extend to a basis.** In $\mathbb Z$ the set $\{2\}$ is independent, but it is not a basis, and any two distinct integers $a,b$ satisfy the nontrivial relation $b\cdot a-a\cdot b=0$, so no larger set is independent.
- **Generating sets may not contain a basis.** $\{2,3\}$ generates $\mathbb Z$ since $3-2=1$, but neither element suffices alone.
- **A submodule of a free module may not be free.** In $\mathbb Z[x]$ the ideal $(2,x)$ is not principal: a generator would divide both $2$ and $x$, so it would be $\pm1$, but every element of $(2,x)$ has even constant term. So one element does not generate it. Two distinct elements $a,b$ of a commutative ring are always dependent, as $b\cdot a-a\cdot b=0$. So it has no basis.
- **A submodule may need more generators than the module**, even infinitely many. Rings in which this last possibility is excluded for ideals are the [Noetherian rings](../rings/noetherian-rings.md).
- **A submodule may have no complement.** $2\mathbb Z$ meets every nonzero subgroup of $\mathbb Z$ nontrivially, so $\mathbb Z\neq2\mathbb Z\oplus C$.

A common mistake is to cancel scalars: $rm=0$ implies neither $r=0$ nor $m=0$. Another is to forget the ring. $\mathbb Z/5$ is free of rank 1 over the ring $\mathbb Z/5$ and not free over $\mathbb Z$.

## Where it leads

Over a principal ideal domain such as $\mathbb Z$ or $k[x]$ most of the damage can be repaired: the [structure theorem](modules-over-principal-ideal-domains.md) describes every finitely generated module, and applied to $k[x]$ it gives normal forms of matrices. How a module is assembled from a submodule and a quotient is the subject of [exact sequences](exact-sequences.md), and changing the ring of scalars requires [tensor products](tensor-products-of-modules.md).
