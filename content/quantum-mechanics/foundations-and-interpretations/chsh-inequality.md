---
id: quantum-mechanics/foundations-and-interpretations/chsh-inequality
title: CHSH inequality
summary: Experimentally testable Bell inequality bounding correlations by two, violated by quantum states up to two root two.
prerequisites:
  - quantum-mechanics/foundations-and-interpretations/bell-theorem
tags: [quantum-mechanics, foundations, bell-inequality, chsh, tsirelson-bound]
aliases: [disuguaglianza CHSH, disuguaglianza di Clauser-Horne-Shimony-Holt]
references:
  - title: CHSH inequality
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/CHSH_inequality
    license: CC-BY-SA-4.0
    note: Checked the 1969 authors, the definition from four correlations, the photon angles, Tsirelson's 1980 paper, fair sampling and the 75% and 85% game values.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Bell's original inequality needs a source whose particles are *perfectly* anticorrelated for equal settings, and no real source is perfect. In 1969 John Clauser, Michael Horne, Abner Shimony and Richard Holt derived a version that drops this requirement. It combines four measured correlations into one number $S$. Every local hidden variable theory gives $|S|\le2$, while quantum mechanics allows values up to $2\sqrt2\approx2.83$. The initials of the authors gave the inequality its name.

## The idea in words

Each of two distant experimenters has a device with a switch in one of two positions, and each run gives $+1$ or $-1$ on each side. The two of them would like their results to agree for three of the four combinations of switch positions, and to disagree for the fourth.

If the results are fixed in advance, this cannot always succeed. Follow the chain: $a$ agrees with $b$, $b$ agrees with $a'$, $a'$ agrees with $b'$, so $a$ and $b'$ must agree too, yet they were asked to disagree. At least one of the four requests fails in every run. The inequality is the statistical form of this remark. Entangled particles do better than the chain allows, although not perfectly.

## Precise statement

The first side chooses between the settings $a$ and $a'$, the second between $b$ and $b'$. For each pair of settings, $E(a,b)$ is the mean product of the two results $\pm1$. If $N_{++}$, $N_{--}$, $N_{+-}$ and $N_{-+}$ count the pairs with each combination of results,

$$
E(a,b) = \frac{N_{++}+N_{--}-N_{+-}-N_{-+}}{N_{++}+N_{--}+N_{+-}+N_{-+}}
$$

The **CHSH quantity** is

$$
S = E(a,b)-E(a,b')+E(a',b)+E(a',b')
$$

It is a pure number. The minus sign may stand in front of any one of the four terms; this only renames the settings. Under the three assumptions of [Bell's theorem](bell-theorem.md), namely single outcomes, local causality and measurement independence,

$$
|S|\le2
$$

In quantum mechanics, with commuting observables on the two sides, $|S|\le2\sqrt2$. This is **Tsirelson's bound**, published by Boris Tsirelson in 1980.

## Derivation of the local bound

Let $\lambda$ be the hidden variables, with density $\rho(\lambda)$. Results may still be random when $\lambda$ is given. Denote by $\bar A(a,\lambda)$ the mean result on the first side for given $\lambda$, and by $\bar B(b,\lambda)$ that on the second side. Both lie between $-1$ and $1$. Local causality makes the two results independent once $\lambda$ is given, so the mean of the product is the product of the means:

$$
E(a,b) = \int\rho(\lambda)\,\bar A(a,\lambda)\,\bar B(b,\lambda)\,\dd\lambda
$$

Measurement independence allows us to use the same $\rho(\lambda)$ in all four terms and to combine them under one integral. Write $\bar A,\bar A',\bar B,\bar B'$ for the four means at a given $\lambda$. The integrand of $S$ is

$$
s(\lambda) = \bar A\,(\bar B-\bar B')+\bar A'\,(\bar B+\bar B')
$$

Since $|\bar A|\le1$ and $|\bar A'|\le1$,

$$
|s(\lambda)|\le|\bar B-\bar B'|+|\bar B+\bar B'| = 2\max(|\bar B|,|\bar B'|)\le2
$$

The equality in the middle holds for any two real numbers: if they have the same sign, the sum of the two terms is twice the larger modulus, and changing the sign of one number only exchanges the terms. An average of numbers between $-2$ and $2$ lies between $-2$ and $2$, so $|S|\le2$. Neither determinism nor perfect correlation was assumed.

## Derivation of the quantum bound

Let $A,A'$ be the observables of the first side and $B,B'$ those of the second. Each has eigenvalues $\pm1$, so its square is the identity $\mathbb 1$, and those of the first side commute with those of the second. Then $S$ is the mean value of the operator

$$
\mathcal C = A(B-B')+A'(B+B')
$$

Square it. The two diagonal terms give $(B-B')^2+(B+B')^2 = 4\cdot\mathbb 1$. In the cross terms use $(B-B')(B+B') = BB'-B'B$ and $(B+B')(B-B') = -(BB'-B'B)$. With the notation $[A,A'] = AA'-A'A$,

$$
\mathcal C^2 = 4\cdot\mathbb 1+[A,A']\,[B,B']
$$

An observable with eigenvalues $\pm1$ does not change the length of a vector. The operator $AA'-A'A$ therefore stretches a vector by at most a factor $2$, and so does $BB'-B'B$. Hence $\langle\mathcal C^2\rangle\le4+4 = 8$. Since a variance is never negative, $\langle\mathcal C\rangle^2\le\langle\mathcal C^2\rangle$, and $|S|\le\sqrt8 = 2\sqrt2$.

The formula also shows what a violation requires. If the two observables on *either* side commute, the last term is zero and $|S|\le2$.

## Reaching the maximum

For two spins in the singlet state, $E(a,b) = -\cos\theta_{ab}$. Put the axes in a plane in the order $a,b,a',b'$, with an angle $\varphi$ between neighbours. The pairs $(a,b)$, $(a',b)$ and $(a',b')$ are $\varphi$ apart, while $(a,b')$ are $3\varphi$ apart, so

$$
S(\varphi) = -3\cos\varphi+\cos3\varphi
$$

The derivative $3\sin\varphi-3\sin3\varphi$ vanishes at $\varphi = 45^\circ$, where $S = -3/\sqrt2-1/\sqrt2 = -2\sqrt2$. Tsirelson's bound is reached. For photon polarization all angles are halved, because orthogonal polarizations are $90^\circ$ apart rather than $180^\circ$; the settings are then $0^\circ$, $22.5^\circ$, $45^\circ$ and $67.5^\circ$.

![Left: the four spin axes that give the largest violation, each 45 degrees from the next. Right: the size of S for the singlet rises above the local bound 2 and touches two root two at 45 degrees, while a local model stays at or below 2](../../../figures/quantum-mechanics/foundations-and-interpretations/chsh-settings-and-violation.svg)

## Worked example: from counts to a conclusion

Consider an illustrative experiment (the counts are invented, but realistic) with $1000$ detected pairs for each of the four setting pairs, near the best angles. For $(a,b)$, $(a',b)$ and $(a',b')$ the results are opposite in $836$ pairs and equal in $164$. For $(a,b')$ the numbers are exchanged.

**Correlations.** $E(a,b) = (164-836)/1000 = -0.672$, the same for the other two, and $E(a,b') = +0.672$. Then

$$
S = -0.672-0.672-0.672-0.672 = -2.688
$$

**Uncertainty.** A product of results is $\pm1$ with mean $E$, so its variance is $1-E^2$. The standard error of each correlation is $\sqrt{(1-0.672^2)/1000} = 0.0234$. Four independent errors add in quadrature: $\sigma_S = 2\times0.0234 = 0.047$. The excess $0.688$ is about $15$ standard errors.

**Quality of the source.** If imperfections multiply all correlations by a factor $v$, called the *visibility*, then $|S| = 2\sqrt2\,v$. Here $v = 2.688/2.828 = 0.95$. A violation at these settings requires $v>1/\sqrt2\approx0.707$.

For comparison, an experiment reported in 2015 by Bas Hensen and coworkers, with electron spins $1.3\unit{km}$ apart, found $|S| = 2.42\pm0.20$ in $245$ trials. The settings were chosen fast enough to exclude communication at the speed of light, and every trial was counted.

## Checks

**Small angle.** As $\varphi\to0$ all axes coincide and $|S|\to2$: perfect correlation alone reaches the local limit but does not exceed it.

**Product states.** In a state $|\alpha\rangle|\beta\rangle$ the correlations factorize, $E(a,b) = \langle A\rangle\langle B\rangle$. The local derivation applies with a single value of $\lambda$, so $|S|\le2$. A statistical mixture of product states gives an average of such values and obeys the same bound. Within quantum mechanics, a violation is therefore a certificate of entanglement.

**Is $2\sqrt2$ forced by the absence of signals?** No. Suppose each side alone always gives $\pm1$ with probability $1/2$, and the results are equal for three setting pairs and opposite for the fourth. Nobody could send a signal with such devices, yet $|S| = 4$. Quantum correlations lie strictly between the local ones and all the non-signalling ones.

**As a game.** Let a referee choose the settings at random and ask for equal results, except for one pair of settings. The success probability is $\frac12+\frac{|S|}{8}$: at most $75\%$ for local strategies, and at most $85.4\%$ with quantum resources.

## Common mistakes and limits

- **Taking $|S|>2$ in one pair as meaningful.** Each pair is measured with one setting on each side. Four separate sets of runs are needed, and the use of a common $\rho(\lambda)$ is the assumption of measurement independence.
- **Forgetting undetected pairs.** If only a few pairs are registered, the bound holds for the detected ones only under *fair sampling*: detection must not depend on $\lambda$ in a way that varies with the settings. Otherwise a local model can imitate a violation.
- **Reading $|S|\le2$ as a proof of locality.** A state may violate the bound at other settings, and some entangled mixed states satisfy it for all settings.
- **Calling $2\sqrt2$ a local bound.** It is the *quantum* maximum. An experiment that reliably exceeded it would contradict quantum mechanics too.
- **Drawing one philosophical conclusion.** A violation excludes the three assumptions taken together. Which one fails is answered differently by different interpretations, as described on the page on Bell's theorem.

## Connections

The inequality is the laboratory form of [Bell's theorem](bell-theorem.md) and uses the singlet of the [EPR paradox](epr-paradox.md). The counts are treated as [random variables](../../probability-and-statistics/probability/random-variables.md). In quantum information a violation certifies *entanglement* and supports *quantum cryptography*. The role of noncommuting observables on each side links it to *contextuality*.
