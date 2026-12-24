---
id: quantum-mechanics/identical-particles/slater-determinants
title: Slater determinants
summary: Antisymmetrized products of single-particle states used to describe many-fermion systems.
prerequisites:
  - quantum-mechanics/identical-particles/pauli-exclusion-principle
tags: [quantum-mechanics, identical-particles, fermions, exchange-interaction, many-body]
aliases: [determinanti di Slater, determinante di Slater]
references:
  - title: Slater determinant
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Slater_determinant
    license: CC-BY-SA-4.0
    note: Checked the 1926 and 1929 dates, the definition and normalization in words, the exchange term for parallel spins only, and the use in the Hartree-Fock method.
  - title: Slater–Condon rules
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Slater%E2%80%93Condon_rules
    license: CC-BY-SA-4.0
    note: Checked in words that one- and two-body operators have no matrix element between determinants that differ in more than two orbitals.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An atom of iron has 26 electrons, and its state must change sign when any two of them are exchanged. Written out as products, the simplest such state has $26!$ terms, about $4\times10^{26}$. A Slater determinant packs all of them into one symbol. It is the simplest state that a set of fermions can have, and it is the starting point of most calculations on atoms, molecules and solids.

## The idea in words

Suppose we have a list of $N$ one-particle states and $N$ fermions to place in them. A product state says "particle 1 is in the first state, particle 2 in the second, and so on". This gives the labels a meaning that they cannot have. The remedy is to add all the ways of assigning the particles to the states, with a plus sign for an even permutation and a minus sign for an odd one.

This recipe, a sum over permutations with signs, is exactly the definition of the determinant of a matrix. Two familiar facts about determinants then become physics. Exchanging two rows changes the sign: this is antisymmetry. A determinant with two equal columns is zero: this is the [Pauli exclusion principle](pauli-exclusion-principle.md).

Werner Heisenberg and Paul Dirac used such determinants in 1926. John Slater introduced them in 1929 as a practical tool for atoms with many electrons, and they carry his name.

## Precise statement

Let $\chi_1,\dots,\chi_N$ be orthonormal one-particle wave functions that include the spin, called **spin-orbitals**. Let $\xi_i$ denote the position and spin component of particle $i$. The **Slater determinant** is

$$
\Psi(\xi_1,\dots,\xi_N)=\frac{1}{\sqrt{N!}}
\begin{vmatrix}
\chi_1(\xi_1)&\chi_2(\xi_1)&\cdots&\chi_N(\xi_1)\\
\chi_1(\xi_2)&\chi_2(\xi_2)&\cdots&\chi_N(\xi_2)\\
\vdots&\vdots&&\vdots\\
\chi_1(\xi_N)&\chi_2(\xi_N)&\cdots&\chi_N(\xi_N)
\end{vmatrix}
$$

Each row belongs to a particle and each column to a spin-orbital. In kets, with the antisymmetrizer $S_-$ of the page [Symmetrization postulate](symmetrization-postulate.md),

$$
|\Psi\rangle=\sqrt{N!}\;S_-\,|\chi_1\rangle|\chi_2\rangle\cdots|\chi_N\rangle
=\frac{1}{\sqrt{N!}}\sum_\sigma(\mathrm{sgn}\,\sigma)\,|\chi_{\sigma(1)}\rangle\cdots|\chi_{\sigma(N)}\rangle
$$

For $N$ particles in three dimensions $|\Psi|^2$ has units $\mathrm{m^{-3N}}$.

**Which states are they?** For fermions that do not interact, a determinant of eigenfunctions of the one-particle Hamiltonian is an exact energy eigenstate, and its energy is the sum of the one-particle energies. With interactions the exact state is in general not a single determinant. Still, the determinants built from a complete set of spin-orbitals form an orthonormal basis of all antisymmetric states, so every state is a sum of determinants.

## Properties and derivations

**Normalization.** The $N!$ products are orthonormal, because two different permutations place at least one particle in two orthogonal states. The norm squared of the sum is therefore $N!$, which the prefactor compensates.

**Freedom of choice.** Replace the occupied spin-orbitals by combinations $\chi'_j=\sum_i\chi_iU_{ij}$ with $U$ a unitary $N\times N$ matrix. The matrix in the determinant is multiplied by $U$, and the determinant by $\det U$, a number of modulus one. The state is the same. A determinant thus describes an occupied *space* of dimension $N$, not a list of privileged orbitals.

**Expectation values.** Let $F$ be an operator that treats all particles alike, so it commutes with $S_-$. Since $S_-^2=S_-$,

$$
\langle\Psi|F|\Psi\rangle=N!\,\langle\chi_1\cdots\chi_N|F\,S_-|\chi_1\cdots\chi_N\rangle
=\sum_\sigma(\mathrm{sgn}\,\sigma)\,\langle\chi_1\cdots\chi_N|F|\chi_{\sigma(1)}\cdots\chi_{\sigma(N)}\rangle
$$

Take a Hamiltonian $H=\sum_ih_i+\sum_{i<j}v_{ij}$, with a one-particle part $h$ and a pair interaction $v$.

- The operator $h_i$ acts on one particle. All the others must be in the same state on both sides, so only the identity permutation survives.
- The operator $v_{ij}$ acts on two particles. The identity survives, and so does the exchange of $i$ and $j$, with sign $-1$.

The result is

$$
\langle H\rangle=\sum_i\langle\chi_i|h|\chi_i\rangle+\sum_{i<j}\left(J_{ij}-K_{ij}\right)
$$

with the **direct** and the **exchange** integrals

$$
J_{ij}=\langle\chi_i\chi_j|v|\chi_i\chi_j\rangle,\qquad K_{ij}=\langle\chi_i\chi_j|v|\chi_j\chi_i\rangle
$$

both energies. $J_{ij}$ is the classical repulsion between two charge clouds. $K_{ij}$ has no classical counterpart. If $v$ does not act on the spin, $K_{ij}$ contains the overlap of the two spin states and vanishes for opposite spins. By the same counting, $H$ has no matrix element between two determinants that differ in more than two spin-orbitals.

**Exchange hole.** The density of a determinant is $\rho(\xi)=\sum_i|\chi_i(\xi)|^2$. Applying the same rule to a pair of positions, the probability density for one particle at $\xi$ and another at $\xi'$ is

$$
\rho_2(\xi,\xi')=\rho(\xi)\rho(\xi')-|\gamma(\xi,\xi')|^2,\qquad \gamma(\xi,\xi')=\sum_i\chi_i(\xi)\chi_i^*(\xi')
$$

At $\xi=\xi'$ the two terms cancel. Around each fermion there is a region from which others with the same spin are missing. Integrating $|\gamma|^2$ over $\xi'$ gives $\rho(\xi)$, so the hole contains exactly one missing particle.

## Worked example: five electrons in a box

Put five electrons of equal spin in a one-dimensional box of length $1\unit{nm}$, in the states $n=1$ to $5$. The left panel of the figure shows the density and what remains when one electron is found at $x=0.4\unit{nm}$. The density at that point is $5.0\unit{nm^{-1}}$, and the density of the other four there is zero. At $0.5\unit{nm}$ it falls from $6.0$ to $4.1\unit{nm^{-1}}$. The integral of the shaded area is $1$. No repulsion has been included.

![Left: density of five equal-spin electrons in a box, and density of the other four when one is found at 0.4 nm; the shaded difference is the exchange hole. Right: first-order energies of helium 1s2s; J raises the level from −68.0 to −56.6 eV, and K splits it into a triplet at −57.8 and a singlet at −55.4 eV](../../../figures/quantum-mechanics/identical-particles/slater-exchange.svg)

## Worked example: helium in the configuration 1s2s

One electron of a helium atom is in the $1s$ orbital and the other in $2s$. Use the orbitals of a single electron around the nucleus of charge $Z=2$. The unit of energy is the hartree, $27.21\unit{eV}$. Without repulsion the energy is

$$
E_0=-\frac{Z^2}{2}\left(1+\frac14\right)=-2.5\ \text{hartree}=-68.0\unit{eV}
$$

The integrals of the Coulomb repulsion between these orbitals are $J=17Z/81$ and $K=16Z/729$ hartree, that is $J=11.42\unit{eV}$ and $K=1.19\unit{eV}$.

**Parallel spins.** The state with both spins up is one determinant, with energy $E_0+J-K=-57.8\unit{eV}$.

**Opposite spins.** There are two determinants, $1s{\uparrow}\,2s{\downarrow}$ and $1s{\downarrow}\,2s{\uparrow}$. Each has the mean energy $E_0+J$, but neither is an eigenstate of the total spin. The repulsion connects them with a matrix element of modulus $K$, and their two combinations have energies $E_0+J\mp K$. The lower one belongs to the same spin triplet as the parallel state. The upper one, at $-55.4\unit{eV}$, is the singlet.

**Comparison.** Spectroscopic data give $-59.19\unit{eV}$ for the triplet and $-58.39\unit{eV}$ for the singlet. The order is correct. With these fixed orbitals the reason is simple: the exchange hole keeps electrons with parallel spins apart and lowers their repulsion. In accurate wave functions the orbitals adjust to the spin state. The $2s$ electron of the triplet is then bound closer to the nucleus, and the triplet lies lower because of this stronger attraction, although its repulsion is slightly larger. The predicted splitting $2K=2.39\unit{eV}$ is three times the measured $0.80\unit{eV}$, because the $2s$ electron actually sees a nucleus screened by the inner one and moves farther out.

## Checks

**Two particles.** For $N=2$ the determinant is $[\chi_1(\xi_1)\chi_2(\xi_2)-\chi_2(\xi_1)\chi_1(\xi_2)]/\sqrt2$, the antisymmetric state already known.

**A particle does not repel itself.** From the definitions $J_{ii}=K_{ii}$, so including $i=j$ in the sum would change nothing.

**Dimensions.** In the box $\gamma$ is in $\mathrm{nm^{-1}}$, so $|\gamma|^2$ and $\rho\rho'$ have the same units.

## Common mistakes

- **Assigning an orbital to an electron.** In a determinant every electron is in every occupied orbital with equal weight.
- **Believing that every antisymmetric state is a determinant.** The helium singlet $1s2s$ needs two.
- **Reading exchange as a new force.** $K$ comes from the ordinary Coulomb repulsion, evaluated in an antisymmetric state.
- **Forgetting the spin.** Two electrons in the same orbital with opposite spins give a nonzero determinant.

## Limits and connections

A single determinant contains the correlation due to antisymmetry, but not the tendency of electrons with opposite spins to avoid each other because of their repulsion. The best single determinant, found by minimizing $\langle H\rangle$ with respect to the orbitals, is the Hartree-Fock approximation. The energy it misses is called correlation energy, and improved methods recover it by adding more determinants.

For a metal the determinant of plane waves is the ground state of the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md). When many determinants are needed, writing permutations becomes impractical, and *Second quantization* replaces them with an algebra of operators.
