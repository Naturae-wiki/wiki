---
id: algebra/group-theory/permutation-group-and-young-tableaux
title: "Permutation group and Young tableaux"
summary: "The symmetric group, its representations and their classification by Young diagrams."
prerequisites: [algebra/group-theory/group-representations]
tags: [group-theory, symmetric-group, young-diagrams, identical-particles]
aliases: [gruppo delle permutazioni e tableaux di Young, gruppo simmetrico, diagrammi di Young]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Hook length formula"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hook_length_formula"
    license: "CC-BY-SA-4.0"
    note: "Statement of the hook length formula, standard Young tableaux, discovery by Frame, Robinson and Thrall in 1953."
---

The symmetric group $S_n$ consists of all rearrangements of $n$ objects. It controls the exchange of identical particles, every finite group sits inside one of the $S_n$ (Cayley's theorem), and its irreducible representations are labelled in a visual way by Young diagrams: rows of boxes stacked like steps. The picture to keep in mind is that a row of boxes means "symmetric in these slots" and a column means "antisymmetric in these slots". Counting the ways to fill a diagram with numbers gives the dimension of the representation, and the same diagrams, read differently, label the multiplets of the unitary groups.

## The symmetric group

$S_n$ is the group of bijections of $\{1,\dots,n\}$ onto itself, with composition as the operation; its order is $n!$. A permutation can be written as a product of disjoint cycles: $(1\,2\,3)$ sends $1\to2\to3\to1$ and leaves everything else fixed. In this page a product $\sigma\tau$ means "first $\tau$, then $\sigma$", as for composition of functions; some books use the opposite order, and the two conventions give different products, for example $(1\,2)(2\,3)=(1\,2\,3)$ here but $(1\,3\,2)$ in the other.

A cycle of length $2$ is a transposition, and every permutation is a product of transpositions. The number of transpositions is not unique, but its parity is, so the sign $\operatorname{sgn}\sigma=\pm1$ is well defined; a cycle of length $k$ is a product of $k-1$ transpositions and has sign $(-1)^{k-1}$. The even permutations form the alternating group $A_n$ of order $n!/2$.

Conjugating a permutation only renames the objects it moves, $\pi(a_1\,a_2\,\dots)\pi^{-1}=(\pi(a_1)\,\pi(a_2)\,\dots)$. Hence two permutations are conjugate if and only if they have the same cycle type, the list of cycle lengths. A cycle type is a partition of $n$, so the conjugacy classes of $S_n$ correspond to partitions, and by *[character theory](character-theory.md)* the number of irreducible [representations](group-representations.md) of $S_n$ equals the number of partitions $p(n)$: $1,2,3,5,7,11,15,22$ for $n=1,\dots,8$. If a cycle type has $m_k$ cycles of length $k$, its class has $n!/\prod_k k^{m_k}m_k!$ elements.

## Young diagrams, tableaux and the hook length formula

A partition $\lambda=(\lambda_1\ge\lambda_2\ge\cdots)$ of $n$ is drawn as a Young diagram of $n$ boxes with $\lambda_i$ boxes in the $i$-th row, rows aligned on the left. Each diagram labels one irrep of $S_n$. The single row $(n)$ is the trivial (fully symmetric) representation, and the single column $(1^n)$ is the sign (fully antisymmetric) one. Reflecting a diagram in its diagonal gives the conjugate (transposed) diagram $\lambda'$, and the irrep of $\lambda'$ is that of $\lambda$ multiplied by the sign representation; the two have the same dimension.

A Young tableau is a diagram filled with the numbers $1,\dots,n$, each used once; it is standard if the entries increase along each row and down each column. The dimension $d_\lambda$ of the irrep equals the number of standard tableaux. A closed formula for that number, the hook length formula, was found in 1953 by Frame, Robinson and Thrall:

$$
d_\lambda=\frac{n!}{\prod_{\text{boxes}}h(\text{box})},
$$

where the hook length $h$ of a box is $1$ plus the number of boxes to its right in the same row plus the number below it in the same column.

**Why the count works.** In a standard tableau the box holding $n$ must be a corner (no box to its right or below). Removing it leaves a standard tableau of a diagram with $n-1$ boxes. So the counts obey the recursion $d_\lambda=\sum d_{\lambda-\square}$, the sum running over the removable corners. In representation language this is the branching rule: restricted to $S_{n-1}$, the irrep $\lambda$ splits into the irreps obtained by removing one corner, each once. For example $(3,1)$ has corners giving $(3)$ and $(2,1)$, so $d_{(3,1)}=1+2=3$; and $(2,2)$ has the single corner giving $(2,1)$, so $d_{(2,2)}=2$. The hook length formula solves this recursion in closed form.

## Worked example: $S_4$

The partitions of $4$ are $(4)$, $(3,1)$, $(2,2)$, $(2,1,1)$, $(1^4)$, matching the five cycle types: the identity ($1$ element), transpositions such as $(1\,2)$ ($6$), double transpositions such as $(1\,2)(3\,4)$ ($3$), $3$-cycles ($8$) and $4$-cycles ($6$). The class sizes add to $1+6+3+8+6=24=4!$. The signs of the classes are $+,-,+,+,-$, so $A_4$ consists of the $1+3+8=12$ even elements.

![The five Young diagrams of S4 with the hook length written in each box and, below each, 24 divided by the product of hooks: dimensions 1, 3, 2, 3, 1, whose squares add up to 24](../../../figures/algebra/group-theory/young-diagrams-s4.svg)

The figure shows the hook lengths. For $(3,1)$ the first row has hooks $4,2,1$ and the second row $1$, so $d=24/8=3$. For $(2,2)$ the hooks are $3,2$ and $2,1$, so $d=24/12=2$. The diagram $(2,1,1)$ is the transpose of $(3,1)$ and also has $d=3$, while $(4)$ and $(1^4)$ have $d=1$.

**Check.** The squares of the dimensions of the irreps of a finite group add up to its order: $1+9+4+9+1=24=4!$. The number of irreps, five, equals the number of classes. For $n=3$ the same rules give $(3)$, $(2,1)$, $(1^3)$ with dimensions $1,2,1$ and $1+4+1=6$.

## Young diagrams for the unitary groups

The same diagrams label the irreps of $SU(N)$ acting on tensors with $n$ indices, each index taking $N$ values. The space of such tensors, $V^{\otimes n}$ with $\dim V=N$, carries both groups at once: $SU(N)$ acting on each index and $S_n$ permuting the indices. It splits into blocks labelled by diagrams with $n$ boxes (Schur–Weyl duality), each block being an $SU(N)$ irrep times the $S_n$ irrep of the same shape. The dimension of the $SU(N)$ irrep is given by the hook content formula

$$
D_\lambda(N)=\prod_{\text{boxes}}\frac{N+c(\text{box})}{h(\text{box})},
$$

where the content $c$ is the column index minus the row index of the box, counted from $0$ in the top left corner. A column of more than $N$ boxes gives $D=0$: one cannot antisymmetrise more than $N$ indices that take only $N$ values.

*Three spins.* For $N=2$ (spin $\tfrac12$) and $n=3$: $D_{(3)}=4$ (spin $\tfrac32$), $D_{(2,1)}=2$ (spin $\tfrac12$), $D_{(1^3)}=0$. Weighting each by the $S_3$ dimension, $4\cdot1+2\cdot2=8=2^3$: two independent spin-$\tfrac12$ doublets appear.

*Three quarks.* For $N=3$: $D_{(3)}=\frac{3\cdot4\cdot5}{3\cdot2\cdot1}=10$, $D_{(2,1)}=\frac{3\cdot4\cdot2}{3\cdot1\cdot1}=8$, $D_{(1^3)}=1$, so $3\otimes3\otimes3=10\oplus8\oplus8\oplus1$ and $10+16+1=27=3^3$. These are the decuplet, the two octets and the singlet of *[SU(3)](../lie-groups-and-lie-algebras/su3-group.md)*.

## Identical particles and common mistakes

Identical bosons need wave functions in the one-row representation and identical fermions in the one-column one. For three or more particles with several degrees of freedom, for instance space and spin, neither part alone needs to be symmetric or antisymmetric: the total is antisymmetric when the spatial part has shape $\lambda$ and the spin part has the conjugate shape $\lambda'$. Since spin-$\tfrac12$ diagrams have at most two rows, the spatial diagrams of electrons have at most two columns. The cycle structure of permutations also produces the combinatorial factors in the partition function of an ideal quantum gas.

Common mistakes:

- **Mixing composition conventions**, which changes products such as $(1\,2)(2\,3)$; fix one and keep it.
- **Confusing the dimension of the $S_n$ irrep with that of the $SU(N)$ irrep** of the same diagram: for $(2,1)$ they are $2$ and, for $SU(3)$, $8$.
- **Counting semistandard instead of standard tableaux.** Standard tableaux (each number once) count $S_n$ dimensions; semistandard ones (entries from $1$ to $N$, repeats allowed along rows) count $SU(N)$ dimensions.
- **Reading a row as a fully symmetric state.** A mixed diagram such as $(2,1)$ describes states symmetric in some pairs and antisymmetric in others only after the symmetriser and antisymmetriser are combined; no state in it is symmetric under all permutations.

The general theory of irreps is in *[group representations](group-representations.md)*, and Young diagrams return for the multiplets of *[SU(N)](../lie-groups-and-lie-algebras/sun-groups.md)* and the addition of spins in *[SU(2)](../lie-groups-and-lie-algebras/su2-group.md)*.
