---
id: quantum-mechanics/quantum-information-and-computation/entanglement
title: Entanglement
summary: Correlations between parts of a composite system that cannot be written as a product of individual states.
prerequisites:
  - quantum-mechanics/open-systems/partial-trace
tags: [quantum-mechanics, entanglement, quantum-information, bell-states, schmidt-decomposition]
aliases: [entanglement quantistico, correlazione quantistica]
references:
  - title: Quantum entanglement
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_entanglement
    license: CC-BY-SA-4.0
    note: Checked the 1935 origin of the term, the definition for mixed states, the partial transpose criterion, monogamy, the experiments quoted and parametric down-conversion.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two quantum systems can be in a state that is known completely while neither of them has a definite state of its own. Such a pair is called entangled. Erwin Schrödinger gave the phenomenon its name in 1935, shortly after Einstein, Podolsky and Rosen had used an example of it to question whether quantum mechanics is complete. Today entanglement is produced routinely in the laboratory. It is the resource behind teleportation and quantum error correction, and it is also the mechanism of decoherence.

## The idea in words

Correlations are familiar. Put the two gloves of a pair in two boxes and send them to two cities. Whoever opens one box knows at once which glove is in the other. Nothing strange has happened, because each glove was left-handed or right-handed all along, and the correlation was created when the boxes were packed.

An entangled pair is also correlated, but the glove picture does not describe it. The correlation exists for several incompatible measurements at once. Two qubits (two-state quantum systems) can agree every time when both are measured along $z$, and also every time when both are measured along $x$. A single qubit cannot have a definite value for both quantities, so quantum mechanics cannot describe the agreement as two prepared individual states.

The picture to keep in mind is that the state belongs to the pair. All the information is in the relation between the parts, and in the extreme case none is in the parts themselves.

## Precise statement

Let systems $A$ and $B$ have state spaces $\mathcal H_A$ and $\mathcal H_B$, so that the pair lives in the [tensor product](../../algebra/linear-algebra/tensor-product.md) $\mathcal H_A\otimes\mathcal H_B$.

- A pure state $|\Psi\rangle$ is a **product state** if $|\Psi\rangle = |\alpha\rangle|\beta\rangle$ for some kets of $A$ and $B$. Otherwise it is **entangled**.
- A [density matrix](../open-systems/density-matrix.md) $\rho$ is **separable** if it is a mixture of product states,

$$
\rho = \sum_k p_k\,\rho_A^{(k)}\otimes\rho_B^{(k)},\qquad p_k\ge0,\quad \sum_k p_k = 1
$$

and entangled if no such decomposition exists.

The second definition has a practical meaning. Two people in separate laboratories who can talk on the phone can prepare any separable state: they draw $k$ at random with probability $p_k$, and each prepares the corresponding local state. They cannot prepare an entangled state in this way. The states and the numbers $p_k$ are dimensionless.

For two qubits the standard entangled states are the four **Bell states**

$$
|\Phi^\pm\rangle = \frac{|00\rangle\pm|11\rangle}{\sqrt2},\qquad |\Psi^\pm\rangle = \frac{|01\rangle\pm|10\rangle}{\sqrt2}
$$

They are orthonormal and form a basis of the four-dimensional space of the pair. For two spins one-half, $|\Psi^-\rangle$ is the singlet, the state of zero total spin.

## Testing a pure state

**Schmidt decomposition.** Expand $|\Psi\rangle = \sum_{i,b}c_{ib}|i\rangle|b\rangle$ in orthonormal bases and collect the amplitudes in a matrix $C$. Any complex matrix has a singular value decomposition $c_{ib} = \sum_k U_{ik}\,s_k\,V_{kb}$, where the columns of $U$ and the rows of $V$ are orthonormal and $s_k\ge0$. Define $|u_k\rangle = \sum_iU_{ik}|i\rangle$ and $|v_k\rangle = \sum_bV_{kb}|b\rangle$. Substituting,

$$
|\Psi\rangle = \sum_k s_k\,|u_k\rangle|v_k\rangle,\qquad \sum_k s_k^2 = 1
$$

One index is enough, although the original sum had two. The number of nonzero $s_k$ is the **Schmidt rank**. If it is one, the state is a product. If the state is a product, $c_{ib} = \alpha_i\beta_b$ has rank one. So a pure state is entangled if and only if its Schmidt rank is larger than one.

**Reduced states.** The [partial trace](../open-systems/partial-trace.md) over $B$ of $|\Psi\rangle\langle\Psi|$ uses $\langle v_l|v_k\rangle = \delta_{kl}$ and gives

$$
\rho_A = \sum_k s_k^2\,|u_k\rangle\langle u_k|,\qquad \rho_B = \sum_k s_k^2\,|v_k\rangle\langle v_k|
$$

A pure state of the pair is therefore entangled exactly when its parts are mixed. For a Bell state $s_1^2 = s_2^2 = 1/2$ and both parts are maximally mixed, $\rho_A = \rho_B = \mathbb 1/2$.

**Two qubits.** A $2\times2$ matrix has rank one exactly when it is nonzero and its determinant vanishes. The state with amplitudes $c_{00},c_{01},c_{10},c_{11}$ is entangled if and only if $c_{00}c_{11}-c_{01}c_{10}\ne0$.

## Entanglement against classical correlation

Compare $|\Phi^+\rangle$ with the equal mixture of $|00\rangle$ and $|11\rangle$, which is separable. Both give equal results along $z$, and both have reduced states $\mathbb 1/2$. Now measure along $x$. Let $|\pm\rangle = (|0\rangle\pm|1\rangle)/\sqrt2$. Substituting $|0\rangle = (|+\rangle+|-\rangle)/\sqrt2$ and $|1\rangle = (|+\rangle-|-\rangle)/\sqrt2$, the cross terms cancel and

$$
|\Phi^+\rangle = \frac{|{+}{+}\rangle+|{-}{-}\rangle}{\sqrt2}
$$

The entangled pair agrees along $x$ too. In the mixture each qubit is in a definite $z$ state on every run, so its $x$ result is a coin toss independent of the partner's.

![Left: probabilities of the four joint results. The entangled pair and the random mixture agree for measurements along z, but along x only the entangled pair stays correlated. Right: mean product of the two results when both are measured along the same axis, turned from z towards x; it stays at 1 for the entangled pair and falls as cos² θ for the mixture](../../../figures/quantum-mechanics/quantum-information-and-computation/entangled-against-mixed.svg)

**A bound for separable states.** Let $X$ and $Z$ be the Pauli matrices, with results $\pm1$. In a product state with Bloch vectors $\vec r$ and $\vec s$, the mean of $X\otimes X$ is $r_xs_x$ and that of $Z\otimes Z$ is $r_zs_z$. By the Cauchy-Schwarz inequality, and because Bloch vectors have length at most one,

$$
\langle X\otimes X\rangle+\langle Z\otimes Z\rangle = r_xs_x+r_zs_z \le |\vec r|\,|\vec s| \le 1
$$

Mixing product states averages the left side, so the bound holds for every separable state. A value above $1$ proves entanglement. An observable used in this way is called an **entanglement witness**.

## Worked example

Take $|\Psi\rangle = 0.8\,|00\rangle+0.6\,|11\rangle$. It is normalized, since $0.64+0.36 = 1$, and it is already in Schmidt form with $s_1 = 0.8$ and $s_2 = 0.6$. The determinant is $0.8\cdot0.6 = 0.48\ne0$, so the state is entangled.

The reduced state is $\rho_A = \mathrm{diag}(0.64, 0.36)$, with purity $0.64^2+0.36^2 = 0.539$, close to the minimum $0.5$. A measurement of $Z$ on $A$ alone has mean $0.28$, and one of $X$ has mean $0$.

For the pair, $Z\otimes Z$ gives $+1$ on both terms, so its mean is $1$. The operator $X\otimes X$ exchanges $|00\rangle$ and $|11\rangle$, so its mean is $2\cdot0.8\cdot0.6 = 0.96$. The sum is $1.96$, well above the separable bound $1$. An experiment that measured these two averages would establish entanglement without reconstructing the whole state.

## Checks

**Product limit.** For $\cos\theta\,|00\rangle+\sin\theta\,|11\rangle$ the witness is $1+\sin2\theta$. At $\theta = 0$ it equals $1$, the largest value a product state can reach. At $\theta = 45^\circ$ it equals $2$, the largest possible value, since each average is at most $1$.

**Local operations.** Applying unitaries $U_A\otimes U_B$ only changes the bases $|u_k\rangle$ and $|v_k\rangle$. The $s_k$ stay the same, so entanglement cannot be created or removed by acting reversibly on each part alone. A joint operation on the two parts is needed, such as an interaction. The controlled-NOT gate, which flips $B$ when $A$ is $|1\rangle$, turns the product $|+\rangle|0\rangle$ into $|\Phi^+\rangle$. In the laboratory a common source is parametric down-conversion, in which a crystal turns one photon into two with entangled polarizations.

## Common mistakes

- **Calling every superposition entangled.** The state $\tfrac12(|00\rangle+|01\rangle+|10\rangle+|11\rangle)$ has four terms but equals $|+\rangle|+\rangle$. Its determinant is $\tfrac14-\tfrac14 = 0$.
- **Equating entanglement with correlation.** The mixture of $|00\rangle$ and $|11\rangle$ is perfectly correlated along $z$ and separable.
- **Testing a mixed state by its parts.** Mixed reduced states signal entanglement only if the whole is pure. The state $\mathbb 1/4$ has reduced states $\mathbb 1/2$ and is a product.
- **Sending messages with it.** Whatever is done to $B$, $\rho_A$ does not change, as shown on the partial trace page. The correlation appears only when the two lists of results are compared.
- **Forgetting the division into parts.** Entanglement is defined relative to a choice of subsystems. The same ket can be a product for one division and entangled for another.

## Limits and connections

For mixed states no simple test covers every dimension. Transposing the indices of $B$ alone turns a separable $\rho$ into another positive matrix, so a negative eigenvalue after this partial transposition proves entanglement. For two qubits, or a qubit and a three-state system, the test also detects every entangled state; in larger systems some escape it. Entanglement is also limited in how it can be shared: a qubit maximally entangled with one partner cannot be entangled with a third. This is called monogamy.

Entanglement by itself does not exclude every classical model that goes beyond quantum states. That question needs measurements along different axes on the two sides and is the subject of *Bell's theorem*. Experiments from Freedman and Clauser in 1972 to the loophole-free tests of 2015 agree with quantum mechanics.

*Entanglement measures* turn the yes-or-no question of this page into a number, using the *von Neumann entropy* of $\rho_A$. *Quantum teleportation* uses a Bell pair to move an unknown state, and *decoherence* is entanglement with an environment that nobody controls.
