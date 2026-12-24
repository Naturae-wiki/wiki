---
id: quantum-mechanics/postulates-and-formalism/dirac-notation
title: Dirac notation
summary: Bra-ket notation for quantum states and linear operators on a Hilbert space.
prerequisites: []
tags: [quantum-mechanics, dirac-notation, hilbert-space, linear-algebra]
aliases: [notazione di Dirac, notazione bra-ket]
references:
  - title: Bra–ket notation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bra%E2%80%93ket_notation
    license: CC-BY-SA-4.0
    note: Checked the 1939 origin, the name from "bracket", the adjoint rules, outer products, the completeness relation and the listed pitfalls.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Quantum mechanics describes the state of a system by a vector in a complex [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md), and its measurable quantities by linear operators acting on that space. Dirac notation is a compact way of writing these objects that does not commit to any particular basis. A state is written $|\psi\rangle$ whether we later choose to describe it by a column of numbers, by a wave function of position, or by a wave function of momentum. The notation also makes the most common manipulations, such as taking components, changing basis and building operators out of vectors, almost mechanical: the symbols fit together like pieces that only join one way.

## The idea in words

Paul Dirac introduced the notation in a short paper in 1939 and used it in later editions of his textbook. The name comes from splitting the word *bracket*. The inner product of two states, written $\langle\phi|\psi\rangle$, is a "bra-ket"; its left half $\langle\phi|$ is a *bra* and its right half $|\psi\rangle$ is a *ket*.

The picture to keep in mind is ordinary linear algebra in $\mathbb C^N$. A ket is a column vector. A bra is a row vector, the conjugate transpose of some column. Putting a bra to the left of a ket multiplies a row by a column and gives a single complex number. Putting a ket to the left of a bra multiplies a column by a row and gives a square matrix, which is an operator. The figure shows both products, together with the geometric meaning of the components of a ket.

![Left: a ket |ψ⟩ = 0.6|0⟩ + 0.8|1⟩ against two orthonormal bases; each component ⟨n|ψ⟩ is the length of the projection onto a basis direction. Right: in a basis a bra is a row and a ket a column, so ⟨φ|ψ⟩ is a number and |ψ⟩⟨φ| is a matrix](../../../figures/quantum-mechanics/postulates-and-formalism/bra-ket-components.svg)

The label inside the ket is only a name. It may be a Greek letter, a quantum number such as $|n\rangle$, an eigenvalue such as $|x\rangle$, or a word such as $|\uparrow\rangle$. What carries the mathematics is the vector, not the label.

## Precise statement

Let $\mathcal H$ be a complex Hilbert space with inner product $\langle\cdot,\cdot\rangle$, linear in the second argument and conjugate-linear in the first, the convention of the [inner product](../../algebra/linear-algebra/inner-product.md) page.

- A **ket** $|\psi\rangle$ is an element of $\mathcal H$.
- A **bra** $\langle\phi|$ is a continuous linear functional on $\mathcal H$, that is an element of the [dual space](../../algebra/linear-algebra/dual-spaces.md) $\mathcal H^*$. By the Riesz representation theorem each such functional comes from exactly one vector $|\phi\rangle$, through $\langle\phi|\,(|\psi\rangle) = \langle\phi,\psi\rangle$. We write the result as $\langle\phi|\psi\rangle$.
- The map $|\phi\rangle\mapsto\langle\phi|$ is conjugate-linear: the bra of $a|\phi\rangle$ is $a^*\langle\phi|$. This is the **dagger** operation, $\langle\phi| = (|\phi\rangle)^\dagger$.
- For a [linear operator](../../algebra/linear-algebra/linear-operators.md) $A$, the **matrix element** $\langle\phi|A|\psi\rangle$ means $\langle\phi|$ applied to the ket $A|\psi\rangle$. The bra of $A|\psi\rangle$ is $\langle\psi|A^\dagger$, where $A^\dagger$ is the adjoint, defined by $\langle\phi|A^\dagger|\psi\rangle = \langle\psi|A|\phi\rangle^*$.
- The **outer product** $|\psi\rangle\langle\phi|$ is the operator that sends $|\chi\rangle$ to $|\psi\rangle\,\langle\phi|\chi\rangle$: it projects onto the "direction" $\phi$ and points the result along $\psi$.
- If $\{|n\rangle\}$ is an orthonormal basis, $\langle m|n\rangle = \delta_{mn}$, then
$$
\sum_n |n\rangle\langle n| = \mathbb 1
$$
which is the **completeness relation** or resolution of the identity.

Kets and bras carry whatever units the state carries. Normalized states of a discrete system are dimensionless; the position eigenkets $|x\rangle$ below have units of $\mathrm{m^{-1/2}}$, so that $\langle x|\psi\rangle$, a wave function, has the units of a probability amplitude per square root of length.

## Where the rules come from

None of the rules is a new postulate: each follows from linearity and the definition of the inner product.

**Components.** Expand a ket in an orthonormal basis, $|\psi\rangle = \sum_n c_n|n\rangle$. Apply the bra $\langle m|$ to both sides. Because a bra is linear, $\langle m|\psi\rangle = \sum_n c_n\langle m|n\rangle = \sum_n c_n\delta_{mn} = c_m$. So the $m$-th component is the bracket $\langle m|\psi\rangle$, and the expansion reads
$$
|\psi\rangle = \sum_n |n\rangle\langle n|\psi\rangle
$$
Since this holds for every $|\psi\rangle$, the operator $\sum_n|n\rangle\langle n|$ acts as the identity. That is the completeness relation: it is nothing more than "a vector equals the sum of its projections".

**Inserting the identity.** The relation can be placed between any two pieces of an expression. For an inner product, $\langle\phi|\psi\rangle = \sum_n\langle\phi|n\rangle\langle n|\psi\rangle = \sum_n \phi_n^*\psi_n$, where $\phi_n = \langle n|\phi\rangle$ and we used $\langle\phi|n\rangle = \langle n|\phi\rangle^*$. This is the familiar row-times-column formula. For an operator, inserting the identity on both sides gives
$$
A = \sum_{m,n}|m\rangle\langle m|A|n\rangle\langle n| = \sum_{m,n} A_{mn}\,|m\rangle\langle n|
$$
so the numbers $A_{mn} = \langle m|A|n\rangle$ are the entries of the matrix of $A$ in this basis. Applying $A$ to a ket and taking components gives $\langle m|A|\psi\rangle = \sum_n A_{mn}\psi_n$, matrix times column.

**The adjoint.** Taking the dagger of $A_{mn}$ gives $\langle m|A|n\rangle^* = \langle n|A^\dagger|m\rangle$, so the matrix of $A^\dagger$ is the conjugate transpose of the matrix of $A$. An operator with $A^\dagger = A$ is self-adjoint (Hermitian in finite dimension); these are the operators that represent observables, and the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) writes them as $A = \sum_a a\,|a\rangle\langle a|$ over an orthonormal basis of eigenkets when the spectrum is discrete. The dagger reverses the order of a product and conjugates numbers: $(c\,|\psi\rangle\langle\phi|\,B)^\dagger = c^*\,B^\dagger|\phi\rangle\langle\psi|$.

**Projectors.** For a normalized ket, $P_\psi = |\psi\rangle\langle\psi|$ satisfies $P_\psi^2 = |\psi\rangle\langle\psi|\psi\rangle\langle\psi| = P_\psi$ and $P_\psi^\dagger = P_\psi$, the two properties that define an orthogonal projector. Its trace is $\sum_n\langle n|\psi\rangle\langle\psi|n\rangle = \sum_n|\langle n|\psi\rangle|^2 = 1$.

## Worked example: a two-state system

Take a two-dimensional space with orthonormal basis $|0\rangle$, $|1\rangle$ (for a spin one-half these would be "up" and "down" along $z$) and the state
$$
|\psi\rangle = \tfrac35|0\rangle + \tfrac{4\mathrm i}{5}|1\rangle
$$
**Normalization.** The bra is $\langle\psi| = \tfrac35\langle0| - \tfrac{4\mathrm i}{5}\langle1|$; note the sign change from conjugating $\mathrm i$. Then $\langle\psi|\psi\rangle = \tfrac{9}{25} + \tfrac{16}{25} = 1$.

**Another basis.** Define $|\pm\rangle = (|0\rangle\pm|1\rangle)/\sqrt2$. The components of $|\psi\rangle$ along them are
$$
\langle+|\psi\rangle = \frac{1}{\sqrt2}\Big(\frac35 + \frac{4\mathrm i}{5}\Big) = \frac{3+4\mathrm i}{5\sqrt2},\qquad \langle-|\psi\rangle = \frac{3-4\mathrm i}{5\sqrt2}
$$
Their squared moduli are $25/50 = 0.5$ each, and they add to $1$, as the completeness relation $|+\rangle\langle+| + |-\rangle\langle-| = \mathbb 1$ requires.

**Operators from outer products.** Build three operators:
$$
Z = |0\rangle\langle0| - |1\rangle\langle1|,\quad X = |0\rangle\langle1| + |1\rangle\langle0|,\quad Y = -\mathrm i\,|0\rangle\langle1| + \mathrm i\,|1\rangle\langle0|
$$
Their matrices are the three Pauli matrices. Each is self-adjoint: for $Y$, the dagger of $-\mathrm i|0\rangle\langle1|$ is $+\mathrm i|1\rangle\langle0|$, which is the other term. The expectation values follow from a few brackets. With $\psi_0 = 3/5$ and $\psi_1 = 4\mathrm i/5$,
$$
\langle\psi|Z|\psi\rangle = |\psi_0|^2 - |\psi_1|^2 = -0.28,\quad
\langle\psi|X|\psi\rangle = 2\,\mathrm{Re}(\psi_0^*\psi_1) = 0,\quad
\langle\psi|Y|\psi\rangle = 2\,\mathrm{Im}(\psi_0^*\psi_1) = 0.96
$$
The value $0$ for $X$ agrees with the equal weights $0.5$ found for $|+\rangle$ and $|-\rangle$, which are the eigenkets of $X$ with eigenvalues $+1$ and $-1$: $0.5\cdot(+1) + 0.5\cdot(-1) = 0$.

## Checks

**A pure-state identity.** For any normalized state of a two-state system, $\langle X\rangle^2 + \langle Y\rangle^2 + \langle Z\rangle^2 = 1$. Here $0^2 + 0.96^2 + 0.28^2 = 0.9216 + 0.0784 = 1$, which confirms the arithmetic above, including the signs from conjugation.

**Shapes.** Every valid expression reads as a well-formed product. A bra followed by a ket is a number, a ket followed by a bra is an operator, an operator followed by a ket is a ket. An expression such as $|\psi\rangle|\phi\rangle$ is not a product in $\mathcal H$ at all; it means a vector in the [tensor product](../../algebra/linear-algebra/tensor-product.md) of two spaces, as used for systems of several particles. Something like $\langle\phi|\,\langle\psi|$ with nothing in between has no meaning in a single space.

**Continuous limit.** For a particle on a line the basis is labelled by position: $\langle x|x'\rangle = \delta(x-x')$ with the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md), and completeness becomes $\int|x\rangle\langle x|\,\dd x = \mathbb 1$. The sum of the discrete case turns into an integral, and the wave function is the component $\psi(x) = \langle x|\psi\rangle$. Inserting the identity gives $\langle\phi|\psi\rangle = \int\phi^*(x)\psi(x)\,\dd x$, the usual $L^2$ inner product. The units check: $\delta(x-x')$ has units $\mathrm{m^{-1}}$, so each $|x\rangle$ has $\mathrm{m^{-1/2}}$, and $\int|x\rangle\langle x|\,\dd x$ is dimensionless, as the identity must be.

## Common mistakes

- **Forgetting to conjugate.** The bra of $a|\phi\rangle$ is $a^*\langle\phi|$, not $a\langle\phi|$. In the example, dropping the conjugate would give $\langle\psi|\psi\rangle = 9/25 - 16/25$, a negative "norm".
- **Treating the label as the vector.** $|1\rangle + |2\rangle$ is not $|3\rangle$. Labels are names, and arithmetic on names is meaningless.
- **Confusing a ket with its wave function.** $|\psi\rangle$ is basis-free; $\psi(x) = \langle x|\psi\rangle$ and $\tilde\psi(p) = \langle p|\psi\rangle$ are two different sets of components of the same ket.
- **Reading $\langle\phi|A|\psi\rangle$ as $A$ acting to the left by default.** It means $\langle\phi|$ applied to $A|\psi\rangle$, which equals the conjugate of $\langle\psi|A^\dagger|\phi\rangle$. Only for self-adjoint $A$ can the operator be thought of as acting either way without care.
- **Taking $|x\rangle$ and $|p\rangle$ as states in $\mathcal H$.** They are not normalizable and are not elements of the Hilbert space; they are generalized eigenvectors, discussed on the [continuous spectrum](../../analysis/distributions-and-function-spaces/continuous-spectrum.md) page and made rigorous by [rigged Hilbert spaces](../../analysis/distributions-and-function-spaces/rigged-hilbert-spaces.md). Using them inside integrals is safe; asking for the probability of exactly one position is not.
- **Overlooking domains.** For unbounded operators such as position and momentum, $A|\psi\rangle$ is defined only for $|\psi\rangle$ in a domain smaller than $\mathcal H$; see [bounded and unbounded operators](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md). In finite dimension this issue does not arise.

## Connections

The notation rests on linear algebra: [vector spaces](../../algebra/linear-algebra/vector-spaces.md), [inner products](../../algebra/linear-algebra/inner-product.md), [dual spaces](../../algebra/linear-algebra/dual-spaces.md) and [Hermitian and unitary matrices](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md), extended to infinite dimension by [Hilbert spaces](../../analysis/distributions-and-function-spaces/hilbert-spaces.md). It is the language of the pages that build on this one: *Postulates of quantum mechanics*, which assigns kets to states and the squared brackets $|\langle a|\psi\rangle|^2$ to probabilities; *Observables and operators*, which develops self-adjoint operators and their eigenkets; and scattering theory, where the *Lippmann-Schwinger equation* is written as an operator equation for kets. In quantum field theory the same notation describes states created from the vacuum $|0\rangle$, as on the page on the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md).
