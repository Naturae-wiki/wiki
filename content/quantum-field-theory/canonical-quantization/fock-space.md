---
id: quantum-field-theory/canonical-quantization/fock-space
title: Fock space
summary: The Hilbert space built from a vacuum by creation operators, containing states of any number of particles.
prerequisites: [quantum-field-theory/canonical-quantization/free-scalar-field]
tags: [quantum-field-theory, canonical-quantization, fock-space, creation-and-annihilation-operators, identical-particles, occupation-numbers]
aliases: [spazio di Fock]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: Fock space
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fock_space
    license: CC-BY-SA-4.0
    note: "Definition as the completed direct sum of symmetric or antisymmetric tensor powers, occupation-number basis, Pauli exclusion, introduced by V. Fock in 1932."
  - title: Creation and annihilation operators
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Creation_and_annihilation_operators
    license: CC-BY-SA-4.0
    note: "Number operator; ladder operators change its eigenvalue by one; anticommutators replace commutators for fermions."
  - title: Coherent state
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Coherent_state
    license: CC-BY-SA-4.0
    note: "Eigenstate of the annihilation operator, Poissonian number distribution, laser light idealized as a coherent state."
---

The [free scalar field](free-scalar-field.md) page ends with a collection of states: the vacuum $|0\rangle$, one-particle states $a_{\vec p}^\dagger|0\rangle$, two-particle states $a_{\vec p}^\dagger a_{\vec q}^\dagger|0\rangle$, and so on. **Fock space** is the single Hilbert space that holds all of them together, with their superpositions. In ordinary quantum mechanics the number of particles is fixed before anything else is said: one electron, two electrons. In a field theory the number of quanta is an observable like any other, and it can take any value, or be uncertain. The picture to keep in mind is a row of drawers, one for each mode of the field. A state says how many quanta lie in each drawer; the creation operator of a mode adds one to its drawer, the annihilation operator removes one, and the vacuum is the state with every drawer empty. The construction was introduced by Vladimir Fock in 1932.

Natural units $\hbar = c = 1$ are used, as on the free scalar field page.

## Statement

Let $\mathcal H_1$ be the Hilbert space of one particle: for a spinless particle, the square-integrable wave packets $f(\vec p)$, with inner product $\int\frac{\dd^3p}{(2\pi)^3}f^*(\vec p)g(\vec p)$. For $N$ identical bosons, let $\mathcal H_N$ be the symmetric part of the [tensor product](../../algebra/linear-algebra/tensor-product.md) of $N$ copies of $\mathcal H_1$: functions $\psi_N(\vec p_1,\dots,\vec p_N)$ that do not change when two arguments are swapped. Let $\mathcal H_0$ be one-dimensional, spanned by the vacuum. The bosonic Fock space is their orthogonal direct sum, completed into a [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md):

$$
\mathcal F = \mathcal H_0 \oplus \mathcal H_1 \oplus \mathcal H_2 \oplus \cdots .
$$

A state is a sequence $(\psi_0, \psi_1, \psi_2, \dots)$ with finite norm $\sum_N\|\psi_N\|^2$. It corresponds to the vector

$$
|\psi\rangle = \sum_{N=0}^\infty\frac{1}{\sqrt{N!}}\int\prod_{i=1}^N\frac{\dd^3p_i}{(2\pi)^3}\,\psi_N(\vec p_1,\dots,\vec p_N)\,a_{\vec p_1}^\dagger\cdots a_{\vec p_N}^\dagger|0\rangle ,
$$

and $\langle\psi|\psi\rangle = \sum_N\int\prod_i\frac{\dd^3p_i}{(2\pi)^3}|\psi_N|^2$. The number of particles is measured by the operator

$$
N = \int\frac{\dd^3p}{(2\pi)^3}\,a_{\vec p}^\dagger a_{\vec p} ,
$$

whose eigenvalue on $\mathcal H_N$ is $N$. The probability of finding $N$ particles in the state $|\psi\rangle$ is $\|\psi_N\|^2/\langle\psi|\psi\rangle$.

With discrete modes, as in a box, the same space has a basis of **occupation-number states**. Label the modes by $k$, with operators $b_k$ obeying $[b_k, b_l^\dagger] = \delta_{kl}$. Then

$$
|n_1, n_2, \dots\rangle = \prod_k\frac{(b_k^\dagger)^{n_k}}{\sqrt{n_k!}}\,|0\rangle, \qquad
b_k^\dagger|\dots n_k\dots\rangle = \sqrt{n_k+1}\,|\dots n_k+1\dots\rangle, \qquad
b_k|\dots n_k\dots\rangle = \sqrt{n_k}\,|\dots n_k-1\dots\rangle ,
$$

where each $n_k = 0, 1, 2, \dots$ and only finitely many are non-zero.

## Derivation

**Ladder factors.** Everything follows from the commutator and from $b|0\rangle = 0$. For one mode, let $|n\rangle$ be a normalized state with $b^\dagger b|n\rangle = n|n\rangle$. Then

$$
\|b^\dagger|n\rangle\|^2 = \langle n|bb^\dagger|n\rangle = \langle n|(b^\dagger b + 1)|n\rangle = n + 1,
\qquad
\|b|n\rangle\|^2 = \langle n|b^\dagger b|n\rangle = n .
$$

Since $[b^\dagger b, b^\dagger] = b^\dagger$, the state $b^\dagger|n\rangle$ has number $n+1$, so it is $\sqrt{n+1}\,|n+1\rangle$ up to a phase, chosen to be 1. Applying this $n$ times to $|0\rangle$ gives $(b^\dagger)^n|0\rangle = \sqrt{n!}\,|n\rangle$, which is the normalization in the occupation-number basis. Operators of different modes commute, so the factors for different $k$ do not interfere.

**Sectors are orthogonal.** $N$ is Hermitian, and its eigenvectors with different eigenvalues are orthogonal. So states with different numbers of particles never overlap, and the sum $\mathcal F = \bigoplus_N\mathcal H_N$ is orthogonal, as claimed.

**Symmetry comes for free.** The creation operators commute, $[a_{\vec p}^\dagger, a_{\vec q}^\dagger] = 0$, so $a_{\vec p}^\dagger a_{\vec q}^\dagger|0\rangle = a_{\vec q}^\dagger a_{\vec p}^\dagger|0\rangle$. Only the symmetric part of $\psi_N$ survives in the integral above: the particles are bosons, and nothing has to be imposed by hand. This is why the occupation numbers are enough to specify a state: asking "which particle is in which mode" has no meaning.

**Normalization of the integral form.** Computing $\langle0|a_{\vec q_N}\cdots a_{\vec q_1}a_{\vec p_1}^\dagger\cdots a_{\vec p_N}^\dagger|0\rangle$ by moving each annihilation operator to the right gives a sum over the $N!$ ways to pair each $\vec q$ with a $\vec p$, each pairing contributing a product of factors $(2\pi)^3\delta^3(\vec q - \vec p)$. For symmetric $\psi_N$ all $N!$ terms are equal, which cancels the $1/N!$ from the two factors $1/\sqrt{N!}$ and gives the stated norm.

**Fermions.** For a field whose quanta are fermions, the commutators are replaced by anticommutators, $\{b_k, b_l^\dagger\} = b_kb_l^\dagger + b_l^\dagger b_k = \delta_{kl}$ and $\{b_k^\dagger, b_l^\dagger\} = 0$. Then $(b_k^\dagger)^2 = 0$: a mode can hold at most one quantum, which is the Pauli exclusion principle, and $\mathcal H_N$ consists of antisymmetric functions. The number operator $b_k^\dagger b_k$ still has eigenvalues $n_k$, now only $0$ and $1$, and the order in which creation operators are written fixes the sign of a state.

![The sectors with N = 0 to 3 particles of the Fock space of a field with three modes. Each box lists every occupation-number state with that total number of quanta. Filled squares mark states with no mode occupied twice, the only ones allowed for fermions; open circles mark states with a doubly or triply occupied mode, allowed only for bosons. Arrows: the creation operator of mode 1 takes the state with n quanta in mode 1 to the one with n + 1, with a factor equal to the square root of n + 1.](../../../figures/quantum-field-theory/canonical-quantization/fock-space-sectors.svg)

## Worked examples

**Counting states.** Take a field with three modes, for instance the three lowest modes of a small box, as in the figure. A state of $N$ bosons is a way of writing $N$ as an ordered sum $n_1 + n_2 + n_3$, and there are $\binom{N+2}{2}$ of these: 1, 3, 6, 10 for $N = 0, 1, 2, 3$. For fermions each $n_k$ is 0 or 1, giving $\binom{3}{N}$ states: 1, 3, 3, 1, and no state at all with $N\ge4$. The fermionic Fock space of $M$ modes has dimension $2^M$, here 8; the bosonic one is infinite-dimensional even for a single mode.

**Two quanta in one mode.** The state $(b_1^\dagger)^2|0\rangle$ has squared norm $\langle0|b_1^2(b_1^\dagger)^2|0\rangle = 2$, so the normalized state is $|2,0,0\rangle = (b_1^\dagger)^2|0\rangle/\sqrt2$. Acting with $b_1$ gives $\sqrt2\,|1,0,0\rangle$, and with $b_2^\dagger$ gives $|2,1,0\rangle$ with factor 1. By contrast $b_1^\dagger b_2^\dagger|0\rangle = |1,1,0\rangle$ is already normalized.

**A state without a definite number of particles.** For one mode and a complex number $\beta$, the **coherent state**

$$
|\beta\rangle = e^{-|\beta|^2/2}\sum_{n=0}^\infty\frac{\beta^n}{\sqrt{n!}}\,|n\rangle
$$

satisfies $b|\beta\rangle = \beta|\beta\rangle$, as follows from $b|n\rangle = \sqrt n\,|n-1\rangle$ by shifting the sum. The probability of $n$ quanta is $P(n) = e^{-|\beta|^2}|\beta|^{2n}/n!$, a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $|\beta|^2$. For $|\beta|^2 = 2.5$: $P(0) = 0.082$, $P(1) = 0.205$, $P(2) = 0.257$, $P(3) = 0.214$, $P(4) = 0.134$, and $0.109$ for five or more. The probabilities add to 1, as the norm requires. This state lies in $\mathcal F$ but in no single sector; the expectation value of the field in it oscillates like a classical wave, and laser light is idealized as such a state of the electromagnetic field.

## Checks

- **One sector reproduces quantum mechanics.** Restricted to $\mathcal H_1$, a state is a single wave packet $f(\vec p)$ with norm $\int\frac{\dd^3p}{(2\pi)^3}|f|^2$, the one-particle quantum mechanics of a free relativistic particle. On $\mathcal H_N$ with fixed $N$, the usual symmetrized $N$-particle quantum mechanics is recovered.
- **Energy.** With $H = \int\frac{\dd^3p}{(2\pi)^3}\omega_{\vec p}a_{\vec p}^\dagger a_{\vec p}$ from the free scalar field page, $[H, N] = 0$: the free Hamiltonian maps each sector into itself, and the state $|n_1, n_2, \dots\rangle$ has energy $\sum_kn_k\omega_k$.
- **Dimensions.** $a_{\vec p}^\dagger$ has mass dimension $-\tfrac32$ and each measure $\dd^3p$ has $+3$, so the integrand of the $N$-particle term in $|\psi\rangle$, a function of dimension $-\tfrac32N$, makes it dimensionless like $|0\rangle$, and $\int|\psi_N|^2\prod\dd^3p$ is a pure number, as a probability must be.
- **Fermion limit.** With anticommutators, $\|b^\dagger|1\rangle\|^2 = \langle1|bb^\dagger|1\rangle = \langle1|(1 - b^\dagger b)|1\rangle = 0$: the ladder stops at $n = 1$, consistent with $\binom{3}{4} = 0$ above.

## Common mistakes and limits

- **Confusing the vacuum with the zero vector.** $|0\rangle$ is a normalized state, $\langle0|0\rangle = 1$, with no particles; $b|0\rangle = 0$ is the zero vector, which is not a state at all.
- **Taking Fock space to be a tensor product of $N$ copies of $\mathcal H_1$.** It is a direct sum over all $N$, and its states can superpose different particle numbers.
- **Forgetting the $\sqrt{n!}$.** $(b^\dagger)^n|0\rangle$ is not normalized when $n\ge2$; dropping the factor spoils probabilities for states with repeated modes but not for states in which all modes differ.
- **Treating plane-wave states as members of $\mathcal F$.** $a_{\vec p}^\dagger|0\rangle$ has infinite norm; members of $\mathcal F$ are built from wave packets.
- **Assuming every state of a field fits in this space.** Every vector of $\mathcal F$ has a finite number of particles with probability 1, so a gas with non-zero density filling infinite space is not in it. More seriously, for an interacting field the free Fock space and its vacuum are not, in general, a correct description of the physical states, a statement made precise by Haag's theorem.
- **Sign errors with fermions.** $b_1^\dagger b_2^\dagger|0\rangle = -b_2^\dagger b_1^\dagger|0\rangle$; a convention for ordering the modes is part of defining the basis.

## Where it leads

Fock space turns the operator algebra of the [free scalar field](free-scalar-field.md) into a concrete space of states, and it is the starting point for scattering: incoming and outgoing particles are described by states in Fock space. The **Dirac field** uses the fermionic version, with two kinds of quanta, particles and antiparticles, and two spin states each. The **quantization of the electromagnetic field** uses the bosonic version with modes labelled by momentum and one of two polarizations; its coherent states describe classical radiation, and its states of definite photon number describe light that no classical wave can mimic. In the free theory $[H, N] = 0$, so the number of quanta never changes; terms in the Lagrangian beyond quadratic order, such as $\lambda\phi^4$, give a Hamiltonian that connects different sectors, and that is how particles are created and destroyed in collisions.
