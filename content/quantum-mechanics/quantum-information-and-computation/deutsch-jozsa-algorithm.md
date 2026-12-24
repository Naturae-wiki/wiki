---
id: quantum-mechanics/quantum-information-and-computation/deutsch-jozsa-algorithm
title: Deutsch-Jozsa algorithm
summary: First algorithm to show exponential quantum advantage, deciding whether a function is constant or balanced.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/quantum-circuits
tags: [quantum-mechanics, quantum-algorithms, deutsch-jozsa, oracle, quantum-computing]
aliases: [algoritmo di Deutsch-Jozsa, algoritmo di Deutsch]
references:
  - title: Deutsch–Jozsa algorithm
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Deutsch%E2%80%93Jozsa_algorithm
    license: CC-BY-SA-4.0
    note: "Checked the authors and dates 1985, 1992, 1998, the query counts of the early versions, the deterministic and randomized classical costs and the remark on Simon's problem."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Can a quantum computer solve a problem with fewer steps than any classical one? The Deutsch-Jozsa algorithm gives a clean example where the answer can be proved. The problem was invented for this purpose and has no practical use. Its value is that every step can be followed by hand, and that the same steps return in more useful algorithms.

## The idea in words

You are given a closed box that computes a function. You put in a string of $n$ bits and it returns 0 or 1. You are promised that the function is of one of two kinds. Either it is **constant**, with the same value for all inputs, or it is **balanced**, with the value 0 for exactly half of the inputs and 1 for the other half. You must find out which, using the box as few times as possible.

A classical user learns one value at a time. After many equal answers the function is probably constant, but certainty requires more than half of the inputs. A quantum user can send in a superposition of all inputs. This does not reveal all the values, because a measurement gives only one string. But the question is not about any single value. It concerns a property of all of them together, and interference can test exactly this property in one use of the box.

## Precise statement

Let $f$ take a string $x$ of $n$ bits to one bit $f(x)$. The box, called an **oracle**, is the unitary operation described on the page on [quantum circuits](quantum-circuits.md),

$$
U_f|x\rangle|y\rangle = |x\rangle|y\oplus f(x)\rangle
$$

where $|x\rangle$ is a register of $n$ qubits, $|y\rangle$ is one more qubit and $\oplus$ is addition modulo 2. One application of $U_f$ is one **query**. The cost of a method is the number of its queries, a pure number.

**Result.** If $f$ is promised to be constant or balanced, one query decides which, with certainty. The register is measured at the end:

- all bits are 0: $f$ is constant;
- at least one bit is 1: $f$ is balanced.

A classical method without errors needs $2^{n-1}+1$ queries in the worst case. To see this, suppose that $2^{n-1}$ queries have all given 0. The other half of the inputs may give 0, and then $f$ is constant, or 1, and then $f$ is balanced. The answers so far fit both cases, so another query is needed. After $2^{n-1}+1$ equal answers a balanced function is excluded.

## Derivation

![Top: circuit of the algorithm, with the states of the text marked by dashed lines. Bottom: probabilities of the eight results for three functions of three bits. The constant function always gives 000, the balanced one never does, and a function that is neither gives 000 with probability 0.5625](../../../figures/quantum-mechanics/quantum-information-and-computation/deutsch-jozsa-outcomes.svg)

**Step 1: superposition.** The Hadamard gate sends $|0\rangle$ to $(|0\rangle+|1\rangle)/\sqrt2$ and $|1\rangle$ to $|-\rangle = (|0\rangle-|1\rangle)/\sqrt2$. Both cases are contained in $\mathsf H|x_1\rangle = \sum_{z_1}(-1)^{x_1z_1}|z_1\rangle/\sqrt2$, with $z_1 = 0, 1$. Multiplying $n$ such factors gives the rule for a whole register:

$$
\mathsf H^{\otimes n}|x\rangle = \frac1{\sqrt{2^n}}\sum_z(-1)^{x\cdot z}|z\rangle,\qquad x\cdot z = x_1z_1+\cdots+x_nz_n
$$

where $\mathsf H^{\otimes n}$ means one Hadamard gate on each qubit. Starting from $|0\ldots0\rangle|1\rangle$, the gates before the oracle produce

$$
|\psi_1\rangle = \frac1{\sqrt{2^n}}\sum_x|x\rangle\,|-\rangle
$$

**Step 2: the query.** The oracle acts on each term separately. If $f(x) = 0$, nothing happens. If $f(x) = 1$, the last qubit is flipped, and $|-\rangle$ becomes $(|1\rangle-|0\rangle)/\sqrt2 = -|-\rangle$. In both cases the result is a factor $(-1)^{f(x)}$:

$$
|\psi_2\rangle = \frac1{\sqrt{2^n}}\sum_x(-1)^{f(x)}|x\rangle\,|-\rangle
$$

This is phase kickback: $|-\rangle$ is an eigenstate of the flip with eigenvalue $-1$, and the sign can be assigned to the register. The last qubit has returned to its initial state and plays no further role. All the values of $f$ are now written in the signs of the amplitudes. A measurement at this point would be useless, because all the probabilities are still $1/2^n$.

**Step 3: interference.** Apply $\mathsf H^{\otimes n}$ again, using the rule of step 1 for every $|x\rangle$. The register becomes

$$
|\psi_3\rangle = \sum_z a_z|z\rangle,\qquad a_z = \frac1{2^n}\sum_x(-1)^{f(x)+x\cdot z}
$$

**Step 4: measurement.** For $z = 0\ldots0$ the product $x\cdot z$ vanishes, and

$$
a_{0\ldots0} = \frac1{2^n}\sum_x(-1)^{f(x)} = \frac{(\text{number of zeros of }f)-(\text{number of ones of }f)}{2^n}
$$

If $f$ is constant, all the signs are equal and $a_{0\ldots0} = \pm1$. The result $0\ldots0$ is certain. If $f$ is balanced, the signs cancel in pairs and $a_{0\ldots0} = 0$. The result $0\ldots0$ never occurs. This proves the statement.

## Worked example with three bits

Let $f(x_1,x_2,x_3) = x_1x_2\oplus x_3$. A circuit for the oracle is a Toffoli gate controlled by $x_1$ and $x_2$ and a CNOT controlled by $x_3$, both acting on the last qubit. For the inputs $000, 001, \ldots, 111$ the values are

$$
f = 0,\ 1,\ 0,\ 1,\ 0,\ 1,\ 1,\ 0
$$

There are four zeros and four ones, so $f$ is balanced. After the query the eight amplitudes are $+,-,+,-,+,-,-,+$ times $1/\sqrt8 = 0.354$. Their sum is zero, so $a_{000} = 0$. Another amplitude is $a_{001}$, where the sign of every term with $x_3 = 1$ is reversed:

$$
a_{001} = \tfrac18(1+1+1+1+1+1-1-1) = \tfrac12
$$

The complete calculation gives $a_{001} = a_{011} = a_{101} = \tfrac12$, $a_{111} = -\tfrac12$ and zero for the others. The four results 001, 011, 101 and 111 have probability $\tfrac14$ each, and the total is 1. Each of them contains a 1, so each proves that $f$ is not constant.

A classical user without errors needs up to $2^2+1 = 5$ queries. With $n = 30$ bits the number is $2^{29}+1 = 536\,870\,913$, against one quantum query.

## Checks

**One bit.** For $n = 1$ there are four functions: two constant, $f = 0$ and $f = 1$, and two balanced, $f = x$ and $f = 1\oplus x$. Here $a_0 = \tfrac12[(-1)^{f(0)}+(-1)^{f(1)}]$ and $a_1 = \tfrac12[(-1)^{f(0)}-(-1)^{f(1)}]$. The result is therefore the bit $f(0)\oplus f(1)$, which is Deutsch's original question. One query gives it, while a classical user needs both values. But the user does not learn $f(0)$ or $f(1)$ separately.

**When the promise fails.** The function $f = x_1x_2x_3$ is 1 for one input out of eight. Then $a_{000} = (7-1)/8 = 0.75$, and 000 appears with probability $0.5625$. The result no longer has a definite meaning. The certainty of the algorithm rests on the promise.

## How large is the advantage?

The comparison must be stated with care. The gap between 1 and $2^{n-1}+1$ holds for classical methods that never fail. Suppose that a small probability of error is allowed. Choose $k$ inputs at random, independently, and answer "constant" if all the values agree. The answer is wrong only if $f$ is balanced and all $k$ values happen to agree. The first value is arbitrary and each of the others agrees with it with probability $\tfrac12$, so

$$
P_\text{error} = 2^{-(k-1)}
$$

For $k = 20$ this is $1.9\times10^{-6}$, whatever $n$ is. The exponential advantage thus exists for exact answers, and disappears if a tiny error is accepted. *Simon's problem*, solved with a similar circuit, has an exponential gap in queries even against classical methods with errors.

The count also treats the oracle as a black box. If a formula for $f$ is given, other classical methods may be possible, and the number of queries says nothing about them.

## Common mistakes

- **"The computer evaluates all values at once and reads them."** The values are in the signs of $|\psi_2\rangle$, and only one global property is read.
- **Preparing the last qubit in $|0\rangle$ without a Hadamard gate.** Then the query in general entangles it with the register instead of producing signs, and the interference of step 3 fails.
- **Expecting a particular string for a balanced function.** Any string except $0\ldots0$ can appear, depending on $f$.
- **Quoting the exponential speed-up without the words "exact" and "query".**

## History and connections

David Deutsch proposed the problem for one bit in 1985, with a method that succeeded half of the time. Deutsch and Richard Jozsa treated $n$ bits in 1992, with two queries and a certain result. The form with one query is due to Cleve, Ekert, Macchiavello and Mosca in 1998.

The circuit also solves another problem without changes. If $f(x) = s\cdot x$ modulo 2 for an unknown string $s$, then $a_z = 2^{-n}\sum_x(-1)^{x\cdot(s+z)}$, which is 1 for $z = s$ and 0 otherwise. One query reveals all of $s$. This is the *Bernstein-Vazirani problem*. *Grover's algorithm* uses the same oracle with signs, and repeats the interference many times. *Shor's algorithm* replaces the last Hadamard gates with the quantum Fourier transform, which detects periods.
