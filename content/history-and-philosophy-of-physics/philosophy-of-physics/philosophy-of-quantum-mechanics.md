---
id: history-and-philosophy-of-physics/philosophy-of-physics/philosophy-of-quantum-mechanics
title: "Philosophy of quantum mechanics"
summary: "Interpretational questions on measurement, reality and locality, from Copenhagen to many-worlds."
prerequisites: []
tags: [quantum-mechanics, philosophy-of-physics, measurement-problem, interpretations, bell-theorem, entanglement]
aliases: [filosofia della meccanica quantistica, interpretazioni della meccanica quantistica, fondamenti della meccanica quantistica]
references:
  - title: "Measurement problem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Measurement_problem"
    license: "CC-BY-SA-4.0"
    note: "Statement of the problem, Schrödinger's cat, the responses of Copenhagen-type views, Everett, de Broglie-Bohm and GRW, and what decoherence does and does not explain."
  - title: "Interpretations of quantum mechanics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Interpretations_of_quantum_mechanics"
    license: "CC-BY-SA-4.0"
    note: "Comparison table (authors, years, determinism, collapse, locality), QBism, relational view, Wigner, the 2011 poll."
  - title: "Bell's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bell%27s_theorem"
    license: "CC-BY-SA-4.0"
    note: "Assumptions of the theorem, Bell 1964, EPR 1935, bound 2, experiments of 1972, 1982 and 2015, 2022 Nobel Prize, how each interpretation reads the violation."
  - title: "Copenhagen interpretation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Copenhagen_interpretation"
    license: "CC-BY-SA-4.0"
    note: "Origin of the name (Heisenberg, about 1955), differences between Bohr and Heisenberg, the cut, observation treated as a physical registration."
  - title: "De Broglie–Bohm theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/De_Broglie%E2%80%93Bohm_theory"
    license: "CC-BY-SA-4.0"
    note: "De Broglie 1927, Bohm 1952, positions guided by the wave function, quantum equilibrium, explicit nonlocality without signalling, criticisms."
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
---
Quantum mechanics tells us, with great accuracy, what will be found when a measurement is made. It is much less clear what the theory says is going on when nobody measures anything, and physicists and philosophers who agree on every prediction disagree about that. The philosophy of quantum mechanics studies this disagreement. It does not ask whether the theory works; it asks what the world must be like for it to work. Three questions organise the subject: what happens in a **measurement**, whether the quantum state describes **reality** or only our knowledge of it, and whether nature is **local**, meaning that what is done in one place cannot instantly affect what happens far away. The first two are still open. On the third there is a theorem, and experiments.

## Two rules that do not fit together

In the textbook theory a system is described by a state (a wave function, or a vector written $|\psi\rangle$), and the state changes in two different ways.

1. Between measurements it evolves continuously and deterministically according to the [Schrödinger equation](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md). This evolution is *linear*: if two states are possible, so is any sum of them (a **superposition**), and each term evolves as if the others were absent.
2. In a measurement the result is one of the possible values, with probability given by the squared magnitude of the corresponding coefficient (the **Born rule**), and afterwards the state is the one matching the result. This change is sudden and random, and is called the **collapse** of the state.

The trouble appears when the measuring apparatus, which is made of atoms, is itself treated with rule 1. Let a system have two states $|0\rangle$ and $|1\rangle$, and let a working apparatus starting in $|\text{ready}\rangle$ end in $|A_0\rangle$ ("pointer shows 0") or $|A_1\rangle$ ("pointer shows 1"):

$$
|0\rangle|\text{ready}\rangle \to |0\rangle|A_0\rangle, \qquad |1\rangle|\text{ready}\rangle \to |1\rangle|A_1\rangle .
$$

Linearity then fixes what happens to a superposition with coefficients $\alpha$ and $\beta$, where $|\alpha|^2 + |\beta|^2 = 1$:

$$
\big(\alpha|0\rangle + \beta|1\rangle\big)\,|\text{ready}\rangle \;\to\; \alpha\,|0\rangle|A_0\rangle + \beta\,|1\rangle|A_1\rangle .
$$

The final state contains both pointer readings. Rule 1 alone never produces the single result that rule 2 asserts, and the theory does not say which physical processes count as measurements. Schrödinger's cat, sealed in a box with a device that kills it if an atom decays, is the same argument made vivid: applied to everything in the box, rule 1 gives a sum of "atom intact, cat alive" and "atom decayed, cat dead". This is the **measurement problem**. Stated compactly, three claims cannot all be true:

- (A) the quantum state is a complete description of a system;
- (B) the state always evolves by the linear Schrödinger equation;
- (C) measurements have single, definite outcomes.

The derivation above shows that (A) and (B) contradict (C). Every interpretation gives up, or reinterprets, at least one of the three.

## The main responses

**Copenhagen-type views** (Niels Bohr, Werner Heisenberg, from 1927) hold that the state is a tool for calculating the probabilities of results obtained with a given experimental arrangement, described in classical terms, and is updated when a result is registered. On such a view the state is not a picture of the system by itself, so (A) is denied in its realist reading and collapse is not a physical process needing a mechanism. There is no single authoritative statement of this position: the name came into use only around 1955, and Bohr and Heisenberg differed, among other things on where and how the division between quantum system and classical apparatus is drawn. Critics object that the division is imprecise and that the theory then has two kinds of evolution with no clear criterion for when each applies.

**Objective-collapse theories** deny (B). In the proposal of Ghirardi, Rimini and Weber (1986) the Schrödinger equation is modified by random, spontaneous localisations that are extremely rare for a single particle but practically immediate for a body made of very many particles. Collapse is then a real physical process. Because the equations are changed, the predictions differ slightly from those of standard quantum mechanics, so these are rival theories that experiments can test rather than interpretations in the strict sense.

**The de Broglie–Bohm theory**, or pilot-wave theory (Louis de Broglie 1927, David Bohm 1952), denies (A). Particles have definite positions at all times; the wave function never collapses and guides their motion. The theory is deterministic, and probabilities express ignorance of the initial positions: if these are distributed according to the squared magnitude of the wave function they remain so, which reproduces the Born rule. A measurement has one outcome because the particles end up in one branch of the wave function. The price is explicit nonlocality: the velocity of one particle depends on the simultaneous positions of the others, which sits uneasily with relativity. Critics also regard the particles as superfluous additional structure.

**Everett's relative-state formulation** (Hugh Everett, 1957), known as the **many-worlds interpretation**, keeps (A) and (B) for the whole universe and denies (C). The state after a measurement really is the sum above; each term contains an observer who sees one definite result, and the terms no longer influence one another. There is no collapse and no special role for measurement. The open question is what probability means when every outcome occurs: its proponents have not reached agreement on how to justify the Born rule.

Other positions take the state to be relative to something. In **QBism** (Christopher Fuchs, Rüdiger Schack) it expresses an agent's degrees of belief about the outcomes of that agent's own actions; in **relational quantum mechanics** (Carlo Rovelli) it describes a relation between a system and another system that acts as observer. Both deny that the state is an observer-independent description. The table summarises how the comparison in the cited encyclopedia article classifies the main options.

| Position | Gives up | Deterministic? | Collapse? | Local? |
|---|---|---|---|---|
| Copenhagen-type | (A), as a description of reality | no | varies with the version | yes |
| Objective collapse | (B) | no | yes, physical | no |
| De Broglie–Bohm | (A): positions are added | yes | only apparent | no |
| Many-worlds | (C) | yes | no | yes |

**Decoherence** is not an interpretation but a consequence of rule 1. A large object cannot be isolated from its environment, and the interaction very quickly suppresses observable interference between terms such as $|A_0\rangle$ and $|A_1\rangle$, so each behaves like a classical alternative. This explains why superpositions of pointer readings are never seen. It does not select one of the terms, so by itself it does not turn the sum into a single outcome; every interpretation uses it, in different ways.

## Locality: from EPR to Bell

In 1935 Einstein, Podolsky and Rosen considered two particles prepared together and then separated. Quantum mechanics predicts perfect correlations: measuring one allows a certain prediction about the other without touching it. If nothing done here can disturb the particle there, they argued, the predicted value must already have been a property of that particle, and since the quantum state does not contain it, the state is incomplete. The natural completion is a **local hidden-variable theory**: each pair carries extra variables $\lambda$, fixed at the source, that determine the result of every possible measurement.

In 1964 John Bell proved that no such theory can reproduce all the predictions of quantum mechanics. The version usually tested is the CHSH inequality (Clauser, Horne, Shimony and Holt). Two experimenters, Alice and Bob, each choose one of two settings ($a$ or $a'$ for Alice, $b$ or $b'$ for Bob) and obtain a result $+1$ or $-1$. Assume:

- **hidden variables:** the results are fixed by the local setting and $\lambda$: $A(a,\lambda) = \pm1$, $B(b,\lambda) = \pm1$;
- **locality:** $A$ does not depend on Bob's setting, nor $B$ on Alice's;
- **measurement independence:** the distribution $\rho(\lambda)$ of the hidden variables does not depend on the settings chosen.

For one value of $\lambda$ write $A, A', B, B'$ for the four results. Since $B$ and $B'$ are $\pm1$, either $B = B'$, and then $B - B' = 0$ and $B + B' = \pm2$, or $B = -B'$, and then $B - B' = \pm2$ and $B + B' = 0$. In both cases

$$
A\,(B - B') + A'\,(B + B') = \pm 2 .
$$

Averaging over $\rho(\lambda)$, with $E(a,b) = \int A(a,\lambda)\,B(b,\lambda)\,\rho(\lambda)\,\dd\lambda$ the **correlation** (the mean of the product of the two results), an average of numbers equal to $\pm2$ lies between $-2$ and $2$:

$$
|S| \le 2, \qquad S = E(a,b) - E(a,b') + E(a',b) + E(a',b') .
$$

**Worked example.** For two spin-$\tfrac12$ particles in the singlet state, measured along directions separated by an angle $\delta$, quantum mechanics gives equal results with probability $\sin^2(\delta/2)$ and opposite results with probability $\cos^2(\delta/2)$, so $E = \sin^2(\delta/2) - \cos^2(\delta/2) = -\cos\delta$. Take coplanar directions $a = 0^\circ$, $b = 45^\circ$, $a' = 90^\circ$, $b' = 135^\circ$. At $\delta = 45^\circ$ the results agree with probability $\sin^2 22.5^\circ = 0.146$ and differ with probability $0.854$, so $E = -0.707$. Then

$$
\begin{aligned}
E(a,b) &= -\cos 45^\circ = -0.707, & E(a,b') &= -\cos 135^\circ = +0.707,\\
E(a',b) &= -\cos 45^\circ = -0.707, & E(a',b') &= -\cos 45^\circ = -0.707,
\end{aligned}
$$

and $S = -0.707 - 0.707 - 0.707 - 0.707 = -2.83$, that is $|S| = 2\sqrt2 > 2$. The quantum prediction violates the inequality.

![The CHSH value for four coplanar directions, each at an angle θ from the previous one. Solid: the quantum prediction for the singlet state, which exceeds 2 for every angle between 0° and about 68.5° and peaks at 2√2 at 45°. Dashed: a local hidden-variable model in which each pair carries a shared hidden direction; it reaches the bound 2 but cannot enter the hatched region.](../../../figures/history-and-philosophy-of-physics/philosophy-of-physics/chsh-bell-violation.svg)

**Checks.** At $\delta = 0$ the correlation is $E = -1$: the results are always opposite, the perfect correlation of the EPR argument, and a local model reproduces it easily. The conflict appears only when intermediate angles are combined, as the figure shows. Secondly, whatever Bob's setting, each of Alice's results occurs with probability $\tfrac12$. Her statistics alone carry no trace of his choice, so the correlations cannot be used to send a signal, and no conflict with relativity arises at the level of what can be observed.

Experiments agree with quantum mechanics. The first test was made by Freedman and Clauser in 1972; in 1982 Alain Aspect and collaborators changed the settings while the photons were in flight; in 2015 three experiments closed the main loopholes at once. Clauser, Aspect and Anton Zeilinger shared the 2022 Nobel Prize in Physics.

What must be given up is where the interpretations part again. The de Broglie–Bohm theory gives up locality. Copenhagen-type views give up the assumption that unperformed measurements have results. Many-worlds keeps local dynamics but rejects the tacit assumption that each measurement has only one outcome. A further logical possibility, superdeterminism, rejects measurement independence.

## Common mistakes

- **"Bell's theorem rules out hidden variables."** It rules out *local* ones, given measurement independence. The de Broglie–Bohm theory is a hidden-variable theory that agrees with every quantum prediction, and it is nonlocal.
- **"Entanglement allows faster-than-light communication."** The local statistics on each side are unchanged by the distant choice; the correlation shows up only when the two records are compared.
- **"The observer's consciousness collapses the wave function, according to Copenhagen."** The founders treated observation as a physical registration by an apparatus. That consciousness plays a role was argued by Eugene Wigner, who later abandoned the idea.
- **"Decoherence solves the measurement problem."** It explains the absence of interference, not the occurrence of one outcome.
- **"The interpretations are just different words for the same physics."** For most of them the predictions do coincide, which is why experiment has not settled the matter; objective-collapse theories are an exception and can be tested.
- **"The question is settled."** In a 2011 poll at a conference on the foundations of quantum mechanics the Copenhagen interpretation received the most votes, 42 %, and Everett's 18 %: there is no consensus.

## Connections

The linear evolution at the root of the measurement problem is that of the [Schrödinger equation](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md), whose conserved total probability is what the Born rule interprets. The probabilities themselves obey the ordinary [axioms of probability](../../probability-and-statistics/probability/probability-axioms.md); what is in dispute is what they are probabilities *of*, and for whom. Bell's argument is the template for later results on which combinations of assumptions quantum theory excludes, and the correlations it analyses are the resource used in quantum cryptography and quantum computing.
