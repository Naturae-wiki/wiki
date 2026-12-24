---
id: quantum-mechanics/quantum-information-and-computation/quantum-error-correction
title: Quantum error correction
summary: Encoding logical qubits in many physical ones so that errors can be detected and corrected without measuring the data.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/quantum-circuits
  - quantum-mechanics/quantum-information-and-computation/entanglement
tags: [quantum-mechanics, quantum-error-correction, stabilizer-codes, surface-code, fault-tolerance]
aliases: [correzione degli errori quantistici, codici quantistici a correzione d'errore]
references:
  - title: Introduction to Quantum Error Correction and Fault Tolerance
    author: Steven M. Girvin
    url: https://arxiv.org/abs/2111.08894
    license: CC-BY-4.0
    note: Checked the parity measurements of the three-qubit code, the Knill-Laflamme conditions, the nine-qubit code and the dates 1995 and 1996.
  - title: Quantum error correction below the surface code threshold
    author: Google Quantum AI and Collaborators
    url: https://arxiv.org/abs/2408.13687
    license: CC-BY-4.0
    note: Checked the logical errors at distances 3, 5 and 7, the factor 2.14, the lifetimes, the qubit counts and the forecast of distance 27 for one error in a million cycles.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The best two-qubit gates of today fail about once in a thousand to ten thousand operations, and useful algorithms need many millions of them. Quantum error correction closes this gap. It stores one **logical qubit** in the joint state of many physical ones, so that the usual errors leave a visible trace and can be undone, while the stored information itself is never looked at.

## The idea in words

A classical bit is protected by repetition. Send 000 or 111 instead of 0 or 1, and if one bit is flipped, the majority still tells the truth. For a [qubit](qubit.md) this recipe seems to fail for three reasons. An unknown quantum state cannot be copied. Looking at the qubits to find the majority would destroy a superposition. And errors are not only flips: a qubit can be rotated by any small angle.

All three obstacles can be avoided. Instead of copying the state, we spread it over several qubits by *entanglement*. Instead of asking each qubit for its value, we ask only whether two qubits are *equal*. The answer locates the error and says nothing about the stored amplitudes. And the act of asking forces a small rotation to become either no error or a complete flip.

## The three-qubit code

Encode $\alpha|0\rangle+\beta|1\rangle$ as

$$
|\psi_L\rangle = \alpha|000\rangle+\beta|111\rangle
$$

Two CNOT gates do this, as in the figure. The result is entangled and is not three copies: a copy would be $(\alpha|0\rangle+\beta|1\rangle)^{\otimes3}$, which contains terms such as $|001\rangle$.

Let $X_i$ and $Z_i$ be the Pauli gates on qubit $i$. The products $Z_1Z_2$ and $Z_2Z_3$ have eigenvalue $+1$ when the two bits are equal and $-1$ when they differ. Both have the value $+1$ on $|000\rangle$ and on $|111\rangle$, so measuring them does not disturb $|\psi_L\rangle$. If one qubit is flipped, the values change:

| error | state | $Z_1Z_2$ | $Z_2Z_3$ |
|---|---|---|---|
| none | $\alpha\lvert000\rangle+\beta\lvert111\rangle$ | $+1$ | $+1$ |
| $X_1$ | $\alpha\lvert100\rangle+\beta\lvert011\rangle$ | $-1$ | $+1$ |
| $X_2$ | $\alpha\lvert010\rangle+\beta\lvert101\rangle$ | $-1$ | $-1$ |
| $X_3$ | $\alpha\lvert001\rangle+\beta\lvert110\rangle$ | $+1$ | $-1$ |

The pair of results is the **syndrome**. Each row has its own syndrome, and in each row both terms give the same one, so $\alpha$ and $\beta$ are untouched. Applying the same $X_i$ again restores the state. In a circuit each parity is written onto an extra qubit by two CNOT gates, and only the extra qubit is measured.

![Left: circuit that encodes a qubit in three, suffers a flip of the second qubit, and measures the parities of qubits 1, 2 and 2, 3 with two extra qubits; both results are −1. Right: logical error per cycle of surface codes of distance 3, 5 and 7 measured in 2024, and the extrapolation of the same law down to one error in a million](../../../figures/quantum-mechanics/quantum-information-and-computation/error-correction-circuit-and-scaling.svg)

## Why small errors become discrete

Suppose that qubit 1 is rotated by a small angle, $E = e^{-\mathrm i\epsilon X_1} = \cos\epsilon\,\mathbb 1-\mathrm i\sin\epsilon\,X_1$. The state becomes

$$
E|\psi_L\rangle = \cos\epsilon\,|\psi_L\rangle-\mathrm i\sin\epsilon\,X_1|\psi_L\rangle
$$

The two terms have different syndromes. The measurement therefore projects on one of them: with probability $\cos^2\epsilon$ the error disappears, and with probability $\sin^2\epsilon$ a complete flip remains, which is known and corrected.

This argument is general. Every operator on one qubit is a combination $a\mathbb 1+bX+cY+dZ$, and $Y = \mathrm iXZ$. A code that corrects $X$, $Z$ and their product on any one qubit corrects *every* error on one qubit, including contact with an environment, whose Kraus operators are such combinations.

## Phase errors, and the general condition

The three-qubit code does nothing against $Z$, since $Z_1|\psi_L\rangle = \alpha|000\rangle-\beta|111\rangle$ looks like another valid state. In the basis $|\pm\rangle = (|0\rangle\pm|1\rangle)/\sqrt2$, however, $Z$ exchanges $|+\rangle$ and $|-\rangle$. So $\alpha|{+}{+}{+}\rangle+\beta|{-}{-}{-}\rangle$ corrects one phase flip. Peter Shor combined the two ideas in 1995: each of the three qubits of the phase code is itself encoded in three qubits. The resulting nine-qubit code corrects any error on one qubit. Andrew Steane found a seven-qubit code in 1996.

When can a set of errors $E_a$ be corrected? Let $P$ be the projector on the space of encoded states. The **Knill-Laflamme condition** is

$$
PE_a^\dagger E_bP = \alpha_{ab}P
$$

where the numbers $\alpha_{ab}$ do not depend on the encoded state. In words, the environment can learn which error happened but nothing about the data.

To see that the condition is sufficient, note that the matrix $\alpha_{ab}$ is Hermitian and positive, so a unitary change of the set of errors makes it diagonal, $PF_a^\dagger F_bP = \beta_a\delta_{ab}P$. For $a\ne b$ the spaces $F_aP$ and $F_bP$ are orthogonal, so a measurement can tell which error occurred. For $a = b$, all inner products between encoded states are multiplied by the same number $\beta_a$. (If $\beta_a = 0$, that error never occurs.) Hence $F_a/\sqrt{\beta_a}$ acts on the code as a unitary operation, and it can be undone.

**How many qubits are needed?** If one logical qubit is stored in $n$, there are $3n$ single-qubit Pauli errors and the case of no error. If each needs its own two-dimensional space, then $2(3n+1)\le2^n$. For $n = 4$ this reads $26\le16$, which is false, and for $n = 5$ it reads $32\le32$. A five-qubit code exists and is the smallest possible.

## Many errors: distance, threshold and surface codes

The **distance** $d$ of a code is the smallest number of single-qubit Pauli errors that changes one encoded state into another without being noticed. A code of odd distance $d$ corrects any $(d-1)/2$ errors.

Real syndrome measurements are themselves imperfect, so they are repeated in cycles, and the circuits must keep one fault from spreading to many qubits. This is called **fault tolerance**. Roughly, a logical error then needs $(d+1)/2$ faults, and its probability per cycle is

$$
\varepsilon_d\approx A\Big(\frac p{p_\text{th}}\Big)^{(d+1)/2}
$$

Here $p$ is the physical error probability per operation, $A$ is a constant and $p_\text{th}$ is the **threshold**. All are pure numbers. If $p<p_\text{th}$, a larger code is better, and the error falls exponentially with $d$. If $p>p_\text{th}$, added qubits bring more errors than they remove.

The **surface code** places $d^2$ data qubits on a square grid, with $d^2-1$ measuring qubits between them. Each checks a product of $X$ or of $Z$ on its two or four neighbours. It needs only links between neighbours and has a high threshold, somewhat below one percent. The price is the number of qubits, $2d^2-1$ for each logical one.

## Worked example

**Three qubits.** Let each qubit flip independently with probability $p$, and let the correction be perfect. It fails if two or three qubits flip:

$$
p_L = 3p^2(1-p)+p^3 = 3p^2-2p^3
$$

For $p = 0.01$, $p_L = 2.98\times10^{-4}$, which is 34 times smaller. Encoding each of the three qubits again gives $p_L(p_L(p)) = 2.7\times10^{-7}$ with nine qubits.

**A real device.** In 2024 a superconducting processor kept a logical qubit in surface codes of distance 3, 5 and 7. The errors per cycle were $6.50\times10^{-3}$, $3.03\times10^{-3}$ and $1.43\times10^{-3}$. Each step of 2 in $d$ divides the error by about $\Lambda = 2.14$, so the device is below threshold. At distance 7 the logical qubit lived for $291\unit{\mu s}$, longer than the best physical one, $119\unit{\mu s}$.

How large must the code be for an error of $10^{-6}$? We need $1.43\times10^{-3}/2.14^{(d-7)/2}\le10^{-6}$, so

$$
d\ge7+2\,\frac{\ln1430}{\ln2.14} = 26.1
$$

The next odd number is $27$, with $2\cdot27^2-1 = 1457$ physical qubits. The measured errors correspond to $\varepsilon_d = 0.030/\Lambda^{(d+1)/2}$. If all physical errors were halved, $\Lambda$ would double to $4.28$, and by the same formula $d = 15$, with 449 qubits, would be enough.

## Checks

**Where repetition stops helping.** The equation $3p^2-2p^3 = p$ has the solutions $0$, $\tfrac12$ and $1$. Below $\tfrac12$ the code helps. The threshold of a real computer is far lower, because the checks fail too.

**Small errors.** Let all three qubits be rotated by $\epsilon$. Each one alone has error probability $\sin^2\epsilon\approx\epsilon^2$. After correction only events with two or more flips survive, of order $\epsilon^4$.

## Common mistakes

- **Calling the code a set of copies.** In $|\psi_L\rangle$ with $|\alpha| = |\beta|$ each single qubit is in the state $\mathbb 1/2$ and says nothing about the relative phase of $\alpha$ and $\beta$.
- **Measuring $Z_1$, $Z_2$ and $Z_3$ and comparing.** This also gives the parities, but it reveals the bits and destroys the superposition. Only the products may be measured.
- **Believing that a correction removes every error.** Two flips in the three-qubit code give the syndrome of the third flip, and the "correction" completes a logical error.
- **Counting logical and physical qubits together.** A hundred physical qubits may make a single logical one.

## Limits and connections

The estimates assume rare and independent errors. A cosmic ray that disturbs a whole chip, or a qubit that leaves its two levels, breaks this assumption and must be handled separately. Protecting a stored qubit is also not enough: gates must act on encoded data. Many codes offer only the Clifford gates in a simple form, and the remaining $T$ gate needs further resources.

The page uses the CNOT and Pauli gates of [quantum circuits](quantum-circuits.md) and the [entanglement](entanglement.md) of many qubits. The errors themselves are *quantum channels*, whose capacity limits every code. The number of physical qubits required for *Shor's algorithm* is dominated by this overhead, and *quantum computing platforms* compares the devices.
