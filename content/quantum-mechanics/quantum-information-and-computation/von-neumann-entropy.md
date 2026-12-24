---
id: quantum-mechanics/quantum-information-and-computation/von-neumann-entropy
title: Von Neumann entropy
summary: Quantum analogue of Shannon entropy, defined from the eigenvalues of the density matrix.
prerequisites:
  - quantum-mechanics/open-systems/density-matrix
tags: [quantum-mechanics, von-neumann-entropy, quantum-information, density-matrix, entropy]
aliases: [entropia di von Neumann, entropia quantistica]
references:
  - title: Von Neumann entropy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Von_Neumann_entropy
    license: CC-BY-SA-4.0
    note: Checked the list of properties, the effect of projective measurements, the 1932 book, and the authors and dates of the Araki-Lieb and strong subadditivity inequalities.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A density matrix may describe a state known completely or one about which very little is known. The von Neumann entropy measures the difference with a single number. It is zero for a pure state, largest for a completely random one, and it does not depend on the basis in which the matrix is written. The same quantity, multiplied by a constant, is the thermodynamic entropy of a system in equilibrium.

## The idea in words

Start from ordinary probability. Suppose an experiment has outcomes with probabilities $p_1, p_2, \dots$ The Shannon entropy $\sum_j p_j\log_2(1/p_j)$ is the average surprise of an outcome, where an outcome of probability $p$ counts for $\log_2(1/p)$. A fair coin has an entropy of one bit. A coin that always lands heads has none.

In quantum mechanics a state gives many probability distributions, one for each measurement. Even a pure state gives random results for most of them. To measure how mixed the state is, we need the randomness that remains whichever basis we choose to measure in. The best choice turns out to be a measurement in the eigenbasis of the [density matrix](../open-systems/density-matrix.md). The Shannon entropy of the eigenvalues is the von Neumann entropy.

## Precise statement

Let $\rho$ be a density matrix on a space of dimension $d$, with eigenvalues $\lambda_j$ and orthonormal eigenkets $|j\rangle$. The **von Neumann entropy** is

$$
S(\rho) = -\mathrm{tr}(\rho\log_2\rho) = -\sum_j\lambda_j\log_2\lambda_j
$$

The logarithm of a positive operator is defined through the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md): it has the same eigenkets, with $\log_2\lambda_j$ in place of $\lambda_j$. Terms with $\lambda_j = 0$ count as zero, because $x\log_2x\to0$ as $x\to0$.

The entropy is a pure number. With base 2 its unit is the **bit**; with the natural logarithm the unit is the nat, and $1\ \text{bit} = \ln2 = 0.693\ \text{nat}$. The thermodynamic entropy, in $\mathrm{J/K}$, is

$$
S_\text{th} = -k_\text{B}\,\mathrm{tr}(\rho\ln\rho) = k_\text{B}\ln2\;S(\rho)
$$

with $k_\text{B}$ the Boltzmann constant. One bit corresponds to $k_\text{B}\ln2 = 9.57\times10^{-24}\unit{J/K}$.

For a two-state system with Bloch vector of length $r$ the eigenvalues are $(1\pm r)/2$, and

$$
S = h\Big(\frac{1+r}{2}\Big),\qquad h(p) = -p\log_2p-(1-p)\log_2(1-p)
$$

The function $h$ is called the binary entropy.

## Properties and where they come from

**Range.** Each $\lambda_j$ lies between $0$ and $1$, so every term $-\lambda_j\log_2\lambda_j$ is at least zero, and it vanishes only for $\lambda_j = 0$ or $1$. Since the eigenvalues add to one, $S = 0$ if and only if one of them is $1$, that is, for a pure state.

**Unitary invariance.** The matrix $U\rho U^\dagger$ has the same eigenvalues as $\rho$, so its entropy is the same. In particular, the entropy of an isolated system does not change in time.

**Klein's inequality.** The other properties follow from one result: for any two density matrices $\rho$ and $\sigma$,

$$
S(\rho) \le -\mathrm{tr}(\rho\log_2\sigma)
$$

To prove it, let $\sigma$ have eigenkets $|b\rangle$ with eigenvalues $\mu_b$, which we take to be positive. Set $w_{jb} = |\langle j|b\rangle|^2$. Completeness gives $\sum_bw_{jb} = \sum_jw_{jb} = 1$. Writing the trace in the eigenbasis of $\rho$,

$$
-\mathrm{tr}(\rho\log_2\sigma) = -\sum_j\lambda_j\sum_bw_{jb}\log_2\mu_b \ge -\sum_j\lambda_j\log_2\nu_j,\qquad \nu_j = \sum_bw_{jb}\,\mu_b
$$

The inequality holds because the logarithm is concave: the average of the logarithms is at most the logarithm of the average. The $\nu_j$ are positive and add to one. Finally, $\ln x\le x-1$ gives, with sums over the $j$ for which $\lambda_j>0$,

$$
\sum_j\lambda_j\ln\frac{\nu_j}{\lambda_j} \le \sum_j\lambda_j\Big(\frac{\nu_j}{\lambda_j}-1\Big) = \sum_j\nu_j-1 \le 0
$$

so $-\sum_j\lambda_j\log_2\nu_j \ge -\sum_j\lambda_j\log_2\lambda_j = S(\rho)$.

Three choices of $\sigma$ give three properties.

1. **Maximum.** With $\sigma = \mathbb 1/d$ the right side is $\log_2d$. So $S(\rho)\le\log_2d$, and the maximally mixed state reaches the bound.
2. **Measurement.** Let $\sigma$ be $\rho$ with its off-diagonal entries in some basis removed. This is the state after a measurement in that basis whose result is not recorded. Since $\log_2\sigma$ is diagonal, only the diagonal of $\rho$ enters the trace, and $-\mathrm{tr}(\rho\log_2\sigma) = S(\sigma)$. Hence $S(\sigma)\ge S(\rho)$. The Shannon entropy of the results is smallest in the eigenbasis, as claimed in the introduction.
3. **Subadditivity.** For a pair with state $\rho_{AB}$ and parts $\rho_A$, $\rho_B$, take $\sigma = \rho_A\otimes\rho_B$. Its logarithm is $\log_2\rho_A\otimes\mathbb 1+\mathbb 1\otimes\log_2\rho_B$, so the right side becomes $S(\rho_A)+S(\rho_B)$ and

$$
S(\rho_{AB}) \le S(\rho_A)+S(\rho_B)
$$

If $\sigma$ has zero eigenvalues, choices 2 and 3 still work, because $\rho$ then has no component on the corresponding kets. When $\rho_{AB} = \rho_A\otimes\rho_B$ the two sides are equal: entropies of independent systems add.

## Worked example: a mixture of non-orthogonal states

The density matrix page studies a source that emits $|0\rangle$ with probability $3/4$ and $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$ with probability $1/4$. The state has a Bloch vector of length $r = 0.791$ and eigenvalues $0.8953$ and $0.1047$. Therefore

$$
S = -0.8953\log_2(0.8953)-0.1047\log_2(0.1047) = 0.143+0.341 = 0.484\ \text{bit}
$$

Compare two other numbers. The Shannon entropy of the source, which knows what it sends, is $h(0.25) = 0.811$ bit. It is larger because $|0\rangle$ and $|+\rangle$ are not orthogonal: no measurement tells them apart with certainty, so part of the information about the choice is lost. The results of a measurement in the basis $|0\rangle,|1\rangle$ have probabilities $0.875$ and $0.125$ and entropy $0.544$ bit, larger than $0.484$ as property 2 requires.

![Left: entropy of a two-state system against the length of its Bloch vector, from one bit for the maximally mixed state to zero for a pure state, with the two examples of the text. Right: entropies of the parts A and B and of the whole AB for three pairs of qubits; for the entangled pair the whole has entropy zero although each part has one bit](../../../figures/quantum-mechanics/quantum-information-and-computation/entropy-qubit-and-pairs.svg)

## Pairs: when the whole has less entropy than a part

Consider three pairs of qubits whose parts are all $\mathbb 1/2$, with one bit each.

- Two independent random qubits have $\rho_{AB} = \mathbb 1/4$ and $S = 2$ bits.
- The equal mixture of $|00\rangle$ and $|11\rangle$ has eigenvalues $1/2, 1/2, 0, 0$ and $S = 1$ bit.
- The pure state $(|00\rangle+|11\rangle)/\sqrt2$ has $S = 0$.

For classical variables the joint entropy is never below that of one part, because knowing both includes knowing one. The third pair breaks this rule. That can happen only for *entangled* pairs, and for a pure state of the pair the entropy of a part measures the entanglement.

The entropy of the whole is still limited from below by $S(\rho_{AB})\ge|S(\rho_A)-S(\rho_B)|$, proved by Araki and Lieb in 1970. For a pure pair it says that both parts have equal entropy.

## Checks: thermal equilibrium

For $\rho = e^{-H/k_\text{B}T}/Z$, with Hamiltonian $H$, absolute temperature $T$ and partition function $Z$, we have $\ln\rho = -H/k_\text{B}T-\ln Z$. Then

$$
S_\text{th} = -k_\text{B}\,\mathrm{tr}(\rho\ln\rho) = \frac{\langle H\rangle}{T}+k_\text{B}\ln Z
$$

which is the relation $F = U-TS_\text{th}$ of thermodynamics, with $U = \langle H\rangle$ and $F = -k_\text{B}T\ln Z$. Both terms are in $\mathrm{J/K}$.

For an electron spin in a field of $1\unit{T}$, the Bloch vector has length $0.587$ at $1\unit{K}$. The entropy is $h(0.793) = 0.735$ bit, or $7.03\times10^{-24}\unit{J/K}$. At $300\unit{K}$ it is one bit to within $4\times10^{-6}$. At $0.1\unit{K}$ it is $3\times10^{-5}$ bit, approaching zero as the spin settles in its ground state.

## Common mistakes

- **Using the diagonal entries.** The formula needs eigenvalues. For $|+\rangle\langle+|$ the diagonal entries give one bit, while the entropy is zero.
- **Using the probabilities of the ensemble.** They give the entropy only if the kets are orthogonal.
- **Expecting growth from the Schrödinger equation.** Unitary evolution keeps $S$ constant. The entropy of a part can grow because it becomes correlated with the rest, and the growth described by the second law needs such a loss of accessible information.
- **Mixing units.** A result in nats is smaller than the one in bits by the factor $0.693$.

## Limits and connections

The derivations assume a finite dimension. In infinite dimension the entropy can be infinite, although it is finite for ordinary thermal states. The most powerful property, strong subadditivity for three systems, was proved by Lieb and Ruskai in 1973 and is not derived here.

Von Neumann presented this entropy in his 1932 book on the foundations of quantum mechanics. The page builds on the [density matrix](../open-systems/density-matrix.md) and extends the ideas of [thermodynamic entropy](../../thermodynamics/second-law/entropy.md). *Entanglement measures* apply it to the parts of a pure state. In quantum information theory it plays the role that Shannon entropy has for classical messages: it sets the number of qubits per signal needed to store the output of a quantum source.
