---
id: algebra/group-theory/groups-and-subgroups
title: "Groups and subgroups"
summary: "Sets with an associative operation, identity and inverses, the mathematics of symmetry."
prerequisites: []
tags: [group-theory, symmetry, algebra]
aliases: [gruppi e sottogruppi]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A group is the algebraic structure that captures symmetry: the set of operations that leave an object or a physical law unchanged, together with the rule for performing one operation after another. Such operations can always be undone and combined, and this is exactly what the group axioms say.

## Definition

A group is a set $G$ with a binary operation $(g,h)\mapsto g\cdot h$ (often written $gh$) satisfying four axioms:

1. **Closure**: $g\cdot h\in G$ for all $g,h\in G$.
2. **Associativity**: $(g\cdot h)\cdot k=g\cdot(h\cdot k)$.
3. **Identity**: there is $e\in G$ with $e\cdot g=g\cdot e=g$ for all $g$.
4. **Inverses**: for each $g$ there is $g^{-1}$ with $g\cdot g^{-1}=g^{-1}\cdot g=e$.

The group is abelian if also $gh=hg$ for all $g,h$. The number of elements is the order $|G|$. Examples: the integers under addition; the non-zero real numbers under multiplication; the rotations of a plane about the origin; the invertible $n\times n$ matrices under matrix multiplication. The identity and inverses are unique, and $(gh)^{-1}=h^{-1}g^{-1}$.

## Subgroups and Lagrange's theorem

A subset $H\subseteq G$ is a subgroup if it is a group under the same operation, which holds if $H$ is non-empty and $gh^{-1}\in H$ whenever $g,h\in H$. The group $\{e\}$ and $G$ itself are the trivial subgroups. For an element $g$, the set $\{g^k\}$ of its powers is a subgroup; its size is the order of $g$, the smallest $k>0$ with $g^k=e$.

For a finite group, Lagrange's theorem states that the order of every subgroup divides $|G|$. The reason is that the left cosets $gH=\{gh:h\in H\}$ all have $|H|$ elements, and they partition $G$ into $|G|/|H|$ disjoint sets. As a consequence the order of each element divides $|G|$, and a group of prime order has no non-trivial subgroups.

## Worked example

Take $\mathbb Z_{12}$, the integers $0,\dots,11$ under addition modulo $12$ (the hours on a clock). It is abelian with order $12$. The element $8$ has multiples $8,\,16\equiv4,\,24\equiv0$, so its order is $3$ and it generates the subgroup $\{0,4,8\}$. This agrees with the general rule that the order of $k$ is $12/\gcd(k,12)=12/4=3$. The subgroup orders $1,2,3,4,6,12$ are exactly the divisors of $12$, as Lagrange's theorem allows; for $\mathbb Z_{12}$ every divisor occurs. The subgroup $\{0,4,8\}$ has $12/3=4$ cosets: $\{0,4,8\}$, $\{1,5,9\}$, $\{2,6,10\}$ and $\{3,7,11\}$.

## Role in physics

The symmetries of a physical system form a group: rotations, translations, reflections, permutations of identical particles, gauge transformations. Conservation laws follow from continuous symmetry groups (Noether's theorem), and the degeneracies of energy levels are fixed by the group's representations. A subgroup describes symmetry breaking: a crystal has a smaller symmetry group than the isotropic liquid it came from. Groups with finitely many elements are studied in [finite groups](finite-groups.md), and their action on vector spaces in [group representations](group-representations.md).
