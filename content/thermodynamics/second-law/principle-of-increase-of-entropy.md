---
id: thermodynamics/second-law/principle-of-increase-of-entropy
title: "Principle of increase of entropy"
summary: "The entropy of an isolated system never decreases."
prerequisites: [thermodynamics/second-law/clausius-inequality, thermodynamics/second-law/entropy]
tags: [thermodynamics, entropy, second-law]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Summary of the laws of thermodynamics\"."
aliases: ["principio di aumento dell'entropia", "legge di accrescimento dell'entropia"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Mix a jug of hot water with a jug of cold water and you get warm water. Wait as long as you like, and the warm water never separates again into hot and cold. Energy is conserved either way, so the first law does not care. Something else must keep the record of which state comes later. That something is entropy: in a system left to itself **the total entropy can grow or stay the same, but never fall**. The picture to keep in mind is a ratchet, a wheel that clicks forward and cannot turn back. Every real process turns it by some amount. An ideal, reversible process leaves it where it is.

## The statement

Let $S$ be the [entropy](entropy.md) of a system, in joules per kelvin. If the system is **isolated**, exchanging neither heat nor work nor matter with anything else, then between any two equilibrium states, the later one minus the earlier one,

$$
\Delta S_\text{isolated} \ge 0 .
$$

Equality holds when the process is reversible, and the strict sign when it is irreversible.

The same is true under a weaker condition. Work carries no entropy, so it is enough that a closed system be **thermally insulated**. A gas in an insulated cylinder may be compressed by a piston, slowly or violently, and its entropy still cannot decrease.

## Proof

Take a process that leads a system from an equilibrium state $A$ to an equilibrium state $B$. It may be as violent as you like in between. Close the cycle by returning from $B$ to $A$ along some *reversible* path. The [Clausius inequality](clausius-inequality.md) applies to the whole cycle:

$$
\int_A^B\frac{\delta Q}{T} + \int_B^A\frac{\delta Q_\text{rev}}{T} \le 0 .
$$

Here $\delta Q$ is the heat absorbed by the system and $T$ the absolute temperature of the body that supplies it. By the definition of entropy the second integral is $S_A - S_B$. Move it to the other side:

$$
S_B - S_A \ge \int_A^B\frac{\delta Q}{T} .
$$

If no heat is exchanged, $\delta Q = 0$ at every step, the right side vanishes, and $S_B \ge S_A$. Equality in the Clausius inequality belongs to reversible cycles only, so $S_B = S_A$ requires the process $A \to B$ to be reversible.

Note what the proof does *not* need: the return path does not have to be thermally insulated, and in an irreversible case it cannot be. The system must then give out heat on the way back to shed the entropy it gained.

## System and surroundings

Most systems are not isolated. The remedy is to include everything they exchange heat with. The system together with its surroundings is isolated, so

$$
\Delta S_\text{system} + \Delta S_\text{surroundings} \ge 0 .
$$

One of the two terms may be negative, as long as the other makes up for it.

**Example: making ice.** A freezer turns $1.0\unit{kg}$ of water at $273\unit{K}$ into ice, removing $334\unit{kJ}$. The water loses entropy, $\Delta S = -334\,000/273.15 = -1223\unit{J/K}$. Suppose the freezer uses $134\unit{kJ}$ of electrical work. It releases $334 + 134 = 468\unit{kJ}$ into a kitchen at $295\unit{K}$, whose entropy rises by $468\,000/295 = 1586\unit{J/K}$. The freezer itself works in cycles and ends unchanged. The total is $+364\unit{J/K}$: allowed.

The principle also gives the least work. With total change zero, the kitchen must receive at least $1223 \times 295 = 360.7\unit{kJ}$, of which $334\unit{kJ}$ come from the water. The rest, $26.7\unit{kJ}$, must be supplied as work. The order found in ice, or in a growing plant, is always paid for in this way by a larger increase elsewhere.

## Equilibrium as maximum entropy

If entropy can only grow, an isolated system changes until its entropy is as large as its constraints allow. After that nothing more can happen: that state is **equilibrium**.

Take two bodies that can exchange heat with each other but with nothing else, at temperatures $T_1$ and $T_2$. If body 1 gains a small energy $\dd U_1$ as heat, body 2 gains $\dd U_2 = -\dd U_1$. The total entropy changes by

$$
\dd S = \frac{\dd U_1}{T_1} + \frac{\dd U_2}{T_2} = \left(\frac{1}{T_1} - \frac{1}{T_2}\right)\dd U_1 \ge 0 .
$$

If $T_1 > T_2$ the bracket is negative, so $\dd U_1$ must be negative: heat leaves the hotter body. The change stops when the bracket is zero, $T_1 = T_2$. The direction of heat flow and the condition for thermal equilibrium both come out of one line. In the same way, bodies free to exchange volume end with equal pressures, and bodies free to exchange particles with equal [chemical potentials](../open-and-chemical-systems/chemical-potential.md).

## Worked example: hot and cold water

Bring $1.0\unit{kg}$ of water at $80^\circ\mathrm{C}$ into contact with $1.0\unit{kg}$ at $20^\circ\mathrm{C}$, in an insulated vessel. Equal masses meet halfway, at $50^\circ\mathrm{C}$. With the specific heat $c = 4186\unit{J/(kg\,K)}$, heating or cooling a mass $m$ from $T_i$ to $T_f$ changes its entropy by $mc\ln(T_f/T_i)$:

- hot water: $4186\ln(323.15/353.15) = -371.6\unit{J/K}$;
- cold water: $4186\ln(323.15/293.15) = +407.9\unit{J/K}$;
- total: $+36.2\unit{J/K}$.

The same $126\unit{kJ}$ of heat leaves one and enters the other, but it counts for more in the colder body.

![Left: total entropy change of two 1 kg bodies of water, starting at 80 °C and 20 °C, against the temperature of the first body, with the total energy fixed. The curve peaks at 50 °C, where the temperatures are equal. Right: at the peak the hot body has lost 371.6 J/K and the cold one gained 407.9 J/K.](../../../figures/thermodynamics/second-law/entropy-maximum-two-bodies.svg)

The left side of the figure shows all the ways of sharing the same energy. The system climbs from the start to the top and stays there. To go down the other side, the first body would have to become colder than the second by itself.

**Check.** At the top the slope is zero because $1/T_1 = 1/T_2$, and the curve returns to zero when the two bodies have exchanged temperatures, which is only a change of labels.

**A chance missed.** Instead of mixing the water, we could have run a reversible engine between the two masses until their temperatures were equal. Then $\Delta S = 0$ demands $T_f^2 = T_1T_2$, so $T_f = \sqrt{353.15\times293.15} = 321.8\unit{K}$, or $48.6^\circ\mathrm{C}$. The water ends cooler than $50^\circ\mathrm{C}$, and the missing energy, $11.7\unit{kJ}$, has become work. Mixing throws that chance away for good.

## One law for all the statements

The principle contains the older forms of the second law. If heat $Q$ passed from a cold body to a hot one with no other effect, the total change would be $Q/T_h - Q/T_c < 0$, against the principle: this is the [Clausius statement](clausius-statement.md). If heat $Q$ from one reservoir at $T$ became work entirely, the change would be $-Q/T < 0$: this is the [Kelvin–Planck statement](kelvin-planck-statement.md). It is more useful than either, because it applies also where there is no engine in sight: to chemical reactions, to melting, to the mixing of gases.

## Common mistakes and limits

- **"Entropy always increases."** Only the total does. A single body that is not insulated may lose entropy freely.
- **Forgetting the surroundings.** A negative $\Delta S$ for the system alone proves nothing.
- **"An allowed process will happen."** The principle says what cannot occur. Wood in air could raise the entropy by burning, yet it sits quietly for years: the principle says nothing about speed.
- **Expecting certainty at small scales.** For a handful of molecules, brief decreases do occur. For ordinary amounts of matter they are so improbable that they are never seen, as explained in [entropy and irreversibility](entropy-and-irreversibility.md).

## Connections

This page builds on the [Clausius inequality](clausius-inequality.md) and on [entropy](entropy.md). [Entropy change in irreversible processes](entropy-change-in-irreversible-processes.md) computes more cases, [entropy production](../irreversible-thermodynamics/entropy-production.md) follows the increase in time and space, and at fixed temperature the principle turns into the rule that the [Helmholtz](../thermodynamic-potentials/helmholtz-free-energy.md) or [Gibbs](../thermodynamic-potentials/gibbs-free-energy.md) free energy is a minimum.
