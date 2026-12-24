---
id: thermodynamics/second-law/entropy-and-irreversibility
title: "Entropy and irreversibility"
summary: "Lost work, the degradation of energy and the arrow of time."
prerequisites: [thermodynamics/second-law/principle-of-increase-of-entropy]
tags: [thermodynamics, entropy, irreversibility, arrow-of-time]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"A microscopic view of entropy\", \"Microscopic definitions of entropy and temperature\" and \"The arrow of time\"."
  - title: "Entropy as an arrow of time"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Entropy_as_an_arrow_of_time"
    license: "CC-BY-SA-4.0"
    note: "Time symmetry of microscopic laws, statistical character of the second law, low-entropy early universe, small systems."
aliases: [entropia e irreversibilità]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Drop a glass and it shatters; no heap of splinters ever leaps back into a glass. Energy is conserved either way, and the laws that govern the atoms would allow both. What sets the direction? Entropy gives two answers that belong together. For the engineer, every increase of the total entropy is a **chance of work thrown away**. For the physicist, it is a step from a state that can be realized in few ways to one that can be realized in vastly more. The picture to keep in mind is a new pack of cards being shuffled: no rule forbids the original order from returning, but nobody waits for it.

## Lost work

Let a system go from state $A$ to state $B$ while exchanging heat with surroundings at the constant absolute temperature $T_0$. Call $Q_0$ the heat it takes from them, $W$ the work it does, $\Delta U$ and $\Delta S$ the changes of its internal energy and entropy. The first law and the total entropy change, called the **entropy generated**, read

$$
W = Q_0 - \Delta U, \qquad S_\text{gen} = \Delta S - \frac{Q_0}{T_0} \ge 0 .
$$

The second is the [principle of increase of entropy](principle-of-increase-of-entropy.md): the surroundings lose $Q_0/T_0$. Solve it for the heat, $Q_0 = T_0\,\Delta S - T_0S_\text{gen}$, and substitute:

$$
W = \left(T_0\,\Delta S - \Delta U\right) - T_0S_\text{gen} .
$$

The bracket depends only on the end states. It is the work of a reversible process, for which $S_\text{gen} = 0$. Every real process between the same states delivers less, by the amount

$$
W_\text{lost} = T_0\,S_\text{gen} .
$$

This is the **Gouy–Stodola theorem**. With $S_\text{gen}$ in $\mathrm{J/K}$ and $T_0$ in kelvins, $W_\text{lost}$ is in joules. If the system also receives fixed amounts of heat from other bodies, their terms join the bracket and the result is unchanged.

## Worked example: a heat leak

A hot body at $400\unit{K}$ gives up $1000\unit{J}$, and the surroundings are at $300\unit{K}$.

- **Direct leak.** $S_\text{gen} = 1000/300 - 1000/400 = 0.833\unit{J/K}$, so $W_\text{lost} = 300\times0.833 = 250\unit{J}$.
- **Reversible engine.** The [Carnot](carnot-theorem.md) efficiency is $1 - 300/400 = 0.25$, so $250\unit{J}$ of work comes out and nothing is lost. This confirms the first line.
- **A real engine delivering $150\unit{J}$.** The surroundings receive $850\unit{J}$, and $S_\text{gen} = 850/300 - 1000/400 = 0.333\unit{J/K}$. The loss is $100\unit{J}$, exactly what separates $150$ from $250$.

![Three ways for 1000 J to leave a body at 400 K with surroundings at 300 K: a direct leak, a reversible engine giving 250 J of work, and a real engine giving 150 J. In each case the work lost is 300 K times the entropy generated.](../../../figures/thermodynamics/second-law/lost-work-heat-leak.svg)

In all three cases the energy balance closes. What was lost is not energy but its *quality*, the possibility of turning it into work. Once the $1000\unit{J}$ sit in the surroundings, no engine can use them without a colder body. [Availability and maximum work](../thermodynamic-potentials/availability-and-maximum-work.md) develops this point of view.

**Limiting case.** If the body is at $300\unit{K}$ too, the leak generates no entropy, and there was no work to be had in the first place.

## Counting arrangements

Why does the total entropy grow? Boltzmann's answer is in the formula

$$
S = k_\text{B}\ln\Omega, \qquad k_\text{B} = 1.381\times10^{-23}\unit{J/K},
$$

where $\Omega$ is the number of **microstates**, the detailed arrangements of all the molecules, that look the same on the large scale.

Consider only which half of a box each of $N$ molecules is in. There are $2^N$ arrangements, equally likely when the gas has settled. Exactly one has every molecule on the left. The number with $n$ on the left is the binomial coefficient $N!/[n!\,(N - n)!]$. For $N = 100$:

- all on the left: probability $2^{-100} = 8\times10^{-31}$;
- exactly $50$ on each side: $1.0\times10^{29}$ arrangements, probability $0.080$;
- between $40$ and $60$ on the left: probability $0.96$.

![Number of ways to place $N = 100$ molecules with $n$ in the left half: almost all microstates are close to an even split.](../../../figures/thermodynamics/second-law/microstates-binomial.svg)

For a mole of gas, $N = 6\times10^{23}$, and the peak in the figure becomes so narrow that a visible imbalance never occurs. The gas spreads out not because something drives it, but because almost every arrangement is a spread-out one.

**Check.** Doubling the volume available to each molecule multiplies $\Omega$ by $2^N$, so $\Delta S = Nk_\text{B}\ln2 = nR\ln2$ for $n$ moles. This is the thermodynamic result for a [free expansion](../first-law/free-expansion.md), obtained by counting.

## The arrow of time

There is a puzzle here, raised by Loschmidt against Boltzmann. Newton's laws work equally well backwards. Film two molecules colliding, run the film in reverse, and you see another possible collision. If every single motion can be reversed, how can the whole have a direction?

The answer has two parts.

- **Statistics.** Reversing every velocity in the spread-out gas would indeed bring it back to one side. But such states are a fantastically small fraction of all those that look the same. A typical state does not return.
- **The starting point.** Counting alone works in both directions of time: from a middling state, entropy is likely to be higher later, but by the same argument also earlier. To explain why it was *lower* yesterday we must add that the world began in a state of very low entropy.

The second part leads to cosmology. The early universe was hot and very uniform. For a gas in a box, uniform means high entropy; but when gravity dominates, matter gains entropy by clumping into stars and galaxies, so uniformity was a state of low entropy. Why the universe started that way is an open question.

## Small systems

The second law is a statement of overwhelming probability, and in small systems the exceptions can be seen. The probability of a spontaneous fluctuation that lowers the entropy by $|\Delta S|$ is roughly

$$
P \sim e^{-|\Delta S|/k_\text{B}} .
$$

For the $100$ molecules, gathering on the left lowers $S$ by $100\,k_\text{B}\ln2$, and the formula returns $2^{-100}$, as it should. For ten molecules the figure is $1/1024$: wait a little and it happens. For a decrease of only $10^{-9}\unit{J/K}$, tiny on a laboratory scale, the exponent is $-7\times10^{13}$. *Fluctuation theorems* make this precise away from equilibrium, and have been tested on microscopic beads and single molecules.

Information enters here too. Maxwell imagined a demon that sorts fast molecules from slow ones with no work, apparently lowering the entropy. But it must record what it sees, and eventually clear its memory. Landauer argued in 1961 that erasing one bit releases at least $k_\text{B}T\ln2$ of heat, $2.9\times10^{-21}\unit{J}$ at $300\unit{K}$, which is enough to save the second law.

## Common mistakes

- **"Lost work is lost energy."** Energy is conserved; its usefulness is not.
- **Using the temperature of the system in $T_0S_\text{gen}$.** It is that of the surroundings where the waste heat finally goes.
- **"Entropy is disorder."** A rough image at best. Oil and water separate by themselves, and the total entropy rises. Count arrangements instead.
- **"Irreversible means impossible to undo."** A gas can be compressed again; what cannot be done is to restore the system *and* the surroundings.
- **"Life violates the second law."** A living thing is not isolated: it keeps its order by releasing more entropy as heat and waste.

## Connections

This page builds on the [principle of increase of entropy](principle-of-increase-of-entropy.md). [Entropy change in irreversible processes](entropy-change-in-irreversible-processes.md) shows how to compute $S_\text{gen}$ case by case, and [entropy production](../irreversible-thermodynamics/entropy-production.md) treats it as a rate. The counting of microstates is the starting point of statistical mechanics, set up in [phase space](../../statistical-mechanics/foundations/phase-space-statistics.md).
