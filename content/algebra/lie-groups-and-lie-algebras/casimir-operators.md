---
id: algebra/lie-groups-and-lie-algebras/casimir-operators
title: Casimir operators
summary: Operators built from generators that commute with the whole algebra and label irreducible representations.
prerequisites: [algebra/lie-groups-and-lie-algebras/roots-and-weights]
tags: [casimir, representations, invariants]
aliases: [operatori di Casimir]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Casimir operator is a combination of the generators of a Lie algebra that commutes with every generator. By Schur's lemma it is a multiple of the identity on each irreducible representation, so its eigenvalue acts as a label of that representation, much like $j(j+1)$ labels angular momentum multiplets.

## Quadratic Casimir

For a Lie algebra with generators $T_a$ normalised by $\operatorname{tr}(T_aT_b)\propto\delta_{ab}$, the quadratic Casimir is the sum of squares

$$
C_2=\sum_a T_aT_a .
$$

It commutes with each generator because $[T_b,\sum_aT_aT_a]=\sum_a\left(f_{bac}T_cT_a+f_{bac}T_aT_c\right)$ and $f_{bac}$ is antisymmetric in $a,c$ while $T_cT_a+T_aT_c$ is symmetric, so the sum vanishes. Schur's lemma then gives $C_2=c\,\mathbb 1$ on any irreducible representation, with $c$ a number depending only on the representation. Semisimple algebras of rank $r$ have $r$ independent Casimir operators (of different degrees); for $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ one needs degree two, and for $\mathrm{SU}(3)$ also degree three.

## Angular momentum

For $\mathrm{SO}(3)$ or [SU(2)](su2-group.md), with $[J_i,J_j]=\mathrm i\epsilon_{ijk}J_k$ and $\hbar=1$,

$$
\vec J^{\,2}=J_x^2+J_y^2+J_z^2 ,\qquad \vec J^{\,2}=j(j+1)\,\mathbb 1\ \text{ on the spin-}j\text{ multiplet}.
$$

Restoring $\hbar$, the eigenvalue is $j(j+1)\hbar^2$ (dimension of angular momentum squared). **Example:** for an electron in a hydrogen $d$ orbital, $l=2$, one finds $\vec L^{\,2}=6\hbar^2$, so $|\vec L|=\sqrt6\,\hbar\approx2.45\,\hbar$, which exceeds the maximum $L_z=2\hbar$, as it must since $\vec L^{\,2}\ge L_z^2$. The fact that $\vec L^{\,2}$ commutes with the Hamiltonian of any central potential is why $l$ is a good quantum number.

## SU(N) and SU(3)

In the fundamental representation of $\mathrm{SU}(N)$ with $\operatorname{tr}(T_aT_b)=\tfrac12\delta_{ab}$ one finds $C_2=(N^2-1)/(2N)$, and in the adjoint representation $C_2=N$. For $\mathrm{SU}(3)$, a representation labelled $(p,q)$ (the numbers of fundamental and conjugate-fundamental indices in its highest weight) has

$$
C_2(p,q)=\frac{p^2+q^2+pq+3p+3q}{3}.
$$

Check: $(1,0)$ gives $4/3$, the quark value; $(0,1)$ the same; $(1,1)$ gives $9/3=3$, equal to $N$, as it must for the octet (the adjoint); $(0,0)$ gives $0$, the singlet. For $\mathrm{SU}(2)$ the analogue is $C_2=j(j+1)$ with $j=\tfrac12$ giving $3/4=(2^2-1)/4$, consistent with the general formula.

## Uses in physics

The Casimir eigenvalue controls the strength of gauge couplings: in quantum chromodynamics the force between a colour-triplet quark and antiquark in a singlet at short distance scales with $C_F=4/3$, while gluon self-interaction involves $C_A=3$. In relativistic physics the Casimirs of the Poincare group, $P^\mu P_\mu$ and the Pauli-Lubanski squared, label the mass and spin of particles. Casimirs also fix the energy levels of rotors: a rigid rotor with moment of inertia $I$ has $E=\hbar^2l(l+1)/(2I)$.
