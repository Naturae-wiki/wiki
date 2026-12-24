---
id: thermodynamics/second-law/clausius-inequality
title: "Clausius inequality"
summary: "The cyclic integral of delta Q / T is non-positive, with equality for reversible cycles."
prerequisites: [thermodynamics/second-law/carnot-theorem]
tags: [thermodynamics, second-law, entropy]
references:
  - title: "Clausius theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Clausius_theorem"
    license: "CC-BY-SA-4.0"
    note: "Temperature in the integral is that of the reservoirs, sign convention, publication in 1862."
aliases: [disuguaglianza di Clausius]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An engine that runs between two bodies is easy to keep accounts for: so much heat in at the hot temperature, so much out at the cold one. Real machines are messier. Steam is heated by gases that cool as they flow past, and gives up heat in several places at several temperatures. The **Clausius inequality** is the form of the second law that copes with all of this. Its recipe is short: each time the system takes in a little heat, divide that heat by the temperature of the body supplying it; add up around the whole cycle, counting heat given out as negative. The total is never positive. The picture to keep in mind is a ledger in which heat is not worth its face value: a joule supplied by a cold body weighs more than a joule supplied by a hot one, and no cycle can close with a surplus.

## The statement

Let a system go through a cycle, exchanging heat with one or more reservoirs. Call $\delta Q$ a small heat absorbed **by the system**, in joules, negative when the system gives heat out, and $T$ the absolute temperature, in kelvins, **of the reservoir** that supplies or receives it. Then

$$
\oint\frac{\delta Q}{T} \le 0 .
$$

The circle on the integral sign means a sum over one complete cycle. The quantity is measured in joules per kelvin. Equality holds if and only if the cycle is reversible, exchanges with the reservoirs included. For a finite number of reservoirs the integral is an ordinary sum, $\sum_i Q_i/T_i \le 0$.

Rudolf Clausius published the theorem in 1862.

## Two reservoirs

Start with an engine that absorbs $Q_h$ at $T_h$ and rejects $Q_c$ at $T_c$, both taken as positive amounts. [Carnot's theorem](carnot-theorem.md) says that its efficiency cannot exceed that of a reversible engine:

$$
1 - \frac{Q_c}{Q_h} \le 1 - \frac{T_c}{T_h} \quad\Rightarrow\quad \frac{Q_c}{Q_h} \ge \frac{T_c}{T_h} \quad\Rightarrow\quad \frac{Q_h}{T_h} - \frac{Q_c}{T_c} \le 0 .
$$

With signs, the system absorbs $Q_1 = Q_h$ and $Q_2 = -Q_c$, so this is exactly $Q_1/T_h + Q_2/T_c \le 0$.

For example, between $600\unit{K}$ and $300\unit{K}$ a reversible engine that takes in $1000\unit{J}$ rejects $500\unit{J}$, and the sum is $1000/600 - 500/300 = 0$. A worse engine rejecting $600\unit{J}$ has $1.667 - 2.000 = -0.333\unit{J/K}$. An engine rejecting only $400\unit{J}$ would have a positive sum, $+0.333\unit{J/K}$, and cannot exist.

## General proof

Now let a system X exchange heats $Q_1, Q_2, \dots$ with any number of reservoirs at $T_1, T_2, \dots$ during a cycle. The trick is to refill every reservoir from a single one, and then use the fact that a single reservoir cannot be a source of work.

1. Add one auxiliary reservoir at a temperature $T_0$ of our choice.
2. For each $i$, place a reversible engine between $T_0$ and $T_i$, scaled so that it delivers to reservoir $i$ exactly the heat $Q_i$ that X takes from it. If $Q_i$ is negative, the engine runs the other way and removes heat.
3. For a reversible engine, heats are proportional to absolute temperatures. So engine $i$ draws from the auxiliary reservoir the heat $Q_{0,i} = T_0\,Q_i/T_i$.
4. After one cycle, X, all the engines and all the reservoirs $T_i$ are back in their initial states. The only heat left in the accounts is the total drawn from $T_0$,

$$
Q_0 = T_0\sum_i\frac{Q_i}{T_i} .
$$

5. The first law, applied to everything except the auxiliary reservoir, says that the net work done equals $Q_0$. If $Q_0$ were positive, the arrangement would turn heat from a single reservoir entirely into work, in a cycle, which the [Kelvin–Planck statement](kelvin-planck-statement.md) forbids. Hence $Q_0 \le 0$, and since $T_0 > 0$,

$$
\sum_i\frac{Q_i}{T_i} \le 0 .
$$

Letting the heats become small and the reservoirs numerous turns the sum into the integral.

![Proof of the Clausius inequality with numbers. A system X absorbs 600 J at 600 K and 200 J at 400 K, rejects 500 J at 300 K and does 300 J of work. Three reversible engines, marked C, restore the three reservoirs using an auxiliary one at 1200 K. That reservoir ends up receiving 200 J, all of it from work.](../../../figures/thermodynamics/second-law/clausius-inequality-proof.svg)

**When does equality hold?** If the cycle of X is reversible, run it backwards: every $Q_i$ changes sign, and the inequality applies again, so the sum is both $\le 0$ and $\ge 0$. It is zero. Conversely, if the sum is zero, then $Q_0 = 0$ and the net work is zero too: the engines have put back everything that X changed, so what X did can be undone, which is the meaning of reversible.

## Worked example: three reservoirs

Take the system in the figure. It absorbs $600\unit{J}$ at $600\unit{K}$ and $200\unit{J}$ at $400\unit{K}$, and rejects $500\unit{J}$ at $300\unit{K}$. The first law gives $W = 600 + 200 - 500 = 300\unit{J}$. Is this allowed?

$$
\sum_i\frac{Q_i}{T_i} = \frac{600}{600} + \frac{200}{400} - \frac{500}{300} = 1 + 0.5 - 1.667 = -0.167\unit{J/K} .
$$

It is negative, so the cycle is possible but irreversible. With $T_0 = 1200\unit{K}$ the auxiliary reservoir gives $1200 \times (-0.167) = -200\unit{J}$: it *receives* $200\unit{J}$, as the figure shows.

What is the best cycle with the same two heat inputs? The sum must be zero, so the heat rejected is $300 \times 1.5 = 450\unit{J}$ and the work $350\unit{J}$. The actual cycle loses $50\unit{J}$, which is $300\unit{K} \times 0.167\unit{J/K}$: the coldest temperature times the deficit. The amount by which the sum falls below zero is a direct measure of the waste.

## Which temperature?

In a violent process the system may have no single temperature at all, while the reservoirs always do. That is why $T$ belongs to the reservoir. The choice matters. Suppose the working gas follows a perfect Carnot cycle between $500\unit{K}$ and $350\unit{K}$, but is heated by a source at $600\unit{K}$ and cooled by a sink at $300\unit{K}$. It takes in $1000\unit{J}$ and rejects $700\unit{J}$.

- With the reservoir temperatures: $1000/600 - 700/300 = -0.667\unit{J/K}$.
- With the gas temperatures: $1000/500 - 700/350 = 0$.

The gas itself does nothing irreversible; the waste lies in the heat crossing the gaps of temperature. In a fully reversible cycle there are no gaps, the two temperatures coincide, and either may be used.

## From the inequality to entropy

For reversible cycles $\oint\delta Q_\text{rev}/T = 0$. A quantity whose sum vanishes around *every* closed path is the change of a function of state, just as height returns to its value after any round trip. That function is the [entropy](entropy.md), defined by $\dd S = \delta Q_\text{rev}/T$.

For an irreversible process from a state $A$ to a state $B$, close the cycle with a reversible return, which contributes $S_A - S_B$. The inequality then gives

$$
\int_A^B\frac{\delta Q}{T} \le S_B - S_A .
$$

With no heat exchanged, the left side is zero and entropy cannot decrease: the [principle of increase of entropy](principle-of-increase-of-entropy.md).

**Checks.** With a single reservoir, the inequality reads $Q/T \le 0$, so $Q \le 0$ and the net work $W = Q$ is not positive: the Kelvin–Planck statement comes back. With no heat exchange at all, both sides are zero and nothing is forbidden that the first law allows.

## Common mistakes

- **Applying it to an open path.** The sum need not be negative for a process that does not return to its initial state. A gas that expands isothermally has a positive $\int\delta Q/T$.
- **Losing the sign.** $\delta Q$ is counted from the point of view of the system: positive in, negative out.
- **Using the system's temperature** in an irreversible exchange.
- **Reading the negative sum as a loss of entropy by the system.** After a cycle the system's entropy is unchanged. It is the reservoirs that have gained: their total change is minus the sum.

## Connections

This page builds on [Carnot's theorem](carnot-theorem.md). It is the bridge from statements about machines to a property of matter, [entropy](entropy.md), and it gives the limits on performance of [refrigerators and heat pumps](refrigerators-and-heat-pumps.md) in a line.
