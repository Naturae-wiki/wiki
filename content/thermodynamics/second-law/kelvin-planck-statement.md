---
id: thermodynamics/second-law/kelvin-planck-statement
title: "Kelvin-Planck statement"
summary: "No cyclic process can convert heat from one reservoir entirely into work."
prerequisites: [thermodynamics/second-law/heat-engines]
tags: [thermodynamics, second-law]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Heat engines\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.3 \"Second Law of Thermodynamics: Entropy\"."
  - title: "Second law of thermodynamics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Second_law_of_thermodynamics"
    license: "CC-BY-SA-4.0"
    note: "Wording of the Kelvin–Planck statement (one reservoir, a cycle) and perpetual motion of the second kind."
aliases: [enunciato di Kelvin-Planck, second law of thermodynamics, secondo principio della termodinamica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The sea holds an enormous store of energy. Cooling all of it by a single degree would release roughly $5\times10^{24}\unit{J}$, thousands of years of humanity's present energy use. Why does no ship simply draw heat from the water, turn it into work and sail for free? Energy conservation does not forbid it. The **Kelvin–Planck statement** of the second law of thermodynamics does: heat taken from one body at one temperature cannot be turned into work by a machine that runs in cycles. To get work out of heat you need a difference of temperature, just as a water mill needs a difference of height and not merely a lot of water.

## The statement

> It is impossible to construct a device that, operating in a cycle, produces no effect other than the absorption of heat from a single reservoir and the performance of an equal amount of work.

Each phrase matters.

- **In a cycle**: the device returns to its initial state, so it cannot pay for the work out of its own reserves.
- **No other effect**: nothing else in the world has changed, apart from the heat extracted and the work delivered.
- **A single reservoir**: a body at one uniform temperature $T$, in kelvins, large enough for $T$ to stay constant.

In terms of the [heat engine](heat-engines.md), let $Q_h$ be the heat taken from the hot side, $Q_c$ the heat rejected and $W$ the net work, all in joules per cycle. The efficiency is $\eta = W/Q_h = 1 - Q_c/Q_h$, and the statement says that $Q_c$ cannot be zero: **no cyclic engine has $\eta = 1$**. A machine that violated it would be a *perpetual motion machine of the second kind*. One of the first kind would create energy; one of the second kind conserves energy but breaks the second law.

## What it forbids and what it allows

![Left: a cyclic engine that turns 20 MW of heat from the sea entirely into work, which is impossible. Centre: an engine between surface water at 298 K and deep water at 278 K, which needs at least 298 MW of heat to deliver 20 MW. Right: a single isothermal expansion, which does convert all its heat into work but leaves the gas in a new state.](../../../figures/thermodynamics/second-law/kelvin-planck-allowed-forbidden.svg)

The left panel of the figure is forbidden. The other two are not:

- **Two reservoirs.** An engine between a warm and a cold body may convert part of the heat, as long as it rejects the rest.
- **A single expansion.** An ideal gas expanding at constant temperature turns all the heat it absorbs into work, because its internal energy does not change ([isothermal process](../first-law/isothermal-process.md)). But the gas ends in a different state, with a larger volume, so this is not a cycle.

Nor does the statement restrict the opposite conversion. Friction turns work entirely into heat all the time, in cycles, with a single reservoir. This is the asymmetry that the second law adds to the first: work and heat are both energy, but only one of the two conversions can be complete and repeatable.

## A formula from the statement

The words can be turned into an inequality. Consider any system that goes through a cycle and exchanges heat with **one** reservoir only. Let $Q$ be the net heat it absorbs and $W$ the net work it does.

1. The system returns to its initial state, so $\Delta U = 0$ and the first law gives $W = Q$.
2. If $W$ were positive, the only effect would be heat from a single reservoir turned into an equal amount of work. That is forbidden, so $W \le 0$.
3. If the cycle is **reversible**, it can also be run backwards, exchanging $-Q$ and $-W$. Step 2 applies to the reversed cycle too, so $-W \le 0$. Both conditions together give $W = 0$.

Therefore

$$
W_\text{cycle} \le 0 \quad \text{(one reservoir)}, \qquad W_\text{cycle} = 0 \quad \text{if reversible.}
$$

This has a useful consequence. Take a system from state $A$ to state $B$ while in contact with a single reservoir, by any process, doing work $W_{AB}$; then bring it back along a reversible path that uses the same reservoir, on which it does work $-W_\text{rev}$, where $W_\text{rev}$ is the work of that path traversed from $A$ to $B$. The whole is a one-reservoir cycle, so $W_{AB} - W_\text{rev} \le 0$, or

$$
W_{AB} \le W_\text{rev} .
$$

The reversible path gives the **most work** that can be had between two states with one reservoir. For one mole of ideal gas doubling its volume at $300\unit{K}$, that maximum is $RT\ln2 = 8.314\times300\times0.6931 = 1729\unit{J}$. A sudden expansion into a vacuum between the same states does no work at all. The [Helmholtz free energy](../thermodynamic-potentials/helmholtz-free-energy.md) grows out of this inequality.

## Worked example: power from the sea

A ship needs $20\unit{MW}$. Drawing just $20\unit{MW}$ of heat from water at $298\unit{K}$ is ruled out. In the tropics, however, deep water is colder, say $278\unit{K}$, and an engine can work between the two. Borrowing the maximum efficiency from the page on the [Carnot cycle](carnot-cycle.md),

$$
\eta_\text{max} = 1 - \frac{278}{298} = 0.067 .
$$

At best the engine must absorb $\dot Q_h = 20/0.0671 = 298\unit{MW}$ from the warm water and reject $\dot Q_c = 298 - 20 = 278\unit{MW}$ to the cold water. The work is there, but fifteen times as much heat has to be handled. Such plants exist on a small scale, under the name *ocean thermal energy conversion*. Their low efficiency is a consequence of the second law, not of poor engineering.

**Limiting case.** As the two temperatures approach each other, $\eta_\text{max} \to 0$. With no difference left there is one reservoir, and no work, as the statement demands.

## Why believe it?

The statement is not derived from the first law or from Newton's laws. It is a generalization from experience: every attempt to build the forbidden machine has failed, and the many consequences of the statement agree with measurements.

Statistical mechanics explains why. Heat is energy spread over the disordered motion of some $10^{23}$ molecules, while work moves many molecules together. For the disordered motion of a body to gather itself into the lifting of a weight is not mechanically impossible, but its probability is so small that it is never seen for objects of everyday size ([entropy and irreversibility](entropy-and-irreversibility.md)). In systems of a few molecules, brief fluctuations of this kind do occur; they average out, and no cyclic machine can live off them.

## Common mistakes

- **"Heat can never be fully converted into work."** It can, once. What is impossible is doing so in a cycle with no other effect.
- **"A better engine will get there."** The limit concerns ideal, frictionless engines as well.
- **Forgetting a hidden change.** A device that seems to run on ambient heat alone always has another resource: a pressure difference, a chemical reaction, a daily temperature swing.
- **Confusing the two kinds of perpetual motion.** Checking the energy balance is not enough to expose the second kind.

One limit of the model: some special systems, such as nuclear spins in a magnetic field, can be prepared at *negative* absolute temperature, and for those the statement has to be reworded. For ordinary matter it holds as given.

## Connections

This page builds on [heat engines](heat-engines.md). The [Clausius statement](clausius-statement.md) looks different but is [logically equivalent](equivalence-of-the-statements-of-the-second-law.md). The proofs of [Carnot's theorem](carnot-theorem.md) and of the [Clausius inequality](clausius-inequality.md) both end by appealing to the statement given here, and lead on to [entropy](entropy.md).
