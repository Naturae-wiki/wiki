---
id: quantum-mechanics/open-systems/cptp-maps
title: Completely positive trace-preserving maps
summary: The most general physical evolution of a quantum system, written with Kraus operators.
prerequisites:
  - quantum-mechanics/open-systems/partial-trace
tags: [quantum-mechanics, cptp-maps, kraus-operators, open-systems, quantum-channels]
aliases: [mappe completamente positive, mappe CPTP, operatori di Kraus]
references:
  - title: Quantum operation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_operation
    license: CC-BY-SA-4.0
    note: Checked complete positivity, the Kraus and Stinespring theorems, unitary freedom, the Choi matrix, the caveat on initial correlations and the dates 1955, 1961, 1975 and 1983.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An isolated quantum system evolves by a unitary operator. A real system also exchanges energy and information with its surroundings, and its state can change in ways that no unitary operator can produce: a pure state can become mixed, and different states can end up as the same one. A completely positive trace-preserving map, or **CPTP map**, is the general rule for such a change. It takes the density matrix before and returns the density matrix after.

## The idea in words

There are two ways to ask what changes of state are possible, and they give the same answer.

The first is physical. Bring in an environment that has had no contact with the system, let the two evolve together as one isolated system, then ignore the environment. The [partial trace](partial-trace.md) gives the final state of the system.

The second is logical. Forget the mechanism, and ask only that density matrices be turned into density matrices, that mixtures be respected, and that this remain true when the system is one part of a larger one. The last demand is the subtle one. Even if a map gives sensible results on the system alone, it may give negative probabilities when the system is entangled with something that the map does not touch.

Both routes lead to a sum of a few terms of the form $K\rho K^\dagger$. Each term can be read as one of the alternative things that may have happened to the system, with no record of which one did.

## Precise statement

Let $\mathcal E$ be a linear map from operators to operators on a state space $\mathcal H$ of finite dimension $d$.

- $\mathcal E$ is **trace-preserving** if $\mathrm{tr}\,\mathcal E(A) = \mathrm{tr}\,A$ for every operator $A$.
- $\mathcal E$ is **positive** if $A\ge0$ implies $\mathcal E(A)\ge0$, where $A\ge0$ means $\langle\phi|A|\phi\rangle\ge0$ for every ket.
- $\mathcal E$ is **completely positive** if $\mathcal I_R\otimes\mathcal E$ is positive for every additional system $R$. Here $\mathcal I_R$ is the map that leaves $R$ unchanged.

**Kraus theorem.** A linear map is completely positive and trace-preserving if and only if it can be written as

$$
\mathcal E(\rho) = \sum_kK_k\,\rho\,K_k^\dagger,\qquad \sum_kK_k^\dagger K_k = \mathbb 1
$$

The **Kraus operators** $K_k$ are dimensionless. At most $d^2$ of them are needed. A single unitary $K = U$ gives back the evolution $U\rho U^\dagger$ of an isolated system.

## Where the formula comes from

**From an environment.** Let the environment start in a pure state $|e_0\rangle$, and let $U$ be the joint evolution. With an orthonormal basis $|e_k\rangle$ of the environment, the partial trace gives

$$
\mathcal E(\rho) = \mathrm{tr}_E\big[U(\rho\otimes|e_0\rangle\langle e_0|)U^\dagger\big] = \sum_k\langle e_k|U|e_0\rangle\,\rho\,\langle e_0|U^\dagger|e_k\rangle
$$

So $K_k = \langle e_k|U|e_0\rangle$. This is a partial matrix element: the environment indices are fixed, and what remains is an operator on the system. The sum rule follows from the completeness of the $|e_k\rangle$:

$$
\sum_kK_k^\dagger K_k = \langle e_0|U^\dagger\Big(\sum_k|e_k\rangle\langle e_k|\Big)U|e_0\rangle = \langle e_0|U^\dagger U|e_0\rangle = \mathbb 1
$$

An environment that starts in a mixed state $\sum_jq_j|e_j\rangle\langle e_j|$ gives the operators $\sqrt{q_j}\,\langle e_k|U|e_j\rangle$, and the form is the same.

**The Kraus form is CPTP.** The trace is $\sum_k\mathrm{tr}(K_kAK_k^\dagger) = \mathrm{tr}\big(\sum_kK_k^\dagger K_kA\big) = \mathrm{tr}\,A$. For a positive operator $\Omega$ on $R$ and the system, and any joint ket $|\Phi\rangle$, set $|\Phi_k\rangle = (\mathbb 1\otimes K_k^\dagger)|\Phi\rangle$. Then $\langle\Phi|(\mathcal I_R\otimes\mathcal E)(\Omega)|\Phi\rangle = \sum_k\langle\Phi_k|\Omega|\Phi_k\rangle\ge0$.

**Every CPTP map has a Kraus form.** Take $R$ with the same dimension $d$ and the unnormalized ket $|\Gamma\rangle = \sum_i|i\rangle|i\rangle$. The **Choi matrix** of the map is

$$
C = (\mathcal I_R\otimes\mathcal E)\big(|\Gamma\rangle\langle\Gamma|\big) = \sum_{i,j}|i\rangle\langle j|\otimes\mathcal E\big(|i\rangle\langle j|\big)
$$

Complete positivity makes $C\ge0$, so the spectral theorem gives $C = \sum_k|v_k\rangle\langle v_k|$, with at most $d^2$ terms whose kets absorb the square roots of the eigenvalues. Expand $|v_k\rangle = \sum_i|i\rangle|v_k^i\rangle$ and define $K_k$ by $K_k|i\rangle = |v_k^i\rangle$. Comparing the coefficients of $|i\rangle\langle j|$ in $C$ gives $\mathcal E(|i\rangle\langle j|) = \sum_kK_k|i\rangle\langle j|K_k^\dagger$, and by linearity this holds for every operator. Trace preservation then requires $\mathrm{tr}\big[(\sum_kK_k^\dagger K_k-\mathbb 1)A\big] = 0$ for every $A$, which is the sum rule.

**Every Kraus form has an environment.** The map $|\psi\rangle|e_0\rangle\mapsto\sum_k(K_k|\psi\rangle)|e_k\rangle$ preserves inner products because of the sum rule, so it can be completed to a unitary on the whole space. The physical and the logical definitions therefore agree. This is the content of *Stinespring's theorem* in finite dimension.

## Worked example: decay of a two-level atom

Let $|0\rangle$ be the ground state of an atom, $|1\rangle$ its excited state, and let the electromagnetic field start with no photon, $|e_0\rangle$. During a given time the excited atom emits a photon, state $|e_1\rangle$, with probability $\gamma$:

$$
|0\rangle|e_0\rangle\to|0\rangle|e_0\rangle,\qquad |1\rangle|e_0\rangle\to\sqrt{1-\gamma}\,|1\rangle|e_0\rangle+\sqrt\gamma\,|0\rangle|e_1\rangle
$$

Reading off $K_k = \langle e_k|U|e_0\rangle$, we obtain the **amplitude damping** map:

$$
K_0 = \begin{pmatrix}1&0\\0&\sqrt{1-\gamma}\end{pmatrix},\qquad K_1 = \begin{pmatrix}0&\sqrt\gamma\\0&0\end{pmatrix}
$$

The sum rule holds, since $K_0^\dagger K_0 = \mathrm{diag}(1,1-\gamma)$ and $K_1^\dagger K_1 = \mathrm{diag}(0,\gamma)$. Take $\gamma = 0.36$ and the initial state $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$, whose matrix has all entries equal to $0.5$. Then

$$
\mathcal E(\rho) = \begin{pmatrix}0.5&0.4\\0.4&0.32\end{pmatrix}+\begin{pmatrix}0.18&0\\0&0\end{pmatrix} = \begin{pmatrix}0.68&0.4\\0.4&0.32\end{pmatrix}
$$

The first term is the alternative "no photon", with probability $0.82$, and the second is "one photon", with probability $0.18$. The purity falls from $1$ to $0.68^2+0.32^2+2(0.4)^2 = 0.885$. The excited population is multiplied by $1-\gamma = 0.64$, while the coherence is multiplied by $\sqrt{1-\gamma} = 0.8$.

The Bloch vector $(x,y,z)$ goes to $\big(\sqrt{1-\gamma}\,x,\ \sqrt{1-\gamma}\,y,\ \gamma+(1-\gamma)z\big)$. The sphere of pure states becomes an ellipsoid, squeezed and pushed towards the ground state, as in the figure.

![Left: a CPTP map as a unitary acting on the system and a fresh environment, followed by the partial trace over the environment. Right: section of the Bloch ball in the x-z plane; amplitude damping with γ = 0.36 sends the outer circle to the solid ellipse, which touches it at the ground state, and the state + to the filled dot; dephasing with p = 0.2 gives the dashed ellipse, centred at the origin](../../../figures/quantum-mechanics/open-systems/cptp-dilation-and-bloch.svg)

## A second map, and the freedom in the operators

Let the phase of a two-state system be flipped with probability $p$, by the operator $Z = |0\rangle\langle0|-|1\rangle\langle1|$, and left alone otherwise. The Kraus operators are $\sqrt{1-p}\,\mathbb 1$ and $\sqrt p\,Z$. The populations stay the same, and the coherences are multiplied by $1-2p$. This is **dephasing**.

For $p = \tfrac12$ the coherences vanish. The same result comes from the operators $|0\rangle\langle0|$ and $|1\rangle\langle1|$, that is, from measuring $Z$ and ignoring the result. A random phase flip and an unread measurement are different stories, but they produce the same map. In general, if $u$ is a unitary matrix of numbers, the operators $L_j = \sum_ku_{jk}K_k$ give the same map as the $K_k$, because $\sum_ju_{jk}u_{jl}^* = \delta_{kl}$. Physically, $u$ is a change of the basis in which the environment is traced out.

## Checks

**No interaction.** For $\gamma = 0$, $K_0 = \mathbb 1$ and $K_1 = 0$, so nothing happens. For $\gamma = 1$ every state goes to $|0\rangle\langle0|$: this map cannot be inverted.

**Composition.** Applying amplitude damping twice multiplies the excited population by $(1-\gamma)^2$. Two steps with $\gamma = 0.36$ equal one step with $\gamma = 1-0.64^2 = 0.5904$. If the decay per unit time is constant, $1-\gamma = e^{-\Gamma t}$, with $\Gamma$ in $\mathrm{s^{-1}}$.

**A map that is positive but not completely positive.** The transpose $\rho\to\rho^T$ preserves the trace and the eigenvalues, so it is positive. Apply it to one half of the entangled state $(|00\rangle+|11\rangle)/\sqrt2$. The entries $\tfrac12$ that connected $|00\rangle$ to $|11\rangle$ now connect $|01\rangle$ to $|10\rangle$, and in that block the matrix has zeros on the diagonal. Its eigenvalues are $\pm\tfrac12$. A negative eigenvalue would be a negative probability, so no physical process transposes one half of a pair.

## Common mistakes

- **Testing positivity only.** The transpose passes that test and is still unphysical.
- **Asking which Kraus operator "really" acted.** Different sets describe the same map. A set acquires a meaning only if the environment is measured in a definite basis.
- **Requiring unitary Kraus operators.** Only the sum $\sum_kK_k^\dagger K_k$ must equal $\mathbb 1$. Exchanging the order, $\sum_kK_kK_k^\dagger$, gives $\mathbb 1$ only for maps that leave $\mathbb 1/d$ unchanged. Amplitude damping does not.
- **Thinking that every CPTP map increases disorder.** With $\gamma = 1$ the maximally mixed state becomes pure. The disorder has moved to the environment.

## Limits and connections

The derivation needs a system and an environment that start *uncorrelated*. If they are already correlated, the final state of the system may not be a function of its initial state alone, and the CPTP description may fail. A map also covers a fixed time interval: it says nothing about the states in between.

The representation theorem goes back to W. F. Stinespring in 1955. E. C. G. Sudarshan, P. M. Mathews and J. Rau studied stochastic maps of density matrices in 1961, Man-Duen Choi published his characterization in 1975, and Karl Kraus set out the operator form in a book of 1983.

This page extends the [density matrix](density-matrix.md) and the partial trace from states to processes. When the environment has no memory, short steps can be chained, and the *Lindblad equation* follows. A *POVM* is what remains if the record $k$ is kept and the final state is ignored. In quantum information the same maps are called *quantum channels*, and *quantum error correction* undoes some of them on part of the state space.
