---
id: algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem
title: Wigner-Eckart theorem
summary: Matrix elements of tensor operators factor into a reduced element and a Clebsch-Gordan coefficient.
prerequisites: [algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients]
tags: [tensor-operators, selection-rules, angular-momentum]
aliases: [teorema di Wigner-Eckart]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Wigner-Eckart theorem separates the geometry of rotations from the physics of an operator. It says that the dependence of a matrix element on the magnetic quantum numbers is completely fixed by [Clebsch-Gordan coefficients](clebsch-gordan-coefficients.md), and that only one number per pair of multiplets, the reduced matrix element, depends on the dynamics. It yields selection rules and ratios of transition rates with no detailed calculation.

## Spherical tensor operators

A spherical tensor operator of rank $k$ is a set of $2k+1$ operators $T^k_q$, $q=-k,\dots,k$, that transforms under rotations like the states $|k,q\rangle$. Equivalently, with the angular momentum operators $J_i$,

$$
[J_z,T^k_q]=\hbar q\,T^k_q,\qquad [J_\pm,T^k_q]=\hbar\sqrt{(k\mp q)(k\pm q+1)}\;T^k_{q\pm1}.
$$

A scalar is $k=0$; the components of a vector $\vec V$ give a $k=1$ tensor with $T^1_{0}=V_z$ and $T^1_{\pm1}=\mp(V_x\pm\mathrm iV_y)/\sqrt2$. A rank-$k$ operator acting on a state of angular momentum $j$ produces a state in the product $k\otimes j$.

## Statement

For states $|\alpha jm\rangle$, where $\alpha$ collects all other quantum numbers, one has (Edmonds' convention)

$$
\langle\alpha'j'm'|T^k_q|\alpha jm\rangle=\langle j\,m;k\,q|j'm'\rangle\,\frac{\langle\alpha'j'\|T^k\|\alpha j\rangle}{\sqrt{2j'+1}} .
$$

The reduced matrix element $\langle\alpha'j'\|T^k\|\alpha j\rangle$ does not depend on $m,m',q$. Normalisations of the reduced element differ between books, so one always has to check the convention. Two consequences follow immediately from the Clebsch-Gordan factor:

- the matrix element vanishes unless $m'=m+q$;
- it vanishes unless $|j-k|\le j'\le j+k$, the triangle rule.

## Worked example: dipole transitions into an s state

Consider a vector operator ($k=1$), such as the electric dipole, between an initial $l=1$ state $|1m\rangle$ and a final $l'=0$ state. The triangle condition is satisfied ($|1-1|\le0\le2$). The condition $m'=m+q$ with $m'=0$ means that $q=-m$: each initial $m$ connects to the final state through exactly one component of the operator. The Clebsch-Gordan coefficient is

$$
\left|\langle1\,m;1\,{-m}|0\,0\rangle\right|=\frac1{\sqrt3}\quad(m=-1,0,1).
$$

With $2j'+1=1$ the three matrix elements have equal magnitude $|\langle0\|T^1\|1\rangle|/\sqrt3$. Hence the three $p\to s$ transitions $m=1,0,-1$ have the same rate, the sum of the squared elements $3\times\tfrac13|\langle0\|T^1\|1\rangle|^2$ gives the total, and rotational symmetry explains why the decay rate of a $p$ level to $s$ does not depend on $m$. Check on dimensions: matrix element and reduced element have the same dimensions as the operator.

## Applications

Selection rules for atomic electric dipole transitions ($\Delta l=\pm1$, $\Delta m=0,\pm1$) come from $k=1$ together with parity, which excludes $\Delta l=0$. Magnetic moments of nuclei and the Landé projection theorem (the statement that within a multiplet $\vec V\propto\vec J$) follow from the case where $T^1$ and $\vec J$ act in the same multiplet, and quadrupole moments from $k=2$. In particle physics the same theorem, applied to isospin, relates the amplitudes of different charge states of a decay to a few reduced amplitudes.
