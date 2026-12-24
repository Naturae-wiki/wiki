---
id: statistical-mechanics/disordered-and-complex-systems/information-and-statistical-mechanics
title: Information theory and statistical mechanics
summary: Shannon entropy and its link to Boltzmann-Gibbs entropy, maximum entropy inference and Landauer's principle.
prerequisites:
  - statistical-mechanics/foundations/boltzmann-entropy
tags: [statistical-mechanics, information-theory, shannon-entropy, maximum-entropy, landauer-principle]
aliases: [teoria dell'informazione e meccanica statistica, principio di massima entropia, principio di Landauer]
references:
  - title: Landauer Principle and Thermodynamics of Computation
    author: Pritam Chattopadhyay, Avijit Misra, Tanmoy Pandit et al.
    url: https://arxiv.org/abs/2506.10876
    license: CC-BY-4.0
    note: Checked the statement of Landauer's principle of 1961, the dates of Shannon, Szilard and Bennett, the role of Maxwell's demon and the experimental tests.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The formula for the entropy of a gas and the formula for the information in a message are the same, up to a constant. This is more than a coincidence of symbols. Entropy measures what is not known about a system when only a few of its properties are given. This reading gives a short route to the Boltzmann distribution, and it leads to a physical law: forgetting one bit has a price in heat.

## The idea in words

Think of a game in which you must identify a hidden object by asking questions with a yes-or-no answer. With 8 equally likely objects, three questions are enough, since each one halves the possibilities. If some objects are more likely than others, a good player needs fewer questions on average. The Shannon entropy is, roughly, that average number.

Now let the hidden object be the microstate of a gas. The player knows only the energy, the volume and the number of particles. The number of missing answers is huge, and it is proportional to the thermodynamic entropy. Entropy is then not a property of a single microstate. It belongs to the description, that is, to the probabilities we assign.

## Shannon entropy

Let a system be in one of $\Omega$ states, with probabilities $P_i\ge0$ and $\sum_iP_i = 1$. The **Shannon entropy** is

$$
H = -\sum_iP_i\log_2P_i
$$

with $0\log_20 = 0$. It is a pure number, and with base 2 its unit is the **bit**. Claude Shannon introduced it in 1948 to find how far messages can be compressed. The quantity $-\log_2P_i$ is the *surprise* of the result $i$: zero for a certain event, one bit for the toss of a fair coin. $H$ is the average surprise.

The **Gibbs entropy** of statistical mechanics is

$$
S = -k_\text{B}\sum_iP_i\ln P_i = (k_\text{B}\ln2)\,H
$$

with $k_\text{B} = 1.380649\times10^{-23}\unit{J/K}$ the Boltzmann constant. One bit corresponds to $k_\text{B}\ln2 = 9.57\times10^{-24}\unit{J/K}$. If all states are equally likely, $P_i = 1/\Omega$, and the sum gives $S = k_\text{B}\ln\Omega$, the [Boltzmann entropy](../foundations/boltzmann-entropy.md).

The logarithm makes entropies add. For two independent systems the joint probability is $P_iQ_j$, and $-\ln(P_iQ_j) = -\ln P_i-\ln Q_j$. Averaging gives $S_{12} = S_1+S_2$.

## An inequality that does most of the work

For two probability distributions $P_i$ and $Q_i$, with $Q_i>0$, define the **relative entropy**

$$
D(P\Vert Q) = \sum_iP_i\ln\frac{P_i}{Q_i}
$$

It is never negative. Indeed $\ln x\le x-1$ for every $x>0$, with equality only at $x = 1$. Therefore, summing over the states with $P_i>0$,

$$
-D(P\Vert Q) = \sum_iP_i\ln\frac{Q_i}{P_i}\le\sum_iP_i\Big(\frac{Q_i}{P_i}-1\Big)\le1-1 = 0
$$

and $D = 0$ only if the two distributions are equal. A first consequence comes from $Q_i = 1/\Omega$: then $D = \ln\Omega-S/k_\text{B}$, so $S\le k_\text{B}\ln\Omega$. The uniform distribution has the largest entropy.

## Maximum entropy and the Boltzmann distribution

Suppose we know only the mean energy $E = \sum_iP_iE_i$ of a system with levels $E_i$. Many distributions agree with this. Which one should we use? E. T. Jaynes proposed in 1957 to take the one with the largest entropy, because any other would assume information that we do not have. This is the **maximum entropy principle**.

**The candidate.** We maximize $-\sum_iP_i\ln P_i$ with [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md) $\alpha$ for the normalization and $\beta$ for the energy. The derivative with respect to $P_i$ must vanish:

$$
-\ln P_i-1-\alpha-\beta E_i = 0
$$

Hence $P_i$ is proportional to $e^{-\beta E_i}$, and normalization gives

$$
Q_i = \frac{e^{-\beta E_i}}Z,\qquad Z = \sum_ie^{-\beta E_i}
$$

The number $\beta$ is fixed by the condition on the mean energy.

**It is the maximum.** Let $P$ be any distribution with the same mean energy. From $D(P\Vert Q)\ge0$,

$$
-\sum_iP_i\ln P_i\le-\sum_iP_i\ln Q_i = \ln Z+\beta\sum_iP_iE_i = \ln Z+\beta E
$$

The right side is the same for all such $P$, and for $P = Q$ the two sides are equal. So $Q$ has the largest entropy, and no other distribution reaches it.

**The meaning of $\beta$.** The maximum entropy is $S = k_\text{B}(\ln Z+\beta E)$. When $E$ changes, so does $\beta$. But $\dd\ln Z/\dd\beta = -E$, so two terms cancel and $\dd S/\dd E = k_\text{B}\beta$. Since $1/T = \partial S/\partial E$, we find $\beta = 1/(k_\text{B}T)$, in $\mathrm{J^{-1}}$. This is the canonical distribution, obtained without a heat bath.

## Worked example: a loaded die

A die has been thrown many times, and we are told only that the average is $4.5$ instead of $3.5$. What should we expect for each face? The faces $k = 1,\ldots,6$ play the role of energy levels, so $Q_k = e^{-\lambda k}/Z$. Solving $\sum_kk\,Q_k = 4.5$ numerically gives $\lambda = -0.371$ and

$$
Q = (0.054,\ 0.079,\ 0.114,\ 0.165,\ 0.240,\ 0.347)
$$

The entropy is $2.328$ bits, against $\log_26 = 2.585$ for a fair die. The information "the mean is 4.5" was worth $0.257$ bits. Another distribution with the same mean is one half for the faces 4 and 5 and zero for the others. Its entropy is 1 bit. Choosing it would mean claiming that a 6 never appears, which nobody told us.

![Left: maximum-entropy probabilities for a die with mean 4.5, bars, and for a fair die with mean 3.5, dashed line. Right: the least mean heat needed to reset a bit, in units of the thermal energy, against the probability that the bit is already 0; it is largest, ln 2, for a completely unknown bit](../../../figures/statistical-mechanics/disordered-and-complex-systems/maximum-entropy-and-erasure.svg)

The negative $\lambda$ would be a negative temperature. It is possible here because the "levels" have an upper limit.

## Landauer's principle

Take a memory whose states 0 and 1 are alike, with the same internal entropy. If it holds an unknown bit it has two possible states. After a reset to 0 it has one. Its entropy has fallen by $k_\text{B}\ln2$, so the entropy of something else must rise. Rolf Landauer argued in 1961 that the difference appears as heat: erasing one unknown bit in contact with surroundings at temperature $T$ releases on average at least

$$
\langle\mathcal Q\rangle\ge k_\text{B}T\ln2
$$

**Derivation.** Let the memory M and the bath B start independent, with the bath in the canonical distribution $Q_i = e^{-\beta E_i}/Z$. The complete system evolves by a reversible law that permutes the microstates, so the joint Gibbs entropy is constant. At the end M and B may be correlated. The sum of their separate entropies is at least the joint one: this is $D\ge0$ applied to the joint distribution and the product of its two parts. So

$$
\Delta S_\text{M}+\Delta S_\text{B}\ge0
$$

Next, let $P$ be the final distribution of the bath. The step used above gives $S_\text{B}'\le k_\text{B}(\ln Z+\beta E')$, where $E'$ is its final mean energy, while initially $S_\text{B} = k_\text{B}(\ln Z+\beta E)$. The heat received is $\langle\mathcal Q\rangle = E'-E$, so $\Delta S_\text{B}\le\langle\mathcal Q\rangle/T$. Combining the two results,

$$
\langle\mathcal Q\rangle\ge-T\,\Delta S_\text{M}
$$

For an unknown bit $\Delta S_\text{M} = -k_\text{B}\ln2$, which is the claim.

**Numbers.** At $300\unit K$ the bound is $2.87\times10^{-21}\unit J$, or $0.018\unit{eV}$. Erasing one gigabyte, $8\times10^9$ bits, needs at least $2.3\times10^{-11}\unit J$. Ordinary electronics dissipates far more. If the bit is known to be 0 with probability $0.9$, its entropy is only $0.469$ bits, and the bound falls to $1.35\times10^{-21}\unit J$.

**Experiments.** The limit was first approached in 2012 with a small bead held by laser light in a double well. A second experiment, in 2014, used a feedback trap. Extrapolated to very slow erasure, its mean work was $(0.71\pm0.03)\,k_\text{B}T$, in agreement with $\ln2 = 0.693$. Fast erasure costs more, with an excess that falls as the inverse of the duration.

## The demon

Maxwell imagined a being that sorts fast and slow molecules and so creates a temperature difference without work. Leo Szilard reduced the idea in 1929 to one molecule in a box. Learning in which half it is gives one bit, and letting it push a piston from that half to the full volume yields

$$
W = \int_{V/2}^V\frac{k_\text{B}T}{V'}\,\dd V' = k_\text{B}T\ln2
$$

The second law seems broken. But the demon now has a used memory, and to start again it must erase one bit, which costs at least $k_\text{B}T\ln2$. Charles Bennett gave this explanation in 1982. Over the whole cycle nothing is gained.

## Checks

**Dimensions.** $k_\text{B}T$ is an energy, and the logarithm is a number.

**A known bit.** If the bit is certainly 0, $\Delta S_\text{M} = 0$ and the bound is zero.

**Limits of $\beta$.** For $\beta\to0$ the maximum-entropy distribution becomes uniform, as it must when the energy plays no role. For $\beta\to\infty$ only the lowest level survives, and $S\to0$ if it is unique.

## Common mistakes

- **"Every computation must dissipate $k_\text{B}T\ln2$ per step."** Only the loss of information has this price. Operations whose input can be recovered from the output can in principle be done without it.
- **Applying the bound to single events.** It holds for the average. In one run the heat can be lower.
- **Taking information as meaning.** A random string has the largest entropy and says nothing.
- **Treating maximum entropy as a law of nature.** It is a rule of inference. If it fails, some relevant constraint was left out, for example a second conserved quantity.
- **Using it far from equilibrium with only the energy fixed.** The result is the equilibrium distribution.

## Limits and connections

For continuous variables $-\int P\ln P$ depends on the choice of coordinates. In mechanics the phase-space volume, divided by powers of the Planck constant, supplies the correct measure. The Landauer bound assumes one bath, initially in equilibrium and independent of the memory.

The page extends the [Boltzmann entropy](../foundations/boltzmann-entropy.md) to unequal probabilities. The distribution found here is that of the *canonical ensemble and partition function*, where it follows from contact with a reservoir. If the mean particle number is also fixed, the same method gives the *grand canonical ensemble*. The role of discarded information in the growth of entropy appears again in the *H-theorem*, and the *von Neumann entropy* is the quantum version of $H$.
