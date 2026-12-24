---
id: quantum-mechanics/open-systems/density-matrix
title: Density matrix
summary: Operator describing pure and mixed states, allowing statistical ensembles and subsystems to be treated.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/quantum-measurement
tags: [quantum-mechanics, density-matrix, mixed-states, open-systems]
aliases: [matrice densità, operatore densità, operatore statistico]
references:
  - title: Density matrix
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Density_matrix
    license: CC-BY-SA-4.0
    note: Checked the defining properties, purity criterion, trace rule, Lüders update, Bloch ball, non-unique ensembles, thermal state and the 1927 origin.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A ket describes a quantum system about which we know as much as quantum mechanics allows. Often we know less. An oven emits atoms whose spins point in random directions, or the system of interest is one half of a pair and we have no access to the other half. In both cases no single ket gives the right predictions, but one operator does: the density matrix. It contains the kets as a special case and is the basic object of quantum statistical mechanics and of the theory of open systems.

## The idea in words

Two kinds of uncertainty can appear together. The first is quantum: even with the ket $|\psi\rangle$ known exactly, a measurement usually has several possible outcomes. The second is ordinary ignorance: a source may produce $|\psi_1\rangle$ on some runs and $|\psi_2\rangle$ on others, and we know only how often.

The predictions of quantum mechanics combine both in a simple way. Every probability depends on a ket only through the projector $|\psi\rangle\langle\psi|$, and it depends on that projector linearly. Averaging predictions over our ignorance is therefore the same as averaging the projectors first. The averaged projector is the density matrix $\rho$, and once we have it we can forget the list of kets it came from.

A state that can be written as a single projector is **pure**; any other state is **mixed**. A mixture must not be confused with a superposition. A superposition of $|0\rangle$ and $|1\rangle$ is one definite ket whose components interfere; a mixture gives the same statistics as a source that emits one or the other at random, with no interference between them.

## Precise statement

A **density matrix**, or density operator, on a Hilbert space $\mathcal H$ is a linear operator $\rho$ with three properties:

1. it is self-adjoint, $\rho^\dagger = \rho$;
2. it is positive, $\langle\phi|\rho|\phi\rangle \ge 0$ for every $|\phi\rangle$;
3. it has unit trace, $\mathrm{tr}\,\rho = \sum_n\langle n|\rho|n\rangle = 1$ in any orthonormal basis.

If a source prepares the normalized ket $|\psi_k\rangle$ with probability $p_k$, where $p_k\ge0$ and $\sum_k p_k = 1$, the density matrix is

$$
\rho = \sum_k p_k\,|\psi_k\rangle\langle\psi_k|
$$

The kets $|\psi_k\rangle$ need not be orthogonal. For an [observable](../postulates-and-formalism/observables-and-operators.md) $A$ whose eigenvalue $a$ has projector $P_a$, the mean value, the probability of the outcome $a$ and the state after that outcome of an ideal projective [measurement](../postulates-and-formalism/quantum-measurement.md) are

$$
\langle A\rangle = \mathrm{tr}(\rho A),\qquad p(a) = \mathrm{tr}(\rho P_a),\qquad \rho \to \frac{P_a\,\rho\,P_a}{\mathrm{tr}(\rho P_a)}
$$

The matrix $\rho$ is dimensionless for a discrete basis, so $\mathrm{tr}(\rho A)$ has the units of $A$. Its diagonal entries $\rho_{nn}$ are the **populations**, the probabilities of finding the system in the basis states. Its off-diagonal entries are the **coherences**, which carry interference between basis states.

## Where the rules come from

**The trace rule.** On the runs that prepare $|\psi_k\rangle$ the mean of $A$ is $\langle\psi_k|A|\psi_k\rangle$. Averaging over runs and inserting the [completeness relation](../postulates-and-formalism/dirac-notation.md) $\sum_n|n\rangle\langle n| = \mathbb 1$,

$$
\langle A\rangle = \sum_k p_k\langle\psi_k|A|\psi_k\rangle = \sum_{k,n}p_k\langle\psi_k|A|n\rangle\langle n|\psi_k\rangle = \sum_n\langle n|\Big(\sum_k p_k|\psi_k\rangle\langle\psi_k|\Big)A|n\rangle = \mathrm{tr}(\rho A)
$$

In the third step the two numbers in each term were exchanged. Choosing $A = P_a$ gives $p(a)$.

**The three properties.** Each projector is self-adjoint and the $p_k$ are real, so $\rho^\dagger = \rho$. Positivity follows from $\langle\phi|\rho|\phi\rangle = \sum_k p_k|\langle\phi|\psi_k\rangle|^2 \ge 0$. The trace is $\sum_k p_k\langle\psi_k|\psi_k\rangle = 1$. Conversely, any operator with the three properties is the density matrix of some source: by the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) $\rho = \sum_j\lambda_j|j\rangle\langle j|$ with orthonormal eigenkets, and positivity and unit trace make the $\lambda_j$ a set of probabilities.

**The purity test.** Since $\mathrm{tr}\,\rho^2 = \sum_j\lambda_j^2$ and $0\le\lambda_j\le1$, we have $\lambda_j^2\le\lambda_j$ and so $\mathrm{tr}\,\rho^2\le1$. Equality requires every $\lambda_j$ to be $0$ or $1$; because they add to one, exactly one of them is $1$. Therefore $\mathrm{tr}\,\rho^2 = 1$ if and only if the state is pure. In dimension $d$ the smallest value is $1/d$, reached by the maximally mixed state $\mathbb 1/d$.

**Measurement update.** Given outcome $a$, the ket $|\psi_k\rangle$ becomes $P_a|\psi_k\rangle$ up to normalization, and Bayes' rule changes its probability from $p_k$ to $p_k\langle\psi_k|P_a|\psi_k\rangle/p(a)$. The normalization factor of the ket cancels the factor $\langle\psi_k|P_a|\psi_k\rangle$, and the sum over $k$ gives $P_a\rho P_a/p(a)$.

**Time evolution.** Each ket obeys the Schrödinger equation $\mathrm i\hbar\,\frac{\dd}{\dd t}|\psi_k\rangle = H|\psi_k\rangle$ with Hamiltonian $H$, and its bra obeys $-\mathrm i\hbar\,\frac{\dd}{\dd t}\langle\psi_k| = \langle\psi_k|H$. The product rule gives the **von Neumann equation**

$$
\frac{\dd\rho}{\dd t} = -\frac{\mathrm i}{\hbar}\,(H\rho - \rho H)
$$

It holds for an isolated system. A system exchanging energy or information with its surroundings needs extra terms.

**Subsystems.** Let a pair be in the pure state $|\Psi\rangle = \sum_{i,a}c_{ia}|i\rangle|a\rangle$ in the [tensor product](../../algebra/linear-algebra/tensor-product.md) of two spaces. An observable $A$ of the first part alone has mean $\sum_{i,j,a}c_{ia}^*c_{ja}\langle i|A|j\rangle$. This equals $\mathrm{tr}(\rho A)$ with $\rho_{ji} = \sum_a c_{ja}c_{ia}^*$. So a part of a system in a pure state is itself described by a density matrix, generally a mixed one, although nobody is ignorant of the state of the whole.

## Worked example: a mixture of non-orthogonal states

A source emits a two-state system in $|0\rangle$ with probability $3/4$ and in $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$ with probability $1/4$. In the basis $|0\rangle,|1\rangle$,

$$
\rho = \frac34\begin{pmatrix}1&0\\0&0\end{pmatrix} + \frac14\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&\tfrac12\end{pmatrix} = \begin{pmatrix}0.875&0.125\\0.125&0.125\end{pmatrix}
$$

The purity is $\mathrm{tr}\,\rho^2 = 0.875^2 + 0.125^2 + 2(0.125)^2 = 0.8125$, so the state is mixed. The probability of finding it in $|+\rangle$ is $\langle+|\rho|+\rangle = \tfrac12(0.875+0.125+2\cdot0.125) = 0.625$, which agrees with the direct count $\tfrac34\cdot\tfrac12 + \tfrac14\cdot1$.

The eigenvalues solve $\lambda^2 - \lambda + 0.09375 = 0$ and are $0.895$ and $0.105$. A different source, emitting the two orthogonal eigenkets of $\rho$ with these probabilities, has the same density matrix. No measurement on the emitted systems can tell the two sources apart.

**The Bloch ball.** Any two-state density matrix can be written with the Pauli matrices $X, Y, Z$ as

$$
\rho = \tfrac12\,(\mathbb 1 + r_xX + r_yY + r_zZ),\qquad \mathrm{tr}\,\rho^2 = \tfrac12\,(1+|\vec r|^2)
$$

where $r_x = \mathrm{tr}(\rho X)$ and similarly for the others. The eigenvalues are $(1\pm|\vec r|)/2$, so positivity means $|\vec r|\le1$. In the example $\vec r = (0.25, 0, 0.75)$, of length $0.791$. For a measurement along a unit vector $\vec n$, the probability of the outcome $+1$ is $\tfrac12(1+\vec r\cdot\vec n)$.

![Left: section of the Bloch ball. The mixture ρ of the example lies on the solid chord between |0⟩ and |+⟩ and also on the dashed diameter between its eigenstates, so two different sources give the same ρ. Right: probability of the outcome +1 along a rotating axis; it swings from 0 to 1 only for a pure state, and stays at 1/2 for the maximally mixed state](../../../figures/quantum-mechanics/open-systems/bloch-disc-and-mixtures.svg)

## Checks and a thermal example

**Pure-state limit.** With a single term, $\rho = |\psi\rangle\langle\psi|$ and $\mathrm{tr}(\rho A) = \langle\psi|A|\psi\rangle$, the usual rule. The overall phase of $|\psi\rangle$ cancels in $\rho$, as it should, since it has no observable effect.

**Superposition against mixture.** The pure state $|+\rangle\langle+|$ and the equal mixture $\mathbb 1/2$ of $|0\rangle$ and $|1\rangle$ have the same populations, $1/2$ and $1/2$. They differ in the coherences, and a measurement of $X$ separates them: it gives $+1$ always for the first and only half the time for the second.

**Thermal equilibrium.** A system in equilibrium with a bath at absolute temperature $T$ is described by $\rho = e^{-H/k_\text{B}T}/Z$, with $Z = \mathrm{tr}\,e^{-H/k_\text{B}T}$ and $k_\text{B}$ the Boltzmann constant. For an electron spin in a field of $1\unit{T}$ the two levels are $1.16\times10^{-4}\unit{eV}$ apart. At $300\unit{K}$ the length of the Bloch vector is $0.0022$, almost the centre of the ball; at $1\unit{K}$ it is $0.587$. As $T\to0$ it tends to $1$, the pure ground state.

## Common mistakes

- **Reading a mixture as a superposition.** Adding kets and adding projectors are different operations. Only the first produces coherences between the states that were added.
- **Taking the ensemble as physical.** The matrix $\rho$ does not reveal which kets were mixed. Statements such as "each atom is really in one of the eigenstates of $\rho$" go beyond what $\rho$ says, and they fail for a part of an entangled pair.
- **Judging mixedness from the off-diagonal entries.** They depend on the basis. Every $\rho$ is diagonal in its own eigenbasis, including a pure one. The purity $\mathrm{tr}\,\rho^2$ is basis-independent.
- **Confusing the sign of the evolution.** The von Neumann equation has the opposite sign to the Heisenberg equation for an observable, because $\rho$ is a state.

## Connections

John von Neumann introduced the formalism in 1927, and Lev Landau arrived at it independently in the same year. This page extends the rules of [quantum measurement](../postulates-and-formalism/quantum-measurement.md) from kets to mixed states. The recipe for subsystems becomes the *partial trace*, on which *entanglement* and *decoherence* rest, and the eigenvalues of $\rho$ define the *von Neumann entropy*. In statistical mechanics $\rho$ takes the place of the probability density on [phase space](../../statistical-mechanics/foundations/phase-space-statistics.md). With a variable number of particles it leads to *Bose-Einstein statistics* and *Fermi-Dirac statistics*.
