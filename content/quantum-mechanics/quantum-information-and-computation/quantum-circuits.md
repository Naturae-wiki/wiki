---
id: quantum-mechanics/quantum-information-and-computation/quantum-circuits
title: Quantum circuits
summary: Computation as a sequence of unitary gates acting on qubits, followed by measurement.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/qubit
tags: [quantum-mechanics, quantum-circuits, quantum-gates, quantum-computing, cnot]
aliases: [circuiti quantistici, porte quantistiche, porte logiche quantistiche]
references:
  - title: Quantum logic gate
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_logic_gate
    license: CC-BY-SA-4.0
    note: "Checked the order of gates in a diagram against the matrix product, the universal gate sets, the roles of the Clifford and Toffoli gates, and that measurement is not a gate."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A classical computer turns input bits into output bits through a network of elementary operations such as AND and NOT. A quantum circuit is the same kind of description for a register of [qubits](qubit.md). Each elementary operation, called a **gate**, acts on a few qubits, usually one or two, and the gates are applied in a fixed order. At the end the qubits are measured, and the results are ordinary bits.

## The idea in words

A circuit is drawn like a musical score. Each horizontal line, or **wire**, is one qubit, and time runs from left to right. A box on a wire is a gate on that qubit. A vertical link between wires is a gate that makes the qubits act on each other. A meter is a measurement.

A gate acts on amplitudes, not on probabilities. This makes the difference from a random classical computation: two paths leading to the same result can have amplitudes of opposite sign and cancel. Designing a quantum algorithm means arranging the gates so that wrong results cancel and right ones add up. The final measurement returns only one string of bits, so without this interference a superposition of many inputs would be of no use.

## Precise statement

The states of $n$ qubits form the [tensor product](../../algebra/linear-algebra/tensor-product.md) of $n$ two-dimensional spaces. Its dimension is $2^n$. The computational basis states are $|x\rangle = |x_1x_2\ldots x_n\rangle$, one for each string of $n$ bits. Here $x_1$ is the bit of the top wire, and $x$ also denotes the integer with these binary digits. A pure state is $|\psi\rangle = \sum_x c_x|x\rangle$, with dimensionless amplitudes $c_x$ and $\sum_x|c_x|^2 = 1$.

A **quantum circuit** consists of three things:

1. an input, usually $|00\ldots0\rangle$;
2. a sequence of [unitary](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md) gates $U_1, U_2, \ldots, U_G$, applied in this order;
3. a measurement in the computational basis, which gives $x$ with probability $|c_x|^2$.

The whole circuit performs the unitary operation

$$
U = U_G\cdots U_2U_1
$$

The first gate stands on the right, because it acts first on the ket. The drawing and the formula therefore run in opposite directions. The number $G$ of gates is the **size** of the circuit. The **depth** is the number of time steps when gates on different qubits are applied together.

The gates used most often on one qubit are the Pauli gates $X$ and $Z$, the Hadamard gate $\mathsf H$, and the phase gate $P(\varphi)$, which leaves $|0\rangle$ unchanged and multiplies $|1\rangle$ by $e^{\mathrm i\varphi}$. Special cases are $Z = P(\pi)$, $S = P(\pi/2)$ and $T = P(\pi/4)$. The basic two-qubit gate is the **controlled NOT**, or CNOT:

$$
\mathrm{CNOT}\,|a\rangle|b\rangle = |a\rangle|b\oplus a\rangle
$$

where $\oplus$ is addition modulo 2. The first qubit is the **control**, drawn as a black dot, and the second is the **target**, drawn as a circled cross. More generally, a **controlled-$U$** applies $U$ to the target if the control is $|1\rangle$ and does nothing if it is $|0\rangle$.

## How gates combine

**A gate on one wire of many.** A gate $V$ on the first of two qubits is the operator $V\otimes\mathbb 1$. It acts on every term of a superposition, so one physical operation acts on all $2^n$ amplitudes. Gates on different wires commute, since $(V\otimes\mathbb 1)(\mathbb 1\otimes W) = V\otimes W = (\mathbb 1\otimes W)(V\otimes\mathbb 1)$.

**Making entanglement.** Start from $|\psi_0\rangle = |00\rangle$ and apply $\mathsf H$ to the first qubit, then a CNOT, as in the upper circuit of the figure:

$$
|\psi_1\rangle = \frac{|0\rangle+|1\rangle}{\sqrt2}|0\rangle = \frac{|00\rangle+|10\rangle}{\sqrt2},\qquad |\psi_2\rangle = \frac{|00\rangle+|11\rangle}{\sqrt2}
$$

The CNOT flips the second bit only in the second term. The result is not a product of two single-qubit states: a product $(p|0\rangle+q|1\rangle)(r|0\rangle+s|1\rangle)$ would need $ps = qr = 0$ and $pr = qs\ne0$, which is impossible. Two gates have produced an entangled *Bell state*. In the opposite order, the CNOT would do nothing to $|00\rangle$ and the final state would be the product $|\psi_1\rangle$.

![Left: circuit that prepares a Bell pair, with the states of the text marked by dashed lines, and circuit that reads the phase φ of a controlled gate. Right: probabilities of the results 0, solid, and 1, dashed, in the second circuit as functions of φ, with the values for the gates T, S and Z marked](../../../figures/quantum-mechanics/quantum-information-and-computation/circuits-bell-and-phase.svg)

**Phase kickback.** Let the target be in an eigenstate $|u\rangle$ of $U$, with $U|u\rangle = e^{\mathrm i\varphi}|u\rangle$. The controlled-$U$ then gives

$$
\frac{|0\rangle+|1\rangle}{\sqrt2}|u\rangle\ \longrightarrow\ \frac{|0\rangle|u\rangle+|1\rangle e^{\mathrm i\varphi}|u\rangle}{\sqrt2} = \frac{|0\rangle+e^{\mathrm i\varphi}|1\rangle}{\sqrt2}|u\rangle
$$

The target is unchanged, and the phase now belongs to the *control*. A second Hadamard gate on the control turns the phase into probabilities. Its state becomes $\tfrac12\big[(1+e^{\mathrm i\varphi})|0\rangle+(1-e^{\mathrm i\varphi})|1\rangle\big]$, so

$$
P(0) = \tfrac14\big|1+e^{\mathrm i\varphi}\big|^2 = \cos^2\frac\varphi2,\qquad P(1) = \sin^2\frac\varphi2
$$

This is the lower circuit of the figure. It is an interferometer with two paths, and many quantum algorithms are extensions of it.

**Classical functions.** Unitary gates can be undone, while an AND gate cannot. The solution is to keep the input. A function $f$ from $n$ bits to one bit becomes the reversible operation

$$
U_f|x\rangle|y\rangle = |x\rangle|y\oplus f(x)\rangle
$$

which permutes the basis states and is its own inverse, because $f(x)\oplus f(x) = 0$. The **Toffoli gate** $|a,b,c\rangle\to|a,b,c\oplus ab\rangle$ computes AND in this way. Together with qubits prepared in $|0\rangle$ or $|1\rangle$, it can compute every Boolean function. A quantum circuit can therefore do whatever a classical circuit can, with a comparable number of gates.

## Universal sets of gates

Not every unitary operation has to be built as a separate device. Two facts are stated here without proof. First, every unitary on $n$ qubits is a finite product of single-qubit gates and CNOTs. Second, the finite set $\{\mathsf H, T, \mathrm{CNOT}\}$ approximates every unitary as closely as desired, up to an overall phase; the Solovay-Kitaev theorem says that for a fixed number of qubits this can be done efficiently. Such sets are called **universal**.

The gates $\mathsf H$, $S$ and CNOT alone are not universal. They generate the *Clifford* operations, and circuits made of them, starting from $|0\ldots0\rangle$, can be simulated efficiently on a classical computer (Gottesman-Knill theorem), although they create entanglement.

Universal does not mean cheap. A general unitary on $n$ qubits has about $4^n$ real parameters, so most of them need exponentially many gates. Useful algorithms are special cases that need far fewer. In the most powerful ones, such as Shor's, the number of gates grows only as a power of $n$.

## Worked example: reading the phase of a gate

Take the lower circuit with $U = T$ and the target in $|1\rangle$, so that $\varphi = \pi/4$. The control ends with amplitudes

$$
\tfrac12(1+e^{\mathrm i\pi/4}) = 0.854+0.354\,\mathrm i,\qquad \tfrac12(1-e^{\mathrm i\pi/4}) = 0.146-0.354\,\mathrm i
$$

The probabilities are $P(0) = 0.729+0.125 = 0.854$ and $P(1) = 0.021+0.125 = 0.146$, equal to $\cos^2 22.5^\circ$ and $\sin^2 22.5^\circ$. In 1000 runs one expects about 854 zeros, with a statistical spread $\sqrt{1000\times0.854\times0.146} = 11$. With $S$ the probabilities are one half each, and with $Z$ the result is always 1.

If the target is instead $0.6|0\rangle+0.8|1\rangle$, which is not an eigenstate, each component acts separately. The component $|0\rangle$ has phase zero and always gives 0. So $P(0) = 0.36+0.64\times0.854 = 0.906$.

## Checks

**Norm.** For every $\varphi$, $\cos^2(\varphi/2)+\sin^2(\varphi/2) = 1$, as unitarity requires. For $\varphi = 0$ the controlled gate is the identity, the two Hadamard gates cancel because $\mathsf H^2 = \mathbb 1$, and $P(0) = 1$.

**Growth of errors.** Suppose that each gate $U_j$ is replaced by a slightly wrong unitary $V_j$. For two gates,

$$
V_2V_1-U_2U_1 = V_2(V_1-U_1)+(V_2-U_2)U_1
$$

Unitary factors do not change lengths, so the error on any state is at most the sum of the two separate errors. By repetition, $G$ gates with errors at most $\epsilon$ give a total error of at most $G\epsilon$. Errors add; they do not grow exponentially. Still, if each gate fails independently with probability $0.001$, a circuit of 1000 gates runs without any failure with probability only $0.999^{1000} = 0.37$.

## Common mistakes

- **Multiplying the matrices in the order of the drawing.** The leftmost gate is the rightmost factor.
- **Thinking that the control is never affected.** Phase kickback changes it. With a Hadamard gate on both wires before and after, a CNOT even acts as a CNOT with control and target exchanged.
- **Reading a wire as a path in space.** The qubits of a superconducting chip, for example, stay in place, and the wire is only time.
- **Thinking that $n$ qubits return $2^n$ results.** One run returns $n$ bits.
- **Mixing conventions for the order of bits.** Some software takes the top wire as the least significant bit.

## Limits and connections

The circuit model assumes perfect gates and isolated qubits. Interaction with the surroundings requires the *density matrix* and *quantum channels*, and long computations need *quantum error correction*. Other models, such as adiabatic computation, exist as well.

The page builds on the [qubit](qubit.md) and on [Dirac notation](../postulates-and-formalism/dirac-notation.md). Phase kickback on a register of $n$ qubits gives the *Deutsch-Jozsa algorithm*; repeated reflections give *Grover's algorithm*; reading a phase with many controls is the core of *Shor's algorithm*. The devices that carry out the gates are described in *quantum computing platforms*.
