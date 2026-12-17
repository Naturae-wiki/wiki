---
id: algebra/group-theory/permutation-group-and-young-tableaux
title: "Permutation group and Young tableaux"
summary: "The symmetric group, its representations and their classification by Young diagrams."
prerequisites: [algebra/group-theory/group-representations]
tags: [group-theory, symmetric-group, young-diagrams, identical-particles]
aliases: [gruppo delle permutazioni e tableaux di Young, gruppo simmetrico]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The symmetric group $S_n$ consists of all rearrangements of $n$ objects. It controls the exchange of identical particles, and its irreducible representations are labelled in a beautifully visual way by Young diagrams.

## The symmetric group

$S_n$ is the group of bijections of $\{1,\dots,n\}$ onto itself, with composition as the operation; its order is $n!$. A permutation can be written as a product of disjoint cycles: $(1\,2\,3)$ sends $1\to2\to3\to1$. A cycle of length $2$ is a transposition, and every permutation is a product of transpositions. The parity (sign) of a permutation is $+1$ if it uses an even number of transpositions and $-1$ otherwise, and the even permutations form the subgroup $A_n$ of order $n!/2$. Two permutations are conjugate if and only if they have the same cycle type, so the conjugacy classes correspond to partitions of $n$, and the number of irreducible [representations](group-representations.md) of $S_n$ is the number of partitions $p(n)$.

## Young diagrams and dimensions

A partition $\lambda=(\lambda_1\ge\lambda_2\ge\cdots)$ of $n$ is drawn as a Young diagram of $n$ boxes with $\lambda_i$ boxes in the $i$-th row. Each diagram labels one irrep of $S_n$. For example $(n)$, a single row, is the trivial (fully symmetric) representation, and $(1^n)$, a single column, is the sign (fully antisymmetric) one. A Young tableau is a diagram filled with the numbers $1,\dots,n$; it is standard if the entries increase along rows and down columns. The dimension of the irrep equals the number of standard tableaux, given by the hook length formula

$$
d_\lambda=\frac{n!}{\prod_{\text{boxes}}h(\text{box})},
$$

where the hook length $h$ of a box is $1$ plus the number of boxes to its right in the same row and below it in the same column.

## Worked example: $S_4$

The partitions of $4$ are $(4)$, $(3,1)$, $(2,2)$, $(2,1,1)$, $(1^4)$, so there are five irreps. The hook lengths are:

- $(3,1)$: first row $4,2,1$, second row $1$. Then $d=24/(4\cdot2\cdot1\cdot1)=3$.
- $(2,2)$: hooks $3,2$ and $2,1$. Then $d=24/(3\cdot2\cdot2\cdot1)=2$.
- $(2,1,1)$ is the transpose of $(3,1)$, so $d=3$; $(4)$ and $(1^4)$ have $d=1$.

Check with $\sum_\lambda d_\lambda^2=|S_4|$: $1+9+4+9+1=24=4!$. The permutation $(1\,2)(3\,4)$ is a product of two transpositions, so it is even.

## Use in physics

Identical particles must have wave functions that are symmetric (bosons) or antisymmetric (fermions) under exchange, corresponding to the one-row and one-column diagrams. For three or more particles with several degrees of freedom, for instance spin and space, the total wave function combines a spatial irrep with a spin irrep of conjugate shape (the transposed diagram) so as to be antisymmetric overall. The same diagrams classify the irreps of the unitary groups $SU(N)$ acting on tensors, which leads to the multiplet structure of quarks and the addition of spins. The cycle structure also determines the combinatorial factors in statistical mechanics, for instance in the expansion of the partition function of an ideal quantum gas.
