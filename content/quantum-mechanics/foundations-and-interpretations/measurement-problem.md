---
id: quantum-mechanics/foundations-and-interpretations/measurement-problem
title: Measurement problem
summary: The tension between unitary evolution and the apparent collapse of the state on measurement.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/quantum-measurement
  - quantum-mechanics/open-systems/decoherence
tags: [quantum-mechanics, foundations, measurement, collapse, interpretations]
aliases: [problema della misura]
references:
  - title: "On the measurement problem in quantum mechanics: a simple proposal"
    author: Luigi E. Picasso
    url: https://arxiv.org/abs/2601.00010
    license: CC-BY-4.0
    note: Checked sections 1 and 2 only, for the two kinds of evolution, the entangled state of system and apparatus, and why unitary evolution cannot give a mixture. Its own proposal is not used.
  - title: Recasting Schrödinger's Cat Thought Experiment as a Remote Measurement Problem
    author: L. L. Brugger, C. Duarte, B. F. Rizzuti
    url: https://arxiv.org/abs/2512.17991
    license: CC-BY-4.0
    note: Checked the date 1935 of Schrödinger's cat.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Quantum mechanics uses two rules for how a state changes. Left alone, a system follows the Schrödinger equation, which is linear and deterministic. When it is measured, its state jumps at random to one of several alternatives. The measuring device is made of atoms, so the first rule should apply to it as well. If it does, the jump never comes out of the calculation. The measurement problem is the question of how these two rules fit together, and of what a measurement is.

## The idea in words

Consider a detector whose pointer goes left if an atom is in state $|0\rangle$ and right if it is in state $|1\rangle$. If the atom is in a superposition of the two, a linear equation of motion does not make the pointer choose. It produces a superposition of "atom 0, pointer left" and "atom 1, pointer right". Yet in the laboratory we see one position.

Erwin Schrödinger made the difficulty vivid in 1935. An atom that may or may not decay is connected to a device that kills a cat. Described by the linear equation, atom and cat end in a superposition that contains both a living and a dead cat. Calling this absurd does not remove it: one has to say which step of the description is wrong or misread.

## Precise statement

The problem can be put as three claims, in a form adapted from the philosopher Tim Maudlin.

1. **Completeness.** The quantum state specifies all the physical properties of a system.
2. **Linearity.** The state always evolves by a linear, unitary operator.
3. **Single results.** Each measurement ends with one definite result, and identical initial states can give different results.

Each claim looks reasonable, but they cannot all be true. The next section shows why.

## Derivation of the conflict

Let the system have orthonormal states $|0\rangle$ and $|1\rangle$. The apparatus starts in the normalized state $|R\rangle$, for "ready". Its final states $|A_0\rangle$ and $|A_1\rangle$, pointer left and pointer right, are orthogonal because they can be told apart with certainty. A good device must work when the result is certain, so the unitary operator $U$ of the interaction satisfies

$$
U|0\rangle|R\rangle = |0\rangle|A_0\rangle,\qquad U|1\rangle|R\rangle = |1\rangle|A_1\rangle
$$

Now let the system start in $c_0|0\rangle+c_1|1\rangle$, with $|c_0|^2+|c_1|^2 = 1$. By linearity alone,

$$
U\big(c_0|0\rangle+c_1|1\rangle\big)|R\rangle = c_0|0\rangle|A_0\rangle+c_1|1\rangle|A_1\rangle\equiv|\Phi\rangle
$$

If neither coefficient is zero, this is neither $|0\rangle|A_0\rangle$ nor $|1\rangle|A_1\rangle$. By claim 1 there is no further fact about where the pointer is, so claim 3 fails. Moreover, the same initial state always leads to the same $|\Phi\rangle$, whereas claim 3 allows different results.

**Ignorance of the apparatus does not help.** Perhaps the ready state differs a little from run to run, and the unknown detail decides the result. Let the possible ready states be $|R_k\rangle$. A working device must take $|0\rangle|R_k\rangle$ to some state $|L_k\rangle$ with the pointer left, and $|1\rangle|R_k\rangle$ to some state $|D_k\rangle$ with the pointer right, for every $k$. Linearity then gives $c_0|L_k\rangle+c_1|D_k\rangle$. For every single $k$ the two pointer positions appear with weights $|c_0|^2$ and $|c_1|^2$. No choice of $k$ gives one position only.

## What decoherence changes, and what it does not

A real pointer is surrounded by air and light, and [decoherence](../open-systems/decoherence.md) sets in. It deals with two parts of the problem.

- **Which alternatives?** The state $(|0\rangle|0\rangle+|1\rangle|1\rangle)/\sqrt2$ can equally be written $(|+\rangle|+\rangle+|-\rangle|-\rangle)/\sqrt2$, with $|\pm\rangle = (|0\rangle\pm|1\rangle)/\sqrt2$. The formula alone does not say which observable was measured. The environment records positions, not superpositions of positions, and this selects the pointer states.
- **Why no interference?** The reduced state of system and apparatus becomes diagonal in those alternatives to extreme accuracy.

What remains is the problem of results. The larger state, environment included, is still a superposition of both alternatives. The diagonal reduced state arises from ignoring part of an entangled whole. It has the same matrix as a mixture in which one alternative is real and unknown, but it was not prepared in that way. To pass from "both, without interference" to "one or the other" takes an additional statement, and here interpretations differ.

## Worked example: collapse or superposition?

The two rules make different predictions, at least in principle. Take $|c_0|^2 = 0.36$ and $|c_1|^2 = 0.64$, and imagine a test that asks whether system and apparatus are in the state $|\Phi\rangle$.

If the evolution was unitary and nothing else was involved, the answer is yes with probability $1$. If a collapse occurred, the state is $|0\rangle|A_0\rangle$ with probability $0.36$, and then the test gives yes with probability $|\langle\Phi|0,A_0\rangle|^2 = 0.36$. The other case is similar, so

$$
p_\text{coll} = 0.36^2+0.64^2 = 0.539
$$

Now let $N$ particles of the environment also react to the pointer. Suppose that the two states in which each is left have overlap $\eta$. The decoherence factor is $r = \eta^N$, and if the test does not include those particles

$$
p_\text{uni} = |c_0|^4+|c_1|^4+2|c_0|^2|c_1|^2\,r = 0.539+0.461\,\eta^N
$$

To separate the two values at three standard deviations one needs about $n = 9\,p_\text{coll}(1-p_\text{coll})/(p_\text{uni}-p_\text{coll})^2$ runs. For $\eta = 0.99$, a very weak record per particle:

| $N$ | $r$ | $p_\text{uni}$ | runs needed |
|---|---|---|---|
| 10 | $0.904$ | $0.956$ | $13$ |
| 100 | $0.366$ | $0.708$ | $79$ |
| 1000 | $4.3\times10^{-5}$ | $0.53922$ | $5.7\times10^9$ |

A real pointer has some $10^{20}$ atoms. The difference is then beyond any test that leaves out the environment. This is why the collapse rule works so well in practice, and also why practice has not yet settled what happens. A test on the *whole*, environment included, would again give $1$ against $0.539$.

![Left: the three claims that conflict and the approaches that give up each one. Right: probability of the result Φ against the number N of unobserved particles, for overlaps 0.99 and 0.90; both unitary curves approach the value 0.539 predicted after collapse](../../../figures/quantum-mechanics/foundations-and-interpretations/measurement-problem-claims.svg)

## The main responses

Each response rejects or reinterprets a claim, and each has a cost that its critics stress.

- **Add something to the state.** In *Bohmian mechanics* particles always have positions, and the pointer is where its particles are. The price is an explicitly nonlocal law of motion.
- **Change the equation.** *Objective collapse theories* add a random term that is negligible for atoms and fast for pointers. They make new predictions, which experiments can test, and they contain new constants.
- **Accept all results.** The *many-worlds interpretation* keeps only the linear equation. Each result occurs in its own branch. Its critics ask what probability then means.
- **Change what the state is for.** *Copenhagen* views and *QBism* do not read the state as a full description of reality, but as a tool for predictions about results. Collapse is then an update of the description. Critics ask where the division between tool and described world lies.

Some physicists consider the whole question a pseudoproblem, because the rules predict every experiment made so far. In a poll of 33 participants of a conference on foundations, held in 2011, $27\%$ chose this answer, while $24\%$ called it a severe difficulty; more than one answer was allowed. The sample is small and is not representative of physicists in general.

## Checks

If $c_1 = 0$, then $p_\text{coll} = p_\text{uni} = 1$. With no superposition the two rules agree and there is no problem. For $\eta = 0$ a single particle suffices to make them agree on all tests that ignore it. The largest difference, $2|c_0|^2|c_1|^2 = \frac12$, occurs for equal weights. All quantities in the example are pure numbers, as probabilities must be.

## Common mistakes

- **"Decoherence solves it."** Decoherence explains the lack of interference and selects the alternatives. A rule or an interpretation is still needed to speak of one result.
- **"The uncertainty principle causes it."** The derivation uses only linearity. No pair of incompatible observables appears.
- **"The problem is the randomness."** A random law is not contradictory. The difficulty is that one rule is random and the other is not, without a criterion for when each applies.
- **"Consciousness must cause collapse."** This has been proposed, but it is one minority answer and not a consequence of the theory.

## Connections

The two rules come from the page on [quantum measurement](../postulates-and-formalism/quantum-measurement.md). The comparison of an entangled whole with its parts uses the [partial trace](../open-systems/partial-trace.md) and the [density matrix](../open-systems/density-matrix.md). The pages on the *Copenhagen interpretation*, the *many-worlds interpretation*, *Bohmian mechanics*, *objective collapse theories* and *QBism* develop the responses listed above.
