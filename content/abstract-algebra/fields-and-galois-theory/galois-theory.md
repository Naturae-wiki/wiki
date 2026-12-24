---
id: abstract-algebra/fields-and-galois-theory/galois-theory
title: "Fundamental theorem of Galois theory"
summary: "The correspondence between the intermediate fields of an extension and the subgroups of its symmetry group."
prerequisites: [abstract-algebra/fields-and-galois-theory/splitting-fields, abstract-algebra/groups/quotient-groups-and-homomorphisms]
tags: [algebra, fields, groups]
aliases: [Teorema fondamentale della teoria di Galois, Corrispondenza di Galois, Gruppo di Galois]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/alg-NT/galois.tex: automorphisms, fixed fields, statement of the fundamental theorem, examples with the cube root of 2"
---

Seen from the rational numbers, the two square roots of 2 are indistinguishable: any algebraic statement with rational coefficients that holds for one holds for the other. Exchanging them is a symmetry of the field they generate. Galois theory studies all the symmetries of this kind. Its main theorem says that the finite group they form is a complete map of the fields lying between the small field and the big one. Questions about fields, which are usually infinite objects, become questions about the subgroups of a finite group.

## Galois extensions and their group

Let $K/F$ be a finite extension. An **automorphism** of $K/F$ is a bijection $\sigma:K\to K$ that respects sums and products and fixes every element of $F$. These maps form a group under composition, written $\operatorname{Aut}(K/F)$.

If $f\in F[x]$ and $f(\alpha)=0$ with $\alpha\in K$, applying $\sigma$ gives $f(\sigma(\alpha))=0$, because the coefficients are fixed. So automorphisms permute the roots of $f$ in $K$.

We call $K/F$ a **Galois extension** if $K$ is the [splitting field](splitting-fields.md) over $F$ of a polynomial $f\in F[x]$ without repeated roots. In this case the group is called the **Galois group**, $\operatorname{Gal}(K/F)$. An automorphism is determined by its action on the roots of $f$, which generate $K$, so $\operatorname{Gal}(K/F)$ is a subgroup of the permutations of the roots.

**Counting lemma.** If $K/F$ is Galois, then $|\operatorname{Gal}(K/F)|=[K:F]$.

*Proof.* Let $\alpha_1,\dots,\alpha_n$ be the roots of $f$ and $F_i=F(\alpha_1,\dots,\alpha_i)$. We extend the identity of $F$ step by step to homomorphisms $F_i\to K$. Suppose $\tau:F_{i-1}\to K$ is given, and let $p$ be the minimal polynomial of $\alpha_i$ over $F_{i-1}$. It divides $f$. So $\tau(p)$ divides $\tau(f)=f$, and it has $\deg p=[F_i:F_{i-1}]$ distinct roots, all in $K$. Each root is the image of $\alpha_i$ under exactly one extension of $\tau$. Multiplying over the steps, there are $[K:F]$ homomorphisms $K\to K$ fixing $F$. Each is injective and $F$-linear on a finite-dimensional space, hence bijective. $\blacksquare$

## The theorem

For a subgroup $H$ of $G=\operatorname{Gal}(K/F)$, the **fixed field** is $K^H=\{x\in K:\sigma(x)=x\text{ for every }\sigma\in H\}$.

**Theorem.** Let $K/F$ be a finite Galois extension with group $G$.

1. The maps $H\mapsto K^H$ and $E\mapsto\operatorname{Gal}(K/E)$ are inverse bijections between the subgroups of $G$ and the fields $E$ with $F\subseteq E\subseteq K$. They reverse inclusions.
2. If $E$ corresponds to $H$, then $[K:E]=|H|$ and $[E:F]=|G|/|H|$.
3. The extension $E/F$ is Galois if and only if $H$ is a normal subgroup of $G$, and then $\operatorname{Gal}(E/F)\cong G/H$.

## Proof

The heart is an inequality due to Artin.

**Lemma.** If $H$ is a finite group of automorphisms of $K$, then $[K:K^H]\le|H|$.

*Proof.* Let $H=\{\sigma_1,\dots,\sigma_n\}$ and take $n+1$ elements $a_1,\dots,a_{n+1}$ of $K$. We look for a relation between them with coefficients in $K^H$. The linear system

$$
\sum_{j=1}^{n+1}\sigma_i(a_j)\,x_j=0,\qquad i=1,\dots,n,
$$

has more unknowns than equations, so it has nonzero solutions in $K$. Choose one with as few nonzero entries as possible, and rescale it so that one entry equals 1. Let $\tau\in H$ and apply $\tau$ to every equation. Since $\tau\sigma_1,\dots,\tau\sigma_n$ are the elements of $H$ in another order, $(\tau(x_j))$ solves the same system, and so does the difference $(x_j-\tau(x_j))$. This difference is zero wherever $x_j=0$, and also at the entry equal to 1. It has fewer nonzero entries, so it is zero. Hence $\tau(x_j)=x_j$ for every $\tau\in H$, that is, $x_j\in K^H$. The equation in which $\sigma_i$ is the identity reads $\sum_j a_jx_j=0$, the relation we wanted. $\blacksquare$

*Proof of 1 and 2.* Let $E$ be an intermediate field and $H=\operatorname{Gal}(K/E)$. The field $K$ is also the splitting field of $f$ over $E$, so $K/E$ is Galois and $|H|=[K:E]$ by the counting lemma. Clearly $E\subseteq K^H$. The inequality gives $[K:K^H]\le|H|=[K:E]$, and with the tower law this forces $K^H=E$.

Conversely let $H$ be a subgroup and $E=K^H$. Clearly $H\subseteq\operatorname{Gal}(K/E)$. The counting lemma and the inequality give $|\operatorname{Gal}(K/E)|=[K:E]\le|H|$. So the two groups coincide, and $[K:E]=|H|$. The maps are inverse to each other. A larger subgroup fixes fewer elements, so inclusions are reversed. The last formula is the [tower law](field-extensions.md): $[E:F]=[K:F]/[K:E]$.

*Proof of 3.* For $\sigma\in G$, an element $\rho\in G$ fixes every element of $\sigma(E)$ if and only if $\sigma^{-1}\rho\sigma$ fixes every element of $E$. So the field $\sigma(E)$ corresponds to the subgroup $\sigma H\sigma^{-1}$. By the bijection, $H$ is normal if and only if $\sigma(E)=E$ for every $\sigma\in G$.

If $E/F$ is Galois, $E$ is generated over $F$ by the roots of some polynomial in $F[x]$. Every $\sigma$ permutes them, so $\sigma(E)=E$ and $H$ is normal.

Suppose instead that $H$ is normal. For $\alpha\in E$, let $\beta_1,\dots,\beta_r$ be the distinct values $\sigma(\alpha)$, $\sigma\in G$. They lie in $E$. The polynomial $g_\alpha=\prod_i(x-\beta_i)$ is unchanged by $G$, so its coefficients are in $K^G=F$. It is irreducible over $F$, since any factor in $F[x]$ having one $\beta_i$ as a root has all of them. Take the distinct polynomials among the $g_\alpha$ with $\alpha$ in a basis of $E/F$: different irreducible monic polynomials share no root, so their product has no repeated root, and $E$ is its splitting field. Thus $E/F$ is Galois.

Finally, restriction $\sigma\mapsto\sigma|_E$ is a homomorphism $G\to\operatorname{Gal}(E/F)$ with kernel $\operatorname{Gal}(K/E)=H$. Its image is isomorphic to $G/H$ by the [first isomorphism theorem](../groups/quotient-groups-and-homomorphisms.md). It has $|G|/|H|=[E:F]$ elements, as many as $\operatorname{Gal}(E/F)$, so it is the whole group. $\blacksquare$

## Example: the cube roots of 2

Let $K=\mathbb{Q}(\alpha,\omega)$ be the splitting field of $x^3-2$, with $\alpha=\sqrt[3]2$ and $\omega=(-1+\uI\sqrt3)/2$. Its degree is 6, so the group has 6 elements. It is a subgroup of the permutations of three roots, which are 6 in all, so $G\cong S_3$.

Define $\rho$ by $\alpha\mapsto\omega\alpha$, $\omega\mapsto\omega$, and $\tau$ by $\alpha\mapsto\alpha$, $\omega\mapsto\omega^2$ (complex conjugation). Then $\rho$ has order 3 and $\tau$ has order 2. The subgroups of $S_3$ are six, so there are exactly six intermediate fields, $\mathbb{Q}$ and $K$ included.

| Subgroup | Order | Fixed field | Degree over $\mathbb{Q}$ |
| --- | --- | --- | --- |
| $1$ | 1 | $K$ | 6 |
| $\langle\tau\rangle$ | 2 | $\mathbb{Q}(\alpha)$ | 3 |
| $\langle\rho\tau\rangle$ | 2 | $\mathbb{Q}(\omega^2\alpha)$ | 3 |
| $\langle\rho^2\tau\rangle$ | 2 | $\mathbb{Q}(\omega\alpha)$ | 3 |
| $\langle\rho\rangle$ | 3 | $\mathbb{Q}(\omega)$ | 2 |
| $G$ | 6 | $\mathbb{Q}$ | 1 |

Check one row: $\rho\tau(\omega^2\alpha)=\rho(\omega^4\alpha)=\rho(\omega\alpha)=\omega\cdot\omega\alpha=\omega^2\alpha$, which is indeed fixed.

![The subgroups of $S_3$ (left, with the trivial group at the top) and the corresponding fields (right). Numbers on the lines are indices and degrees; they agree.](../../../figures/abstract-algebra/fields-and-galois-theory/galois-correspondence-cube-root.svg)

The subgroup $\langle\rho\rangle$ is normal, and $\mathbb{Q}(\omega)$ is the splitting field of $x^2+x+1$. The subgroups of order 2 are conjugate to one another and not normal; accordingly, $\mathbb{Q}(\alpha)$ is not Galois over $\mathbb{Q}$.

## If the hypothesis is dropped

Take $\mathbb{Q}(\alpha)/\mathbb{Q}$ alone. An automorphism sends $\alpha$ to a root of $x^3-2$ in $\mathbb{Q}(\alpha)$, a real field, so $\alpha$ is fixed and the group is trivial. One subgroup cannot describe two fields, $\mathbb{Q}$ and $\mathbb{Q}(\alpha)$. The correspondence fails, and so does the counting lemma, since $1\neq3$.

## Common mistakes

- Reading the lattice the wrong way up. Large subgroups correspond to small fields.
- Assuming that every permutation of the roots is a symmetry. For $x^4+1$, with root $\zeta$, the other roots are $\zeta^3,\zeta^5,\zeta^7$, so the image of $\zeta$ decides everything: the group has order 4, not 24.
- Treating "Galois" as transitive. Both $\mathbb{Q}(\sqrt2)/\mathbb{Q}$ and $\mathbb{Q}(\sqrt[4]2)/\mathbb{Q}(\sqrt2)$ are Galois, being of degree 2, but $\mathbb{Q}(\sqrt[4]2)/\mathbb{Q}$ is not: the roots $\pm\uI\sqrt[4]2$ are missing.
- Using the statement for infinite extensions. There one has to restrict to subgroups closed in a suitable topology.

## Where it leads

Translating "solvable by radicals" into a property of $G$ proves the [insolvability of the quintic](insolvability-of-the-quintic.md). The groups of *cyclotomic fields* explain which [regular polygons](ruler-and-compass-constructions.md) can be drawn.
