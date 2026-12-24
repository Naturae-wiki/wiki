---
id: quantum-mechanics/postulates-and-formalism/postulates-of-quantum-mechanics
title: Postulates of quantum mechanics
summary: The rules linking states, observables, measurement outcomes, probabilities and time evolution.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/dirac-notation
tags: [quantum-mechanics, postulates, born-rule, time-evolution]
aliases: [postulati della meccanica quantistica, assiomi della meccanica quantistica]
references:
  - title: Mathematical formulation of quantum mechanics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mathematical_formulation_of_quantum_mechanics
    license: CC-BY-SA-4.0
    note: "Checked the list of postulates (states as rays, observables, Born rule, state update, evolution, tensor product) and the 1932 date of von Neumann's book."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The postulates of quantum mechanics are the small set of rules that connect the mathematics of [kets and operators](dirac-notation.md) to what happens in a laboratory. They answer five questions. How is the condition of a system described? How is a measurable quantity described? Which values can a measurement give, and how often? What is the state afterwards? How does the state change while nobody measures it? The rules cannot be proved from something deeper within the theory. They are accepted because their consequences agree with experiment.

## The idea in words

In classical mechanics the state of a particle is a list of values, its position and momentum, and a measurement reads a value that was already on the list. In quantum mechanics the state is a vector, and the vector does not contain a definite value for every quantity. What it does contain is a probability for each possible outcome of each possible measurement.

The theory then has two separate rules for change. Between measurements the vector turns smoothly and predictably: the same initial state always leads to the same later state. When a measurement gives a result, the vector is replaced by one that agrees with that result, and which result occurs is random. A typical calculation therefore has three stages: **prepare** a state, let it **evolve**, then **measure** and compute probabilities.

John von Neumann set out a complete formulation of this kind in his 1932 book. Textbooks number and group the rules in different ways, but the content is the same.

## Precise statement

**1. States.** An isolated system is associated with a complex [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md) $\mathcal H$. Its pure state is described by a normalized ket $|\psi\rangle$, with $\langle\psi|\psi\rangle = 1$. The kets $|\psi\rangle$ and $e^{\mathrm i\alpha}|\psi\rangle$, with $\alpha$ real, describe the same state.

**2. Observables.** Every measurable quantity is represented by a self-adjoint operator $A$ on $\mathcal H$. For a discrete spectrum the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) gives
$$
A = \sum_a a\,P_a,\qquad P_aP_b = \delta_{ab}P_a,\qquad \sum_a P_a = \mathbb 1
$$
where the real numbers $a$ are the distinct eigenvalues and $P_a$ is the projector onto the space of eigenvectors with eigenvalue $a$. The eigenvalues are the only possible outcomes of a measurement of $A$, and they carry the units of the quantity.

**3. Probabilities (Born rule).** If the state is $|\psi\rangle$, the outcome $a$ occurs with probability
$$
p(a) = \langle\psi|P_a|\psi\rangle
$$
If only one normalized eigenket $|a\rangle$ belongs to $a$, this is $p(a) = |\langle a|\psi\rangle|^2$.

**4. State update.** Immediately after an ideal measurement with outcome $a$ the state is
$$
|\psi_a\rangle = \frac{P_a|\psi\rangle}{\sqrt{p(a)}}
$$

**5. Time evolution.** While the system is isolated, or acted on only by prescribed external fields, the state obeys the Schrödinger equation
$$
\mathrm i\hbar\,\frac{\dd}{\dd t}|\psi(t)\rangle = H\,|\psi(t)\rangle
$$
where the self-adjoint operator $H$, the Hamiltonian, is the observable for energy, in joules, and $\hbar = 1.054571817\times10^{-34}\unit{J\,s}$ is the reduced Planck constant.

**6. Composite systems.** The state space of a system made of parts $1$ and $2$ is the [tensor product](../../algebra/linear-algebra/tensor-product.md) $\mathcal H_1\otimes\mathcal H_2$. For identical particles only part of this space is allowed, as explained by the *symmetrization postulate*.

For a quantity with a continuous range, such as position, sums become integrals and probabilities become densities: $|\psi(x)|^2\,\dd x$ is the probability of finding a particle between $x$ and $x+\dd x$.

## What follows from the postulates

**The probabilities make sense.** Since $P_a^\dagger = P_a = P_a^2$, we have $p(a) = \langle\psi|P_a^\dagger P_a|\psi\rangle = \lVert P_a|\psi\rangle\rVert^2 \ge 0$. Summing over all outcomes and using $\sum_aP_a = \mathbb 1$ gives $\sum_a p(a) = \langle\psi|\psi\rangle = 1$.

**A global phase cannot be observed.** Replacing $|\psi\rangle$ by $e^{\mathrm i\alpha}|\psi\rangle$ changes $p(a)$ into $e^{-\mathrm i\alpha}e^{\mathrm i\alpha}\langle\psi|P_a|\psi\rangle$, the same number. This is why the first postulate identifies the two kets.

**Averages.** Over many runs on identically prepared systems, the mean outcome tends to
$$
\langle A\rangle = \sum_a a\,p(a) = \langle\psi|\Big(\sum_a a\,P_a\Big)|\psi\rangle = \langle\psi|A|\psi\rangle
$$

**Evolution preserves the norm.** The adjoint of the Schrödinger equation is $-\mathrm i\hbar\frac{\dd}{\dd t}\langle\psi| = \langle\psi|H$, because $H^\dagger = H$. The product rule gives
$$
\frac{\dd}{\dd t}\langle\psi|\psi\rangle = \Big(\frac{\mathrm i}{\hbar}\langle\psi|H\Big)|\psi\rangle + \langle\psi|\Big(-\frac{\mathrm i}{\hbar}H|\psi\rangle\Big) = 0
$$
Total probability stays equal to $1$ at all times.

**Solution for a constant Hamiltonian.** Let $H|n\rangle = E_n|n\rangle$, with orthonormal eigenkets $|n\rangle$ that form a basis, and expand $|\psi(t)\rangle = \sum_n c_n(t)|n\rangle$. Applying $\langle n|$ to the Schrödinger equation gives $\mathrm i\hbar\,\dot c_n = E_nc_n$, whose solution is an exponential. Therefore
$$
|\psi(t)\rangle = \sum_n c_n(0)\,e^{-\mathrm iE_nt/\hbar}\,|n\rangle
$$
Each energy component keeps its weight $|c_n|^2$ and only turns its phase.

## Worked example: an electron spin in a magnetic field

The spin of an electron has a two-dimensional state space with basis $|0\rangle$ (up along $z$) and $|1\rangle$ (down). In a magnetic field $B$ along $z$ the Hamiltonian is
$$
H = \frac{\hbar\omega}{2}\big(|0\rangle\langle0| - |1\rangle\langle1|\big),\qquad \omega = \frac{g\mu_BB}{\hbar}
$$
with $g = 2.00232$ the magnitude of the electron $g$-factor and $\mu_B = 9.27401\times10^{-24}\unit{J/T}$ the Bohr magneton. For $B = 1.00\unit{mT}$ we find $\omega = 1.761\times10^8\unit{rad/s}$, a period $2\pi/\omega = 35.7\unit{ns}$.

**Prepare.** Let the initial state be $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$.

**Evolve.** The energies are $\pm\hbar\omega/2$, so
$$
|\psi(t)\rangle = \frac{1}{\sqrt2}\Big(e^{-\mathrm i\omega t/2}|0\rangle + e^{\mathrm i\omega t/2}|1\rangle\Big)
$$

**Measure.** Take the observable $X = |0\rangle\langle1|+|1\rangle\langle0|$, whose eigenkets are $|\pm\rangle = (|0\rangle\pm|1\rangle)/\sqrt2$ with outcomes $\pm1$. It is the spin along $x$ in units of $\hbar/2$. The Born rule gives
$$
p(+1) = \Big|\tfrac12\big(e^{-\mathrm i\omega t/2}+e^{\mathrm i\omega t/2}\big)\Big|^2 = \cos^2\frac{\omega t}{2}
$$
At $t = 12.0\unit{ns}$, $\omega t = 2.113\unit{rad}$, so $p(+1) = 0.242$, $p(-1) = 0.758$ and the mean is $\langle X\rangle = 0.242-0.758 = -0.516$. No single run gives $-0.516$: every run gives $+1$ or $-1$.

**Update.** If the outcome is $+1$, the state is again $|+\rangle$ and the evolution restarts from there. If it is $-1$, it restarts from $|-\rangle$. The figure shows both possibilities. The jump is the fourth postulate at work, and the smooth curves are the fifth.

![Probability that a measurement of X gives +1, for an electron spin in a field of 1 mT prepared in the state |+⟩. The state evolves smoothly until X is measured at 12 ns, when the probability is 0.24. Afterwards the curve restarts from 1 if the outcome was +1 (solid) or from 0 if it was −1 (dashed)](../../../figures/quantum-mechanics/postulates-and-formalism/evolution-and-measurement.svg)

## Checks

**Dimensions.** In $e^{-\mathrm iE_nt/\hbar}$ the exponent has units $\mathrm{J\cdot s/(J\,s)}$, so it is a pure number. Probabilities are dimensionless because normalized states are.

**Limiting cases.** As $B\to0$, $\omega\to0$ and $p(+1) = 1$ at every time: with no field nothing changes. If the initial state is an energy eigenstate, $|0\rangle$, evolution multiplies it by a global phase only, so no probability ever changes. Such states are called stationary.

**Energy statistics.** In the state $|\psi(t)\rangle$ each energy $\pm\hbar\omega/2$ has probability $1/2$ at all times, so $\langle H\rangle = 0$ is constant, as expected when $H$ does not depend on time.

## Common mistakes

- **Ignoring relative phases.** A global phase is invisible, but the relative phase between components is not. In the example the whole time dependence of $p(+1)$ comes from it.
- **Adding probabilities instead of amplitudes.** When several terms lead to the same final ket, first add the complex amplitudes, then take the squared modulus. Probabilities are added only for orthogonal final kets, as $P_a$ does when an eigenvalue has several eigenkets.
- **Reading a superposition as ignorance.** The state $|+\rangle$ is not "up or down, we do not know which". A random mixture of up and down would give $X=+1$ half of the time, while $|+\rangle$ gives it always at $t=0$.
- **Using the Schrödinger equation through a measurement.** The equation in postulate 5 does not apply to a system coupled to an apparatus, which is neither isolated nor acted on only by a prescribed field.

## Limits and connections

These rules treat pure states and ideal measurements. Systems with classical uncertainty or an environment need the *density matrix*, and imperfect detectors need a wider notion of measurement called a *POVM*. The postulates also do not say what physically counts as a measurement; that question is the *measurement problem*, on which interpretations differ while agreeing on the probabilities.

The page builds on [Dirac notation](dirac-notation.md). The pages *Observables and operators* and *Quantum measurement* develop postulates 2 to 4, and *Schrödinger equation* develops postulate 5.
