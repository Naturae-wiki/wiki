---
id: quantum-mechanics/foundations-and-interpretations/contextuality
title: Contextuality
summary: Dependence of measurement outcomes on which compatible measurements are made alongside them.
prerequisites:
  - quantum-mechanics/foundations-and-interpretations/kochen-specker-theorem
tags: [quantum-mechanics, foundations, contextuality, hidden-variables, kcbs-inequality]
aliases: [contestualità, contestualità quantistica]
references:
  - title: Linear-optical test of quantum contextuality with sequential measurements
    author: J. Liu, B. Olamaei, L. Zhang et al.
    url: https://arxiv.org/abs/2605.18112
    license: CC-BY-4.0
    note: "Checked the definition of context, the pentagon inequality with bound 2, the need for nondisturbing measurements, the value 2.2363 ± 0.0041 and the tolerated photon loss."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A property of an everyday object does not depend on what else we choose to look at. The mass of a stone is the same whether we also measure its colour or its temperature. Contextuality is the failure of this idea in quantum mechanics. If we try to explain results by values that were already there, the value must depend on which other measurements are made alongside, even when those measurements do not disturb one another. This page turns the idea into two inequalities that an experiment can test.

## The idea in words

Two observables are *compatible* if they can be measured together, so that each result can be repeated however many times the other is measured. In quantum mechanics this means that their operators commute. A set of mutually compatible observables that are measured together is a **context**.

One observable $A$ can belong to two contexts, one with $B$ and another with $C$, while $B$ and $C$ are not compatible with each other. We can measure $A$ with $B$, or $A$ with $C$, but never all three together. Each context gives an ordinary table of results. The question is whether all the tables can come from one common list of values. When they cannot, the data are **contextual**.

The situation resembles an impossible staircase in a drawing. Every corner, seen alone, looks like a real staircase. Only the attempt to join the corners fails.

## Precise statement

Let $p(a,b\,|\,A,B)$ be the probability of the results $a$ and $b$ when the compatible observables $A$ and $B$ are measured together. A **noncontextual model** consists of a variable $\lambda$ with probabilities $\mu(\lambda)$, and a value $v_\lambda(A)$ for every observable, such that in every context

$$
p(a,b\,|\,A,B) = \sum_{\lambda\,:\,v_\lambda(A) = a,\ v_\lambda(B) = b}\mu(\lambda)
$$

The essential point is that $v_\lambda(A)$ carries no mention of $B$. Data are contextual if no such model exists. Probabilities are pure numbers, and below we use observables whose values are also pure numbers.

**What does not depend on the context.** The probability of $a$ alone is the same in every context. Let $P_a$ and $Q_b$ be the commuting projectors belonging to the results $a$ and $b$ of $A$ and $B$, with $\sum_bQ_b = \mathbb 1$. The probability of both results is $\langle\psi|P_aQ_b|\psi\rangle$, so

$$
\sum_b\langle\psi|P_aQ_b|\psi\rangle = \langle\psi|P_a|\psi\rangle
$$

with no trace of $B$. Contextuality is therefore not visible as a change in the statistics of $A$. It concerns the values that a hidden-variable model would need behind those statistics.

## A test with five yes/no questions

Take five projectors $P_1,\dots,P_5$ arranged in a ring, so that neighbours are orthogonal: $P_kP_{k+1} = 0$, with $P_6 = P_1$. Neighbours are compatible and cannot both give 1.

**Noncontextual bound.** For each $\lambda$, every projector has a fixed mark 0 or 1, and two neighbours are never both 1. On a ring of five, three marks equal to 1 would force two of them to be neighbours. So at most two are 1, and averaging over $\lambda$ gives

$$
\Sigma = \sum_{k=1}^5p(P_k = 1)\le2
$$

**Quantum value.** In a space of dimension three choose the unit vectors

$$
|\ell_k\rangle = \big(\sin\theta\cos\varphi_k,\ \sin\theta\sin\varphi_k,\ \cos\theta\big),\qquad\varphi_k = \frac{4\pi k}{5}
$$

They lie on a cone of half-angle $\theta$ around the third axis. Neighbours are orthogonal if $\sin^2\theta\cos\frac{4\pi}5+\cos^2\theta = 0$. Since $\cos\frac{4\pi}5 = -\cos\frac\pi5$, this means $\tan^2\theta = 1/\cos\frac\pi5$, and

$$
\cos^2\theta = \frac{\cos(\pi/5)}{1+\cos(\pi/5)} = \frac1{\sqrt5} = 0.447
$$

so $\theta = 48.0^\circ$. Prepare the system in the state $|\psi\rangle = (0,0,1)$, along the axis. Then each $P_k = |\ell_k\rangle\langle\ell_k|$ gives 1 with probability $|\langle\ell_k|\psi\rangle|^2 = 1/\sqrt5$, and

$$
\Sigma = \frac5{\sqrt5} = \sqrt5 = 2.236 > 2
$$

This is the inequality of Alexander Klyachko, Ali Can, Sinem Binicioğlu and Alexander Shumovsky, called KCBS after its authors. They wrote it for a spin 1. There $P_k$ asks whether the spin component along an axis is zero. With the observables $A_k = \mathbb 1-2P_k$, whose values are $\pm1$, and $P_kP_{k+1} = 0$, one finds $\langle A_kA_{k+1}\rangle = 1-2p_k-2p_{k+1}$. The sum of the five correlations is $5-4\Sigma$. It must be at least $-3$ in a noncontextual model, and it equals $5-4\sqrt5 = -3.944$ here.

![Left: five projectors on a ring; joined ones are compatible and exclusive, and a fixed marking with two 1s is the best possible, against the quantum sum 2.236. Right: nine observables of two spins; the operators in each row and in the first two columns multiply to +1, in the last column to −1](../../../figures/quantum-mechanics/foundations-and-interpretations/contextuality-pentagon-square.svg)

## A test that works in every state

The second example, due to Asher Peres and David Mermin, uses two spins one-half. Let $X$, $Y$, $Z$ be the Pauli operators, with eigenvalues $\pm1$, for which $XY = \mathrm iZ$ and $YX = -\mathrm iZ$. The right-hand panel of the figure shows nine observables, where $X\otimes Y$ means $X$ on the first spin and $Y$ on the second. The three observables in any row or column commute.

Multiply the operators in the last row. The first two give $(X\otimes Y)(Y\otimes X) = XY\otimes YX = \mathrm iZ\otimes(-\mathrm iZ) = Z\otimes Z$, and the third factor makes $(Z\otimes Z)^2 = \mathbb 1$. In the last column, $(X\otimes X)(Y\otimes Y) = XY\otimes XY = (\mathrm iZ)\otimes(\mathrm iZ) = -Z\otimes Z$, so the product is $-\mathbb 1$. The other rows and columns give $+\mathbb 1$.

Now try to give the nine cells fixed values $\pm1$. Call $R_i$ and $C_j$ the products of the values in row $i$ and column $j$. The product of all six is $+1$, because every cell is counted twice. Consider

$$
\chi = \langle R_1\rangle+\langle R_2\rangle+\langle R_3\rangle+\langle C_1\rangle+\langle C_2\rangle-\langle C_3\rangle
$$

The value 6 would need $R_i = C_1 = C_2 = 1$ and $C_3 = -1$, whose product is $-1$. This is impossible, so at least one term is $-1$ and $\chi\le6-2 = 4$. Quantum mechanics gives $\chi = 6$ in every state, because the products are multiples of the identity.

## Worked example: how good must the experiment be?

**Loss.** Suppose that a detector responds with probability $\eta$ whenever $P_k$ should give 1, and that failures are counted as 0. Then $\Sigma = \eta\sqrt5$. A violation needs $\eta>2/\sqrt5 = 0.894$, so less than $10.6\%$ of the events may be lost.

**A wrong state.** The operator $\sum_kP_k$ has the eigenvalue $\sqrt5$ along the axis. Its trace is 5, and by symmetry the two other eigenvalues are equal, so each is $(5-\sqrt5)/2 = 1.382$. A state tilted by an angle $\alpha$ from the axis gives

$$
\Sigma(\alpha) = 2.236\cos^2\alpha+1.382\sin^2\alpha
$$

This exceeds 2 if $\cos^2\alpha>0.618/0.854 = 0.724$, that is $\alpha<31.7^\circ$. The state $(1,0,0)$ gives $1.382$ and shows no violation. Unlike the square, this test depends on the state.

**Measured values.** A single-photon experiment reported in 2026 found $\Sigma = 2.2363\pm0.0041$, which is $58$ standard deviations above 2. For the square, an experiment on two trapped calcium ions, published in 2009, gave $\chi = 5.46\pm0.04$ for one state and at least $5.23$ for the other nine states tested. All are above 4. They fall short of 6 because of imperfect operations.

## Limits and debates

The bounds assume that the observable measured with $B$ is really the same as the one measured with $C$, and that compatible measurements do not disturb each other. Real devices satisfy this only approximately. A supporter of noncontextual values can blame a violation on small disturbances. Experiments answer by measuring the disturbance and enlarging the bound accordingly, which requires further assumptions about how disturbances act. In a Bell test, distance does this work, because the two observables of a context are measured far apart. A Bell inequality is thus a noncontextuality inequality in which a violation also conflicts with locality.

Robert Spekkens proposed in 2004 a broader notion that covers preparations and unsharp measurements as well. In that sense even a single spin one-half is contextual, although the Kochen-Specker theorem does not apply in dimension two. The word therefore needs a definition each time it is used.

## Common mistakes

- **"The probabilities of $A$ change with the context."** They do not, as derived above. Only a model with predetermined values has to be contextual.
- **"Contextuality means that measurements disturb the system."** A classical system disturbed by clumsy instruments also gives context-dependent results. The quantum effect is striking because the measurements in a context do not disturb one another's statistics.
- **"It proves that nothing exists before measurement."** It excludes noncontextual values. Bohmian mechanics keeps definite particle positions and accepts contextual results for other observables.
- **"Any three observables that commute in pairs can be contextual."** If all the observables commute there is one context and an ordinary joint probability distribution. Overlapping contexts are necessary.

## Connections

This page gives a quantitative form to the [Kochen-Specker theorem](kochen-specker-theorem.md), and relies on compatible [observables](../postulates-and-formalism/observables-and-operators.md) and on the [tensor product](../../algebra/linear-algebra/tensor-product.md) for two spins. The *CHSH inequality* is the best-known case with distant parties. Contextuality is also studied as a resource. In 2014 Mark Howard and coworkers linked it to *magic states*, the special inputs that raise a restricted set of quantum gates to universal quantum computation.
