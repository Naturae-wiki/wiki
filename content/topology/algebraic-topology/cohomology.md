---
id: topology/algebraic-topology/cohomology
title: "Cohomology"
summary: "The dual of homology, with a product that tells apart spaces having the same homology."
prerequisites: [topology/algebraic-topology/mayer-vietoris-sequence]
tags: [topology, cohomology, cup-product]
aliases: ["Coomologia", "Prodotto cup"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapters Singular cohomology and Application of cohomology: cochains, duality with homology, cup product, cohomology ring of the torus."
---

Homology studies the pieces of a space: points, edges, triangles, and the cycles they form. Cohomology studies the measuring instruments: rules that give a number to every edge, or to every triangle. A rule on edges that gives total zero around every small triangle cannot see local detail. If it still gives a nonzero total along some closed path, it has found a hole.

At first this looks like the same information written backwards, and over a field it nearly is. The gain is that numbers can be multiplied. Two measurements can be combined into a third one, and this product can separate spaces that have the same homology groups.

## Cochains and coboundary

Let $X$ be a space cut into ordered simplices, with chain groups $C_n$ and boundary $\partial:C_{n}\to C_{n-1}$ as in [homology](homology.md). (For an arbitrary space, use singular simplices; the formulas are the same.) Let $R$ be a commutative ring, such as $\mathbb Z$, $\mathbb R$ or $\mathbb Z/2$.

An **$n$-cochain** is a homomorphism $\varphi:C_n\to R$, which amounts to a free choice of one element of $R$ for each $n$-simplex. The group of $n$-cochains is $C^n(X;R)$. The **coboundary** $\delta:C^n\to C^{n+1}$ is defined by

$$
(\delta\varphi)(\sigma)=\varphi(\partial\sigma).
$$

Since $\partial\partial=0$, we get $(\delta\delta\varphi)(\sigma)=\varphi(\partial\partial\sigma)=0$. So the image of $\delta$ is contained in the kernel of the next $\delta$, and we can define

$$
H^n(X;R)=\frac{\ker(\delta:C^n\to C^{n+1})}{\operatorname{im}(\delta:C^{n-1}\to C^n)}=\frac{\text{cocycles}}{\text{coboundaries}} .
$$

In degree $0$, $(\delta\varphi)([v_0,v_1])=\varphi(v_1)-\varphi(v_0)$. A $0$-cocycle is a function with equal values at the ends of each edge, that is, a function constant on each connected piece.

A continuous map $f:X\to Y$ induces $f^*:H^n(Y;R)\to H^n(X;R)$, in the opposite direction: a measurement on $Y$ is pulled back to $X$ by first sending simplices to $Y$.

## Duality with homology

**Theorem.** If $F$ is a field, then $H^n(X;F)\cong\operatorname{Hom}_F(H_n(X;F),F)$.

*Proof.* Let $C_n$ now denote chains with coefficients in $F$, with cycles $Z_n$ and boundaries $B_n$. A cocycle $\varphi$ satisfies $\varphi(\partial c)=0$, so it vanishes on $B_n$. Restricted to $Z_n$ it gives a linear map $Z_n/B_n=H_n\to F$. This defines a linear map $\Phi$ from cocycles to $\operatorname{Hom}(H_n,F)$.

*$\Phi$ is surjective.* A linear map on $Z_n$ that vanishes on $B_n$ extends to $C_n$, because a subspace of a vector space has a complement. The extension still vanishes on $B_n$, so it is a cocycle.

*The kernel of $\Phi$ is the coboundaries.* If $\varphi=\delta\psi$, then $\varphi(z)=\psi(\partial z)=0$ on cycles. Conversely, let $\varphi$ vanish on $Z_n=\ker\partial$. Then $\psi(\partial c)=\varphi(c)$ is a well defined linear map on $B_{n-1}$. Extend it to $C_{n-1}$; the result satisfies $\delta\psi=\varphi$. $\square$

Over $\mathbb Z$ the extensions may not exist, and torsion moves up by one degree. The real projective plane has a cell complex with one cell in each of the dimensions $0,1,2$, with $\partial_2=2$ and $\partial_1=0$. So $H_1=\mathbb Z/2$ and $H_2=0$. Dualising, $\delta:C^1\to C^2$ is multiplication by $2$, so $H^1=0$ and $H^2=\mathbb Z/2$.

## The cup product

For $\varphi\in C^k(X;R)$ and $\psi\in C^\ell(X;R)$, the **cup product** measures the front of a simplex with $\varphi$ and the back with $\psi$:

$$
(\varphi\smile\psi)([v_0,\dots,v_{k+\ell}])=\varphi([v_0,\dots,v_k])\;\psi([v_k,\dots,v_{k+\ell}]).
$$

**Lemma.** $\delta(\varphi\smile\psi)=\delta\varphi\smile\psi+(-1)^k\,\varphi\smile\delta\psi$.

*Proof.* Evaluate on $[v_0,\dots,v_{k+\ell+1}]$; a hat marks a vertex left out. The two terms on the right are

$$
\sum_{i=0}^{k+1}(-1)^i\varphi([v_0,..,\hat v_i,..,v_{k+1}])\,\psi([v_{k+1},..,v_{k+\ell+1}]),
$$

$$
\sum_{i=k}^{k+\ell+1}(-1)^{i}\varphi([v_0,..,v_k])\,\psi([v_k,..,\hat v_i,..,v_{k+\ell+1}]).
$$

The last term of the first sum is $(-1)^{k+1}\varphi([v_0,..,v_k])\,\psi([v_{k+1},..,v_{k+\ell+1}])$. The first term of the second is the same with sign $(-1)^k$, so they cancel. What is left is the sum over $i$ of $(-1)^i(\varphi\smile\psi)$ on the face without $v_i$, which is the left side. $\square$

So the product of two cocycles is a cocycle. If $\varphi=\delta\eta$ and $\delta\psi=0$, then $\varphi\smile\psi=\delta(\eta\smile\psi)$ is a coboundary, and similarly on the other side. The product therefore passes to cohomology classes and makes the sum of all $H^n(X;R)$ a ring. On classes it satisfies $\alpha\smile\beta=(-1)^{k\ell}\beta\smile\alpha$, a fact we quote without proof.

## Worked example: the torus

Glue opposite sides of a square and cut it along a diagonal. The torus gets one vertex, three edges $a,b,c$ and two triangles $U$ and $L$.

![A square with opposite sides glued, giving a torus. The upper triangle U and the lower triangle L share the diagonal c. Both start at the lower left corner and end at the upper right one.](../../../figures/topology/algebraic-topology/torus-cup-product.svg)

The lower triangle $L$ runs first along $a$, then along $b$; the upper triangle $U$ first along $b$, then along $a$. Both have diagonal $c$, so $\partial L=b-c+a$ and $\partial U=a-c+b$. Hence $T=L-U$ is a cycle, the whole torus.

A $1$-cochain $\varphi$ is a cocycle when $\varphi(c)=\varphi(a)+\varphi(b)$. Since there is one vertex, $\delta$ is zero on $0$-cochains, and $H^1(T;\mathbb Z)\cong\mathbb Z^2$ with basis

| | $a$ | $b$ | $c$ |
|---|---|---|---|
| $\alpha$ | 1 | 0 | 1 |
| $\beta$ | 0 | 1 | 1 |

Now multiply. On $L$ the front edge is $a$ and the back edge is $b$; on $U$ it is the reverse:

$$
(\alpha\smile\beta)(L)=\alpha(a)\beta(b)=1,\qquad(\alpha\smile\beta)(U)=\alpha(b)\beta(a)=0 .
$$

So $\alpha\smile\beta$ has value $1-0=1$ on the cycle $T$. A coboundary has value $0$ on a cycle, so $\alpha\smile\beta\neq0$ in $H^2$. In the other order the values are $0$ on $L$ and $1$ on $U$, with total $-1$, in agreement with the sign rule. And $\alpha\smile\alpha$ is $\alpha(a)\alpha(b)=0$ on both triangles.

## Same homology, different product

Let $W=S^2\vee S^1\vee S^1$ be a sphere and two circles joined at one point. Its homology groups are $\mathbb Z,\mathbb Z^2,\mathbb Z$, the same as those of the torus. In $W$, however, every product of two classes of degree $1$ is zero.

To see it, let $r:W\to S^1\vee S^1$ crush the sphere to the common point. The sphere contributes nothing in degree $1$, so $r^*$ is an isomorphism on $H^1$ and we can write the two classes as $r^*\alpha'$ and $r^*\beta'$. Cup products are compatible with maps, so $r^*\alpha'\smile r^*\beta'=r^*(\alpha'\smile\beta')$. But $\alpha'\smile\beta'$ lies in $H^2(S^1\vee S^1)=0$, since a graph has no triangles.

A homotopy equivalence would give an isomorphism of rings. So the torus and $W$ are not homotopy equivalent, although the groups alone do not notice.

## Common mistakes and where it leads

- **Reading homology groups as the full answer.** Equal groups in every degree do not imply equal cohomology rings.
- **Assuming that integer cohomology is just the dual.** The projective plane above shows the shift of torsion.
- **Expecting cochains to commute up to sign.** On the torus $(\alpha\smile\beta)(L)=1$ while $(\beta\smile\alpha)(L)=0$. The sign rule holds for classes.

The groups of a union can be computed by the dual form of the [Mayer-Vietoris sequence](mayer-vietoris-sequence.md), with arrows reversed. On a smooth manifold with real coefficients, cochains can be replaced by differential forms and the cup product by the wedge product: this is [de Rham cohomology](de-rham-cohomology.md). The algebra of complexes behind both theories is that of *exact sequences*.
