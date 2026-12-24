---
id: quantum-mechanics/foundations-and-interpretations/bell-theorem
title: Bell's theorem
summary: Result showing that no local hidden variable theory can reproduce all quantum correlations.
prerequisites:
  - quantum-mechanics/foundations-and-interpretations/epr-paradox
tags: [quantum-mechanics, foundations, bell-inequality, locality, hidden-variables]
aliases: [teorema di Bell, disuguaglianza di Bell]
references:
  - title: Bell's theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bell%27s_theorem
    license: CC-BY-SA-4.0
    note: Checked the 1964 paper, the assumptions (locality, measurement independence, single outcomes), the main experiments with dates, and the responses of the interpretations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [EPR argument](epr-paradox.md) suggests that the results of measurements on two distant particles were fixed in advance by properties that the quantum state does not mention. In 1964 John Bell asked what such properties could do. He found that if they respect locality, the correlations they produce obey an inequality, and that quantum mechanics predicts correlations that break it. A question that had looked philosophical became one that experiments can decide.

## The idea in words

Imagine that the two particles of a pair leave the source carrying the same instruction sheet. It tells each particle which result to give for every possible measurement. Such sheets explain perfect correlations without effort. They also impose restrictions, because one sheet has to answer *all* questions, including those that are not asked.

Suppose there are three questions with yes/no answers. Whatever the sheet says, at least two of the three answers coincide, since there are only two possible answers. This trivial remark limits how often answers to *different* questions can disagree. Quantum mechanics exceeds the limit. Therefore its predictions cannot come from sheets prepared at the source.

## Precise statement

Two experimenters measure particles $A$ and $B$ far from each other. The first chooses a setting $a$, the second a setting $b$, and each obtains a result $A,B = \pm1$. For spins the setting is a unit vector and the result is the spin component in units of $\hbar/2$. Let $\lambda$ denote everything about the pair and its past that is relevant to the results, with probability density $\rho(\lambda)$. It may include the quantum state itself. The assumptions are:

1. **Single outcomes.** Each measurement has one definite result, described by ordinary probabilities.
2. **Local causality.** Once $\lambda$ is given, the probability of a result on one side depends neither on the distant setting nor on the distant result:
$$
P(A,B\,|\,a,b,\lambda) = P(A\,|\,a,\lambda)\,P(B\,|\,b,\lambda)
$$
3. **Measurement independence.** The settings can be chosen independently of $\lambda$, so $\rho(\lambda)$ is the same for all $a$ and $b$.

A theory satisfying all three is called a **local hidden variable theory**. **Bell's theorem** says that no such theory reproduces all the predictions of quantum mechanics.

Determinism is not on the list. The probabilities in assumption 2 need not be 0 or 1. The quantity to compare is the **correlation** $E(a,b)$, the mean of the product $AB$. It is dimensionless and lies between $-1$ and $1$.

## Derivation of Bell's 1964 inequality

For this inequality we add one property of the singlet state: equal settings always give opposite results, $E(a,a) = -1$.

**Step 1: the results are predetermined.** For fixed $\lambda$ and setting $a$ on both sides, let $p$ and $q$ be the probabilities of $+1$ at $A$ and at $B$. By assumption 2, equal results have probability $pq+(1-p)(1-q)$. This must vanish for all $\lambda$, apart from a set of probability zero. Both terms are nonnegative, so $pq = 0$ and $(1-p)(1-q) = 0$. The only solutions are $(p,q) = (1,0)$ and $(0,1)$. So $\lambda$ fixes the result, which we write $A(a,\lambda) = \pm1$, and

$$
B(a,\lambda) = -A(a,\lambda)
$$

Determinism is thus a consequence of locality and perfect anticorrelation. This is the EPR reasoning in modern form.

**Step 2: write the correlation.** With assumption 3 the same density appears for all settings:

$$
E(a,b) = \int\rho(\lambda)\,A(a,\lambda)\,B(b,\lambda)\,\dd\lambda = -\int\rho(\lambda)\,A(a,\lambda)\,A(b,\lambda)\,\dd\lambda
$$

**Step 3: compare three settings.** Subtract the expressions for $(a,b)$ and $(a,c)$, and use $A(b,\lambda)^2 = 1$:

$$
E(a,b)-E(a,c) = -\int\rho(\lambda)\,A(a,\lambda)A(b,\lambda)\,\big[1-A(b,\lambda)A(c,\lambda)\big]\,\dd\lambda
$$

The product $A(a,\lambda)A(b,\lambda)$ is $\pm1$ and the square bracket is never negative. Taking absolute values inside the integral,

$$
|E(a,b)-E(a,c)| \le \int\rho(\lambda)\big[1-A(b,\lambda)A(c,\lambda)\big]\dd\lambda = 1+E(b,c)
$$

This is Bell's inequality. No quantum mechanics was used, apart from the perfect anticorrelation.

## The quantum prediction

For the singlet, the EPR page shows $(\mathbb 1\otimes\sigma_b)|S\rangle = -(\sigma_b\otimes\mathbb 1)|S\rangle$, where $\sigma_b$ represents the spin along $\vers b$. Therefore

$$
E(a,b) = \langle S|\sigma_a\otimes\sigma_b|S\rangle = -\langle S|(\sigma_a\sigma_b)\otimes\mathbb 1|S\rangle = -\tfrac12\,\mathrm{tr}(\sigma_a\sigma_b)
$$

The last step uses the reduced state $\rho_A = \tfrac12\mathbb 1$ from the [partial trace](../open-systems/partial-trace.md). The product of two different matrices among $\sigma_x,\sigma_y,\sigma_z$ has trace zero, and each square is $\mathbb 1$, with trace 2. So $\mathrm{tr}(\sigma_a\sigma_b) = 2\,\vers a\cdot\vers b$ and

$$
E(a,b) = -\vers a\cdot\vers b = -\cos\theta_{ab}
$$

with $\theta_{ab}$ the angle between the two axes.

## Worked example: three axes at 60 degrees

Take $\vers a,\vers b,\vers c$ in one plane, at $0^\circ$, $60^\circ$ and $120^\circ$. Quantum mechanics gives

$$
E(a,b) = -0.5,\qquad E(a,c) = +0.5,\qquad E(b,c) = -0.5
$$

The left side of Bell's inequality is $|-0.5-0.5| = 1$. The right side is $1-0.5 = 0.5$. The inequality is violated by a factor of two, which proves the theorem.

The same conclusion can be reached by counting. Use axes at $0^\circ$, $120^\circ$ and $240^\circ$ and list the eight possible sheets for $A$, from $(+,+,+)$ to $(-,-,-)$; $B$ carries the opposite sheet. If two *different* axes are chosen at random, the results at $A$ and $B$ are opposite when the two entries of the sheet agree. In the sheets $(+,+,+)$ and $(-,-,-)$ that happens for all three pairs of axes, and in the other six for one pair out of three. Whatever the mixture of sheets, opposite results occur with probability at least $1/3$. The quantum probability is $(1-E)/2$ with $E = -\cos120^\circ = 0.5$, that is $1/4$.

![Left: correlation of the singlet and of a local model against the angle between the axes; they agree at 0, 90 and 180 degrees only. Right: for coplanar axes at 0, θ and 2θ the left side of Bell's inequality exceeds the right side for all θ between 0 and 90 degrees; the dots mark the worked example, 1 against 0.5](../../../figures/quantum-mechanics/foundations-and-interpretations/bell-correlations.svg)

## Checks

**A local model obeys the bound.** Let $\lambda$ be a unit vector $\vec\lambda$ distributed uniformly over the sphere, with $A = \mathrm{sign}(\vers a\cdot\vec\lambda)$ and $B = -\mathrm{sign}(\vers b\cdot\vec\lambda)$. The results are equal when $\vec\lambda$ falls in one of the two wedges between the planes perpendicular to $\vers a$ and $\vers b$, a fraction $\theta/\pi$ of the sphere. Hence $E = 2\theta/\pi-1$, with $\theta$ in radians. For axes at $0,\theta,2\theta$ (with $\theta\leq90^\circ$) the left side is $2\theta/\pi$ and the right side is also $2\theta/\pi$: the model reaches the bound and does not cross it.

**Where the violation lives.** For the same axes in the singlet the excess of left over right is $\cos\theta-\cos2\theta-(1-\cos\theta) = 2\cos\theta\,(1-\cos\theta)$. It vanishes at $\theta = 0$ and $90^\circ$ and is largest, $0.5$, at $60^\circ$. An experiment restricted to parallel and perpendicular axes would see nothing unusual.

**No signalling.** Each side alone gives $\pm1$ with probability $1/2$ for every setting. The violation shows up only when the two lists of results are brought together.

## Experiments

Real sources never give $E(a,a) = -1$ exactly, so tests use inequalities that do not need step 1, such as the *CHSH inequality*. Stuart Freedman and John Clauser reported a violation in 1972. Alain Aspect and coworkers changed the settings during the flight of the photons in 1982. In 2015 three experiments closed the two main loopholes together: possible communication between the sides, and undetected particles. The results agree with quantum mechanics. Clauser, Aspect and Anton Zeilinger received the 2022 Nobel Prize in Physics.

## What must be given up

If the quantum predictions are correct, at least one assumption fails. The theorem does not say which.

- **Local causality fails** in Bohmian mechanics, where the distant setting can influence a result, and in theories with physical collapse, where the distant result does. Neither permits controllable signals.
- **Single outcomes fail** in the many-worlds interpretation, where all results occur in different branches.
- **Measurement independence fails** in superdeterministic models, where settings and particles share a common cause, and in retrocausal ones, where the settings influence the earlier $\lambda$.
- **Copenhagen-type and QBist views** decline to describe the results by an underlying $\lambda$ at all, and do not see the violation as an action at a distance. Critics reply that $\lambda$ may be the quantum state itself, so these views too must say which assumption they reject.

Physicists disagree about the best summary. Some say that nature is nonlocal, taking assumption 2 as the meaning of locality. Others say that "local realism" fails, and keep the word *locality* for the absence of signals.

## Common mistakes

- **"Bell excluded hidden variables."** He excluded *local* ones, under assumption 3. Bohmian mechanics reproduces the quantum predictions of nonrelativistic theory.
- **"Only determinism is excluded."** Assumption 2 already allows probabilities, and the CHSH derivation never uses determinism.
- **"Bell's inequality is a prediction of quantum mechanics."** It is a prediction of local hidden variable theories.
- **"Every entangled measurement violates it."** The settings matter, as the figure shows.

## Connections

The theorem starts where the [EPR paradox](epr-paradox.md) ends. The probabilities follow the ordinary [axioms](../../probability-and-statistics/probability/probability-axioms.md). The *CHSH inequality* is the version used in laboratories. The *Kochen-Specker theorem* restricts hidden variables by a different assumption, noncontextuality, without referring to distance.
