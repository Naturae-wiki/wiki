---
id: thermodynamics/thermodynamic-potentials/availability-and-maximum-work
title: "Availability and maximum work"
summary: "Exergy: the maximum useful work obtainable from a system in a given environment."
prerequisites: [thermodynamics/thermodynamic-potentials/gibbs-free-energy, thermodynamics/second-law/entropy-and-irreversibility]
tags: [thermodynamics, exergy, efficiency]
aliases: [exergia, lavoro massimo]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
How much useful work can be extracted from a system that is not in equilibrium with its environment? The answer is its **availability**, or **exergy**: a measure of energy quality that accounts for the second law.

## Setting

A system interacts with an environment at fixed temperature $T_0$ and pressure $p_0$ (the atmosphere, the sea). The system can exchange heat only with the environment, and the work it does on the environment by expanding, $p_0\,\Delta V$, is not useful.

## Availability

The maximum useful work obtainable as the system goes to equilibrium with the environment is

$$
W_\text{max} = A - A_0, \qquad A = U + p_0V - T_0S
$$

where $A_0$ is the value of $A$ in the final equilibrium ("dead") state. $A$ resembles the Gibbs free energy, but with the **environment's** $T_0$ and $p_0$ instead of the system's own.

**Proof sketch.** Total entropy cannot decrease: $\Delta S - Q/T_0 \ge 0$, where $Q$ is the heat the system receives from the environment. The first law gives $W = Q - \Delta U$; subtracting the useless $p_0\Delta V$, $W_\text{useful} = Q - \Delta U - p_0\Delta V \le T_0\Delta S - \Delta U - p_0\Delta V = -\Delta A$.

Special cases:

- at $T = T_0$, $V$ fixed: $W_\text{max} = -\Delta F$ ([Helmholtz free energy](helmholtz-free-energy.md));
- at $T = T_0$, $p = p_0$: $W_\text{max} = -\Delta G$ (non-expansion work, [Gibbs free energy](gibbs-free-energy.md)).

## Exergy of heat

Heat $Q$ available at temperature $T$ in an environment at $T_0$ has exergy

$$
Q\left(1 - \frac{T_0}{T}\right)
$$

the work a Carnot engine could extract. Heat close to ambient temperature is nearly worthless as a source of work, however large the amount: the oceans contain huge internal energy but very little exergy.

**Example.** $1\unit{MJ}$ of heat at $600\unit{K}$ with $T_0 = 300\unit{K}$ has exergy $0.5\unit{MJ}$; at $330\unit{K}$, only $0.09\unit{MJ}$.

## Exergy destruction

Every irreversibility destroys exergy at the rate $T_0\dot S_\text{gen}$ ([entropy and irreversibility](../second-law/entropy-and-irreversibility.md)). Exergy analysis of a power plant shows where the work potential is lost: typically most in the boiler (heat transfer across large temperature differences during combustion), much less in the condenser, even though the condenser rejects most of the energy.
