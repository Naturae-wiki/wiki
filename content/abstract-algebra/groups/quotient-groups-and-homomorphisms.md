---
id: abstract-algebra/groups/quotient-groups-and-homomorphisms
title: "Quotient groups and homomorphisms"
summary: "Maps that respect the group operation, normal subgroups as their kernels, and the isomorphism theorems."
prerequisites: [algebra/group-theory/groups-and-subgroups]
tags: [group-theory, homomorphism, quotient-group]
aliases: [gruppo quoziente, omomorfismo di gruppi, teoremi di isomorfismo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/H113/quotient.tex: homomorphisms, kernel, cosets, normal subgroups, quotient group, first isomorphism theorem."
---

Telling the time forgets information: "three o'clock" does not say which day it is. Yet hours can still be added without knowing the day, because the forgotten part never influences the answer. A homomorphism is a map between groups that forgets in this consistent way, and a quotient group is what remains once the forgotten part has been declared to be nothing. The two notions turn out to be the same thing seen from two sides.

## Homomorphisms and their kernels

Let $G$ and $H$ be [groups](../../algebra/group-theory/groups-and-subgroups.md), written multiplicatively, with identities $e_G$ and $e_H$. A **homomorphism** is a map $\varphi:G\to H$ with
$$
\varphi(ab)=\varphi(a)\varphi(b)\qquad\text{for all }a,b\in G .
$$
It preserves the identity: $\varphi(e_G)=\varphi(e_Ge_G)=\varphi(e_G)\varphi(e_G)$, and cancelling one factor gives $\varphi(e_G)=e_H$. It preserves inverses: $\varphi(a)\varphi(a^{-1})=\varphi(e_G)=e_H$, so $\varphi(a^{-1})=\varphi(a)^{-1}$. A bijective homomorphism is an **isomorphism**, and then we write $G\cong H$.

The **kernel** is $\ker\varphi=\{a\in G:\varphi(a)=e_H\}$ and the **image** is $\varphi(G)=\{\varphi(a):a\in G\}$. Both are subgroups. The kernel measures exactly how much is forgotten:
$$
\varphi(a)=\varphi(b)\iff\varphi(a^{-1}b)=e_H\iff a^{-1}b\in\ker\varphi\iff a\ker\varphi=b\ker\varphi .
$$
Two elements have the same image precisely when they lie in the same left coset of the kernel. In particular, $\varphi$ is injective if and only if $\ker\varphi=\{e_G\}$.

## Normal subgroups and the quotient

A subgroup $N$ of $G$ is **normal**, written $N\trianglelefteq G$, if $gNg^{-1}=N$ for every $g\in G$; equivalently $gN=Ng$ for every $g$. This is an equality of sets: $g$ need not commute with the individual elements of $N$. It is enough to check $gNg^{-1}\subseteq N$ for every $g$, because the same inclusion for $g^{-1}$ gives $N\subseteq gNg^{-1}$.

Let $G/N$ be the set of left cosets $aN$. We would like to multiply cosets by
$$
(aN)(bN)=abN .
$$

**Theorem.** This rule is well defined if and only if $N$ is normal. In that case $G/N$ is a group, the **quotient group**, and $\pi:G\to G/N$, $\pi(a)=aN$, is a surjective homomorphism with kernel $N$.

*Proof.* The issue is that a coset has many representatives. Suppose $N$ is normal, and let $a'=an$, $b'=bm$ with $n,m\in N$. Then
$$
a'b'=an\,bm=ab\,(b^{-1}nb)\,m ,
$$
and $b^{-1}nb\in N$ by normality, so $a'b'N=abN$: the result does not depend on the choice.

Conversely, suppose the rule is well defined. For $n\in N$ and $g\in G$ we have $nN=eN$, hence $(nN)(gN)=(eN)(gN)$, that is $ngN=gN$. So $g^{-1}ng\in N$ for all $g$ and $n$, which is normality.

When the rule is well defined the group axioms pass from $G$ to $G/N$: associativity because $(ab)c=a(bc)$, the identity is $eN=N$, and the inverse of $aN$ is $a^{-1}N$. Finally $\pi(ab)=abN=\pi(a)\pi(b)$, and $\pi(a)=N$ if and only if $a\in N$. $\square$

Kernels are normal: if $\varphi(n)=e_H$ then $\varphi(gng^{-1})=\varphi(g)\varphi(g)^{-1}=e_H$. The theorem supplies the converse, since $N=\ker\pi$. So the normal subgroups of $G$ are exactly the kernels of homomorphisms out of $G$.

If $G$ is finite, Lagrange's theorem gives $|G/N|=|G|/|N|$.

## The first isomorphism theorem

**Theorem.** Let $\varphi:G\to H$ be a homomorphism with kernel $K$. Then $\overline\varphi:G/K\to\varphi(G)$, $\overline\varphi(aK)=\varphi(a)$, is an isomorphism.

*Proof.* The chain of equivalences in the first section says $aK=bK\iff\varphi(a)=\varphi(b)$. Read from left to right it says that $\overline\varphi$ is well defined; read from right to left, that it is injective. It is surjective onto $\varphi(G)$ by definition of the image. And $\overline\varphi(aK\,bK)=\overline\varphi(abK)=\varphi(ab)=\overline\varphi(aK)\,\overline\varphi(bK)$. $\square$

To identify a quotient $G/N$ it therefore suffices to find a homomorphism with kernel $N$ and look at its image. For example the determinant maps the invertible real $n\times n$ matrices onto the non-zero reals with kernel the matrices of determinant one, so $GL_n(\mathbb R)/SL_n(\mathbb R)\cong\mathbb R^\times$.

## Two more isomorphism theorems

Both follow by choosing the right homomorphism.

**Second theorem.** Let $A$ be a subgroup of $G$ and $N\trianglelefteq G$. Then $AN=\{an\}$ is a subgroup, $A\cap N\trianglelefteq A$, and $A/(A\cap N)\cong AN/N$.

*Proof.* $AN$ contains $e$; it is closed under products since $an\,a'n'=aa'(a'^{-1}na')n'$, and under inverses since $(an)^{-1}=a^{-1}(an^{-1}a^{-1})$. Restrict $\pi:G\to G/N$ to $A$. Its image is the set of cosets $aN$ with $a\in A$, which is $AN/N$, because $anN=aN$. Its kernel is $A\cap N$. Apply the first theorem. $\square$

**Third theorem.** If $N\subseteq M$ are both normal in $G$, then $M/N\trianglelefteq G/N$ and $(G/N)/(M/N)\cong G/M$.

*Proof.* The map $G/N\to G/M$, $aN\mapsto aM$, is well defined because $N\subseteq M$; it is a surjective homomorphism, and its kernel is $\{aN:a\in M\}=M/N$. Apply the first theorem. $\square$

A check in $\mathbb Z$, with $A=4\mathbb Z$ and $N=6\mathbb Z$: here $A+N=2\mathbb Z$ and $A\cap N=12\mathbb Z$, and both $4\mathbb Z/12\mathbb Z$ and $2\mathbb Z/6\mathbb Z$ have three elements.

## Worked examples

**A cyclic group.** Let $\varphi:\mathbb Z_{12}\to\mathbb Z_{12}$, $\varphi(x)=3x$. It respects addition modulo 12. Its kernel is $\{0,4,8\}$, and its image is $\{0,3,6,9\}$, with $12/3=4$ elements as predicted. The fibre over $3$ is the coset $1+\ker\varphi=\{1,5,9\}$: indeed $3$, $15$ and $27$ are all $3$ modulo 12.

![The map sending x to 3x on the integers modulo 12. Each column is one coset of the kernel 0, 4, 8, and the whole column is sent to a single element of the image 0, 3, 6, 9](../../../figures/abstract-algebra/groups/kernel-cosets-z12.svg)

**A non-abelian group.** Four letters can be split into two pairs in three ways: $12|34$, $13|24$ and $14|23$. Every permutation in $S_4$ permutes these three splittings, which gives a homomorphism $S_4\to S_3$. The transposition $(1\,2)$ fixes the first splitting and swaps the other two, while $(1\,3)$ fixes the second and swaps the others. Two different transpositions generate $S_3$, so the map is surjective and its kernel has $24/6=4$ elements. The permutations $e$, $(1\,2)(3\,4)$, $(1\,3)(2\,4)$ and $(1\,4)(2\,3)$ preserve all three splittings, so they are the kernel $V$, and $S_4/V\cong S_3$.

**Dropping normality.** In $S_3$ take $H=\{e,(1\,2)\}$. Composing from right to left, $(1\,3)(1\,2)=(1\,2\,3)$, so $(1\,3)$ and $(1\,2\,3)$ represent the same left coset. Multiplying that coset by itself would give $(1\,3)^2=e$ with one choice, and $(1\,2\,3)^2=(1\,3\,2)$ with the other. These lie in different cosets, so the product is meaningless.

## Common mistakes

- **Treating $G/N$ as a subgroup of $G$.** Its elements are cosets. $\mathbb Z/2\mathbb Z$ has an element of order two, and $\mathbb Z$ has none, so it is not even isomorphic to a subgroup.
- **Rebuilding $G$ from $N$ and $G/N$.** Both $\mathbb Z_4$ and $\mathbb Z_2\times\mathbb Z_2$ have a normal subgroup $\mathbb Z_2$ with quotient $\mathbb Z_2$.
- **Assuming isomorphic subgroups give isomorphic quotients.** In $\mathbb Z_2\times\mathbb Z_4$, dividing by the subgroup generated by $(1,0)$ gives $\mathbb Z_4$; dividing by the one generated by $(0,2)$ gives $\mathbb Z_2\times\mathbb Z_2$.
- **Taking normality to be transitive.** In the dihedral group of the square (see [finite groups](../../algebra/group-theory/finite-groups.md)), $\{e,s\}$ is normal in $\{e,r^2,s,sr^2\}$, which is normal in the whole group, but $rsr^{-1}=sr^2\notin\{e,s\}$.

## Where it leads

Homomorphisms from a group into permutations are [group actions](group-actions.md). Dividing repeatedly by normal subgroups leads to [solvable and simple groups](solvable-and-simple-groups.md). Imposing relations on generators is a quotient too, as in [free groups and presentations](free-groups-and-presentations.md). The same construction for rings replaces normal subgroups by [ideals](../rings/ideals-and-quotient-rings.md).
