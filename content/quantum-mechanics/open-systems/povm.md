---
id: quantum-mechanics/open-systems/povm
title: Generalized measurements and POVMs
summary: Measurements described by positive operators that sum to the identity, going beyond projective measurement.
prerequisites:
  - quantum-mechanics/open-systems/density-matrix
tags: [quantum-mechanics, povm, quantum-measurement, open-systems, quantum-information]
aliases: [misure generalizzate, POVM, misura a valori di operatori positivi]
references:
  - title: POVM
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/POVM
    license: CC-BY-SA-4.0
    note: Checked the definition, Naimark's theorem, the non-unique state after measurement, non-repeatability and the state discrimination example.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The textbook measurement uses a set of orthogonal projectors, one for each result. Many real measurements do not fit this pattern. A detector sometimes misses a particle or fires without one, a photon is destroyed when it is counted, and a probe that touches a system gently reveals only part of the information. A generalized measurement covers all these cases with one rule. Its results are described by a set of positive operators that add up to the identity, called a **POVM**, short for *positive operator-valued measure*.

## The idea in words

To predict how often each result occurs, we need a machine that takes the [density matrix](density-matrix.md) of the system and returns a list of probabilities. Only a few things are required of it. It must respect mixtures: if the source emits one state or another at random, the probabilities must be averaged in the same proportion. Its numbers must be positive, and they must add up to one. A POVM is exactly the most general machine with these properties. Orthogonality of the operators is not on the list, so it can be dropped.

There is also a physical picture. Let the system interact with an auxiliary system, called an **ancilla**, and then make an ordinary projective measurement on the ancilla. Seen from the system alone, the result is a generalized measurement. Nothing beyond the usual rules of quantum mechanics is needed. We only stop insisting that the instrument should act on the system directly.

## Precise statement

A POVM with a finite number of results $m$ on a state space $\mathcal H$ is a set of operators $E_m$, called **effects**, with

$$
E_m \ge 0,\qquad \sum_m E_m = \mathbb 1
$$

The first condition means that $\langle\phi|E_m|\phi\rangle\ge0$ for every ket. If the state is $\rho$, the result $m$ has probability

$$
p(m) = \mathrm{tr}(\rho E_m)
$$

which for a pure state is $\langle\psi|E_m|\psi\rangle$. The effects and the probabilities are dimensionless. The number of results is not limited by the dimension $d$ of $\mathcal H$.

The effects give the statistics but not the state after the measurement. For that we need **measurement operators** $M_m$ with $M_m^\dagger M_m = E_m$. If each result corresponds to a single such operator, the state after the result $m$ is

$$
\rho_m = \frac{M_m\,\rho\,M_m^\dagger}{p(m)}
$$

A [projective measurement](../postulates-and-formalism/quantum-measurement.md) is the special case $M_m = E_m = P_m$ with $P_mP_n = \delta_{mn}P_m$.

## Where it comes from

**From the requirements on probabilities.** Let $p_m(\rho)$ be the probability of the result $m$. Respecting mixtures means $p_m(q\rho_1+(1-q)\rho_2) = q\,p_m(\rho_1)+(1-q)\,p_m(\rho_2)$ for $0\le q\le1$. Every self-adjoint operator is a combination of density matrices with real coefficients, so $p_m$ extends to a linear function on self-adjoint operators. In finite dimension every linear function of a matrix has the form $\sum_{ij}\rho_{ij}(E_m)_{ji} = \mathrm{tr}(\rho E_m)$ for some matrix $E_m$, which is self-adjoint because the values are real. Taking $\rho = |\phi\rangle\langle\phi|$ shows that $p_m\ge0$ means $E_m\ge0$. Finally, $\sum_mp_m = 1$ for every state gives $\langle\phi|\sum_mE_m|\phi\rangle = 1$ for every normalized ket. A self-adjoint operator with this property has all its eigenvalues equal to $1$, so it is the identity.

**From an ancilla.** Let the system be in $|\psi\rangle$ and the ancilla in a fixed state $|a_0\rangle$. A joint unitary $U$ acts, and the result can be expanded in an orthonormal basis $|m\rangle$ of the ancilla:

$$
U\,|\psi\rangle|a_0\rangle = \sum_m \big(M_m|\psi\rangle\big)|m\rangle
$$

This equation defines the operators $M_m$, which are linear in $|\psi\rangle$ because $U$ is. Since $U$ preserves the norm, $\sum_m\langle\psi|M_m^\dagger M_m|\psi\rangle = 1$ for every $|\psi\rangle$, and so $\sum_mM_m^\dagger M_m = \mathbb 1$. A projective measurement of the ancilla gives $m$ with probability $\lVert M_m|\psi\rangle\rVert^2 = \langle\psi|E_m|\psi\rangle$ and leaves the system in $M_m|\psi\rangle/\sqrt{p(m)}$. Averaging over a mixture, as on the density matrix page, gives the formula for $\rho_m$.

**The converse.** Given any POVM, choose $M_m = \sqrt{E_m}$, the positive square root. The map $V|\psi\rangle = \sum_m(M_m|\psi\rangle)|m\rangle$ preserves inner products, because $\langle\phi|V^\dagger V|\psi\rangle = \langle\phi|\sum_mE_m|\psi\rangle = \langle\phi|\psi\rangle$. In finite dimension such a map can be completed to a unitary on system and ancilla by choosing its action on the remaining orthogonal states. So every POVM is a projective measurement on a larger space. This is the finite case of **Naimark's theorem**.

## Worked example 1: an imperfect detector

A detector should fire when a two-state system is in $|1\rangle$. It has efficiency $0.90$, and it fires by mistake with probability $0.02$ when the system is in $|0\rangle$. Its effects are

$$
E_\text{click} = 0.02\,|0\rangle\langle0| + 0.90\,|1\rangle\langle1|,\qquad E_\text{no} = 0.98\,|0\rangle\langle0| + 0.10\,|1\rangle\langle1|
$$

They are positive and add up to $\mathbb 1$, but they are not projectors. In the state $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$ the click probability is $\tfrac12(0.02+0.90) = 0.46$. If $M_\text{click} = \sqrt{E_\text{click}}$, the state after a click has population $0.45/0.46 = 0.978$ in $|1\rangle$. A click is strong evidence for $|1\rangle$, but not a proof. A second measurement of the same kind clicks again with probability $(0.02^2+0.90^2)/0.92 = 0.881$, not with certainty.

## Worked example 2: telling two non-orthogonal states apart

A source emits $|0\rangle$ or $|+\rangle$ with equal probability. Their overlap is $s = \langle0|+\rangle = 1/\sqrt2$, so no measurement can always identify the state. We can however ask for a measurement that is never wrong, if we allow it to answer "I do not know" some of the time.

Let $|-\rangle = (|0\rangle-|1\rangle)/\sqrt2$. The state $|+\rangle$ never gives a result whose effect is proportional to $|-\rangle\langle-|$, so such a result proves that the state was $|0\rangle$. In the same way an effect proportional to $|1\rangle\langle1|$ proves that it was $|+\rangle$. Take

$$
E_0 = c\,|-\rangle\langle-|,\qquad E_+ = c\,|1\rangle\langle1|,\qquad E_? = \mathbb 1-E_0-E_+
$$

We want the largest $c$ for which $E_?\ge0$. The sum $|-\rangle\langle-|+|1\rangle\langle1|$ has trace $2$ and determinant $\tfrac12$, so its eigenvalues are $1\pm s$. The condition is $c(1+s)\le1$, and the best choice is $c = 1/(1+s) = 0.586$. Each state is then identified with probability

$$
\langle0|E_0|0\rangle = \langle+|E_+|+\rangle = \frac{c}{2} = 1-s = 0.293
$$

and the answer is inconclusive with probability $s = 0.707$. A projective measurement does worse. Measuring in the basis $|+\rangle,|-\rangle$ can identify only $|0\rangle$, and it does so half the time. Averaged over the two states, it succeeds with probability $0.25$. Three results on a two-dimensional space are what make the improvement possible.

![Left: the three effects of example 2 as arrows in the x-z plane of the Bloch ball; laid end to end they close a triangle, as required by the sum rule. The effect for 0 points away from the state +, and the effect for + points away from the state 0. Right: probabilities of the three results as the measured state turns from 0 to 1; one conclusive result vanishes at each of the two marked states](../../../figures/quantum-mechanics/open-systems/povm-discrimination.svg)

**Geometry.** Any effect of a two-state system can be written $E_m = \tfrac12(w_m\mathbb 1+\vec w_m\cdot\vec\sigma)$, where $\vec\sigma$ collects the Pauli matrices $X, Y, Z$. Positivity means $|\vec w_m|\le w_m$. The sum rule means $\sum_mw_m = 2$ and $\sum_m\vec w_m = 0$. For a state with Bloch vector $\vec r$, $p(m) = \tfrac12(w_m+\vec w_m\cdot\vec r)$. In the example $\vec w_0$ and $\vec w_+$ have length $0.586$ and point along $-x$ and $-z$, and $\vec w_?$ has length $0.828$.

## Checks

**Projective limit.** With efficiency $1$ and no false clicks, the detector of example 1 has $E_\text{click} = |1\rangle\langle1|$, an ordinary projector, and the result becomes repeatable.

**Orthogonal and identical states.** In example 2, for two states with general real overlap $0\le s\le1$, the success probability is $1-s$. It is $1$ for orthogonal states and $0$ for identical ones, as it must be.

**A useless measurement.** The effects $E_m = q_m\mathbb 1$ with $\sum_mq_m = 1$ form a valid POVM. The result has probability $q_m$ whatever the state: it is a random number drawn without looking at the system.

## Common mistakes

- **Reading $E_m$ as the operator that updates the state.** The update uses $M_m$, not $E_m$. For any unitaries $W_m$, the operators $W_mM_m$ give the same effects but different final states. A photon counter, which leaves no photon, and a gentler device may share the same POVM.
- **Expecting repeatability.** An immediate second measurement may give a different result, as in example 1.
- **Believing that a POVM beats the limits of quantum mechanics.** It cannot separate non-orthogonal states without error or inconclusive answers. If a guess is demanded every time in example 2, the best error rate allowed by quantum mechanics is $\tfrac12(1-\sqrt{1-s^2}) = 0.146$, a result known as the *Helstrom bound*.
- **Looking for an observable.** The labels $m$ need not be eigenvalues of any operator on $\mathcal H$. They are just names of results.

## Limits and connections

The page treats a finite number of results. For a continuous quantity, such as a position read with finite resolution, the sum becomes an integral over effects. The state update given above also assumes that the apparatus keeps a full record. If the label $m$ hides several microscopic alternatives, $M_m\rho M_m^\dagger$ is replaced by a sum of such terms.

If the result is not read at all, the state becomes $\sum_mM_m\rho M_m^\dagger$. Maps of this form are the *completely positive trace-preserving maps*, and the operators $M_m$ then play the role of *Kraus operators*. In quantum information POVMs set the limits on how much can be learned from a *qubit*, and unambiguous discrimination is one of the strategies considered for an eavesdropper in *quantum cryptography*.
