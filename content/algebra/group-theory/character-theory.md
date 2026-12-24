---
id: algebra/group-theory/character-theory
title: "Character theory"
summary: "Traces of representation matrices that classify representations and obey orthogonality relations."
prerequisites: [algebra/group-theory/group-representations]
tags: [group-theory, characters, representations]
aliases: [teoria dei caratteri]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The matrices of a representation depend on the choice of basis, but their traces do not. These traces, called characters, retain enough information to identify a representation completely and to decompose it into irreducible parts by simple arithmetic.

## Definition and properties

For a [representation](group-representations.md) $\rho$ of a finite group $G$ on a complex vector space, the character is

$$
\chi(g)=\operatorname{tr}\rho(g).
$$

Because $\operatorname{tr}(ABA^{-1})=\operatorname{tr}B$, the character is the same for equivalent representations and is constant on each conjugacy class. Further, $\chi(e)=\dim\rho$, and for a direct sum $\chi=\chi_1+\chi_2$, while for a tensor product $\chi=\chi_1\chi_2$. For unitary representations, $\chi(g^{-1})=\chi(g)^*$. The number of inequivalent irreps equals the number of conjugacy classes, so the table of characters of irreps against classes (the character table) is square.

## Orthogonality

Define the inner product of two characters

$$
\langle\chi,\psi\rangle=\frac1{|G|}\sum_{g\in G}\chi(g)^*\,\psi(g).
$$

The characters of irreps $\chi_a$ satisfy $\langle\chi_a,\chi_b\rangle=\delta_{ab}$. A representation with character $\chi$ then decomposes as $\bigoplus_an_a\rho_a$ with multiplicities

$$
n_a=\langle\chi_a,\chi\rangle ,
$$

and $\langle\chi,\chi\rangle=\sum_an_a^2$, which equals $1$ if and only if the representation is irreducible. This is the usual test of irreducibility. Since $\chi$ is constant on classes, the sum can be written over classes $C$ with weights $|C|$.

## Worked example: $D_3$

The group $D_3\cong S_3$ has three classes, $\{e\}$, $\{r,r^2\}$ (size $2$) and $\{s,sr,sr^2\}$ (size $3$), and three irreps, $A_1$ (trivial), $A_2$ (sign) and $E$ (two-dimensional):

| | $e$ | $2r$ | $3s$ |
|---|---|---|---|
| $A_1$ | 1 | 1 | 1 |
| $A_2$ | 1 | 1 | $-1$ |
| $E$ | 2 | $-1$ | 0 |

Check of orthogonality: $\langle E,E\rangle=\tfrac16(1\cdot4+2\cdot1+3\cdot0)=1$, and $\langle E,A_1\rangle=\tfrac16(2-2+0)=0$. Now consider the permutation representation on the three vertices of a triangle. The identity fixes all three vertices, a rotation fixes none, and a reflection fixes one, so $\chi=(3,0,1)$. The multiplicities are

$$
n_{A_1}=\tfrac16(3+0+3)=1,\quad n_{A_2}=\tfrac16(3+0-3)=0,\quad n_E=\tfrac16(6+0+0)=1 .
$$

Hence the three-dimensional representation is $A_1\oplus E$, and the dimensions add up, $1+2=3$. The $A_1$ part is the symmetric combination of the three vertices.

## Use in physics

Characters predict how a degenerate level splits when the symmetry is lowered: restrict the character of the full group to the subgroup and decompose. They give selection rules for transitions, where a matrix element $\langle f|\hat O|i\rangle$ can be non-zero only if the product representation contains the trivial irrep, which is a test on characters. They are used to count normal modes of molecules and the allowed infrared and Raman lines, as seen for [point groups](point-groups-and-space-groups.md), and to count states in the combination of angular momenta.
