---
id: quantum-mechanics/foundations-and-interpretations/kochen-specker-theorem
title: Kochen-Specker theorem
summary: Proof that noncontextual hidden variables assigning definite values to all observables are impossible.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/observables-and-operators
tags: [quantum-mechanics, foundations, hidden-variables, contextuality, no-go-theorem]
aliases: [teorema di Kochen-Specker, teorema di Bell-Kochen-Specker]
references:
  - title: Kochen–Specker theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kochen%E2%80%93Specker_theorem
    license: CC-BY-SA-4.0
    note: Checked the 1966 and 1967 dates, the 117 projectors, the two assumptions, the dimension requirement and the parity argument with 18 vectors in 9 bases.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Quantum mechanics gives probabilities for the results of measurements. A natural guess is that every observable has a definite value before it is measured, and that the measurement reveals it. The Kochen-Specker theorem shows that this guess cannot be right in its simplest form. If the value of an observable does not depend on how it is measured, then no list of values for all observables is consistent with the relations that quantum mechanics imposes among them. John Bell gave a proof in 1966, and Simon Kochen and Ernst Specker published theirs in 1967. Unlike *Bell's theorem* on local hidden variables, this result needs no distant particles and no particular state.

## The idea in words

In a space of dimension four, a measurement can be a question with four exclusive answers, one for each vector of an orthonormal basis. If the answer exists beforehand, exactly one of the four vectors is "the true one". Mark it with 1 and the other three with 0.

The same vector can belong to several different bases, and so appear among the answers to several different questions. Suppose its mark is a property of the system alone, the same in every basis. Now try to mark all the vectors. It is a puzzle like a sudoku, and it has no solution. A small table of 18 vectors is enough to prove it.

## Precise statement

Let the state space have finite dimension $d$. A **value assignment** gives each observable $A$ a real number $v(A)$, with the units of $A$. The assumptions are:

1. **Value definiteness.** At every moment all observables have definite values, and $v(A)$ is one of the eigenvalues of $A$, that is a possible result.
2. **Noncontextuality.** The number $v(A)$ belongs to the operator $A$. It does not depend on which other compatible observables are measured with it, or on the procedure used.
3. **Functional relations.** If $B = f(A)$ then $v(B) = f(v(A))$. The motivation is that measuring $A$ and applying $f$ to the result is one way to measure $f(A)$.

**Theorem.** If $d\geq3$, no value assignment satisfies all three.

Assumption 2 is hidden in the notation. If the value depended on the measurement context, we would have to write $v(A,\text{context})$. The statistical predictions are not used: only the possible results and the algebra of the operators enter.

## From observables to a marking puzzle

Take an orthonormal basis $|e_1\rangle,\dots,|e_d\rangle$ and the projectors $P_i = |e_i\rangle\langle e_i|$, which are observables with eigenvalues 0 and 1. Choose distinct numbers $a_i$ and define $A = \sum_ia_iP_i$. Let $f_i$ be a function with $f_i(a_i) = 1$ and $f_i(a_j) = 0$ for $j\ne i$. Then $P_i = f_i(A)$, as described on the page on [observables](../postulates-and-formalism/observables-and-operators.md).

By assumption 1, $v(A)$ equals one of the eigenvalues, say $a_k$. By assumption 3, $v(P_i) = f_i(a_k)$, which is 1 for $i = k$ and 0 otherwise. Therefore:

> In every orthonormal basis exactly one projector has the value 1, and the others have the value 0.

A projector $P_i$ is fixed by its **ray**, the set of multiples of $|e_i\rangle$. If a ray also belongs to another basis, its projector is a function of a second observable $A'$, which in general does not commute with $A$. By assumption 2 the value is the same in both. So each ray carries one mark, 0 or 1.

## Proof in dimension four with 18 rays

The figure lists nine bases of a four-dimensional space, as found by Adán Cabello and coworkers. The vectors are written without normalization: $1\,{-1}\,0\,0$ stands for the ray of $(1,-1,0,0)$. Two facts can be checked by hand.

- In each column the four vectors are mutually orthogonal. In basis 4, for example, $(1,-1,1,-1)\cdot(1,-1,-1,1) = 1+1-1-1 = 0$.
- There are 18 different rays, and each appears in exactly two columns.

Suppose marks satisfying the rule exist. Add up the marks in all 36 cells of the table in two ways.

*By columns.* Each column contains exactly one 1. The total is $9$, which is odd.

*By rays.* Each ray appears twice with the same mark, so it contributes 0 or 2. The total is even.

No number is both odd and even, so the marks do not exist. $\blacksquare$

![Table of nine orthogonal bases of a four-dimensional space, one per column, built from 18 rays labelled A to R; each ray appears in two columns. Shaded cells show a best attempt: four rays marked 1 satisfy eight bases, and basis 9 is left with no mark](../../../figures/quantum-mechanics/foundations-and-interpretations/kochen-specker-18-rays.svg)

## Other dimensions

**Larger dimensions follow.** Suppose a marking existed in dimension $d+1$. Any basis contains a ray $|e\rangle$ with mark 0. Consider the $d$-dimensional space of vectors orthogonal to $|e\rangle$. Each orthonormal basis of it, completed with $|e\rangle$, is a basis of the larger space. It contains exactly one 1, and this is not on $|e\rangle$. So the marking works in dimension $d$. In other words, if it is impossible in dimension $d$ it is impossible in $d+1$, and the 18-ray proof covers all $d\ge4$.

**Dimension three** needs a different set of rays. Kochen and Specker used 117. A smaller set, due to Asher Peres, has the 33 rays obtained from $(0,0,1)$, $(0,1,1)$, $(0,1,\sqrt2)$ and $(1,1,\sqrt2)$ by permuting the components and changing their signs. For this page we checked by an exhaustive computer search that they cannot be marked so that every orthogonal triple has exactly one 1 and no two orthogonal rays both have 1.

**Dimension two escapes.** Each ray then belongs to only one basis, so contexts never overlap. An explicit model exists for a spin one-half prepared along the unit vector $\vers m$. Draw a unit vector $\vec\lambda$ uniformly from the sphere and give the spin along $\vers n$, in units of $\hbar/2$, the value

$$
v(\vers n) = \mathrm{sign}\big[\vers n\cdot(\vers m+\vec\lambda)\big]
$$

The number $u = \vers n\cdot\vec\lambda$ is uniformly distributed between $-1$ and $1$. With $c = \vers n\cdot\vers m$, the value is $+1$ when $u>-c$, which has probability $(1+c)/2$. The mean is $c$, exactly the quantum mean value. Opposite directions get opposite values, as they should.

## Worked example: an average that can be tested

Exact orthogonality is an idealization, so it helps to have a statement with a margin. Let $\Sigma$ be the sum of the marks of the 18 rays. If each basis has *at most* one 1, the column count gives $2\Sigma\le9$. Since $\Sigma$ is an integer, $\Sigma\le4$, and this holds also for averages over any mixture of markings.

Quantum mechanics gives, in *any* state, probabilities $p_i$ that add up to 1 in each basis. Take the normalized state $(1,0,0,0)$. In basis 4 the probabilities are $|1|^2/4 = 0.25$ for each of the first two rays, $1/2$ for $(1,1,0,0)$ and $0$ for $(0,0,1,1)$, with sum $1$. Summing over all nine bases counts every ray twice, so

$$
\sum_{i=1}^{18}p_i = \frac92 = 4.5 > 4
$$

The same number results for every state, because $\sum_iP_i = 4.5\,\mathbb 1$. We confirmed this matrix identity and the maximum of 4 numerically. The gap between 4 and 4.5 can be tested with the 18 projectors.

## What the theorem leaves open

At least one assumption must be dropped. The theorem does not decide which.

- **Contextual values.** A theory may assign results that depend on the whole arrangement. Bohmian mechanics does so: particles have definite positions, but the result of a spin measurement also depends on the apparatus. The theorem does not exclude it.
- **No values before measurement.** Copenhagen-type and QBist views reject value definiteness.
- **No single value after measurement.** In the many-worlds view all results occur, in different branches.

There is also a debate about precision. In 1999 David Meyer pointed out that rays with rational components in three dimensions *can* be marked consistently, although they come arbitrarily close to every ray. Since real devices have finite precision, he argued that the theorem alone does not exclude noncontextual models of experiments. Others have replied that such markings change wildly between neighbouring rays, and that inequalities like the one above restore a test under further assumptions.

## Common mistakes

- **"Quantum mechanics excludes hidden variables."** The theorem excludes *noncontextual* ones that give values to all observables.
- **"The value changes because the measurement disturbs the system."** The contradiction concerns values before any measurement. Disturbance is one way to motivate contextual results, but it is not used in the proof.
- **"It is a statement about noncommuting observables only."** Assumption 3 is applied only within a set of commuting observables. The contradiction arises from the way such sets overlap.
- **"It is the same as Bell's theorem."** Bell's inequality assumes locality and uses statistics in an entangled state. Here noncontextuality is assumed for a single system in any state.

## Connections

The proof uses only projectors and functions of an observable, from [observables and operators](../postulates-and-formalism/observables-and-operators.md), and the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md). *Contextuality* develops the idea of measurement context and its use as a resource. *Bell's theorem* can be read as the case in which noncontextuality is justified by distance.
