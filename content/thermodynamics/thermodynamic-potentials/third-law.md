---
id: thermodynamics/thermodynamic-potentials/third-law
title: "Third law of thermodynamics"
summary: "The Nernst heat theorem and the unattainability of absolute zero."
prerequisites: [thermodynamics/thermodynamic-potentials/response-functions]
tags: [thermodynamics, third-law, low-temperatures]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Quantum mechanics and zero entropy\"."
aliases: [terzo principio della termodinamica, teorema di Nernst]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **third law of thermodynamics** concerns the behaviour of systems near absolute zero.

## Statements

**Nernst heat theorem** (1906): as $T \to 0$, the entropy change of any isothermal process between equilibrium states tends to zero.

**Planck's form**: the entropy of every pure, perfectly crystalline substance in equilibrium tends to the same value, which can be taken as zero, as $T \to 0$:

$$
\lim_{T\to0}S = 0
$$

**Unattainability**: it is impossible to reach absolute zero in a finite number of steps.

## Consequences

- **Heat capacities vanish** as $T \to 0$. Since $S(T) = \int_0^T C(T')/T'\,\dd T'$ must stay finite, $C \to 0$. For insulating solids $C \propto T^3$ (Debye), for metals $C \propto T$ from conduction electrons.
- **Expansion coefficients vanish**: by a [Maxwell relation](maxwell-relations.md), $\beta V = -(\partial S/\partial p)_T \to 0$.
- **Absolute entropies.** The third law fixes the constant in entropy, so absolute entropies can be measured by integrating $C_p/T$ from near zero, adding $L/T$ at each phase transition. Tabulated standard entropies come from such measurements.
- **Classical ideal gas fails**: its entropy $nC_V\ln T$ diverges at $T \to 0$. Real substances condense, and quantum statistics take over.

## Why absolute zero cannot be reached

Cooling methods alternate between steps (for example, isothermal magnetization and adiabatic demagnetization of a paramagnetic salt). Each step lowers the temperature by a fraction that shrinks as $T \to 0$, because the entropy curves for different values of the external field all converge to the same value at $T = 0$. An infinite number of steps would be needed.

![Entropy versus temperature for a paramagnet in two magnetic fields: alternating isothermal and adiabatic steps approach $T = 0$ ever more slowly, because both curves end at $S = 0$.](../../../figures/thermodynamics/thermodynamic-potentials/third-law-steps.svg)

Laboratories reach nanokelvins in atomic gases and microkelvins in solids, but never zero.

## Quantum origin

The third law reflects quantum mechanics: at $T = 0$ a system is in its ground state, and if that state is unique, $\Omega = 1$ and $S = k_\text{B}\ln1 = 0$. Glasses and some crystals (ice, CO, N₂O) have a **residual entropy** because they freeze into one of many nearly degenerate configurations without reaching true equilibrium; for ice, Pauling's estimate $R\ln(3/2) \approx 3.4\unit{J/(mol\,K)}$ agrees with measurements.
