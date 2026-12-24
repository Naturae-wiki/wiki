---
id: quantum-mechanics/identical-particles/symmetrization-postulate
title: Symmetrization postulate
summary: States of identical particles are symmetric for bosons and antisymmetric for fermions.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/postulates-of-quantum-mechanics
tags: [quantum-mechanics, identical-particles, bosons, fermions, exchange-symmetry]
aliases: [postulato di simmetrizzazione, particelle identiche]
references:
  - title: Identical particles
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Identical_particles
    license: CC-BY-SA-4.0
    note: Checked the exchange eigenvalues, the spin-statistics link, the helium isotopes, the counting for two particles in two states, and the remarks on parastatistics and anyons.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two electrons have exactly the same mass, charge and spin, and no experiment can put a mark on one of them. The symmetrization postulate says what this means for the quantum state of several such particles. When two identical particles are exchanged, the state must either stay the same or change sign, and which of the two happens is fixed once and for all by the kind of particle. This one rule adds to the [postulates of quantum mechanics](../postulates-and-formalism/postulates-of-quantum-mechanics.md) a restriction that shapes atoms, metals, lasers and stars.

## The idea in words

In classical mechanics identical objects can still be told apart. We follow each billiard ball along its path, so "ball 1" always means the same ball. In quantum mechanics there are no paths to follow. If two electrons come close together and later one is detected on the left, the question "was it the first or the second?" has no answer that any measurement could reveal.

The formalism nevertheless forces us to write labels, because the state of two particles lives in a [tensor product](../../algebra/linear-algebra/tensor-product.md) with a first and a second factor. The labels are bookkeeping, not physics, and the postulate removes the unphysical information they would carry. It does so by keeping only those states that look the same after the labels are shuffled, up to a sign.

## Precise statement

Let $\mathcal H$ be the state space of one particle, including its spin. For $N$ particles of the same kind the full tensor product is $\mathcal H^{\otimes N}$. The **exchange operator** $\Pi_{ij}$ swaps the states of particles $i$ and $j$; for two particles

$$
\Pi_{12}\,|a\rangle|b\rangle = |b\rangle|a\rangle
$$

where the first ket always refers to particle 1. The postulate states that every physical state $|\Psi\rangle$ satisfies, for all pairs $i\ne j$,

$$
\Pi_{ij}|\Psi\rangle = +|\Psi\rangle\ \text{ (bosons)}\qquad\text{or}\qquad \Pi_{ij}|\Psi\rangle = -|\Psi\rangle\ \text{ (fermions)}
$$

States of the first type are called **symmetric**, those of the second type **antisymmetric**. In terms of wave functions, with $\xi$ standing for position and spin component together, $\Psi(\xi_2,\xi_1) = \pm\Psi(\xi_1,\xi_2)$.

The sign is linked to the spin. Particles of integer spin, such as photons, are bosons; particles of half-integer spin, such as electrons, protons and neutrons, are fermions. In non-relativistic quantum mechanics this link is taken from experiment. In relativistic quantum field theory it is a theorem, the *spin-statistics theorem*, published by Wolfgang Pauli in 1940.

## Where the rule comes from

**Two particles.** If the particles are truly identical, $|\Psi\rangle$ and $\Pi_{12}|\Psi\rangle$ must give the same prediction for every measurement. Assume that they are therefore the same state, that is, the same ket up to a number: $\Pi_{12}|\Psi\rangle = c\,|\Psi\rangle$. Exchanging twice restores the original order, so $\Pi_{12}^2 = \mathbb 1$ and $c^2 = 1$. Hence $c = +1$ or $c = -1$.

**Many particles.** Suppose each exchange multiplies $|\Psi\rangle$ by a number $c_{ij}$. Any pair $(k,l)$ can be reached from $(i,j)$ by first applying a permutation $\sigma$ that brings $k,l$ to the places $i,j$, then exchanging, then undoing $\sigma$: $\Pi_{kl} = \Pi_\sigma^{-1}\Pi_{ij}\Pi_\sigma$. Acting on $|\Psi\rangle$, the number produced by $\Pi_\sigma$ cancels against that of its inverse, and $c_{kl} = c_{ij}$. All pairs share the same sign, so a state cannot be symmetric in one pair and antisymmetric in another.

**The sign never changes.** The Hamiltonian $H$ of identical particles treats them alike, so it commutes with every $\Pi_{ij}$. If $\Pi_{ij}|\Psi\rangle = c|\Psi\rangle$ at one time, then $\Pi_{ij}H|\Psi\rangle = cH|\Psi\rangle$, and the Schrödinger equation only ever adds vectors with the same $c$. Bosons remain bosons.

**What is assumed.** The first step is an assumption, not a proof. For three or more particles $\mathcal H^{\otimes N}$ also contains sets of states that the permutations mix among themselves. Quantum mechanics with such states, called *parastatistics*, is mathematically possible, but no elementary particle is known to need it. This is why the rule is a postulate.

## Building the allowed states

Let $\Pi_\sigma$ be the operator of a permutation $\sigma$ of $N$ objects, and let $\mathrm{sgn}\,\sigma = \pm1$ be its sign, $+1$ for an even number of exchanges and $-1$ for an odd number. Define

$$
S_+ = \frac{1}{N!}\sum_\sigma \Pi_\sigma,\qquad S_- = \frac{1}{N!}\sum_\sigma (\mathrm{sgn}\,\sigma)\,\Pi_\sigma
$$

Multiplying $S_\pm$ by an exchange only reorders the sum, so $\Pi_{ij}S_\pm = S_\pm\Pi_{ij} = \pm S_\pm$. Averaging this over all permutations gives $S_\pm^2 = S_\pm$: these operators are the projectors onto the symmetric and antisymmetric states. The two spaces are orthogonal, since $S_+S_- = (S_+\Pi_{12})S_- = S_+(\Pi_{12}S_-) = -S_+S_-$, which forces $S_+S_- = 0$.

For two particles in orthonormal one-particle states $|a\rangle\ne|b\rangle$ the normalized results are

$$
|\Psi_\pm\rangle = \frac{1}{\sqrt2}\Big(|a\rangle|b\rangle \pm |b\rangle|a\rangle\Big)
$$

For $a = b$ the symmetric state is simply $|a\rangle|a\rangle$, and the antisymmetric combination vanishes. That is the *Pauli exclusion principle*.

**Counting.** With $d$ one-particle states, distinguishable particles have $d^N$ independent states. Bosons have $\binom{d+N-1}{N}$, one for each list of how many particles are in each state. Fermions have $\binom dN$, one for each choice of $N$ different states. For $N = d = 2$ the numbers are $4$, $3$ and $1$. If all allowed states are equally likely, two bosons are found in the same state with probability $2/3$, compared with $1/2$ for distinguishable particles and $0$ for fermions.

## Worked example: two particles in a box

Take a one-dimensional box of length $L = 1.00\unit{nm}$ with one-particle wave functions $\phi_n(x) = \sqrt{2/L}\,\sin(n\pi x/L)$ for $0\le x\le L$. Two particles that do not interact, both with the same spin state, occupy $n = 1$ and $n = 2$. The spin part $|{\uparrow}\rangle|{\uparrow}\rangle$ is symmetric, so the sign falls entirely on the spatial part:

$$
\Psi_\pm(x_1,x_2) = \frac{1}{\sqrt2}\big[\phi_1(x_1)\phi_2(x_2)\pm\phi_2(x_1)\phi_1(x_2)\big]
$$

**Mean squared distance.** Expand $\langle(x_1-x_2)^2\rangle = \langle x_1^2\rangle + \langle x_2^2\rangle - 2\langle x_1x_2\rangle$. The box integrals are $\langle x\rangle_n = L/2$, $\langle x^2\rangle_n = L^2\big(\tfrac13-\tfrac{1}{2\pi^2n^2}\big)$ and $x_{12} = \int_0^L\phi_1\,x\,\phi_2\,\dd x = -16L/9\pi^2$. The cross terms of $|\Psi_\pm|^2$ contribute only to $\langle x_1x_2\rangle$, by $\pm x_{12}^2$, because in the other averages they contain the vanishing integral $\int\phi_1\phi_2\,\dd x$. Hence

$$
\langle(x_1-x_2)^2\rangle_\pm = L^2\Big(\frac16-\frac{5}{8\pi^2}\Big) \mp 2x_{12}^2 = (0.1033\mp0.0649)\,L^2
$$

The root-mean-square distance is $0.196\unit{nm}$ for the symmetric state, $0.321\unit{nm}$ for distinguishable particles (no cross term) and $0.410\unit{nm}$ for the antisymmetric state.

**Which half?** The integral of $\phi_1\phi_2$ over the left half is $4/3\pi = 0.424$. The probability of finding both particles there is $\tfrac14\pm0.424^2$, that is $0.43$ or $0.07$, as the figure shows. No force acts between the particles. The correlation comes from the symmetry alone.

![Two non-interacting particles in the states n = 1 and n = 2 of a box. Left: density of their distance; the symmetric state favours small distances and the antisymmetric one vanishes at zero distance. Right: probability of finding both in the left half, one in each half, or both in the right half](../../../figures/quantum-mechanics/identical-particles/two-particles-in-a-box.svg)

## Checks

**Dimensions.** Both terms in the distance formula are $L^2$ times a pure number, as they must be.

**Particles far apart.** Suppose $|a\rangle$ and $|b\rangle$ are localized in regions that do not overlap, such as two electrons in distant laboratories. Then every cross term contains a product $\phi_a^*(x)\phi_b(x) = 0$. A measurement made in one region gives the same result as if the particles were distinguishable. This is why we may ignore all the other electrons of the universe.

**Three particles, two states.** Here $2^3 = 8$, the symmetric space has dimension $\binom43 = 4$ and the antisymmetric one has dimension $0$. The remaining $4$ dimensions are the mixed-symmetry states that the postulate excludes.

## Common mistakes

- **Symmetrizing only the positions.** The sign applies to the exchange of everything, spin included. Two electrons may have a symmetric spatial part if their spin part is antisymmetric, as in the state $(|{\uparrow}\rangle|{\downarrow}\rangle-|{\downarrow}\rangle|{\uparrow}\rangle)/\sqrt2$.
- **Reading $|a\rangle|b\rangle\pm|b\rangle|a\rangle$ as "we do not know which is which".** It is a superposition with a definite relative sign, whose interference terms are measurable, not a random mixture.
- **Applying the rule to different species.** An electron and a proton are distinguishable, and no symmetry connects them.
- **Forgetting composites.** Exchanging two identical composite particles exchanges all their constituents, giving a factor $-1$ for each fermion inside. A helium-4 atom has $2$ protons, $2$ neutrons and $2$ electrons, six fermions, so it is a boson. Helium-3, with five, is a fermion. The description as a single particle holds as long as the internal structure is not disturbed.

## Limits and connections

The argument above supposes that swapping labels is all an exchange can be. For particles confined to a plane, moving one around the other can matter too, and excitations called *anyons* can acquire phases other than $\pm1$.

The next page, *Pauli exclusion principle*, develops the fermionic case, and *Slater determinants* writes $S_-$ applied to a product as a determinant. *Second quantization* builds the symmetry into the algebra of operators, so that labels never appear. In the statistical mechanics of many particles, the counting above leads to *Bose-Einstein statistics* and *Fermi-Dirac statistics*.
