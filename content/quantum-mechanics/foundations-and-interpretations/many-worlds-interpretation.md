---
id: quantum-mechanics/foundations-and-interpretations/many-worlds-interpretation
title: Many-worlds interpretation
summary: Interpretation without collapse in which all outcomes occur in branching components of a universal wave function.
prerequisites:
  - quantum-mechanics/foundations-and-interpretations/measurement-problem
tags: [quantum-mechanics, foundations, interpretations, branching, born-rule]
aliases: [interpretazione a molti mondi, interpretazione di Everett]
references:
  - title: "The Everett Interpretation: Probability"
    author: Simon Saunders
    url: https://arxiv.org/abs/2103.03966
    license: CC-BY-4.0
    note: Checked the date and title of Everett's 1957 paper, branch weights and statistics, decoherence and the preferred basis, branch counting, the Deutsch and Wallace argument, and the objections to it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The many-worlds interpretation starts from one decision: take the Schrödinger equation as exactly true, for atoms, instruments and observers alike, and add nothing. There is then no collapse. A measurement with two possible results leads to a state in which both have occurred, each seen by its own version of the observer. Hugh Everett III published the idea in 1957 under the title "Relative state" formulation of quantum mechanics. Bryce DeWitt later made it widely known under its present name.

## The idea in words

The linear equation says that a superposition measured by a device becomes a superposition of "result 0 recorded" and "result 1 recorded". The usual reaction is that something must remove one of the two. Everett's was to ask what the state looks like from the inside. In the first part, the observer remembers result 0, and so do the notebook and everyone who reads it. In the second part, the same holds for result 1. Neither part contains anyone who sees a blurred pointer. The equation already accounts for the experience of a single result, supporters say, provided that we include ourselves in the description.

The parts are called **branches** or worlds. They are not other places. They are components of one state, which have stopped influencing each other.

## Precise statement

- **There is one universal state** $|\Psi\rangle$, for the whole closed system, including observers.
- **It always evolves unitarily.** Measurements are ordinary interactions.
- **Branches are defined by decoherence.** The state has the form
$$
|\Psi\rangle = \sum_ic_i|i\rangle|A_i\rangle|E_i\rangle
$$
where $|i\rangle$ are states of the measured system, $|A_i\rangle$ of apparatus and observer, and $|E_i\rangle$ of the environment, with $\langle E_i|E_j\rangle\approx0$ for $i\ne j$.
- **The weight** of branch $i$ is the pure number $w_i = |c_i|^2$, and $\sum_iw_i = 1$. It plays the role of the probability in the Born rule.

The first two points are the postulates. The third is a result of [decoherence](../open-systems/decoherence.md): it is approximate, and it does not fix an exact number of branches. How far the fourth can be derived is the most debated question.

**Why branches are autonomous.** The evolution operator $U$ is linear, so $U\sum_ic_i|\Psi_i\rangle = \sum_ic_iU|\Psi_i\rangle$, where $|\Psi_i\rangle = |i\rangle|A_i\rangle|E_i\rangle$. Each term evolves as if the others were absent. Interference could reveal the others only if the terms became alike again in every detail, environment included. For large systems this is not feasible.

## Where the weights come from

Several arguments aim to show that a rational observer should use $|c_i|^2$ as a probability. David Deutsch gave one in 1999, based on decision theory, which David Wallace strengthened. Others are due to Wojciech Zurek and to Charles Sebens and Sean Carroll. We follow the core of the last two. It assumes that *a change made only to the environment does not alter the probabilities of results in the system*.

**Equal amplitudes.** Suppose that a measurement has given $(|0\rangle|E_0\rangle+|1\rangle|E_1\rangle)/\sqrt2$, with the apparatus included in $|0\rangle$ and $|1\rangle$. Exchange the two environment states, by an operation on the environment only. The state becomes $(|0\rangle|E_1\rangle+|1\rangle|E_0\rangle)/\sqrt2$. By the assumption, the probability of result 0 is unchanged. By the same assumption applied to operations on the *system*, the probabilities of $E_0$ and $E_1$ are the same in the two states, because an exchange of $|0\rangle$ and $|1\rangle$ also connects them. In the first state, 0 goes with $E_0$, so $p(0) = p(E_0)$. In the second, 1 goes with $E_0$, so $p(1) = p(E_0)$. Therefore $p(0) = p(1) = \frac12$. The same reasoning gives $1/n$ for $n$ terms of equal amplitude.

**Unequal amplitudes.** Take $\sqrt{4/5}\,|{\uparrow}\rangle|E_\uparrow\rangle+\sqrt{1/5}\,|{\downarrow}\rangle|E_\downarrow\rangle$. Split the environment into two parts, with orthonormal states $|e_k\rangle$ and $|f_k\rangle$. An operation on the environment alone can turn $|E_\uparrow\rangle$ into $\frac12\sum_{k=1}^4|e_k\rangle|f_k\rangle$ and $|E_\downarrow\rangle$ into $|e_5\rangle|f_5\rangle$. Since $\sqrt{4/5}\cdot\frac12 = \sqrt{1/5}$, the state is now

$$
\tfrac1{\sqrt5}\big(|{\uparrow}\rangle|e_1\rangle|f_1\rangle+|{\uparrow}\rangle|e_2\rangle|f_2\rangle+|{\uparrow}\rangle|e_3\rangle|f_3\rangle+|{\uparrow}\rangle|e_4\rangle|f_4\rangle+|{\downarrow}\rangle|e_5\rangle|f_5\rangle\big)
$$

Now regard the spin and the first part together as the system, and the second part as its environment. On each side the five states are orthonormal, so the equal-amplitude argument applies. The five terms have probability $\frac15$ each, and four of them contain $\uparrow$. Hence $p(\uparrow) = \frac45 = |c_\uparrow|^2$. The method works for all rational weights, and continuity extends it to the others.

## Worked example: a hundred measurements

Measure $N$ spins, each prepared so that $\uparrow$ has weight $p = 0.8$. There are $2^N$ sequences of results. A sequence with $k$ results $\uparrow$ has weight $p^k(1-p)^{N-k}$, and $\binom Nk$ sequences have that $k$. For $N = 3$ the sequence $\uparrow\uparrow\uparrow$ has weight $0.8^3 = 0.512$ and $\downarrow\downarrow\downarrow$ has $0.2^3 = 0.008$.

The total weight at each $k$ is a binomial distribution. Its mean is $pN$ and its variance is $p(1-p)N$, so the fraction $k/N$ has variance $p(1-p)/N$. Chebyshev's inequality then bounds the weight of all sequences whose fraction differs from $p$ by more than $\delta$:

$$
w(|k/N-p|>\delta)\le\frac{p(1-p)}{N\delta^2}
$$

It tends to zero as $N$ grows. For $N = 100$ there are $2^{100} = 1.27\times10^{30}$ sequences. The exact sums are:

| fraction of $\uparrow$ | share of weight | share of sequences |
|---|---|---|
| $0.7$ to $0.9$ | $0.992$ | $3.9\times10^{-5}$ |
| $0.4$ to $0.6$ | $3.6\times10^{-6}$ | $0.965$ |

Almost all the weight lies on sequences that confirm the Born rule. Almost all sequences, simply counted, contradict it. Everything depends on why weight, and not number, should guide our expectations.

![Left: tree of three measurements with eight sequences; line width shows the weight, from 0.512 for three ups to 0.008 for three downs. Right: for 100 measurements the number of sequences peaks at a fraction 0.5 of ups, while the weight peaks at 0.8](../../../figures/quantum-mechanics/foundations-and-interpretations/many-worlds-branch-weights.svg)

## Objections and replies

**"If everything happens, probability is meaningless."** Before the measurement we know that each result will occur, so what are we uncertain about? *Reply:* after the branching and before looking at the pointer, each observer does not know which branch they are in. Others say that weights guide rational decisions exactly as probabilities do. Critics, among them Adrian Kent, answer that the assumptions behind such arguments are not forced on a rational person, and that the theory still does not explain why we should have found Born-rule statistics.

**"Count the branches."** Two results, so one half each? *Reply:* the number of branches is not well defined, since decoherence splits each result into countless finer ones. A count also changes when the environment does something irrelevant, while weights do not. Critics accept that counting fails but do not agree that this establishes the weights.

**"Which basis defines the worlds?"** A state can be expanded in many ways. *Reply:* decoherence selects stable, approximately classical alternatives. Worlds are emergent, as a temperature is, and need no exact definition. Critics find it uncomfortable that something as basic as a world should be approximate, and some add that calling small terms negligible already uses the Born rule.

**"It is extravagant."** *Reply:* economy should be judged by laws, not by the number of objects. The theory has fewer postulates than one with collapse. Critics answer that unobservable worlds are a high price for one removed rule.

**"It cannot be tested."** *Reply:* the theory fails if any physical collapse is found, so tests of superposition with larger and larger objects put it at risk. But they do not separate it from other interpretations that keep the same equation.

## Checks

For $c_1 = 0$ there is one branch of weight 1, and no branching occurs. If a branch splits further, its amplitude is multiplied by numbers whose squared moduli add up to 1, so the parts share its weight and the total stays 1. The mean energy of the universal state is also constant: it is an average over the branches with their weights, not a sum that grows with their number.

## Common mistakes

- **"Universes are created at each measurement."** Nothing is added. One state develops separate components.
- **"Our decisions split the world."** Branching occurs wherever decoherence does, with or without people.
- **"The branches can communicate."** Linearity makes each term evolve as if the others were absent. Only interference could reveal them, and decoherence puts that out of reach.
- **"A collapse travels faster than light here."** There is no collapse. *Bell's theorem* assumes single results, and this interpretation rejects that assumption.

## Connections

This page takes one way out of the [measurement problem](measurement-problem.md): it gives up single results and keeps linearity. The role of the environment relies on the [partial trace](../open-systems/partial-trace.md). *Bohmian mechanics* has the same wave function and adds particles that occupy one branch, while *objective collapse theories* change the equation so that only one branch survives.
