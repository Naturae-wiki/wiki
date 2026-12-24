---
id: quantum-mechanics/foundations-and-interpretations/qbism
title: QBism
summary: Interpretation in which quantum states express an agent's personal degrees of belief about measurement outcomes.
prerequisites:
  - quantum-mechanics/foundations-and-interpretations/measurement-problem
tags: [quantum-mechanics, foundations, interpretations, bayesian-probability, born-rule]
aliases: [QBismo, bayesianesimo quantistico]
references:
  - title: A Simple Dilemma for QBism
    author: Emily Adlam
    url: https://arxiv.org/abs/2612.31385
    license: CC-BY-4.0
    note: Checked the core commitments (subjective states, normative Born rule), the treatment of Wigner's friend and the objection about evidence and communication.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A weather forecaster says that the probability of rain is 70 percent. When rain starts, the number jumps to 100 percent. Nobody asks what physical process made the probability collapse, because the number described the forecaster's expectations and not the clouds. QBism says that a quantum state is a number of this kind. It belongs to the person who uses it, and collapse is a change of mind in the light of experience. The name comes from "quantum Bayesianism", after the Bayesian view of probability on which the interpretation is built.

## The idea in words

The [measurement problem](measurement-problem.md) asks how a wave function spread over several results becomes a wave function with one. The question is pressing if the wave function is part of the world. QBism denies this. The world is real and pushes back when we act on it, but the state $|\psi\rangle$ is a tool with which one agent organizes expectations about the consequences of that agent's own actions.

Quantum mechanics is then less like a map of nature and more like a manual for good gambling. It does not say what the probabilities *are*. It says how the probabilities you assign to different measurements must fit together if you are not to work against yourself.

## Precise statement

An **agent** is anyone who can act on the world and use the theory. The main claims are the following.

1. **Probabilities are personal.** A probability $p$ is the agent's degree of belief, defined by willingness to bet: the agent regards $p$ units of money as the fair price of a ticket that pays one unit if the event occurs. This also holds for $p = 1$, which expresses complete confidence and not a fact in nature that forces the event.
2. **States are personal.** A [density matrix](../open-systems/density-matrix.md) $\rho$ is a compact list of an agent's probabilities. Two agents may assign different states to the same system, and neither need be wrong.
3. **Measurements are actions.** A measurement is an action of the agent on the world, and its result is an experience of that agent. The result is created in the process and was not there before.
4. **The Born rule is normative.** It tells an agent how to relate beliefs about different measurements. It is an addition to ordinary probability theory, suggested by the character of our world.
5. **Collapse is updating.** After a result the agent assigns a new state, as anyone revises probabilities on learning something.

## Why beliefs must obey rules

If probabilities are only beliefs, why not choose any numbers? The standard answer is called **Dutch-book coherence**. An agent whose betting prices break the rules of probability can be sold a set of bets that loses money in every case.

Suppose an agent assigns $0.6$ to "the result is $+$" and also $0.6$ to "the result is $-$". The agent considers it fair to pay $0.60$ for each ticket, $1.20$ in total. Exactly one ticket pays $1.00$. The loss is $0.20$ whatever happens. The only prices for two exclusive and exhaustive results that avoid a sure loss, whether the agent buys or sells, add up to one. Similar arguments give the other rules. Coherence restricts how the numbers of one agent fit together. It does not fix their values, and it says nothing about two different agents.

## The Born rule as a rule about beliefs

QBists try to write the Born rule using probabilities only, with no $\rho$ in sight. For a qubit this can be done explicitly.

Choose four unit vectors $\vec n_1,\dots,\vec n_4$ that point to the corners of a regular tetrahedron. They satisfy $\sum_i\vec n_i = 0$ and, by symmetry, $\sum_i(\vec r\cdot\vec n_i)\,\vec n_i = \tfrac43\,\vec r$ for every vector $\vec r$. The factor $\frac43$ follows by taking $\vec r = \vec n_1$: since $\vec n_1\cdot\vec n_i = -\frac13$ for $i\ne1$, the sum is $\vec n_1-\frac13(\vec n_2+\vec n_3+\vec n_4) = \frac43\vec n_1$. Let $\Pi_i = \frac12(\mathbb 1+\vec n_i\cdot\vec\sigma)$ be the projectors on the corresponding states, where $\vec\sigma$ is the vector of the three Pauli matrices. Because $\sum_i\frac12\Pi_i = \mathbb 1$, the four operators $\frac12\Pi_i$ describe a possible measurement with four results. It is called the **reference measurement**.

Let the agent's state be $\rho = \frac12(\mathbb 1+\vec r\cdot\vec\sigma)$. The probabilities of the four results are
$$
p(i) = \tfrac12\,\mathrm{tr}(\rho\,\Pi_i) = \tfrac14\,(1+\vec r\cdot\vec n_i)
$$
These four numbers contain the whole state. To recover it, note that $3p(i)-\frac12 = \frac14+\frac34\,\vec r\cdot\vec n_i$. Then
$$
\sum_i\big[3p(i)-\tfrac12\big]\Pi_i = \tfrac12\,\mathbb 1\sum_i\big[\tfrac14+\tfrac34\,\vec r\cdot\vec n_i\big]+\tfrac12\sum_i\tfrac34\,(\vec r\cdot\vec n_i)\,\vec n_i\cdot\vec\sigma = \tfrac12\,\mathbb 1+\tfrac12\,\vec r\cdot\vec\sigma = \rho
$$
where $\sum_i\frac14\vec n_i = 0$ was used. Now let $D_j$ be the operators of any other measurement, with results $j$. Define $r(j|i) = \mathrm{tr}(D_j\Pi_i)$, the probability the agent would give to $j$ after obtaining $i$ in the reference measurement and assigning the state $\Pi_i$. Taking the trace of $\rho D_j$ gives
$$
q(j) = \mathrm{tr}(\rho D_j) = \sum_{i=1}^4\big[3p(i)-\tfrac12\big]\,r(j|i)
$$
This is the Born rule, written entirely as a relation between probabilities.

Compare it with the law of total probability, $\sum_ip(i)\,r(j|i)$, which applies when the reference measurement is really carried out first and its result ignored. The two differ, because the two experiments differ. Coherence alone does not connect them. The connection is the empirical content that quantum theory adds, and in the QBist view it is where the theory says something about the world.

## Worked example

Let the agent be certain of $+$ along $z$, $\vec r = \vec n_1 = \uK$. The reference probabilities are $p(1) = \frac12$ and $p(2) = p(3) = p(4) = \frac14(1-\frac13) = \frac16$. The conditional probabilities for $+$ along $z$ are $r(+|1) = 1$ and $r(+|i) = \frac12(1-\frac13) = \frac13$ for the others.

- **Reference measurement performed first:** $\frac12\cdot1+3\cdot\frac16\cdot\frac13 = \frac23$.
- **Not performed:** the weights $3p(i)-\frac12$ are $1,0,0,0$, and $q(+) = 1$.

For a state at angle $\theta$ from $z$ the first rule gives $\frac12(1+\frac13\cos\theta)$ and the second $\frac12(1+\cos\theta)$. At $\theta = 60^\circ$ these are $0.583$ and $0.75$. The figure shows both curves.

![Left: experiment A measures the qubit along z directly, experiment B first performs a reference measurement with four results. Right: probability of + along z against the angle of the state; the solid curve for A follows the Born rule, the dashed curve for B follows the law of total probability; they start at 1 and 2/3 and meet at 90°](../../../figures/quantum-mechanics/foundations-and-interpretations/qbism-born-rule-weights.svg)

**Checks.** The weights add up to $3\cdot1-4\cdot\frac12 = 1$, so the $q(j)$ add up to one. For complete ignorance, $\vec r = 0$, all $p(i) = \frac14$, every weight is $\frac14$ and the two rules agree. Some weights can be negative: they are not probabilities.

In dimension $d$ the analogous formula has weights $(d+1)p(i)-\frac1d$ and $d^2$ reference results. It needs a symmetric set of $d^2$ states, called a SIC, which has been found in many dimensions but not proved to exist in all.

## How different agents come to agree

Subjective does not mean arbitrary. Suppose Alice and Bob receive many copies of a system, which both regard as prepared in the same unknown way. For the chance of the result 0, Alice starts from a uniform distribution, with mean $0.50$. Bob starts from a distribution with mean $0.80$ and the weight of $10$ earlier trials, $8$ of them 0. They measure $100$ copies and find 0 in $75$ cases. Bayes' rule gives Alice $(75+1)/(100+2) = 0.745$ and Bob $(75+8)/(100+10) = 0.755$. Their final states nearly coincide. For a QBist this is what "finding the state of the source" means: the agreement of agents who began with open minds, not the discovery of a property.

## The case for QBism

**Measurement.** There is no second dynamical law to explain, because updating is not dynamics.

**Wigner's friend.** A friend measures a spin in a closed laboratory and assigns the state of the result found. Wigner, outside, assigns an entangled state to friend and spin. In QBism there is no contradiction: these are expectations of two agents with different experiences. When Wigner asks, the answer becomes an experience of his own.

**Locality.** A distant measurement changes the state Alice assigns to Bob's particle, not the particle. In the EPR argument the step from "predicted with certainty" to "element of reality" is refused by claim 1. In *Bell's theorem*, QBists reject the idea that results are facts for everyone at the moment they occur.

## The main objections

- **What is the world like?** Critics say that a theory about bets does not explain why atoms are stable or why interference occurs. QBists answer that the structure of the Born rule itself carries information about reality, though indirectly. The programme of deriving the whole formalism in this way is unfinished.
- **Too much subjectivity.** If any state is allowed, physicists who assign a "wrong" state to a well-prepared beam seem to make no mistake. The QBist reply is that they will do badly by their own standards and will revise.
- **Evidence and communication.** Emily Adlam argued in 2026 that if states are always purely subjective, then either experiments cannot support the formalism or observers cannot tell one another their results. How QBism should respond is under discussion.
- **Solipsism.** The charge that only the agent exists is rejected by QBists, who hold that other agents and the outside world are real. Critics doubt that the view can say enough about them.
- **Who is an agent?** No precise criterion is given. Supporters see this as no worse than in decision theory; others see a trace of the original problem.

## Common mistakes

- **"Consciousness collapses the wave function."** Nothing physical collapses. Only an agent's assignments change.
- **"There are hidden values that we do not know."** The probabilities are not ignorance of a pre-existing result. Claim 3 denies such results.
- **"It is the same as the Copenhagen interpretation."** Both treat the state as a tool. Copenhagen-type views usually take results and apparatus as objective and shared, whereas QBism refers them to one agent.
- **"It predicts something new."** It uses the standard rules and gives the standard numbers.

## History and connections

Carlton Caves, Christopher Fuchs and Rüdiger Schack argued in 2002 that quantum probabilities are Bayesian. Fuchs and Schack developed the more radical view, and the word QBism appeared in the literature in 2009. N. David Mermin later joined them in presenting it.

The page relies on [quantum measurement](../postulates-and-formalism/quantum-measurement.md) for the Born rule and the state update. The reference measurement is an example of a *POVM*. *Bohmian mechanics*, *objective collapse theories* and the *many-worlds interpretation* take the opposite course: in them the wave function is part of an observer-independent description, although their supporters differ on whether it is a physical object or more like a law. A comparison is on the page [philosophy of quantum mechanics](../../history-and-philosophy-of-physics/philosophy-of-physics/philosophy-of-quantum-mechanics.md).
