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
The entropy of an isolated system never decreases. It stays constant in reversible processes and increases in irreversible ones:

$$
\Delta S_\text{isolated} \ge 0
$$

This is the most general statement of the second law of thermodynamics.

## Proof

Consider any process taking a system from state $A$ to state $B$, and close the cycle by a reversible process back from $B$ to $A$. The [Clausius inequality](clausius-inequality.md) gives

$$
\int_A^B\frac{\delta Q}{T} + \int_B^A\frac{\delta Q_\text{rev}}{T} \le 0 \quad\Rightarrow\quad S_B - S_A \ge \int_A^B\frac{\delta Q}{T}
$$

with equality only if the process $A \to B$ is reversible. For an isolated system $\delta Q = 0$, hence $S_B \ge S_A$.

## Universe = system + surroundings

Any system together with its surroundings forms an isolated whole, so

$$
\Delta S_\text{system} + \Delta S_\text{surroundings} \ge 0
$$

The entropy of a system **can** decrease (water freezing in a freezer, a living cell building proteins), but only if the entropy of the surroundings increases by at least as much (the freezer releases heat to the kitchen).

## Equilibrium as maximum entropy

An isolated system evolves until its entropy is as large as the constraints allow. Equilibrium conditions follow from maximizing $S$: for two bodies exchanging energy, maximizing $S_1 + S_2$ at fixed total energy gives equal temperatures; exchanging volume gives equal pressures; exchanging particles gives equal chemical potentials.

**Example.** $1.0\unit{kg}$ of water at $80^\circ\mathrm{C}$ is mixed with $1.0\unit{kg}$ at $20^\circ\mathrm{C}$; the result is $2.0\unit{kg}$ at $50^\circ\mathrm{C}$. $\Delta S = 4186\left[\ln\frac{323}{353} + \ln\frac{323}{293}\right] \approx 4186\,(-0.0888 + 0.0975) \approx +36\unit{J/K} > 0$.

## Equivalence with the other statements

A process transferring heat from cold to hot with no other effect, or converting heat from one reservoir entirely into work, would decrease total entropy. So the principle contains the [Clausius](clausius-statement.md) and [Kelvin–Planck](kelvin-planck-statement.md) statements.
