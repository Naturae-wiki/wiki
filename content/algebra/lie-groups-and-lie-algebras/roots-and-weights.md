---
id: algebra/lie-groups-and-lie-algebras/roots-and-weights
title: Roots and weights
summary: Eigenvalue labels of the Cartan generators that classify Lie algebra representations.
prerequisites: [algebra/lie-groups-and-lie-algebras/su3-group]
tags: [roots, weights, cartan-subalgebra]
aliases: [radici e pesi]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

To classify the representations of a Lie algebra one diagonalises as many generators as possible at once and records the eigenvalues. Those eigenvalues are the weights of a state; the weights carried by the generators themselves are the roots. The procedure generalises the way $J_z$ eigenvalues and ladder operators organise angular momentum multiplets.

## Cartan subalgebra and weights

A Cartan subalgebra is a maximal set of mutually commuting Hermitian generators $H_1,\dots,H_r$; the number $r$ is the rank ($r=1$ for $\mathrm{SU}(2)$, $r=2$ for [SU(3)](su3-group.md), $r=N-1$ for $\mathrm{SU}(N)$). In a representation the $H_i$ can be diagonalised simultaneously:

$$
H_i\,|\mu\rangle=\mu_i\,|\mu\rangle .
$$

The vector $\mu=(\mu_1,\dots,\mu_r)$ is the weight of the state $|\mu\rangle$. For $\mathrm{SU}(2)$ with $H=J_z$ the weights are $m=-j,\dots,j$. In particle physics the weights are additive quantum numbers such as $(I_3,Y)$.

## Roots and ladder operators

The remaining generators can be combined into operators $E_\alpha$ satisfying

$$
[H_i,E_\alpha]=\alpha_i\,E_\alpha .
$$

The vector $\alpha$ is a root. The operator $E_\alpha$ shifts weights by $\alpha$: if $H_i|\mu\rangle=\mu_i|\mu\rangle$ then $H_iE_\alpha|\mu\rangle=(\mu_i+\alpha_i)E_\alpha|\mu\rangle$, or the result is zero. For $\mathrm{SU}(2)$, $E_{\pm}=J_\pm$ with roots $\pm1$. Roots occur in pairs $\pm\alpha$, and the number of roots plus the rank equals the dimension of the algebra. Root differences between weights tell how a representation is connected by raising and lowering operators, and every irreducible representation has a unique highest weight.

## Worked example: SU(3)

Use the coordinates $(I_3,Y)$ with $H_1=I_3$ and $H_2=Y$. The three quark states of the fundamental representation have weights

$$
u:\ (\tfrac12,\tfrac13),\qquad d:\ (-\tfrac12,\tfrac13),\qquad s:\ (0,-\tfrac23).
$$

The roots are the differences of these weights, because $E_\alpha$ converts one quark into another:

$$
\pm(1,0)\ (u\leftrightarrow d),\quad \pm(\tfrac12,1)\ (u\leftrightarrow s),\quad \pm(-\tfrac12,1)\ (d\leftrightarrow s).
$$

That makes $6$ roots, and with the rank $2$ one has $6+2=8=\dim\mathrm{SU}(3)$. The adjoint representation, the octet, has exactly these six roots as its nonzero weights and a doubly degenerate weight $(0,0)$ from the Cartan generators themselves. The hexagonal pattern with a double point at the centre is the familiar octet diagram of mesons and baryons. In the three-dimensional representation the weights form a triangle; the antiquarks form the inverted triangle.

## Dimensional check and use

The weights of a representation are unchanged under reflections through the hyperplanes orthogonal to roots (the Weyl group), which for $\mathrm{SU}(3)$ includes the $u\leftrightarrow d$ isospin symmetry and the $d\leftrightarrow s$ and $u\leftrightarrow s$ analogues. Counting weights with multiplicity gives the dimension: $3$ for the triplet, $6+2=8$ for the octet. Roots and weights are the tool used to build multiplets, to find the allowed decays and mass splittings, and to read off which states a gauge boson can connect.
