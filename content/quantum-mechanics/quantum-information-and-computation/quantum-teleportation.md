---
id: quantum-mechanics/quantum-information-and-computation/quantum-teleportation
title: Quantum teleportation
summary: Transfer of an unknown qubit state using a shared entangled pair and classical communication.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/entanglement
  - quantum-mechanics/quantum-information-and-computation/qubit
tags: [quantum-mechanics, quantum-teleportation, entanglement, bell-measurement, quantum-information]
aliases: [teletrasporto quantistico]
references:
  - title: Quantum teleportation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_teleportation
    license: CC-BY-SA-4.0
    note: Checked the protocol, its resources, the 1993 authors, the 1997 experiments, the 2/3 classical limit, the 143 km and 1,400 km records and entanglement swapping.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose Alice holds a qubit in a state she does not know and wants Bob, far away, to have a qubit in exactly that state. She cannot measure the state and phone him the answer, because one measurement on one qubit reveals very little. Quantum teleportation solves the problem without sending any qubit at the time of the transfer. It uses an entangled pair shared in advance and two ordinary bits. The protocol was published in 1993 by Bennett, Brassard, Crépeau, Jozsa, Peres and Wootters.

## The idea in words

Alice and Bob share a Bell pair, one half each. Alice does not ask her unknown qubit "which state are you in?" She asks a joint question to that qubit and to her half of the pair: "how are you two related?" The answer says nothing about the unknown state itself. But Bob's half has a known relation to Alice's half, so the answer also fixes how Bob's qubit is related to the unknown one. There are four possible relations: equal, or different by one of three known rotations. Alice sends Bob the answer, which takes two bits, and Bob undoes the rotation.

What travels is the state, not matter and not energy. Bob's particle was with him from the start. Alice's original loses its state in the process.

## Precise statement

The unknown state of qubit $C$ is $|\varphi\rangle_C = \alpha|0\rangle+\beta|1\rangle$, with $|\alpha|^2+|\beta|^2 = 1$. Qubits $A$ (with Alice) and $B$ (with Bob) are in the Bell state $|\Phi^+\rangle_{AB} = (|00\rangle+|11\rangle)/\sqrt2$. All amplitudes are dimensionless. The protocol is:

1. Alice measures $C$ and $A$ together in the basis of the four [Bell states](entanglement.md), and obtains two bits $a$ and $b$.
2. She sends $a$ and $b$ to Bob over an ordinary channel.
3. Bob applies to $B$ the operator $Z^aX^b$, that is first $X$ if $b = 1$, then $Z$ if $a = 1$.

Here $X$ exchanges $|0\rangle$ and $|1\rangle$, and $Z$ changes the sign of $|1\rangle$; they are two of the Pauli matrices. At the end $B$ is in the state $\alpha|0\rangle+\beta|1\rangle$, whatever $\alpha$ and $\beta$ are and whatever the result of the measurement.

| Bell state of $C$ and $A$ | bits $a\,b$ | state of $B$ before correction | Bob applies |
|---|---|---|---|
| $\lvert\Phi^+\rangle = (\lvert00\rangle+\lvert11\rangle)/\sqrt2$ | 0 0 | $\alpha\lvert0\rangle+\beta\lvert1\rangle$ | nothing |
| $\lvert\Psi^+\rangle = (\lvert01\rangle+\lvert10\rangle)/\sqrt2$ | 0 1 | $\alpha\lvert1\rangle+\beta\lvert0\rangle$ | $X$ |
| $\lvert\Phi^-\rangle = (\lvert00\rangle-\lvert11\rangle)/\sqrt2$ | 1 0 | $\alpha\lvert0\rangle-\beta\lvert1\rangle$ | $Z$ |
| $\lvert\Psi^-\rangle = (\lvert01\rangle-\lvert10\rangle)/\sqrt2$ | 1 1 | $\alpha\lvert1\rangle-\beta\lvert0\rangle$ | $X$, then $Z$ |

![Left: circuit of the protocol. Alice applies a controlled-NOT and a Hadamard gate to C and A and measures both; the bits a and b, drawn as double lines, tell Bob which corrections to apply to B. Right: average fidelity when the shared pair is a Bell state mixed with noise; it exceeds the value 2/3 reachable without entanglement only for w above 1/3](../../../figures/quantum-mechanics/quantum-information-and-computation/teleportation-circuit.svg)

## Derivation

Write the state of the three qubits in the order $C, A, B$ and multiply out:

$$
|\varphi\rangle_C|\Phi^+\rangle_{AB} = \frac{1}{\sqrt2}\big(\alpha|00\rangle|0\rangle+\alpha|01\rangle|1\rangle+\beta|10\rangle|0\rangle+\beta|11\rangle|1\rangle\big)
$$

The first ket of each term is for the pair $CA$. Adding and subtracting the definitions of the Bell states gives the product kets in terms of them:

$$
|00\rangle = \frac{|\Phi^+\rangle+|\Phi^-\rangle}{\sqrt2},\quad |11\rangle = \frac{|\Phi^+\rangle-|\Phi^-\rangle}{\sqrt2},\quad |01\rangle = \frac{|\Psi^+\rangle+|\Psi^-\rangle}{\sqrt2},\quad |10\rangle = \frac{|\Psi^+\rangle-|\Psi^-\rangle}{\sqrt2}
$$

Substitute these and collect the terms with the same Bell state of $CA$:

$$
\begin{aligned}
|\varphi\rangle_C|\Phi^+\rangle_{AB} = \tfrac12\big[&|\Phi^+\rangle(\alpha|0\rangle+\beta|1\rangle)+|\Psi^+\rangle(\alpha|1\rangle+\beta|0\rangle)\\
{}+{}&|\Phi^-\rangle(\alpha|0\rangle-\beta|1\rangle)+|\Psi^-\rangle(\alpha|1\rangle-\beta|0\rangle)\big]
\end{aligned}
$$

This is an identity. Nothing has been done to the qubits yet; the same state has been written in another basis. Each bracket is a normalized state of $B$, so each result of the Bell measurement has probability $|\tfrac12|^2 = \tfrac14$, independent of $\alpha$ and $\beta$. After the measurement $B$ is in the state next to the observed Bell state. The corrections follow by inspection. For the last row, $X$ turns $\alpha|1\rangle-\beta|0\rangle$ into $\alpha|0\rangle-\beta|1\rangle$, and $Z$ then restores the sign.

**Measuring in the Bell basis.** Alice can do it with ordinary single-qubit measurements after two gates. A controlled-NOT flips $A$ when $C$ is $|1\rangle$. A Hadamard gate $\mathsf H$ on $C$ sends $|0\rangle$ to $(|0\rangle+|1\rangle)/\sqrt2$ and $|1\rangle$ to $(|0\rangle-|1\rangle)/\sqrt2$. For $|\Phi^-\rangle$ the first step gives $(|0\rangle-|1\rangle)|0\rangle/\sqrt2$ and the second gives $|1\rangle|0\rangle$, so $a = 1$ and $b = 0$. The other three rows work in the same way: $b$ tells whether the two qubits were equal or different, and $a$ gives the relative sign.

## Worked example

Let $\alpha = 0.6$ and $\beta = 0.8\,\mathrm i$, so that $0.36+0.64 = 1$. Suppose Alice finds $a = 1$ and $b = 1$. Bob's qubit is then in the state $0.6\,|1\rangle-0.8\,\mathrm i\,|0\rangle$. He applies $X$ and gets $0.6\,|0\rangle-0.8\,\mathrm i\,|1\rangle$, then $Z$ and gets $0.6\,|0\rangle+0.8\,\mathrm i\,|1\rangle$, the original state.

Suppose instead that he had not received the bits. A measurement of $B$ in the basis $|0\rangle,|1\rangle$ gives $0$ with probability $0.36$, $0.64$, $0.36$ or $0.64$ in the four equally likely cases. The average is $0.5$, whatever the state was.

If Alice is $1400\unit{km}$ away, the distance reached with the Micius satellite, her message needs at least $1.4\times10^6\unit{m}/c = 4.7\unit{ms}$, with $c$ the speed of light. The transfer is complete only after that time.

## Checks: signals, copies and noise

**No faster-than-light signal.** Before the message arrives, Bob's qubit is described by the average of the four states in the table. The operators $\mathbb 1, X, Z, ZX$ act on the Bloch vector $(r_x,r_y,r_z)$ as the identity and as half turns about the $x$, $z$ and $y$ axes. The average of the four vectors is zero, because each component keeps its sign twice and changes it twice. Bob has $\rho_B = \mathbb 1/2$, as he had before Alice did anything.

**No copy.** After the Bell measurement, $C$ and $A$ are in one of four fixed states that do not contain $\alpha$ or $\beta$. The state exists only at Bob's side, in agreement with the no-cloning theorem, which forbids a machine that copies unknown states.

**A noisy pair.** Real pairs are imperfect. Let the shared state be $w\,|\Phi^+\rangle\langle\Phi^+|+(1-w)\,\mathbb 1/4$, with $w$ between $0$ and $1$. The **fidelity** $F$ is the probability that Bob's qubit passes a test for being in the state $|\varphi\rangle$. With weight $w$ the protocol works perfectly. With weight $1-w$ Bob's qubit is random and unrelated to everything else, and passes with probability $1/2$. So

$$
F = w+\frac{1-w}{2} = \frac{1+w}{2}
$$

Compare this with a strategy without entanglement: Alice measures $C$ in the basis $|0\rangle,|1\rangle$, and Bob prepares the state she found. The fidelity is $|\alpha|^4+|\beta|^4 = 1-2|\alpha\beta|^2$. Averaged over all states of the Bloch sphere, with $|\alpha\beta|^2 = \tfrac14\sin^2\theta$ and a mean of $\sin^2\theta$ equal to $2/3$, it is $1-\tfrac13 = \tfrac23$. No strategy of this kind does better on average. The noisy pair beats it only if $w>1/3$, which is exactly the range in which this pair is entangled. For $w = 0.8$, $F = 0.90$.

## Common mistakes

- **Thinking that matter is transported.** Bob must already have a particle, and a Bell pair must have been distributed beforehand by some quantum channel.
- **Thinking that the state arrives instantly.** Without the two bits Bob has a random qubit.
- **Thinking that Alice learns the state.** Her four results are equally likely for every input. If the probabilities depended on $\alpha$, the measurement would extract information and disturb the state.
- **Thinking that two bits contain the state.** The amplitudes are continuous, and two bits cannot specify them. The bits only select a correction.
- **Reusing the pair.** After the protocol $A$ is entangled with $C$ and no longer with $B$. Each teleported qubit consumes one Bell pair.

## Limits and connections

The derivation assumes perfect gates, a complete Bell measurement and a pair that survives until it is used. Teleportation was first demonstrated in 1997 with photons, and later with trapped ions and other systems. Photons travelled $143\unit{km}$ between two Canary Islands in 2012, and the Micius experiment sent them from the ground to a satellite.

The input qubit may itself be part of an entangled pair. Because the protocol is linear in $|\varphi\rangle$, it then transfers the entanglement as well, and two particles that never met become entangled. This is **entanglement swapping**, the basis of proposed quantum repeaters for long-distance networks.

The page builds on [entanglement](entanglement.md) and on the [qubit](qubit.md). *Entanglement measures* quantify the resource that is consumed, *quantum circuits* develop the notation of the figure, and teleportation of gates is used in schemes based on *quantum error correction*.
