---
id: quantum-mechanics/identical-particles/pauli-exclusion-principle
title: Pauli exclusion principle
summary: No two identical fermions can occupy the same quantum state.
prerequisites:
  - quantum-mechanics/identical-particles/symmetrization-postulate
tags: [quantum-mechanics, identical-particles, fermions, exclusion-principle, atomic-structure]
aliases: [principio di esclusione di Pauli, principio di Pauli]
references:
  - title: Pauli exclusion principle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pauli_exclusion_principle
    license: CC-BY-SA-4.0
    note: Checked the 1925 and 1940 dates, the statement and its link with antisymmetry, helium and lithium, the helium search limit, the stability-of-matter papers and the role in compact stars.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Put more and more electrons into an atom, a box or a star, and they do not all settle into the state of lowest energy. Each one-particle state accepts a single electron and is then full. This is the exclusion principle, which Wolfgang Pauli formulated for electrons in 1925 and which holds for every kind of fermion. It gives atoms their shells, keeps the electrons of a metal moving at absolute zero, and is needed to explain why ordinary matter takes up space.

## The idea in words

Think of the one-particle states as seats. Any number of identical bosons can share one seat. Fermions cannot: once a seat is taken, the next fermion must find another, usually one with more energy. A cold collection of fermions therefore fills the seats from the lowest energy upwards, and the last ones to arrive have a large energy although the temperature is zero.

No force pushes the second fermion away. The state with two fermions in the same seat is missing from the list of possible states, because it cannot be antisymmetric. The principle is a consequence of the [symmetrization postulate](symmetrization-postulate.md), not an additional law.

## Precise statement

Let $|\Psi\rangle$ be a state of $N$ identical fermions and let $|\varphi\rangle$ be any normalized one-particle state, with spin included. Define the operator that counts how many particles are in $|\varphi\rangle$,

$$
n_\varphi = \sum_{i=1}^N Q_i,\qquad Q_i = |\varphi\rangle\langle\varphi|\ \text{acting on particle } i
$$

The exclusion principle says that on antisymmetric states the only possible outcomes of a measurement of $n_\varphi$ are $0$ and $1$. In particular $\langle n_\varphi\rangle\le1$. The number $n_\varphi$ is dimensionless.

For electrons in an atom, in the approximation where each electron has its own orbital, a one-particle state is labelled by four quantum numbers: $n$ for the shell, $l$ and $m_l$ for the orbital angular momentum, and $m_s=\pm\tfrac12$ for the spin component. The principle then takes its best-known form: no two electrons of an atom share all four.

## Where it comes from

**Two fermions.** With $|a\rangle$ and $|b\rangle$ orthonormal, the antisymmetric state is $(|a\rangle|b\rangle-|b\rangle|a\rangle)/\sqrt2$. If we let $b = a$ the two terms cancel and nothing is left. A zero vector cannot be normalized, so it describes no state.

In terms of wave functions, let $\xi$ denote position and spin component together. Antisymmetry says $\Psi(\xi_2,\xi_1) = -\Psi(\xi_1,\xi_2)$. Setting $\xi_1=\xi_2=\xi$ gives $\Psi(\xi,\xi) = -\Psi(\xi,\xi)$, so $\Psi(\xi,\xi)=0$: two fermions with the same spin component are never found at the same point.

**The general case.** A state of many interacting fermions need not be a single product made antisymmetric, so the statement about $n_\varphi$ needs its own proof. The operators $Q_i$ are projectors, $Q_i^2 = Q_i$, and they commute because they act on different particles. Take two of them. The product $Q_iQ_j$ projects both particles onto $|\varphi\rangle$. Exchanging two particles that are in the same state changes nothing, so

$$
Q_iQ_j\,\Pi_{ij} = Q_iQ_j
$$

where $\Pi_{ij}$ is the exchange operator. For a fermionic state $\Pi_{ij}|\Psi\rangle = -|\Psi\rangle$. Hence

$$
Q_iQ_j|\Psi\rangle = Q_iQ_j\Pi_{ij}|\Psi\rangle = -Q_iQ_j|\Psi\rangle\quad\Rightarrow\quad Q_iQ_j|\Psi\rangle = 0
$$

Now square the counting operator:

$$
n_\varphi^2|\Psi\rangle = \sum_i Q_i^2|\Psi\rangle + \sum_{i\ne j}Q_iQ_j|\Psi\rangle = n_\varphi|\Psi\rangle
$$

The operator $n_\varphi$ is symmetric in the particles, so it maps antisymmetric states into antisymmetric states. On that space it satisfies $n_\varphi^2 = n_\varphi$. An eigenvalue $\nu$ must obey $\nu^2 = \nu$, so it is $0$ or $1$. The proof uses no Hamiltonian, so it holds with or without interactions.

## Worked example: ten electrons in a box

Place $N = 10$ electrons in a one-dimensional box of length $L = 1.00\unit{nm}$ and ignore their mutual repulsion. The one-particle energies are

$$
E_n = n^2E_1,\qquad E_1 = \frac{h^2}{8m_eL^2} = 0.376\unit{eV}
$$

with $h$ the Planck constant and $m_e$ the electron mass. Each $n$ offers two states, spin up and spin down. In the ground state the ten electrons fill $n = 1$ to $n = 5$ in pairs:

$$
E_\text{tot} = 2\,(1+4+9+16+25)\,E_1 = 110\,E_1 = 41.4\unit{eV}
$$

Ten bosons of the same mass would all sit in $n = 1$, with total energy $10\,E_1 = 3.76\unit{eV}$. The highest occupied level is at $25E_1 = 9.40\unit{eV}$. The smallest excitation moves one electron from $n = 5$ to $n = 6$ and costs $(36-25)E_1 = 4.14\unit{eV}$; every jump from a lower level to $n=5$ or below is blocked because those states are full.

**Degeneracy pressure.** All the energies scale as $1/L^2$, so shrinking the box raises them. The force on a wall is $-\dd E_\text{tot}/\dd L = 2E_\text{tot}/L = 82.7\unit{eV/nm}$, which is $13.3\unit{nN}$, eleven times the $1.2\unit{nN}$ of the bosons. This resistance to compression at zero temperature is called degeneracy pressure.

![Left: ten bosons share the lowest level of a box, while ten electrons fill the levels n = 1 to 5 in pairs of opposite spin. Right: ground-state energy per particle in units of the lowest level; it stays at 1 for bosons and grows with the number of electrons, reaching 11 for ten of them](../../../figures/quantum-mechanics/identical-particles/filling-levels.svg)

## Shells of atoms

For given $n$ the orbital quantum number runs over $l = 0,1,\dots,n-1$, and for each $l$ there are $2l+1$ values of $m_l$. With two spin values, a subshell holds $2(2l+1)$ electrons, that is $2, 6, 10, 14$ for $l = 0,1,2,3$, and a shell holds

$$
\sum_{l=0}^{n-1}2(2l+1) = 2n^2
$$

The two electrons of helium both occupy the $1s$ orbital ($n=1$, $l=0$) with opposite spins. In lithium that orbital is full, so the third electron must go to $n = 2$, where it is much more weakly bound. The chemical similarity of elements in one column of the periodic table follows from this filling. The order in which subshells fill, however, also depends on the repulsion between electrons, which the principle alone does not determine.

## Checks

**Large numbers.** For even $N$ the box energy is $E_\text{tot} = 2E_1\sum_{n=1}^{N/2}n^2 = \tfrac{1}{12}N(N+1)(N+2)E_1$, which gives $110E_1$ for $N = 10$. For large $N$ the energy per electron tends to $N^2E_1/12 = h^2(N/L)^2/96m_e$. It depends only on the density $N/L$, as it should in a large system. Bosons would have a vanishing energy per particle in the same limit.

**One fermion.** For $N = 1$ there are no pairs $i\ne j$, and the principle imposes nothing.

**Dimensions.** $h^2/(m_eL^2)$ has units $\mathrm{J^2\,s^2\,kg^{-1}\,m^{-2}} = \mathrm J$.

**Experiment.** A violation would allow atoms in states that the principle forbids. A search for helium atoms in a forbidden state found none and limited their weight to $5\times10^{-6}$.

## Common mistakes

- **"Two electrons cannot be in the same place."** Two electrons with opposite spins can share an orbital and can be found close together, as in helium. Exclusion concerns the complete state, spin included.
- **Treating it as a force.** There is no exclusion term in the Hamiltonian. The effect on energy and pressure comes from which states are available.
- **Extending it across the universe.** The $1s$ orbital of one hydrogen atom and that of a distant one are different states because they are centred at different points. Both can be occupied with the same spin.
- **Applying it to different particles.** A proton and a neutron, or an electron and a muon, do not exclude each other.
- **Thinking that it depends on the chosen basis.** The proof holds for every $|\varphi\rangle$, so superpositions offer no way around it.

## Limits and connections

The statement in terms of filled levels is exact only when particles do not interact. With interactions, individual levels are an approximation, but $\langle n_\varphi\rangle\le1$ survives. The principle alone also does not prove that matter is stable. Freeman Dyson and Andrew Lenard showed in 1967 that bulk matter held together by electric forces would shrink to a much smaller volume without it, and Elliott Lieb and Walter Thirring gave a simpler proof in 1975.

*Slater determinants* give a systematic way to write states that respect the principle. In three dimensions the filling of levels gives the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md), the simplest model of a metal, and at finite temperature *Fermi-Dirac statistics*. Degeneracy pressure supports *white dwarfs* against gravity and contributes to the support of *neutron stars*.
