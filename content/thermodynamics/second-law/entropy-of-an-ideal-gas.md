---
id: thermodynamics/second-law/entropy-of-an-ideal-gas
title: "Entropy of an ideal gas"
summary: "S(T, V) and S(T, p) for an ideal gas, with entropy changes in simple processes."
prerequisites: [thermodynamics/second-law/entropy, thermodynamics/first-law/specific-heats-of-gases]
tags: [thermodynamics, entropy, ideal-gas]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Entropy of a monoatomic ideal gas\"."
aliases: [entropia del gas ideale, entropia del gas perfetto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For an ideal gas the entropy can be written explicitly as a function of the state variables. The formulas give entropy changes in any process between two states.

## Derivation

From the fundamental relation $T\,\dd S = \dd U + p\,\dd V$, with $\dd U = nC_V\,\dd T$ and $p = nRT/V$:

$$
\dd S = nC_V\frac{\dd T}{T} + nR\frac{\dd V}{V}
$$

Integrating (with constant $C_V$):

$$
S(T, V) = nC_V\ln T + nR\ln V + \text{const}
$$

or, between two states,

$$
\Delta S = nC_V\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1}
$$

Using $V \propto T/p$ gives the equivalent form

$$
\Delta S = nC_p\ln\frac{T_2}{T_1} - nR\ln\frac{p_2}{p_1}
$$

## Special cases

| Process | $\Delta S$ |
|---|---|
| isothermal | $nR\ln(V_2/V_1)$ |
| isochoric | $nC_V\ln(T_2/T_1)$ |
| isobaric | $nC_p\ln(T_2/T_1)$ |
| reversible adiabatic | $0$ |

The adiabatic case reproduces Poisson's law: $\Delta S = 0$ means $C_V\ln T + R\ln V = \text{const}$, i.e. $TV^{R/C_V} = TV^{\gamma-1} = \text{const}$ ([adiabatic process](../first-law/adiabatic-process.md)).

**Example.** $2.0\unit{mol}$ of a diatomic gas goes from $300\unit{K}$, $20\unit{L}$ to $450\unit{K}$, $30\unit{L}$, by any process: $\Delta S = 2.0\cdot\frac52\cdot8.314\ln1.5 + 2.0\cdot8.314\ln1.5 \approx 16.9 + 6.7 = 23.6\unit{J/K}$.

## Absolute entropy and the Sackur–Tetrode equation

Classical thermodynamics leaves the constant undetermined, and $\ln V$ without a reference volume is not even extensive. Statistical mechanics with quantum mechanics fixes both: for a monatomic ideal gas of $N$ atoms of mass $m$,

$$
S = Nk_\text{B}\left[\ln\left(\frac{V}{N}\left(\frac{2\pi mk_\text{B}T}{h^2}\right)^{3/2}\right) + \frac52\right]
$$

the Sackur–Tetrode equation, in agreement with measured absolute entropies of noble gases. The factor $V/N$ makes $S$ extensive, resolving the Gibbs paradox.

## Low-temperature failure

The formula $C_V\ln T$ diverges to $-\infty$ as $T \to 0$, violating the [third law](../thermodynamic-potentials/third-law.md). At low temperature real gases condense, and quantum statistics replaces the ideal-gas description.
