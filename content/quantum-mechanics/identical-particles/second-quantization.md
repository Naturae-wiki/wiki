---
id: quantum-mechanics/identical-particles/second-quantization
title: Second quantization
summary: Description of many-particle systems with creation and annihilation operators acting on a Fock space.
prerequisites:
  - quantum-mechanics/identical-particles/symmetrization-postulate
  - quantum-mechanics/one-dimensional-problems/ladder-operators
tags: [quantum-mechanics, identical-particles, fock-space, creation-operators, many-body]
aliases: [seconda quantizzazione, formalismo dei numeri di occupazione]
references:
  - title: Second quantization
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Second_quantization
    license: CC-BY-SA-4.0
    note: Checked the history (Dirac 1927, Jordan and Wigner 1928, Fock 1932), the origin of the name and the action of fermionic operators on empty and filled states.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [symmetrization postulate](symmetrization-postulate.md) first gives each identical particle a label and then forbids every state in which the labels would matter. For two particles this is a small nuisance. For ten electrons an antisymmetrized product has $10! = 3\,628\,800$ terms. Second quantization removes the labels from the start. It describes a state by how many particles occupy each one-particle state, and it writes every observable with operators that add or remove a particle.

## The idea in words

Imagine a hotel register. The first-quantized description lists the guests and the room of each one. If the guests are truly identical, that list contains fictitious information. Only the number of guests in each room is real. The second-quantized description keeps just those numbers.

Physical processes then become simple moves. A particle that passes from room $l$ to room $k$ is removed from $l$ and added to $k$. The operator that removes is written $a_l$, the one that adds is $a_k^\dagger$, and the process is $a_k^\dagger a_l$. For bosons these operators obey the same algebra as the [ladder operators](../one-dimensional-problems/ladder-operators.md) of a harmonic oscillator. The rungs of the ladder are now numbers of particles. For fermions one sign in the algebra changes, and the ladder has only two rungs, empty and full.

The method began with Paul Dirac in 1927 and was developed by Pascual Jordan, who introduced the name, with Eugene Wigner in 1928, and by Vladimir Fock in 1932. The name is misleading, because nothing is quantized twice: this is the ordinary quantum mechanics of identical particles in better notation.

## Precise statement

Choose an orthonormal basis $|k\rangle$, $k = 1,2,\dots$, of one-particle states, spin included. The **occupation-number state** $|n_1,n_2,\dots\rangle$ has $n_k$ particles in the state $|k\rangle$. All these states, for every total number $N = \sum_k n_k$, form an orthonormal basis of the **Fock space**. The state with no particles is the **vacuum** $|0\rangle$. It is a normalized state, not the zero vector.

The **annihilation operators** $a_k$ and their adjoints, the **creation operators** $a_k^\dagger$, are dimensionless and satisfy $a_k|0\rangle = 0$. For bosons

$$
[a_k,a_l^\dagger] = \delta_{kl},\qquad [a_k,a_l] = [a_k^\dagger,a_l^\dagger] = 0
$$

where $[A,B] = AB-BA$. For fermions

$$
\{a_k,a_l^\dagger\} = \delta_{kl},\qquad \{a_k,a_l\} = \{a_k^\dagger,a_l^\dagger\} = 0
$$

where $\{A,B\} = AB+BA$ is the anticommutator. The basis states are

$$
|n_1,n_2,\dots\rangle = \prod_k\frac{(a_k^\dagger)^{n_k}}{\sqrt{n_k!}}\,|0\rangle
$$

with the factors in order of increasing $k$ from left to right. The operator $\hat n_k = a_k^\dagger a_k$ counts the particles in $|k\rangle$.

For bosons $n_k = 0,1,2,\dots$, and $a_k$, $a_k^\dagger$ produce the oscillator factors $\sqrt{n_k}$ and $\sqrt{n_k+1}$. For fermions the anticommutator gives $(a_k^\dagger)^2 = 0$, so $n_k$ is $0$ or $1$. This is the *Pauli exclusion principle*. Moving a fermionic operator into place past the occupied states before $k$ costs one sign for each:

$$
a_k|\dots1_k\dots\rangle = (-1)^{s_k}|\dots0_k\dots\rangle,\qquad s_k = \sum_{j<k}n_j
$$

**Dictionary with labelled states.** The state $a_{k_1}^\dagger\cdots a_{k_N}^\dagger|0\rangle$ stands for $\sqrt{N!}\,S_\pm|k_1\rangle\cdots|k_N\rangle$, where $S_\pm$ is the projector onto symmetric (bosons) or antisymmetric (fermions) states. For two different states this is $(|k\rangle|l\rangle\pm|l\rangle|k\rangle)/\sqrt2$, already normalized. The exchange sign of the wave function has become the sign in the exchange of two creation operators.

## Observables in terms of the operators

**One-body operators.** Kinetic energy or an external potential is a sum $F = \sum_i f(i)$, in which the same operator $f$ acts on each particle $i$. With $f_{kl} = \langle k|f|l\rangle$ the claim is

$$
F = \sum_{kl}f_{kl}\,a_k^\dagger a_l
$$

To prove it, take $f = |k\rangle\langle l|$, since every $f$ is a combination of these. Acting on a product of one-particle states, $F$ replaces each factor $|m\rangle$ in turn by $\delta_{lm}|k\rangle$ and adds the results. Symmetrizing commutes with this, because $F$ treats all particles alike. Now compute, for bosons and for fermions,

$$
[a_k^\dagger a_l,\,a_m^\dagger] = \delta_{lm}\,a_k^\dagger
$$

The bosonic case is the product rule. In the fermionic case $a_k^\dagger a_la_m^\dagger = a_k^\dagger(\delta_{lm}-a_m^\dagger a_l) = \delta_{lm}a_k^\dagger+a_m^\dagger a_k^\dagger a_l$, where two sign changes cancel. So when $a_k^\dagger a_l$ moves to the right through a string of creation operators, it leaves behind a sum of strings in which each $a_m^\dagger$ in turn has become $\delta_{lm}a_k^\dagger$. At the end $a_l|0\rangle = 0$. The two actions coincide.

**Two-body operators.** A pair interaction is $\tfrac12\sum_{i\ne j}v(i,j)$. Let $v_{klmn} = \langle k|\langle l|\,v\,|m\rangle|n\rangle$, where the first factor refers to the first particle. We need the operator $\sum_{i\ne j}(|k\rangle\langle m|)_i(|l\rangle\langle n|)_j$. It is the full double sum minus the terms with $i=j$, that is

$$
a_k^\dagger a_m\,a_l^\dagger a_n-\delta_{ml}\,a_k^\dagger a_n = a_k^\dagger a_l^\dagger a_na_m
$$

The equality follows by exchanging $a_m$ and $a_l^\dagger$, then $a_m$ and $a_n$; for fermions the two signs cancel again. Therefore

$$
V = \frac12\sum_{klmn}v_{klmn}\,a_k^\dagger a_l^\dagger a_na_m
$$

The order $a_na_m$ matters for fermions. With both annihilation operators on the right, $V$ gives zero on any one-particle state, as it must, since a particle does not interact with itself.

**Field operators.** Choosing positions as the one-particle basis gives $\psi(x) = \sum_k\phi_k(x)\,a_k$, where $\phi_k(x) = \langle x|k\rangle$. The operator $\psi^\dagger(x)$ creates a particle at $x$. Completeness of the $\phi_k$ gives $\psi(x)\psi^\dagger(x')\mp\psi^\dagger(x')\psi(x) = \delta(x-x')$, with the upper sign for bosons, and the density of particles is $\psi^\dagger(x)\psi(x)$.

## Worked example: two particles on two sites

Let identical particles live on two sites, such as two neighbouring wells of a potential. The one-particle states are $|1\rangle$ and $|2\rangle$. A particle hops with amplitude $-J$, and each pair on the same site costs an energy $U$:

$$
H = -J\big(a_1^\dagger a_2+a_2^\dagger a_1\big)+\frac U2\sum_{k=1}^2\hat n_k(\hat n_k-1)
$$

**Two bosons.** The states are $|2,0\rangle$, $|1,1\rangle$ and $|0,2\rangle$. The ladder factors give $a_1^\dagger a_2|1,1\rangle = \sqrt2\,\sqrt1\,|2,0\rangle$, so the matrix of $H$ is

$$
\begin{pmatrix}U&-\sqrt2J&0\\-\sqrt2J&0&-\sqrt2J\\0&-\sqrt2J&U\end{pmatrix}
$$

The combination $(|2,0\rangle-|0,2\rangle)/\sqrt2$ has energy $U$. The other two energies solve $E(E-U) = 4J^2$, so $E_\pm = \tfrac U2\pm\sqrt{\tfrac{U^2}4+4J^2}$.

Take $J/h = 100\unit{Hz}$ and $U/h = 200\unit{Hz}$, where $h$ is Planck's constant. The lowest energy is $E_-/h = 100-\sqrt{10\,000+40\,000} = -123.6\unit{Hz}$. In this state the probability of finding one particle on each site is $0.724$, compared with $0.5$ at $U = 0$. Repulsion keeps the particles apart.

**Two fermions with the same spin.** There is one state, $|1,1\rangle$. Hopping would need two particles on one site, and $a_1^\dagger a_2a_1^\dagger a_2^\dagger|0\rangle = 0$ because $(a_1^\dagger)^2 = 0$. The energy is zero for every $J$ and $U$.

![Left: the three states of two bosons on two sites, linked by hopping with matrix element minus the square root of 2 times J, and the single state of two fermions of equal spin. Right: energies against U. The dot marks the lowest boson energy of the example, at U = 2J; the line with squares is the fermion energy](../../../figures/quantum-mechanics/identical-particles/two-site-occupation.svg)

## Checks

**Non-interacting limit.** One particle on two sites has energies $\mp J$. For $U = 0$ the boson formula gives $-2J$, $0$ and $2J$: both particles in the lower state, one in each, both in the upper one. For fermions only "one in each" is allowed, with energy $-J+J = 0$, as found.

**Labelled particles.** The same Hamiltonian written on the four states $|1\rangle|1\rangle,\dots,|2\rangle|2\rangle$ of two labelled particles has eigenvalues $-123.6$, $0$, $200$ and $323.6\unit{Hz}$ times $h$. The eigenvector for $0$ is antisymmetric and the others are symmetric.

**Strong repulsion.** For $U\gg J$ the lowest energy tends to $-4J^2/U$ and the state to $|1,1\rangle$.

## Common mistakes

- **Reading $a^\dagger a$ as the creation of matter.** In the Hamiltonians of this page every term has as many $a^\dagger$ as $a$, so $H$ commutes with the total number. The operators are bookkeeping for transitions.
- **Forgetting the order for fermions.** $a_1^\dagger a_2^\dagger|0\rangle = -a_2^\dagger a_1^\dagger|0\rangle$. The overall sign is a convention, but once an order is chosen it must be kept.
- **Counting only half the pair terms.** The $\tfrac12$ in $V$ is needed because the sum contains each pair twice.
- **Treating $\psi(x)$ as a wave function.** It is an operator that removes a particle at $x$. The wave function of a one-particle state $|\chi\rangle$ is the number $\langle0|\psi(x)|\chi\rangle$.

## Limits and connections

The formalism is exactly equivalent to labelled, symmetrized wave functions when the number of particles is fixed. It does not make the many-body problem easy: the number of occupation states still grows very quickly with particles and sites. Its gain is a compact language in which approximations can be formulated. It is also more general, because Fock space allows superpositions of different particle numbers.

*Slater determinants* are the occupation-number states of fermions in the position representation. The two-site Hamiltonian for bosons is the smallest version of the Bose-Hubbard model, the counterpart of the *Hubbard model* for electrons in condensed matter physics. In relativistic theories, where particles really are created and destroyed, the same operators arise from the modes of a field: see [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md) and [Fock space](../../quantum-field-theory/canonical-quantization/fock-space.md).
