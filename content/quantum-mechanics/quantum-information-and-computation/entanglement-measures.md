---
id: quantum-mechanics/quantum-information-and-computation/entanglement-measures
title: Entanglement measures
summary: Quantities such as concurrence and entanglement entropy that quantify how entangled a state is.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/entanglement
  - quantum-mechanics/quantum-information-and-computation/von-neumann-entropy
tags: [quantum-mechanics, entanglement, concurrence, negativity, quantum-information]
aliases: [misure di entanglement, concorrenza]
references:
  - title: Concurrence (quantum computing)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Concurrence_(quantum_computing)
    license: CC-BY-SA-4.0
    note: Checked that concurrence is a monotone built from the spin-flipped state, its link to the entanglement of formation, and the Wootters 1998 reference.
  - title: Negativity (quantum mechanics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Negativity_(quantum_mechanics)
    license: CC-BY-SA-4.0
    note: Checked the definition from the negative eigenvalues of the partial transpose, its monotonicity, and that it vanishes for some entangled states.
  - title: Entanglement of formation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Entanglement_of_formation
    license: CC-BY-SA-4.0
    note: Checked the definition as a minimum over pure-state decompositions, the Hill-Wootters and Wootters papers, and the failure of additivity.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A pair of qubits in the state $0.99\,|00\rangle+0.14\,|11\rangle$ is entangled, and so is a Bell pair, but the first is almost a product state and the second is as entangled as two qubits can be. An entanglement measure is a number that expresses the difference. For pure states one number, the entanglement entropy, does most of the work. For mixed states there are several measures, which answer different questions and need not agree.

## The idea in words

Entanglement is what two distant laboratories cannot make for themselves. Each can manipulate and measure its own system, and they can exchange ordinary messages, for instance to agree on what to do next. These allowed actions are called **local operations and classical communication**, abbreviated LOCC. With them the laboratories can create any classical correlation, but never entanglement.

This suggests a rule for a sensible measure: it must not increase, on average, under LOCC. Such a quantity is called an **entanglement monotone**. It behaves like the fuel in a tank. The laboratories can use it, waste it or keep it, but refilling needs an interaction between the two systems, or the exchange of quantum particles.

## Precise statement

A measure $E(\rho)$ assigns to each state of a pair $AB$ a number $E\ge0$ such that $E = 0$ for every [separable](entanglement.md) state and $E$ does not increase on average under LOCC. As a consequence $E$ is unchanged by local unitaries, which can be undone by other local unitaries. The measures below are dimensionless; those built on entropy are quoted in bits.

**Entanglement entropy.** For a pure state $|\Psi\rangle$ with reduced states $\rho_A$ and $\rho_B$,

$$
E(\Psi) = S(\rho_A) = S(\rho_B)
$$

where $S$ is the [von Neumann entropy](von-neumann-entropy.md). It ranges from $0$ to $\log_2d$, with $d$ the smaller of the two dimensions.

**Concurrence.** For a pure state of two qubits with amplitudes $c_{00},c_{01},c_{10},c_{11}$,

$$
C(\Psi) = 2\,|c_{00}c_{11}-c_{01}c_{10}|
$$

It ranges from $0$ to $1$. For a mixed state $\rho$ of two qubits, let $\tilde\rho = (Y\otimes Y)\,\rho^*\,(Y\otimes Y)$, where $Y$ is the Pauli matrix and the complex conjugate is taken in the basis $|00\rangle,\dots,|11\rangle$. Let $\ell_1\ge\ell_2\ge\ell_3\ge\ell_4$ be the square roots of the eigenvalues of $\rho\tilde\rho$, which are real and not negative. Wootters showed in 1998 that

$$
C(\rho) = \max(0,\ \ell_1-\ell_2-\ell_3-\ell_4)
$$

**Entanglement of formation.** A mixed state can be prepared by mixing pure states in many ways. The entanglement of formation is the average entanglement entropy of the cheapest recipe,

$$
E_F(\rho) = \min\sum_kp_k\,E(\Psi_k)\qquad\text{over all}\quad \rho = \sum_kp_k|\Psi_k\rangle\langle\Psi_k|
$$

**Negativity.** Let $\rho^{T_B}$ be the partial transpose, with entries $\langle i,b|\rho^{T_B}|j,c\rangle = \langle i,c|\rho|j,b\rangle$. The negativity $N(\rho)$ is the sum of the absolute values of its negative eigenvalues.

## From concurrence to entropy

For two qubits the amplitudes form a $2\times2$ matrix, here called $M$ with entries $c_{ib}$, and $\rho_A = MM^\dagger$. Its trace is $1$ and its determinant is $|\det M|^2 = C^2/4$. The eigenvalues of $\rho_A$ therefore solve $\lambda^2-\lambda+C^2/4 = 0$:

$$
\lambda_\pm = \frac{1\pm\sqrt{1-C^2}}{2},\qquad E(\Psi) = h\Big(\frac{1+\sqrt{1-C^2}}{2}\Big)
$$

with $h(p) = -p\log_2p-(1-p)\log_2(1-p)$ the binary entropy. The entropy grows with $C$, so for pure states of two qubits both put all states in the same order. Wootters proved that the second formula also holds for mixed states of two qubits, with $E_F(\rho)$ on the left and $C(\rho)$ on the right. This is what makes the minimum over all recipes computable. We use that theorem without proof.

**Negativity of a pure state.** Local unitaries do not change $N$, so use the Schmidt form $s_1|00\rangle+s_2|11\rangle$. The partial transpose leaves the diagonal entries $s_1^2$ and $s_2^2$ in place and moves the off-diagonal entry $s_1s_2$, which connected $|00\rangle$ and $|11\rangle$, so that it connects $|01\rangle$ and $|10\rangle$. That block has eigenvalues $\pm s_1s_2$. Hence $N = s_1s_2 = C/2$.

## Why concurrence cannot increase

Let laboratory $A$ make any measurement on its qubit. Outcome $k$ acts on the ket through a $2\times2$ matrix $K_k$, and the probabilities add to one for every state if $\sum_kK_k^\dagger K_k = \mathbb 1$. After outcome $k$, of probability $p_k$, the amplitude matrix is $K_kM/\sqrt{p_k}$, and the concurrence is

$$
C_k = \frac{2|\det(K_kM)|}{p_k} = \frac{|\det K_k|}{p_k}\,C
$$

The average is $\sum_kp_kC_k = C\sum_k|\det K_k|$. The matrix $K_k^\dagger K_k$ has eigenvalues $x,y\ge0$ with $|\det K_k| = \sqrt{xy}\le(x+y)/2 = \tfrac12\mathrm{tr}(K_k^\dagger K_k)$. Adding over $k$ gives $\sum_k|\det K_k|\le\tfrac12\mathrm{tr}\,\mathbb 1 = 1$. So the average concurrence cannot grow. The same argument applies to $B$, and to every further round. It covers pure states with every result recorded. If a result is forgotten the state becomes mixed, and its concurrence is at most the average over the forgotten alternatives, because for mixed states too $C(\rho)$ is the smallest average concurrence among all decompositions into pure states.

## Worked example 1: a pure state

For $0.8\,|00\rangle+0.6\,|11\rangle$, $C = 2\cdot0.8\cdot0.6 = 0.96$ and $N = 0.48$. The reduced state has eigenvalues $0.64$ and $0.36$, and

$$
E = -0.64\log_2(0.64)-0.36\log_2(0.36) = 0.943\ \text{bit}
$$

The formula through $C$ agrees: $\sqrt{1-0.96^2} = 0.28$ gives eigenvalues $(1\pm0.28)/2$.

The entropy has an operational meaning. From $n$ copies of a pure state, LOCC can extract about $nE$ Bell pairs when $n$ is large, and about $nE$ Bell pairs are enough to make the copies back. So 1000 of these pairs are worth about 943 Bell pairs.

A single copy can also be improved by luck. Let $A$ apply $K_1 = \mathrm{diag}(0.75, 1)$, with $K_2 = \mathrm{diag}(\sqrt{1-0.75^2}, 0)$ for the other outcome. Outcome 1 leaves amplitudes $0.6$ and $0.6$, a Bell state after normalization, with probability $0.36+0.36 = 0.72$. Outcome 2 leaves the product $|00\rangle$. The average concurrence falls from $0.96$ to $0.72$, although one branch ends at $1$.

## Worked example 2: a noisy Bell pair

The **Werner state** mixes a Bell state with white noise. It was first written with the singlet; here we use $|\Phi^+\rangle = (|00\rangle+|11\rangle)/\sqrt2$, which differs only by a local unitary:

$$
\rho_w = w\,|\Phi^+\rangle\langle\Phi^+|+(1-w)\,\frac{\mathbb 1}{4},\qquad 0\le w\le1
$$

Here $\tilde\rho_w = \rho_w$, because $\rho_w$ is real and $Y\otimes Y$ sends $|\Phi^+\rangle$ to $-|\Phi^+\rangle$. The $\ell$ are then the eigenvalues of $\rho_w$ itself: $(1+3w)/4$ once and $(1-w)/4$ three times. So

$$
C = \max\Big(0,\ \frac{3w-1}{2}\Big)
$$

The partial transpose has eigenvalues $(1+w)/4$ three times and $(1-3w)/4$ once, so $N = \max(0,(3w-1)/4)$. Both say that the pair is entangled only for $w>1/3$. For $w = 0.8$ we get $C = 0.70$, $N = 0.35$ and $E_F = h(0.857) = 0.592$ bit.

![Left: entanglement entropy E, concurrence C and negativity N of the pure state cos θ|00⟩ + sin θ|11⟩; all peak at 45°, and the dotted line marks the example 0.8, 0.6. Right: entanglement of formation, concurrence and negativity of a Bell state mixed with noise; all vanish up to w = 1/3, and the dotted line marks w = 0.8](../../../figures/quantum-mechanics/quantum-information-and-computation/entanglement-measures-curves.svg)

## Checks

**Limits.** At $w = 1$ the values are $C = 1$, $N = 1/2$ and $E_F = 1$ bit, those of a Bell state. At $w = 0$ the state is $\mathbb 1/4$, a product, and all vanish.

**Weak entanglement.** For small $C$, $\lambda_-\approx C^2/4$, so $E\approx\lambda_-\log_2(1/\lambda_-)$ up to terms of order $\lambda_-$, which goes to zero faster than $C$. This is why the curve of $E$ starts flat in the figure while that of $C$ starts with a finite slope.

## Common mistakes

- **Using $S(\rho_A)$ for a mixed pair.** Every Werner state has $\rho_A = \mathbb 1/2$ and $S(\rho_A) = 1$ bit, including the separable $\mathbb 1/4$. The entropy of a part counts all correlations and all noise.
- **Comparing numbers from different measures.** A concurrence of $0.70$ and an $E_F$ of $0.592$ bit describe the same state. For mixed states, two measures can even order two states differently.
- **Reading $N = 0$ as separable.** This is right for two qubits and for a qubit with a three-state system. In larger systems some entangled states have no negativity.
- **Averaging over the given ensemble.** An equal mixture of $|\Phi^+\rangle$ and $|\Phi^-\rangle = (|00\rangle-|11\rangle)/\sqrt2$ equals an equal mixture of $|00\rangle$ and $|11\rangle$. It is separable, although both ingredients are maximally entangled.

## Limits and connections

Closed formulas for mixed states are exceptional. The one for $C(\rho)$ holds for two qubits only, and in larger systems the minimum in $E_F$ is hard to compute, while $N$ needs only eigenvalues. $E_F$ is also not additive in general: two systems prepared together can cost less than separately. Entanglement among three or more parts is not captured by a single number.

This page turns the definitions of [entanglement](entanglement.md) into numbers through the [von Neumann entropy](von-neumann-entropy.md). In *quantum teleportation* the quality of the shared pair limits how faithfully a state arrives, and in the theory of many-body systems the entanglement entropy of a region is used to characterize ground states.
