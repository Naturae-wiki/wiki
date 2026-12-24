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
A hot stone dropped in a lake cools down in a rush, with temperature differences everywhere and no neat path to follow. How can we compute the change of a quantity defined through *reversible* heat exchange? The answer is a kind of detour. To find the difference in height between two villages you need not follow the landslide that came down between them; any footpath will do. Entropy, like height, depends only on where you are. So we forget the real process, choose a gentle reversible one with the same start and the same end, and add up $\delta Q/T$ along that.

## The method

For any two equilibrium states $A$ and $B$ of a system, the [entropy](entropy.md) difference is

$$
S_B - S_A = \int_A^B\frac{\delta Q_\text{rev}}{T},
$$

in joules per kelvin, where $\delta Q_\text{rev}$ is the heat absorbed in a reversible process and $T$ the absolute temperature. The recipe has three steps.

1. **Fix the end states** of every body involved, usually from conservation of energy.
2. **Invent a reversible path** between those states, separately for each body, and integrate.
3. **Add the results.** For the system and its surroundings together, the sum is positive if the process was irreversible.

The integral of the *actual* heat over the temperature of the body that supplied it does not give $\Delta S$. By the [Clausius inequality](clausius-inequality.md) it falls short of it.

![Left: a gas expanding freely into a vacuum, and a hot copper block dropped into a lake. Right: the reversible replacements with the same end states, a slow expansion on a bath with a piston, and the block passed along a series of baths at falling temperatures. The replacements give the entropy changes of the gas and of the block.](../../../figures/thermodynamics/second-law/real-and-replacement-paths.svg)

## Free expansion

$n$ moles of ideal gas rush from volume $V_1$ into a vacuum and fill $V_2$ ([free expansion](../first-law/free-expansion.md)). No heat, no work, and the same final temperature. The replacement, at the top right of the figure, is a slow isothermal expansion against a piston, with heat drawn from a bath at the same $T$. There $Q_\text{rev} = nRT\ln(V_2/V_1)$, with $R = 8.314\unit{J/(mol\,K)}$, so

$$
\Delta S = \frac{Q_\text{rev}}{T} = nR\ln\frac{V_2}{V_1} > 0 .
$$

One mole doubling its volume gains $5.76\unit{J/K}$. In the real process the surroundings were untouched, so this is the total. In the replacement the bath loses the same amount and the total is zero. The gas cannot tell the difference; the rest of the world can.

## Heat conduction

Heat $Q$ flows through a bar from a large body at $T_h$ to one at $T_c < T_h$. In a steady state the bar does not change, so neither does its entropy. Each body absorbs or releases heat at its own constant temperature:

$$
\Delta S = -\frac{Q}{T_h} + \frac{Q}{T_c} = Q\,\frac{T_h - T_c}{T_hT_c} > 0 .
$$

For $1000\unit{J}$ passing from $400$ to $300\unit{K}$ the total is $1000\times100/120\,000 = 0.83\unit{J/K}$. As $T_h \to T_c$ it vanishes: heat transfer across a very small temperature difference is nearly reversible. That is what makes the many baths in the figure work.

## Worked example: a hot block in a lake

A $1.0\unit{kg}$ block of copper at $400\unit{K}$, with heat capacity $C = 385\unit{J/K}$, is dropped into a lake at $290\unit{K}$.

**End states.** The lake is so large that it stays at $290\unit{K}$. The block ends there too and gives out $Q = 385\times110 = 42.35\unit{kJ}$.

**The block.** Cool it reversibly through a series of baths. At each stage it absorbs $\delta Q = C\,\dd T$, which is negative:

$$
\Delta S_\text{block} = \int_{400}^{290}\frac{C\,\dd T}{T} = 385\ln\frac{290}{400} = -123.8\unit{J/K}.
$$

**The lake.** It receives all the heat at one temperature: $\Delta S_\text{lake} = 42\,350/290 = +146.0\unit{J/K}$.

**Total.** $+22.2\unit{J/K}$. The block did lose entropy, but the lake gained more.

**Check: do it in stages.** Suppose the block first rests in a bath at $340.6\unit{K}$, the geometric mean, and only then goes into the lake. The block still loses $123.8\unit{J/K}$, but part of the heat is now received at a higher temperature, and the total drops to $10.5\unit{J/K}$. With $10$ equal-ratio steps it is $2.0$, with $100$ steps $0.20\unit{J/K}$. The more gradual the process, the closer the total comes to zero, which is the reversible limit.

## Two finite bodies

Two bodies with constant heat capacities $C_1$ and $C_2$, at $T_1$ and $T_2$, touch inside an insulating box. Conservation of energy, $C_1(T_f - T_1) + C_2(T_f - T_2) = 0$, fixes the final temperature

$$
T_f = \frac{C_1T_1 + C_2T_2}{C_1 + C_2},
$$

and heating or cooling each one reversibly gives

$$
\Delta S = C_1\ln\frac{T_f}{T_1} + C_2\ln\frac{T_f}{T_2} .
$$

To see that this is positive, let $w_i = C_i/(C_1 + C_2)$, so that $w_1 + w_2 = 1$ and $T_f = w_1T_1 + w_2T_2$. Then

$$
\Delta S = (C_1 + C_2)\left[\ln(w_1T_1 + w_2T_2) - (w_1\ln T_1 + w_2\ln T_2)\right].
$$

The logarithm is a concave function: its value at an average exceeds the average of its values, unless $T_1 = T_2$. So the bracket is positive. As $C_2 \to \infty$ we return to the block and the lake. The [principle of increase of entropy](principle-of-increase-of-entropy.md) works out the case of hot and cold water.

## Mixing and friction

**Mixing.** Two different ideal gases, $n_A$ and $n_B$ moles, sit side by side at the same $T$ and $p$. The partition is removed. Each gas expands freely into the whole volume as if the other were absent. At equal $T$ and $p$ the initial share of the volume equals the mole fraction, $V_A/V = x_A$, so

$$
\Delta S = -R\left(n_A\ln x_A + n_B\ln x_B\right) > 0 .
$$

If the gases are identical, removing the partition changes nothing, and $\Delta S = 0$. This is the *Gibbs paradox*, discussed with [entropy of mixing](../open-and-chemical-systems/entropy-of-mixing.md).

**Friction.** A $2.0\unit{kg}$ crate lowered $3.0\unit{m}$ by a rope slipping through a brake loses $mgh = 2.0\times9.81\times3.0 = 58.9\unit{J}$ of potential energy, which warms surroundings at $293\unit{K}$. Heating the surroundings reversibly by the same energy gives $\Delta S = 58.9/293 = 0.20\unit{J/K}$. The crate has only changed height, which does not affect its entropy. No heat came from a hotter body here: work was turned into internal energy.

## Common mistakes

- **"$Q = 0$, so $\Delta S = 0$."** True only for a reversible process; the free expansion is the standard counterexample.
- **Joining the states with a reversible *adiabatic* path.** Such a path keeps $S$ constant, so it can never lead from the start to the end of a free expansion.
- **Using $Q/T$ for a body whose temperature changes.** Integrate: for constant $C$ the result is $C\ln(T_f/T_i)$, with temperatures in kelvins.
- **Stopping at one body.** Only the total must be positive.
- **Computing the surroundings along the replacement path.** Their entropy change is that of the *real* process. In the replacement the surroundings are different.

**Limits.** The method needs equilibrium states at both ends. During the process itself the body may have no single temperature. When it is close to equilibrium in each small region, [entropy production](../irreversible-thermodynamics/entropy-production.md) can be followed in time.

## Connections

This page builds on the [principle of increase of entropy](principle-of-increase-of-entropy.md) and the [entropy of an ideal gas](entropy-of-an-ideal-gas.md). The total $\Delta S$ has a practical meaning: multiplied by the temperature of the surroundings it is the work that a reversible process could have delivered. For the copper block that is $290\times22.2 = 6.4\unit{kJ}$ out of $42\unit{kJ}$. The page on [entropy and irreversibility](entropy-and-irreversibility.md) proves this and asks why the total always grows.
