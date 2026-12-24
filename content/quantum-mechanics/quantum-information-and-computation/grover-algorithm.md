---
id: quantum-mechanics/quantum-information-and-computation/grover-algorithm
title: Grover's algorithm
summary: Quantum search of an unstructured database in a number of steps that scales as the square root of its size.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/quantum-circuits
tags: [quantum-mechanics, quantum-algorithms, grover, quantum-search, amplitude-amplification]
aliases: [algoritmo di Grover, algoritmo di ricerca di Grover]
references:
  - title: Grover's algorithm
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Grover%27s_algorithm
    license: CC-BY-SA-4.0
    note: "Checked the 1996 origin, the iteration count for k matches, the optimality results, the figure of 2^64 iterations for a 128-bit key and the limits of the quadratic speed-up."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose that a lock opens with one code out of a million, and that nothing about the lock suggests which code is better than another. The only method is to try. On average half of the codes must be tried. Lov Grover showed in 1996 that a quantum computer able to test codes in superposition needs only about 800 tests. The number of steps grows as the square root of the number of codes. This gain is smaller than an exponential one, but it applies to every problem whose solutions can be recognized.

## The idea in words

The register starts in a superposition of all the candidates with equal amplitudes. Testing them in superposition is not enough, because a measurement would return a random candidate. Grover's method makes the amplitude of the right one grow, by repeating two operations. The first is the test, which changes the sign of the amplitude of the right candidate. This does not alter any probability. The second reflects every amplitude about the average of all of them. The marked amplitude is negative, far below the average, and is sent far above it. The others become slightly smaller.

In geometric terms the state is an arrow in a plane, and each repetition turns it by the same small angle towards the solution. After the right number of turns one measures. If one goes on turning, the arrow passes the solution and moves away.

## Precise statement

There are $N = 2^n$ candidates, labelled by the strings $x$ of $n$ bits, and one of them, $w$, is **marked**. The test is a [quantum circuit](quantum-circuits.md) that applies the **oracle**

$$
O|x\rangle = \begin{cases}-|x\rangle & x = w\\ \ \ |x\rangle & x\ne w\end{cases}\qquad\text{that is}\qquad O = \mathbb 1-2|w\rangle\langle w|
$$

A circuit that computes a function $f$ with $f(w) = 1$ and $f(x) = 0$ otherwise can be used in this way: with its output qubit prepared in $(|0\rangle-|1\rangle)/\sqrt2$, phase kickback produces the sign. One use of $O$ is one **query**. Let

$$
|s\rangle = \mathsf H^{\otimes n}|0\ldots0\rangle = \frac1{\sqrt N}\sum_x|x\rangle
$$

be the uniform superposition, where $\mathsf H^{\otimes n}$ is a Hadamard gate on each qubit. The **Grover iteration** is

$$
\mathcal G = D\,O,\qquad D = 2|s\rangle\langle s|-\mathbb 1
$$

The algorithm prepares $|s\rangle$, applies $\mathcal G$ a number $k$ of times and measures the register. The probability of finding $w$ is

$$
P_k = \sin^2\big[(2k+1)\theta\big],\qquad \sin\theta = \frac1{\sqrt N}
$$

It is close to 1 for $k\approx\frac\pi4\sqrt N$. Here $\theta$ is an angle in radians, and all the other quantities are pure numbers.

## Derivation

**The reflection about the average.** Apply $D$ to a state with amplitudes $c_x$. Since $\langle s|\psi\rangle = \sum_xc_x/\sqrt N = \sqrt N\,\bar c$, where $\bar c$ is the average amplitude, each amplitude changes as

$$
c_x\ \longrightarrow\ 2\bar c-c_x
$$

which is the reflection of $c_x$ about $\bar c$.

**A plane is enough.** Let $|r\rangle$ be the uniform superposition of the $N-1$ unmarked states. The initial state is

$$
|s\rangle = \frac1{\sqrt N}|w\rangle+\sqrt{\frac{N-1}N}\,|r\rangle = \sin\theta\,|w\rangle+\cos\theta\,|r\rangle
$$

Both $O$ and $D$ send combinations of $|w\rangle$ and $|r\rangle$ into combinations of the same kind, with real coefficients. So the state always is an arrow in this plane, $|\phi\rangle = \sin\phi\,|w\rangle+\cos\phi\,|r\rangle$, at an angle $\phi$ from the axis $|r\rangle$.

**Two reflections make a rotation.** The oracle changes the sign of the $|w\rangle$ component, so it takes $\phi$ to $-\phi$, a reflection about the axis $|r\rangle$. The operator $D$ leaves $|s\rangle$ unchanged and reverses the direction orthogonal to it. It is the reflection about the line at angle $\theta$, which takes an angle $\phi'$ to $2\theta-\phi'$. Together,

$$
\phi\ \longrightarrow\ -\phi\ \longrightarrow\ 2\theta+\phi
$$

Each iteration turns the arrow by $2\theta$. Starting from $\phi = \theta$, after $k$ iterations $\phi = (2k+1)\theta$, and the probability of $w$ is $\sin^2\phi$, as stated.

![Left: the state in the plane of the marked state and of the other states for N = 8; it starts at the angle θ and turns by 2θ at each iteration, coming closest to the marked state at k = 2 and passing it at k = 3. Right: success probability after k iterations, circles, on the curve of the formula, compared with a random guess](../../../figures/quantum-mechanics/quantum-information-and-computation/grover-rotation.svg)

**When to stop.** The arrow points along $|w\rangle$ if $(2k+1)\theta = \pi/2$, so the best $k$ is the integer nearest to

$$
k_* = \frac{\pi}{4\theta}-\frac12\approx\frac\pi4\sqrt N
$$

where the last form uses $\theta\approx1/\sqrt N$ for large $N$. Rounding changes $k$ by at most $\tfrac12$, and so the final angle by at most $\theta$. The success probability is therefore at least $\cos^2\theta = 1-1/N$. If the measured candidate fails the test, one simply starts again.

**The gates of $D$.** Since $|s\rangle = \mathsf H^{\otimes n}|0\ldots0\rangle$ and $\mathsf H$ is its own inverse,

$$
D = \mathsf H^{\otimes n}\big(2|0\ldots0\rangle\langle0\ldots0|-\mathbb 1\big)\mathsf H^{\otimes n}
$$

The operation in the middle changes the sign of every basis state except $|0\ldots0\rangle$. It needs a number of elementary gates proportional to $n$ if auxiliary qubits are available. The cost of the whole search is thus dominated by the queries.

## Worked example: eight candidates

Take $n = 3$ and $N = 8$. Then $\sin\theta = 1/\sqrt8$ and $\theta = 20.70^\circ$. The formula gives $k_* = 1.67$, so two iterations are best. Follow the amplitudes.

1. **Start.** All amplitudes are $1/\sqrt8 = 0.3536$. The probability of $w$ is $0.125$.
2. **First iteration.** The oracle makes the marked amplitude $-0.3536$. The average is $(7-1)\times0.3536/8 = 0.2652$. After the reflection the marked amplitude is $2\times0.2652+0.3536 = 0.8839$ and the others are $2\times0.2652-0.3536 = 0.1768$. Now $P_1 = 0.781$.
3. **Second iteration.** The average after the oracle is $(7\times0.1768-0.8839)/8 = 0.0442$. The marked amplitude becomes $0.9723$ and the others $-0.0884$. Now $P_2 = 0.945$.
4. **A third iteration is harmful.** The average is now negative, and $P_3 = 0.330$.

The formula agrees: $5\theta = 103.5^\circ$ and $\sin^2 103.5^\circ = 0.945$. Two classical tests followed by the best guess would succeed with probability $3/8$.

For a large case, $N = 2^{20} = 1\,048\,576$ gives $k_* = 803.7$. With 804 iterations the failure probability is $2.4\times10^{-7}$. A classical search needs about $524\,000$ tests on average. After 1608 iterations, twice too many, the probability of success is about $10^{-10}$.

## Checks

**Four candidates.** For $N = 4$, $\theta = 30^\circ$ and one iteration gives $3\theta = 90^\circ$. The marked item is found with certainty with a single query.

**Small angles.** For $k\ll\sqrt N$, $P_k\approx(2k+1)^2/N$. The probability grows as the square of the number of queries, while in a classical search it grows only linearly, as $k/N$. This is the origin of the square root. Queries add amplitude, and the probability is the square of the amplitude.

**Several solutions.** If $M$ candidates are marked, the same derivation holds with $|w\rangle$ replaced by the uniform superposition of the marked states and $\sin\theta = \sqrt{M/N}$. The number of iterations is about $\frac\pi4\sqrt{N/M}$. For $M = 2$ and $N = 8$ one iteration is exact. For $M = N/2$, $\theta = 45^\circ$ and the probability stays at $\tfrac12$ forever, so the method gives nothing. But then a random guess is already good.

## Limits of the speed-up

Bennett, Bernstein, Brassard and Vazirani proved that any quantum method for this problem needs a number of queries proportional to $\sqrt N$. So Grover's algorithm could at most be improved in the constant. Zalka showed that for a given number of queries no method finds the marked item with a larger probability. An exponential gain for problems without structure is therefore impossible. The square root of $2^n$ is $2^{n/2}$, which is still exponential in $n$.

In cryptography, finding a key of 128 bits would need about $\frac\pi4\,2^{64} = 1.4\times10^{19}$ iterations, one after the other. At a million iterations per second this takes $4.6\times10^5$ years. Dividing the work does not help much: with $p$ machines, each searching $N/p$ keys, the time falls only by $\sqrt p$. Doubling the length of the key restores the original security against this method.

## Common mistakes

- **"More iterations are better."** The probability oscillates, and one must stop at $k_*$.
- **"The oracle must already know the answer."** It must recognize a solution, not know it. Checking that two numbers multiply to a given product is much easier than finding them.
- **Imagining a list of data on a disk.** Loading $N$ unsorted records takes about $N$ steps, which cancels the gain. The natural use is a function that can be computed.
- **Forgetting that the number of solutions fixes $k_*$.** If $M$ is unknown, one runs the algorithm with several different values of $k$, or first estimates $M$ by *quantum counting*.

## Connections

The page builds on [quantum circuits](quantum-circuits.md), in particular on phase kickback, which the *Deutsch-Jozsa algorithm* uses once and Grover's algorithm at every step. The rotation in a plane is the same mathematics as the rotation of a [qubit](qubit.md) between two states. In its general form, called *amplitude amplification*, the method increases the success probability of other quantum algorithms. *Shor's algorithm* obtains a much larger gain because its problem has a structure, a period, that interference can detect. Long searches would also need *quantum error correction*, whose overhead can cancel a gain that is only quadratic.
