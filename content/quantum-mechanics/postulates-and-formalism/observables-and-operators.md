---
id: quantum-mechanics/postulates-and-formalism/observables-and-operators
title: Observables and operators
summary: Hermitian operators representing measurable quantities, whose eigenvalues are the possible measurement results.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/dirac-notation
tags: [quantum-mechanics, observables, hermitian-operators, expectation-value]
aliases: [osservabili e operatori, osservabile quantistica]
references:
  - title: Observable
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Observable_(physics)
    license: CC-BY-SA-4.0
    note: "Checked that observables are self-adjoint operators with eigenvalues as outcomes, and that not every self-adjoint operator is a physically meaningful observable."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An observable is a physical quantity that can be measured: an energy, a position, a component of spin. In classical mechanics it is a function of the state, so each state gives it one value. In quantum mechanics it is a linear operator acting on the state space. This page explains why an operator is the right kind of object, why it must be Hermitian, and how possible results, averages and spreads are read from it.

## The idea in words

A measurement of a quantity has a list of possible results, and for each result there are states in which that result is certain. To describe the quantity we therefore need two things: a list of real numbers, and a direction (or a set of directions) in the state space attached to each number. An operator packs both into one object. Its eigenvalues are the numbers and its eigenvectors are the directions.

A general state does not lie along any of these directions. It is a superposition of them, and the squared size of each component is the probability of the corresponding result. The operator is thus a compact table of "results and the states that go with them". Applying the operator to a state is *not* the act of measuring it.

## Precise statement

Let $\mathcal H$ be the [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md) of the system. An **observable** is represented by a self-adjoint [linear operator](../../algebra/linear-algebra/linear-operators.md) $A = A^\dagger$, which means $\langle\phi|A|\psi\rangle = \langle\psi|A|\phi\rangle^*$ for all kets, in the notation of the [Dirac notation](dirac-notation.md) page. In finite dimension *self-adjoint* and *Hermitian* mean the same thing, and the matrix of $A$ equals its conjugate transpose.

If the spectrum is discrete,
$$
A\,|a,k\rangle = a\,|a,k\rangle,\qquad A = \sum_a a\,P_a,\qquad P_a = \sum_k|a,k\rangle\langle a,k|
$$
Here $a$ is an eigenvalue, with the units of the quantity. The index $k$ counts the orthonormal eigenkets that share it, and $P_a$ is the projector onto their span. An eigenvalue with more than one independent eigenket is called **degenerate**. The statements linking this to experiment are:

- the possible results of measuring $A$ are its eigenvalues;
- in the normalized state $|\psi\rangle$, the result $a$ has probability $p(a) = \langle\psi|P_a|\psi\rangle$;
- the mean result, or **expectation value**, is $\langle A\rangle = \langle\psi|A|\psi\rangle$;
- the **spread** (standard deviation) is $\Delta A = \sqrt{\langle A^2\rangle - \langle A\rangle^2}$.

Common examples for a particle of mass $m$ on a line, acting on a wave function $\psi(x)$, are the position $x$ (multiplication by $x$, in metres), the momentum $p = -\mathrm i\hbar\,\frac{\dd}{\dd x}$ (in $\mathrm{kg\,m/s}$) and the energy $H = \frac{p^2}{2m}+V(x)$ (in joules), with $V$ the potential energy.

## Why the operator must be Hermitian

**Hermitian operators have real eigenvalues.** Let $A|a\rangle = a|a\rangle$ with $\langle a|a\rangle = 1$. Then $a = \langle a|A|a\rangle$. Taking the complex conjugate and using $A^\dagger = A$ gives $a^* = \langle a|A^\dagger|a\rangle = \langle a|A|a\rangle = a$, so $a$ is real.

**Different results have orthogonal states.** Let $A|a\rangle = a|a\rangle$ and $A|b\rangle = b|b\rangle$. Evaluate $\langle a|A|b\rangle$ in two ways. Acting to the right gives $b\,\langle a|b\rangle$. The bra form of the first equation is $\langle a|A = a\langle a|$, since $a$ is real, which gives $a\,\langle a|b\rangle$. Subtracting, $(a-b)\langle a|b\rangle = 0$, so $\langle a|b\rangle = 0$ when $a\neq b$. This is what the probabilities require: a system certain to give $a$ has zero probability of giving $b$.

**The converse.** Suppose $\langle\psi|A|\psi\rangle$ is real for every $|\psi\rangle$, as a mean of real results must be. Set $B = A - A^\dagger$; then $\langle\psi|B|\psi\rangle = 0$ for every $|\psi\rangle$. Choose $|\psi\rangle = |u\rangle+|v\rangle$, then $|\psi\rangle = |u\rangle+\mathrm i|v\rangle$. Removing the terms that vanish leaves
$$
\langle u|B|v\rangle + \langle v|B|u\rangle = 0,\qquad \mathrm i\,\langle u|B|v\rangle - \mathrm i\,\langle v|B|u\rangle = 0
$$
Dividing the second equation by $\mathrm i$ and adding the first gives $2\langle u|B|v\rangle = 0$ for all $u,v$. So $B = 0$ and $A = A^\dagger$. Real averages in all states force the operator to be Hermitian.

**Completeness.** Finally, the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) guarantees that the eigenkets of a self-adjoint operator with discrete spectrum, as in any finite dimension, span the space: $\sum_aP_a = \mathbb 1$, so the probabilities of all results add up to one.

## Functions of an observable and the spread

If a measurement of $A$ gives $a$, then we also know that $A^2$ has the value $a^2$. More generally, $f(A) = \sum_a f(a)P_a$ has the same eigenkets and the results $f(a)$. For the square this agrees with the operator product, because $P_aP_b = \delta_{ab}P_a$ removes all cross terms.

The variance can be written as the squared length of a vector:
$$
(\Delta A)^2 = \langle\psi|(A-\langle A\rangle)^2|\psi\rangle = \big\lVert (A-\langle A\rangle)|\psi\rangle\big\rVert^2
$$
Expanding the square gives $\langle A^2\rangle - 2\langle A\rangle^2+\langle A\rangle^2$, the earlier formula. The length is zero only if $A|\psi\rangle = \langle A\rangle|\psi\rangle$. Hence **a state has a definite value of $A$ exactly when it is an eigenstate of $A$**.

## Worked example: a two-state system

Take a system with two orthonormal basis states $|1\rangle$ and $|2\rangle$ whose Hamiltonian, in milli-electronvolts, is
$$
H = \begin{pmatrix}1 & -2\mathrm i\\ 2\mathrm i & 4\end{pmatrix}\unit{meV}
$$
It is Hermitian: the diagonal is real and the off-diagonal entries are complex conjugates.

**Results.** The eigenvalues solve $(1-E)(4-E) - (-2\mathrm i)(2\mathrm i) = E^2-5E = 0$, since $(-2\mathrm i)(2\mathrm i) = 4$. A measurement of the energy therefore gives $0$ or $5\unit{meV}$, never the diagonal entries $1$ or $4$.

**Eigenkets.** Solving $H|e\rangle = E|e\rangle$ in each case gives
$$
|e_0\rangle = \frac{1}{\sqrt5}\begin{pmatrix}2\mathrm i\\1\end{pmatrix},\qquad |e_5\rangle = \frac{1}{\sqrt5}\begin{pmatrix}1\\2\mathrm i\end{pmatrix}
$$
They are orthogonal: $\langle e_0|e_5\rangle = \frac15\big[(-2\mathrm i)(1) + (1)(2\mathrm i)\big] = 0$.

**Statistics in the state $|1\rangle$.** The probabilities are $p(0) = |2\mathrm i|^2/5 = 0.8$ and $p(5) = 1/5 = 0.2$. The mean is $0.8\times0+0.2\times5 = 1\unit{meV}$, equal to the matrix element $\langle1|H|1\rangle$. The mean square is $0.2\times25 = 5\unit{meV^2}$, so $\Delta H = \sqrt{5-1} = 2\unit{meV}$, which is the modulus of the off-diagonal element. In the state $|2\rangle$ the probabilities are exchanged and the mean is $4\unit{meV}$. The diagonal entries of a matrix are thus averages in the basis states, not results.

![Left: mean energy and spread in the states cos θ |e₀⟩ + sin θ |e₅⟩; the spread (dashed) is zero only at the eigenstates, marked by circles, where the mean is 0 or 5 meV. Right: probabilities of the two possible results in the states |1⟩ and |2⟩, with the mean at 1 and 4 meV, values never obtained in a single measurement](../../../figures/quantum-mechanics/postulates-and-formalism/expectation-and-spread.svg)

## Checks

**Reconstruction.** Since one eigenvalue is zero, $H$ must equal $5\unit{meV}\,|e_5\rangle\langle e_5|$. The column $(1, 2\mathrm i)$ times the row $(1, -2\mathrm i)$ gives $\begin{pmatrix}1&-2\mathrm i\\2\mathrm i&4\end{pmatrix}$, as it should.

**Limiting case.** In the figure, as $\theta\to0$ or $\theta\to90^\circ$ the state approaches an eigenstate, the spread tends to zero and the mean tends to an eigenvalue. The spread is largest, $2.5\unit{meV}$, for equal weights at $45^\circ$. A mean always lies between the smallest and the largest eigenvalue, because it is a weighted average.

**Momentum.** The operator $p = -\mathrm i\hbar\,\dd/\dd x$ contains an explicit $\mathrm i$, yet it is Hermitian. Integrating by parts, for functions that vanish at infinity,
$$
\int\phi^*(-\mathrm i\hbar\psi')\,\dd x = \int(-\mathrm i\hbar\phi')^*\,\psi\,\dd x
$$
The minus sign from the integration by parts is compensated by the conjugation of $\mathrm i$. Without the $\mathrm i$, the derivative alone would be anti-Hermitian. Dimensions agree too: $\hbar$ in $\mathrm{J\,s}$ divided by a length is $\mathrm{kg\,m/s}$.

## Common mistakes and limits

- **Thinking that $A|\psi\rangle$ is the state after the measurement.** In the example $H|e_0\rangle = 0$, which is not a state at all. The update after a result uses the projector $P_a$ instead.
- **Taking $\langle A\rangle$ as the expected single result.** It is an average over many identically prepared systems.
- **Multiplying observables freely.** If $A$ and $B$ are Hermitian, $(AB)^\dagger = BA$, so $AB$ is Hermitian only when the two commute. The combination $\frac12(AB+BA)$ always is.
- **Forgetting domains.** In infinite dimension, position, momentum and most energies are [unbounded operators](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md), and self-adjoint is stronger than Hermitian: it also requires $A$ and $A^\dagger$ to have the same domain. Their spectra may be [continuous](../../analysis/distributions-and-function-spaces/continuous-spectrum.md), in which case "eigenkets" such as $|x\rangle$ are not normalizable and probabilities become densities.
- **Assuming that every self-adjoint operator can be measured in practice.** The correspondence also fails for some quantities: time and, in the non-relativistic theory, mass enter as parameters rather than as operators.

## Connections

This page rests on [Hermitian matrices](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md) and [eigenvalues and eigenvectors](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md). What happens to the state when a result is obtained is the subject of *Quantum measurement*. Whether two observables can have definite values together is decided by *Commutators*. The fact that a mean energy cannot lie below the lowest eigenvalue is the basis of the *variational method*.
