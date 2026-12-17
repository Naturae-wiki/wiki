---
id: thermodynamics/second-law/clausius-inequality
title: "Clausius inequality"
summary: "The cyclic integral of delta Q / T is non-positive, with equality for reversible cycles."
prerequisites: [thermodynamics/second-law/carnot-theorem]
tags: [thermodynamics, second-law, entropy]
aliases: [disuguaglianza di Clausius]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Clausius inequality** is the mathematical form of the second law from which entropy follows. For any cyclic process,

$$
\oint\frac{\delta Q}{T} \le 0
$$

where $\delta Q$ is the heat absorbed by the system from a reservoir at temperature $T$. Equality holds if and only if the cycle is reversible.

## Two reservoirs

For any engine between $T_h$ and $T_c$, [Carnot's theorem](carnot-theorem.md) gives $Q_c/Q_h \ge T_c/T_h$, with equality for reversible engines. Writing heats with signs ($Q_1 = Q_h$ absorbed, $Q_2 = -Q_c$ absorbed):

$$
\frac{Q_1}{T_h} + \frac{Q_2}{T_c} \le 0
$$

which is the inequality for two reservoirs.

## General proof

Let the system exchange heat $\delta Q_i$ with a sequence of reservoirs at temperatures $T_i$ during a cycle. For each, place a reversible Carnot engine between a common auxiliary reservoir at $T_0$ and the reservoir $T_i$, arranged to supply exactly $\delta Q_i$ to it. That engine takes $T_0\,\delta Q_i/T_i$ from the auxiliary reservoir. After one cycle of everything, the system and all reservoirs $T_i$ are back to their initial states; the only net effects are heat $T_0\sum_i\delta Q_i/T_i$ taken from the single reservoir $T_0$ and an equal net work done. The [Kelvin–Planck statement](kelvin-planck-statement.md) forbids this from being positive:

$$
T_0\sum_i\frac{\delta Q_i}{T_i} \le 0 \quad\Rightarrow\quad \oint\frac{\delta Q}{T} \le 0
$$

If the cycle is reversible, running it backwards changes the sign of every $\delta Q$, so the inequality must hold both ways: $\oint\delta Q/T = 0$.

## Consequence: entropy

For reversible processes, $\oint\delta Q_\text{rev}/T = 0$ around every cycle. So the integral of $\delta Q_\text{rev}/T$ between two states does not depend on the path, and defines a state function, the [entropy](entropy.md):

$$
\dd S = \frac{\delta Q_\text{rev}}{T}
$$

For an irreversible process between the same states, the inequality gives $\int\delta Q/T < \Delta S$, which leads to the [principle of increase of entropy](principle-of-increase-of-entropy.md).

## Which temperature

In an irreversible process the system may not even have a well-defined temperature. $T$ in the inequality is the temperature of the reservoir supplying the heat, at the boundary.
