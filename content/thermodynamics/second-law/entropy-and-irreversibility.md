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
aliases: [entropia e irreversibilità]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Entropy measures how much of a system's energy is no longer available to do work, and its increase gives physical processes a direction in time.

## Lost work

When an irreversible process generates entropy $\Delta S_\text{gen}$ in an environment at temperature $T_0$, the work that could have been obtained, but was not, is

$$
W_\text{lost} = T_0\,\Delta S_\text{gen}
$$

(the Gouy–Stodola theorem). **Example.** Letting $1\unit{kJ}$ of heat leak from $400\unit{K}$ to $300\unit{K}$ generates $0.83\unit{J/K}$; with the environment at $300\unit{K}$, $250\unit{J}$ of work that a Carnot engine could have extracted is lost forever. Energy is conserved, but its quality is degraded.

## Microscopic interpretation

Boltzmann related entropy to the number $\Omega$ of microstates (arrangements of positions and velocities of all molecules) that realize a given macrostate: $S = k_\text{B}\ln\Omega$.

Consider $N$ molecules of a gas that can be in either half of a box. The number of microstates with all molecules in the left half is $1$; with them evenly spread it is about $2^N$. For $N = 100$ the probability of finding all in one half is $2^{-100} \approx 10^{-30}$; for $N \sim 10^{23}$ it is unimaginably smaller. The gas spreads out not because a law forbids the reverse, but because the spread-out macrostates are overwhelmingly more numerous.

![Number of ways to place $N = 100$ molecules with $n$ in the left half: almost all microstates are close to an even split.](../../../figures/thermodynamics/second-law/microstates-binomial.svg)

## The arrow of time

Newton's laws are symmetric in time: a film of colliding molecules looks equally valid when run backwards. Yet macroscopic processes go one way: eggs break, perfume spreads, heat flows from hot to cold. The second law supplies the arrow of time.

Two ingredients explain it:

- **statistics**: the typical evolution from a special, low-entropy macrostate is towards more probable ones;
- **initial conditions**: the universe started in a state of very low entropy (the early universe was extraordinarily uniform), and we live during its long approach to equilibrium.

Fluctuations that lower the entropy of small systems do occur and are observed in microscopic systems (fluctuation theorems), but their probability falls exponentially with the size of the decrease.

## Information

Shannon's measure of missing information has the same form as Boltzmann's entropy. Landauer showed (1961) that erasing one bit of information in a computer must dissipate at least $k_\text{B}T\ln2$ of heat, linking thermodynamics and information: this also resolves the paradox of Maxwell's demon, a hypothetical being that would sort fast and slow molecules without work.
