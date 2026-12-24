---
id: quantum-mechanics/postulates-and-formalism/quantum-measurement
title: Quantum measurement
summary: Projective measurement, Born rule probabilities and the state update after an outcome is obtained.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/observables-and-operators
tags: [quantum-mechanics, measurement, born-rule, projectors]
aliases: [misura quantistica, misura in meccanica quantistica]
references:
  - title: Measurement in quantum mechanics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Measurement_in_quantum_mechanics
    license: CC-BY-SA-4.0
    note: "Checked the Lüders rule with projectors onto eigenspaces, the POVM generalization, and the caveat that a measurement may destroy the system."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A quantum measurement does two things. It produces a result, drawn at random with probabilities fixed by the state, and it leaves the system in a new state that depends on the result. This page states the standard rules for an ideal, or *projective*, measurement and derives their main consequences: a result can be repeated, a measurement generally disturbs the system, and the order of measurements matters.

## The idea in words

Each possible result of an [observable](observables-and-operators.md) has its own subspace of the state space, containing the states for which that result is certain. These subspaces are mutually orthogonal and together fill the whole space. A state vector can therefore be split into perpendicular pieces, one for each result, like a vector in space split into its components along the axes.

Measuring selects one piece. The probability of selecting it is its squared length, and the squared lengths add up to one by Pythagoras' theorem. After the measurement the other pieces are gone, and the selected piece, stretched back to unit length, is the new state. If the state was already inside one subspace, there is only one piece, the result is certain and nothing changes.

## Precise statement

Let the system be in the normalized state $|\psi\rangle$, and let the observable be $A = \sum_a a\,P_a$. The real numbers $a$ are its distinct eigenvalues and $P_a$ is the projector onto the eigenspace of $a$, with
$$
P_a^\dagger = P_a,\qquad P_aP_b = \delta_{ab}P_a,\qquad \sum_aP_a = \mathbb 1
$$

- **Results.** A measurement of $A$ gives one of the eigenvalues $a$, in the units of the quantity.
- **Born rule.** The result $a$ has the dimensionless probability
$$
p(a) = \langle\psi|P_a|\psi\rangle = \lVert P_a|\psi\rangle\rVert^2
$$
- **State update (Lüders rule).** If the result is $a$, the state just after the measurement is
$$
|\psi_a\rangle = \frac{P_a|\psi\rangle}{\sqrt{p(a)}}
$$

For a non-degenerate eigenvalue $P_a = |a\rangle\langle a|$. Then $p(a) = |\langle a|\psi\rangle|^2$, and the new state is $|a\rangle$ up to a phase. The update is also called *collapse* or *reduction* of the state.

## Consequences, derived

**The new state is normalized.** Its squared norm is $\langle\psi|P_a^\dagger P_a|\psi\rangle/p(a) = \langle\psi|P_a|\psi\rangle/p(a) = 1$. The square root in the denominator is there for this purpose.

**Results are repeatable.** Measure $A$ again immediately, before the state evolves. Since $P_a|\psi_a\rangle = P_a^2|\psi\rangle/\sqrt{p(a)} = |\psi_a\rangle$, the probability of finding $a$ again is $\langle\psi_a|P_a|\psi_a\rangle = 1$. For another value $b$, $P_bP_a = 0$ and the probability is zero. Randomness enters the first time only.

**Sequences.** Let a measurement of $A$ with result $a$ be followed at once by one of $B = \sum_b b\,Q_b$, where $Q_b$ are the projectors of $B$. The probability of the pair is the product of the probability of $a$ and that of $b$ in the updated state:
$$
p(a\text{ then }b) = p(a)\,\frac{\langle\psi|P_aQ_bP_a|\psi\rangle}{p(a)} = \lVert Q_bP_a|\psi\rangle\rVert^2
$$
In the opposite order it is $\lVert P_aQ_b|\psi\rangle\rVert^2$. If the projectors commute the two are equal for every state; in general they differ.

**An unread measurement still has an effect.** If $A$ is measured and the result ignored, the probability of $b$ is $\sum_a\lVert Q_bP_a|\psi\rangle\rVert^2$. Without the first measurement it would be $\lVert\sum_aQ_bP_a|\psi\rangle\rVert^2$. A sum of squares replaces the square of a sum, so the interference terms between different $a$ are lost.

## Worked example 1: a degenerate result

A system has three orthonormal states $|1\rangle,|2\rangle,|3\rangle$. The observable $A$ has the value $a_1$ in both $|1\rangle$ and $|2\rangle$, and $a_2$ in $|3\rangle$. The state is $|\psi\rangle = \frac13\big(|1\rangle+2|2\rangle+2|3\rangle\big)$, whose norm is $(1+4+4)/9 = 1$.

The projector on $a_1$ is $|1\rangle\langle1|+|2\rangle\langle2|$. So $p(a_1) = \frac19+\frac49 = \frac59 \approx 0.556$ and $p(a_2) = \frac49 \approx 0.444$. After the result $a_1$ the state is
$$
|\psi_{a_1}\rangle = \frac{\frac13(|1\rangle+2|2\rangle)}{\sqrt{5/9}} = \frac{|1\rangle+2|2\rangle}{\sqrt5}
$$
The superposition of $|1\rangle$ and $|2\rangle$ survives, with its relative amplitudes unchanged, because the measurement did not distinguish them. A finer apparatus that did distinguish them would leave either $|1\rangle$ or $|2\rangle$, a different final state.

To confirm the number $5/9$ one needs many copies of the system. With $1000$ runs the observed fraction has a statistical standard deviation $\sqrt{\frac59\cdot\frac49\cdot\frac1{1000}} = 0.016$.

## Worked example 2: the order of spin measurements

For a spin one-half let $Z$ and $X$ be the spin components along $z$ and $x$, in units of $\hbar/2$, so that all results are $\pm1$. The eigenkets of $Z$ are $|0\rangle$ for $+1$ and $|1\rangle$ for $-1$. Those of $X$ are $|\pm\rangle = (|0\rangle\pm|1\rangle)/\sqrt2$.

Start from $|0\rangle$. Measuring $Z$ gives $+1$ with certainty. Now measure $X$ first. Each result has probability $|\langle\pm|0\rangle|^2 = \frac12$, and the state becomes $|+\rangle$ or $|-\rangle$. In either case a following measurement of $Z$ gives $-1$ with probability $|\langle1|\pm\rangle|^2 = \frac12$. The total probability of $Z=-1$ is $\frac12\cdot\frac12+\frac12\cdot\frac12 = \frac12$, although it was zero before. The measurement of $X$ has erased the definite value of $Z$. The left panel of the figure shows the four branches.

![Left: starting from |0⟩, X is measured and then Z; each branch has probability one half, so each of the four final results has probability one quarter. Right: probability that all N spin measurements give +1 when the measured axis is turned from 0° to 180° in N equal steps; it rises from 0 at N = 1 towards 1](../../../figures/quantum-mechanics/postulates-and-formalism/sequential-measurements.svg)

## Checks

**Many gentle steps.** The state "up" along an axis tilted by an angle $\theta$ from $z$ towards $x$ is $\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle$. A spin that is up along one axis is therefore found up along an axis at angle $\theta$ with probability $\cos^2(\theta/2)$. This gives $1$ at $\theta=0$, $\frac12$ at $90^\circ$ (example 2) and $0$ at $180^\circ$, as it must. Now turn the measurement axis from $0^\circ$ to $180^\circ$ in $N$ equal steps, measuring at each one. The probability that every result is $+1$ is
$$
p_N = \Big(\cos^2\frac{\pi}{2N}\Big)^N \approx 1-\frac{\pi^2}{4N}\qquad(N\to\infty)
$$
For $N = 1, 2, 10, 100$ it equals $0$, $0.25$, $0.781$ and $0.976$. In the limit the measurements carry the spin all the way round with certainty. This shows that the change of state in a measurement is real: a passive reading of existing values could not turn the spin. The same mathematics lies behind the quantum Zeno effect, in which frequent measurements of one fixed observable hold a state in place.

**Certain results leave no disturbance.** If $|\psi\rangle$ is an eigenstate with eigenvalue $a$, then $P_a|\psi\rangle = |\psi\rangle$, $p(a) = 1$ and the state is unchanged.

## Common mistakes

- **Measuring one copy to find the state.** A single run gives one eigenvalue, and the original state is then gone. Probabilities and averages require many systems prepared in the same way.
- **Projecting onto one eigenket when the eigenvalue is degenerate.** Use the projector on the whole eigenspace, as in example 1.
- **Forgetting to renormalize** before computing the probabilities of a second measurement.
- **Blaming only clumsy instruments.** The disturbance in example 2 is present in the ideal rule. No refinement of the apparatus that measures $X$ removes it.
- **Applying repeatability after a delay.** It holds for an immediate second measurement. If the state evolves in between, the result may change.

## Limits and connections

Projective measurement is an idealization. A photodetector absorbs the photon it counts, so there is no system left on which to repeat the measurement. Real detectors also have noise and limited efficiency. These cases are described by a *POVM*, a set of positive operators that add up to the identity but need not be projectors. For a quantity with a [continuous spectrum](../../analysis/distributions-and-function-spaces/continuous-spectrum.md), such as position, a real instrument has a finite resolution and selects an interval rather than a point.

The rules say what happens when a measurement occurs, but not which physical processes count as measurements. This open question is the *measurement problem*. The present page builds on [observables and operators](observables-and-operators.md) and uses [Dirac notation](dirac-notation.md). The loss of interference in an unread measurement is described naturally by the *density matrix*. The condition under which the order of two measurements is irrelevant is the subject of *Commutators*, and the disturbance of example 2 is what makes *quantum cryptography* possible.
