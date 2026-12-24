---
id: algebra/lie-groups-and-lie-algebras/casimir-operators
title: Casimir operators
summary: Operators built from generators that commute with the whole algebra and label irreducible representations.
prerequisites: [algebra/lie-groups-and-lie-algebras/roots-and-weights]
tags: [casimir, representations, invariants]
aliases: [operatori di Casimir, invarianti di Casimir]
references:
  - title: "Casimir element"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Casimir_element"
    license: "CC-BY-SA-4.0"
    note: "Quadratic Casimir from an invariant bilinear form (Killing form), centrality, constant value on highest-weight modules via ρ, Racah theorem on rank, Casimir (1931)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Casimir operator is a polynomial in the generators of a Lie algebra that commutes with every generator. The prototype is the square of the angular momentum, $\vec J^{\,2}$: rotations change $J_x$, $J_y$ and $J_z$ but leave the length of $\vec J$ alone. Because a Casimir commutes with everything the group can do, Schur's lemma forces it to act as a plain number on each irreducible representation, so its eigenvalue is a label of that representation, just as $j(j+1)$ labels an angular momentum multiplet. Casimirs answer a practical question: given a state, which representation does it belong to, without having to explore the whole multiplet? They are named after the Dutch physicist Hendrik Casimir, who identified them in 1931 while describing the dynamics of rigid bodies.

## Definition and the quadratic Casimir

Let $T_a$, $a=1,\dots,n$, be Hermitian generators with $[T_a,T_b]=\mathrm i f_{abc}T_c$ (sum over repeated indices). A Casimir operator is an element $C$ of the algebra of polynomials in the $T_a$ (the *universal enveloping algebra*) such that $[C,T_a]=0$ for every $a$. It is in general not itself a generator: $\vec J^{\,2}$ is not a rotation.

For a compact simple algebra one can choose the basis so that $\operatorname{tr}(T_aT_b)\propto\delta_{ab}$ in any representation; then the structure constants $f_{abc}$ are totally antisymmetric, and the *quadratic Casimir* is the sum of squares

$$
C_2=\sum_a T_aT_a .
$$

**Proof that it commutes.** Using $[T_b,T_aT_a]=[T_b,T_a]T_a+T_a[T_b,T_a]$,

$$
[T_b,C_2]=\mathrm i f_{bac}\left(T_cT_a+T_aT_c\right).
$$

The factor $f_{bac}$ changes sign when $a$ and $c$ are swapped, while $T_cT_a+T_aT_c$ does not, so the double sum over $a$ and $c$ cancels term by term. In a general basis the same construction reads $C_2=g^{ab}T_aT_b$, with $g^{ab}$ the inverse of an invariant bilinear form such as the Killing form.

**Schur's lemma.** On an irreducible representation, an operator that commutes with all the generators is a multiple of the identity, so $C_2=c_2(R)\,\mathbb 1$ with a number $c_2(R)$ that depends only on the representation $R$.

**How many.** A semisimple algebra of rank $r$ has exactly $r$ independent Casimir operators (a theorem of Racah). For $\mathrm{SU}(2)$, rank $1$, $\vec J^{\,2}$ is the only one; $\mathrm{SU}(N)$, rank $N-1$, has Casimirs of degrees $2,3,\dots,N$. Together their eigenvalues determine the irreducible representation completely.

## Eigenvalue from the highest weight

The eigenvalue is easiest to compute on one convenient state, the highest weight state, because Schur's lemma guarantees the same answer everywhere in the multiplet. For angular momentum, with $\hbar=1$ and $J_\pm=J_x\pm\mathrm iJ_y$,

$$
\vec J^{\,2}=J_-J_++J_z^2+J_z .
$$

On the top state $|j,j\rangle$ the raising operator gives zero, so $\vec J^{\,2}|j,j\rangle=(0+j^2+j)|j,j\rangle$ and the eigenvalue is $j(j+1)$ on every state of the multiplet. The same trick works for any simple algebra, using the Cartan generators and root operators of [roots and weights](roots-and-weights.md): on a representation with highest weight $\lambda$,

$$
c_2(\lambda)=(\lambda,\lambda+2\delta),
$$

where $\delta$ is half the sum of the positive roots and $(\ ,\ )$ is the scalar product in which the Cartan generators are orthonormal. For $\mathrm{SU}(2)$ the only positive root is $1$, so $\delta=\tfrac12$ and $c_2=j(j+1)$ again.

![States of the SU(2) multiplets j = 0 to 2 drawn at the height of their Casimir eigenvalue j(j+1), with the parabola m² below: inside each multiplet J² is the same for every m and, for j > 0, larger than J_z²](../../../figures/algebra/lie-groups-and-lie-algebras/casimir-su2-multiplets.svg)

The figure places every state $|j,m\rangle$ for $j\le2$ at the height of its Casimir eigenvalue: each multiplet is a horizontal row, because $\vec J^{\,2}$ does not care about $m$. The dashed parabola is $J_z^2=m^2$. Even the edge states with $m=\pm j$ sit above it by $j$, the value of $J_x^2+J_y^2$ there: for $j>0$ the angular momentum can never point exactly along an axis.

## Worked example: SU(3)

With $T_a=\lambda_a/2$, the Gell-Mann matrices of [SU(3)](su3-group.md) halved, the Cartan generators are $T_3$ and $T_8$. The positive roots are $(\tfrac12,\tfrac{\sqrt3}2)$, $(\tfrac12,-\tfrac{\sqrt3}2)$ and $(1,0)$, so $\delta=(1,0)$. The quark representation $\mathbf 3$ has highest weight $\lambda=(\tfrac12,\tfrac1{2\sqrt3})$, with $(\lambda,\lambda)=\tfrac14+\tfrac1{12}=\tfrac13$ and $2(\lambda,\delta)=1$, so

$$
c_2(\mathbf 3)=\tfrac13+1=\tfrac43 .
$$

The octet has highest weight $(1,0)$, giving $1+2=3$. In terms of the Dynkin labels $(p,q)$ of a representation, the general result is

$$
c_2(p,q)=\frac{p^2+q^2+pq+3p+3q}{3},
$$

which gives $\tfrac43$ for $\mathbf 3=(1,0)$ and $\bar{\mathbf 3}=(0,1)$, $3$ for $\mathbf 8=(1,1)$, $\tfrac{10}3$ for $\mathbf 6=(2,0)$ and $6$ for $\mathbf{10}=(3,0)$. They can be confirmed by building the representations as explicit matrices (the $\mathbf 6$ and $\mathbf{10}$ as symmetric products of two and three quark triplets) and summing $T_aT_a$, which gives a multiple of the identity in each case.

The quadratic Casimir does not separate $\mathbf 3$ from $\bar{\mathbf 3}$. The cubic Casimir $C_3=d_{abc}T_aT_bT_c$ does, where $d_{abc}$ is the totally symmetric tensor defined by $\{\lambda_a,\lambda_b\}=\tfrac43\delta_{ab}\mathbb 1+2d_{abc}\lambda_c$. Its eigenvalue is

$$
c_3(p,q)=\frac{(p-q)(2p+q+3)(p+2q+3)}{18},
$$

so $c_3(\mathbf 3)=\tfrac{10}9$, $c_3(\bar{\mathbf 3})=-\tfrac{10}9$, and $c_3=0$ for the octet, which is its own conjugate.

## Second example: spin-orbit coupling

Casimirs also evaluate products of two sets of generators. If $\vec J=\vec L+\vec S$, then $\vec J^{\,2}=\vec L^{\,2}+\vec S^{\,2}+2\vec L\cdot\vec S$, so

$$
\vec L\cdot\vec S=\tfrac12\left[j(j+1)-l(l+1)-s(s+1)\right]\hbar^2
$$

on states of definite $j$, built with [Clebsch-Gordan coefficients](clebsch-gordan-coefficients.md). For a $p$ electron ($l=1$, $s=\tfrac12$) this is $+\tfrac12\hbar^2$ for $j=\tfrac32$ and $-\hbar^2$ for $j=\tfrac12$, so a spin-orbit energy $\xi\,\vec L\cdot\vec S/\hbar^2$ splits the level by $\tfrac32\xi$, with the four $j=\tfrac32$ states above and the two $j=\tfrac12$ states below. The weighted mean, $(4\cdot\tfrac12-2\cdot1)/6=0$, vanishes, a useful check: the trace of $\vec L\cdot\vec S$ is zero. More generally consecutive levels of one term are separated by an amount proportional to the larger $j$, the Landé interval rule. This is the algebra behind the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) of hydrogen.

## Checks

- **Dimensions.** $\vec J^{\,2}$ has eigenvalue $j(j+1)\hbar^2$, the dimensions of an angular momentum squared. For a $d$ orbital, $l=2$, $|\vec L|=\sqrt6\,\hbar\approx2.45\,\hbar$, more than the largest $L_z=2\hbar$, as $\vec L^{\,2}\ge L_z^2$ requires.
- **Classical limit.** $j(j+1)=(j+\tfrac12)^2-\tfrac14$, so for large $j$ the eigenvalue approaches the classical $|\vec J|^2$; the extra $j$ is a quantum effect that matters only for small $j$.
- **Trivial representation.** $c_2=0$ for the singlet, since all generators vanish there.
- **Index relation.** Taking the trace of $C_2$ on a representation of dimension $d_R$ gives $c_2(R)\,d_R=T(R)\,n$, with $\operatorname{tr}(T_aT_b)=T(R)\delta_{ab}$ and $n$ the number of generators. For the $\mathbf 3$: $\tfrac43\cdot3=\tfrac12\cdot8=4$.

## Common mistakes

- **Quoting a value without its normalisation.** $c_2=\tfrac43$ for quarks assumes $\operatorname{tr}(T_aT_b)=\tfrac12\delta_{ab}$; rescaling the generators rescales every eigenvalue.
- **Taking one Casimir as a complete label.** For rank above one, a single Casimir can coincide on different representations, as $\mathbf 3$ and $\bar{\mathbf 3}$ show.
- **Reading $j(j+1)$ as $j^2$.** The length of the angular momentum is $\sqrt{j(j+1)}\,\hbar$, not $j\hbar$.

## Uses in physics

The fundamental of $\mathrm{SU}(N)$ has $c_2=(N^2-1)/(2N)$ and the adjoint $c_2=N$. In quantum chromodynamics these are the colour factors $C_F=\tfrac43$ and $C_A=3$: the short-distance potential between a quark and an antiquark in a colour singlet carries $C_F$, while gluon self-interactions carry $C_A$. In relativity the Casimirs of the Poincare group, $P^\mu P_\mu=m^2c^2$ and the square of the Pauli-Lubanski vector, label particles by mass and spin, see [Lorentz and Poincare groups](lorentz-and-poincare-groups.md). Whenever a Hamiltonian is itself a Casimir, its levels are fixed by group theory: a rigid rotor with moment of inertia $I$ has $H=\vec L^{\,2}/(2I)$ and energies $E=\hbar^2l(l+1)/(2I)$, each $(2l+1)$-fold degenerate. Casimirs also appear in the [Wigner-Eckart theorem](wigner-eckart-theorem.md), where $\vec J^{\,2}$ fixes the constant of the projection theorem.
