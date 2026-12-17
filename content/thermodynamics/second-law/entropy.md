---
id: thermodynamics/second-law/entropy
title: "Entropy"
summary: "The state function S with dS = delta Q_rev / T, defined from the Clausius equality."
prerequisites: [thermodynamics/second-law/clausius-inequality]
tags: [thermodynamics, entropy, second-law]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Entropy\" and \"Entropy as a Macroscopic Quantity\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.3 \"Second Law of Thermodynamics: Entropy\"."
aliases: [entropia]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Entropy** is the state function introduced by Clausius (1865) to express the second law quantitatively. Its changes measure the heat exchanged reversibly, divided by the temperature at which it is exchanged.

## Definition

For a reversible process,

$$
\dd S = \frac{\delta Q_\text{rev}}{T}, \qquad S_B - S_A = \int_A^B\frac{\delta Q_\text{rev}}{T}
$$

The [Clausius inequality](clausius-inequality.md) guarantees that the integral is the same along every reversible path from $A$ to $B$, so $S$ is a function of the state. Its unit is $\mathrm{J/K}$. It is extensive.

## Computing entropy changes

Because $S$ is a state function, its change in **any** process, reversible or not, can be computed along a convenient **reversible** path between the same initial and final states.

- **Heating at constant pressure** with heat capacity $C_p$: $\Delta S = \int C_p\,\dd T/T = C_p\ln(T_2/T_1)$ (constant $C_p$).
- **Phase change** at temperature $T$ with latent heat $L$: $\Delta S = mL/T$.
- **Isothermal ideal gas**: $\Delta S = nR\ln(V_2/V_1)$.
- **Reversible adiabatic** process: $\Delta S = 0$ (isentropic).

**Example.** Melting $1.0\unit{kg}$ of ice at $273\unit{K}$: $\Delta S = 334\,000/273 \approx 1.22\unit{kJ/K}$. Heating the water to $373\unit{K}$: $4186\ln(373/273) \approx 1.31\unit{kJ/K}$. Boiling it: $2\,256\,000/373 \approx 6.05\unit{kJ/K}$, the largest contribution, reflecting the large increase in disorder from liquid to vapour.

## The second law in terms of entropy

For an isolated system, $\Delta S \ge 0$: entropy never decreases, and it increases in every irreversible process ([principle of increase of entropy](principle-of-increase-of-entropy.md)). Equilibrium is the state of maximum entropy compatible with the constraints.

## Combined with the first law

For a reversible process of a fluid, $\delta Q = T\,\dd S$ and $\delta W = p\,\dd V$, so

$$
\dd U = T\,\dd S - p\,\dd V
$$

This relation involves only state functions, so it holds for any process between neighbouring equilibrium states: the [fundamental thermodynamic relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md).

## Microscopic meaning

Boltzmann showed that entropy counts the number $\Omega$ of microscopic states compatible with the macroscopic state:

$$
S = k_\text{B}\ln\Omega
$$

Increasing entropy means evolving towards macrostates realized by overwhelmingly more microstates ([entropy and irreversibility](entropy-and-irreversibility.md)).
