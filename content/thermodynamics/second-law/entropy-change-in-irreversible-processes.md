---
id: thermodynamics/second-law/entropy-change-in-irreversible-processes
title: "Entropy change in irreversible processes"
summary: "Computing Delta S for free expansion, heat conduction and mixing by a reversible path."
prerequisites: [thermodynamics/second-law/principle-of-increase-of-entropy, thermodynamics/second-law/entropy-of-an-ideal-gas]
tags: [thermodynamics, entropy, irreversibility]
aliases: [variazione di entropia nei processi irreversibili]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In an irreversible process $\int\delta Q/T$ does not give the entropy change. Because entropy is a state function, the change is computed along a **reversible** path connecting the same initial and final states, however different that path is from the real process.

## Free expansion

$n$ moles of ideal gas expand freely from $V_1$ to $V_2$: $Q = 0$, $W = 0$, $\Delta T = 0$. Replace it with a reversible isothermal expansion between the same states:

$$
\Delta S = nR\ln\frac{V_2}{V_1} > 0
$$

even though no heat was exchanged in the real process. The surroundings are untouched, so this is also the entropy change of the universe.

## Heat conduction between two bodies

Heat $Q$ flows from a large body at $T_h$ to one at $T_c$ through a conducting bar (in steady state the bar's entropy is constant). Treat each body as a reservoir changing reversibly:

$$
\Delta S = -\frac{Q}{T_h} + \frac{Q}{T_c} = Q\,\frac{T_h - T_c}{T_hT_c} > 0
$$

**Example.** $1000\unit{J}$ flows from $400\unit{K}$ to $300\unit{K}$: $\Delta S = 1000\cdot100/120000 \approx 0.83\unit{J/K}$.

## Two finite bodies coming to equilibrium

Bodies with heat capacities $C_1$, $C_2$ at $T_1$, $T_2$ reach the common temperature $T_f = (C_1T_1 + C_2T_2)/(C_1 + C_2)$. Heating or cooling each one reversibly:

$$
\Delta S = C_1\ln\frac{T_f}{T_1} + C_2\ln\frac{T_f}{T_2} > 0
$$

positive whenever $T_1 \neq T_2$, by the concavity of the logarithm.

## Mixing of ideal gases

Two different ideal gases, $n_A$ and $n_B$ moles, initially in separate parts of a container at the same $T$ and $p$, mix when the partition is removed. Each gas expands into the whole volume:

$$
\Delta S = -R\left(n_A\ln x_A + n_B\ln x_B\right) > 0
$$

with $x_i$ the mole fractions ([entropy of mixing](../open-and-chemical-systems/entropy-of-mixing.md)). If the two gases are identical there is no change: this is the Gibbs paradox, resolved by the indistinguishability of identical particles.

## Friction

A body sliding with friction on a surface at temperature $T$ dissipates work $W_f$ into heat. The same final state could be reached by reversibly giving heat $W_f$ to the surface, so $\Delta S = W_f/T$.

## The common pattern

In each case the entropy generated is (energy degraded)/(temperature). The [lost work](entropy-and-irreversibility.md), the work that could have been obtained with a reversible process, is $T_0\,\Delta S_\text{universe}$, where $T_0$ is the temperature of the environment.
