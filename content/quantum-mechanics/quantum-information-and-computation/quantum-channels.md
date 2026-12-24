---
id: quantum-mechanics/quantum-information-and-computation/quantum-channels
title: Quantum channels
summary: Noisy quantum operations such as depolarizing and amplitude damping, and their capacities.
prerequisites:
  - quantum-mechanics/open-systems/cptp-maps
  - quantum-mechanics/quantum-information-and-computation/qubit
tags: [quantum-mechanics, quantum-channels, channel-capacity, depolarizing-channel, quantum-information]
aliases: [canali quantistici, capacità di un canale quantistico]
references:
  - title: On the Low-Noise Quantum Capacity of the Depolarizing Channel
    author: Hassan Khodaiemehr, Chen Feng
    url: https://arxiv.org/abs/2612.27233
    license: CC-BY-4.0
    note: Checked the form of the depolarizing channel, the hashing rate and its zero at 0.1893, the vanishing capacity for q of at least 1/4 and what is still open.
  - title: Classical Capacity and Entanglement Cost of the Amplitude Damping Channel
    author: Ziao Tang, Chengkai Zhu, Ge Bai et al.
    url: https://arxiv.org/abs/2609.28592
    license: CC-BY-4.0
    note: Checked the general formula for the classical capacity and the 2026 proof that the single-use value is exact for amplitude damping.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A quantum channel is anything that takes in a quantum state and gives out another one, usually damaged: an optical fibre, a memory that must hold a qubit for a millisecond, a gate that is not perfect. Mathematically it is a completely positive trace-preserving map, described on the page about [CPTP maps](../open-systems/cptp-maps.md). This page takes that description as given. It collects the noise models used most often for a [qubit](qubit.md), and asks a new question: how much information can still be sent through each of them?

## The idea in words

A classical noisy channel, such as a bad telephone line, has one number that sums it up. Shannon showed that below a certain rate, the *capacity*, messages can be sent with as few errors as desired, by spreading each message over many uses of the line. Above that rate errors cannot be avoided.

A quantum channel has more than one capacity, because there is more than one thing to send. The sender may want to transmit ordinary bits, using quantum states as signals. Or the sender may want to transmit qubits, with all their superpositions and their entanglement with other systems. The second task is harder. Bits only need the output states to be distinguishable. Qubits also need the environment to learn nothing, because whatever the environment learns about a superposition destroys it.

The picture to keep in mind is therefore a channel with *two* outputs. One goes to the receiver and one to the environment. The quantum capacity measures how much better informed the receiver is than the environment.

## Four standard channels

All parameters below are probabilities between 0 and 1. The operators $X, Y, Z$ are the Pauli matrices, and $\vec r = (r_x,r_y,r_z)$ is the Bloch vector of the input.

- **Phase flip**, or dephasing: $\mathcal E(\rho) = (1-p)\rho+pZ\rho Z$. The components $r_x, r_y$ are multiplied by $1-2p$, and $r_z$ is unchanged. It describes the loss of a phase without loss of energy.
- **Depolarizing**: one of the three Pauli errors happens, each with probability $q/3$,

$$
\mathcal E(\rho) = (1-q)\rho+\frac q3\,(X\rho X+Y\rho Y+Z\rho Z)
$$

- **Amplitude damping**: the excited state $|1\rangle$ decays to $|0\rangle$ with probability $\gamma$. The Kraus operators are $K_0 = \mathrm{diag}(1,\sqrt{1-\gamma})$ and $K_1 = \sqrt\gamma\,|0\rangle\langle1|$.
- **Erasure**: with probability $p$ the qubit is lost and replaced by a state $|e\rangle$ orthogonal to $|0\rangle$ and $|1\rangle$. The receiver knows that the loss occurred.

**Depolarizing noise shrinks the Bloch ball evenly.** Conjugation by $X$ keeps $r_x$ and reverses $r_y$ and $r_z$; the other two act in the same way on their own axes. In the sum of the three terms each component appears once with a plus sign and twice with a minus sign. So $X\rho X+Y\rho Y+Z\rho Z$ has Bloch vector sum $-\vec r$, and the output has

$$
\vec r\,' = \Big(1-q-\frac q3\Big)\vec r = \Big(1-\frac{4q}3\Big)\vec r
$$

The same map can be written as $(1-\lambda)\rho+\lambda\mathbb 1/2$ with $\lambda = 4q/3$: for $q\le\tfrac34$, the state is replaced by complete noise with probability $\lambda$. Both conventions are in use, so a quoted "depolarizing probability" is meaningless until its definition is given.

**Relaxation times.** In a real qubit, damping and dephasing act together during a time $t$. Let the excited population decay as $1-\gamma = e^{-t/T_1}$, and let dephasing alone multiply the coherences by $1-2p = e^{-t/T_\varphi}$. Damping multiplies them by $\sqrt{1-\gamma}$, so together they decay as $e^{-t/T_2}$ with

$$
\frac1{T_2} = \frac1{2T_1}+\frac1{T_\varphi}
$$

All three times are in seconds. It follows that $T_2\le2T_1$: a qubit that loses its energy cannot keep its phase for longer than this.

## Sending classical bits

Use the binary entropy $h(x) = -x\log_2x-(1-x)\log_2(1-x)$, and let $S(\rho)$ be the entropy, in bits, of the eigenvalues of $\rho$. Suppose the sender uses states $\rho_j$ with probabilities $w_j$. The **Holevo information** is

$$
\chi = S\Big(\sum_jw_j\,\mathcal E(\rho_j)\Big)-\sum_jw_j\,S\big(\mathcal E(\rho_j)\big)
$$

the entropy of the average output minus the average entropy of the outputs. The Holevo-Schumacher-Westmoreland theorem, quoted here without proof, says that the maximum of $\chi$ over all choices is a rate that can be reached with independent signals. The true **classical capacity** $C$ is the limit of $\chi_\text{max}/n$ for $n$ uses taken together, because entangled signals might do better. M. B. Hastings showed in 2009 that for some channels they do.

For the standard channels they do not help.

- Phase flip: the states $|0\rangle$ and $|1\rangle$ pass untouched, so $C = 1$ bit for every $p$.
- Erasure: a fraction $1-p$ of the signals arrives, and $C = 1-p$.
- Depolarizing: a pure input comes out with Bloch vector of length $|1-4q/3|$ and eigenvalues $1-2q/3$ and $2q/3$. Two opposite signals average to $\mathbb 1/2$, with entropy 1. So $C = 1-h(2q/3)$.
- Amplitude damping: use two signals $\sqrt{1-s}\,|0\rangle\pm\sqrt s\,|1\rangle$ with equal probability. In the average the coherences cancel, and the excited population is $(1-\gamma)s$. Each single output has determinant $\gamma(1-\gamma)s^2$, which fixes its eigenvalues. The result is

$$
C = \max_s\Big[h\big((1-\gamma)s\big)-h\Big(\tfrac12+\tfrac12\sqrt{1-4\gamma(1-\gamma)s^2}\Big)\Big]
$$

This was long known as the best rate without entangled signals. Proofs that it is the full capacity appeared only in preprints of September 2026.

## Sending qubits

Let $\rho_E$ be the state left in the environment. From the environment model of the CPTP page, its matrix elements are $(\rho_E)_{kl} = \mathrm{tr}(K_k\rho K_l^\dagger)$. The **coherent information** is

$$
I_c(\rho,\mathcal E) = S\big(\mathcal E(\rho)\big)-S(\rho_E)
$$

By the theorem of Lloyd, Shor and Devetak, the **quantum capacity** $Q$ is the maximum of $I_c$, again taken over many uses and divided by their number. For phase flip, erasure and amplitude damping a single use is enough.

**Phase flip.** Take $\rho = \mathbb 1/2$. The output is also $\mathbb 1/2$, with entropy 1. The environment has $\rho_E = \mathrm{diag}(1-p,p)$, because the off-diagonal terms are proportional to $\mathrm{tr}\,Z = 0$. Hence $Q = 1-h(p)$.

**Amplitude damping.** Take $\rho = \mathrm{diag}(1-s,s)$. The receiver has excited population $(1-\gamma)s$, and the environment holds a photon with probability $\gamma s$. So for $\gamma\le\tfrac12$

$$
Q = \max_s\big[h\big((1-\gamma)s\big)-h(\gamma s)\big]
$$

**Why the capacity vanishes at one half.** Replacing $\gamma$ by $1-\gamma$ exchanges what the receiver and the environment get. At $\gamma = \tfrac12$ the two outputs are equal. If the receiver could recover the message, so could the environment, and an unknown state would have been copied, which quantum mechanics forbids. For $\gamma>\tfrac12$ the environment has the better copy, and $Q = 0$. The same argument for erasure gives $Q = 0$ for $p\ge\tfrac12$, and below that $Q = 1-2p$.

**Depolarizing.** With $\rho = \mathbb 1/2$ the environment has eigenvalues $1-q, q/3, q/3, q/3$, and $I_c = 1-h(q)-q\log_23$. This **hashing rate** is only a lower bound. It vanishes at $q = 0.189$, while the capacity is known to vanish from $q = \tfrac14$. At intermediate noise there are better codes, and an exact formula is not known for any $q$ between $0$ and $\tfrac14$.

![Capacities of the four channels against their noise parameter. Left: the classical capacity, equal to one bit for the phase flip. Right: the quantum capacity, which reaches zero at one half for the phase flip, the erasure and the amplitude damping channel; for the depolarizing channel the dotted line is the hashing rate, only a lower bound](../../../figures/quantum-mechanics/quantum-information-and-computation/quantum-channel-capacities.svg)

## Worked example: damping and a long fibre

**A damped qubit.** Take $\gamma = 0.36$, as in the example of the CPTP page. Numerical maximization gives $C = 0.586$ bits at $s = 0.414$ and $Q = 0.227$ qubits at $s = 0.438$. In a long code, each thousand uses can carry almost 586 reliable bits, or 227 reliable qubits, but not both. The best $s$ is below one half because $|1\rangle$ is the state that suffers. For $\gamma = 0.1$ the values rise to $0.840$ and $0.709$.

**A fibre.** Encode a qubit in the polarization of a photon, and suppose that detectors reveal whether a photon has arrived. Loss is then an erasure. With a typical attenuation of $0.2\unit{dB/km}$ the probability of arrival after a length $L$ is $1-p = 10^{-0.02L}$, with $L$ in kilometres. After $10\unit{km}$ it is $0.631$, and $Q = 2(0.631)-1 = 0.262$ qubits per photon. The capacity becomes zero when $10^{-0.02L} = \tfrac12$, at $L = 15.1\unit{km}$. Beyond that distance no code sent in one direction can protect a qubit, although classical bits still pass at the rate $0.5$ and below.

This does not make long-distance quantum communication impossible. If the receiver can answer by an ordinary telephone line, the sender can distribute halves of entangled pairs, keep those that arrived and use them for *teleportation*. The rate for erasure then becomes $1-p$.

## Checks

**No noise.** For zero noise all formulas give $C = Q = 1$, since $h(0) = 0$. For $\gamma = 1$ the output is always $|0\rangle$, and both capacities vanish.

**Order.** A qubit can carry a bit, so $Q\le C$, as every pair of curves in the figure shows.

**Certain errors are harmless.** For the phase flip with $p = 1$, $Q = 1-h(1) = 1$. An error that always happens is a known unitary operation, and it can be undone. The worst value is $p = \tfrac12$, where the environment holds a complete record of $Z$.

## Common mistakes

- **Speaking of "the" capacity.** At $p = \tfrac12$ the phase flip channel has $C = 1$ and $Q = 0$. With free shared entanglement there is a third capacity, which reaches two bits for a noiseless qubit.
- **Confusing capacity with fidelity.** Capacity is a limit for long codes with vanishing error. It says little about one unprotected qubit.
- **Adding quantum capacities.** Smith and Yard showed in 2008 that two channels, each with $Q = 0$, can have positive capacity when used together.
- **Modelling every error as depolarizing.** It is the most symmetric model, not the most realistic. Physical relaxation has a preferred state.

## Limits and connections

These models assume that successive uses are independent. Noise that drifts slowly, or that hits several qubits at once, needs a larger map. The capacities also assume encoding and decoding without errors.

The page extends the [CPTP maps](../open-systems/cptp-maps.md) from single processes to communication. The entropies are those of the *von Neumann entropy* page. *Quantum error correction* constructs codes for such noise, whose rates cannot exceed the quantum capacity, and the times $T_1$ and $T_2$ return in *quantum computing platforms*.
