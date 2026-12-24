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
  - title: "Sackur–Tetrode equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sackur%E2%80%93Tetrode_equation"
    license: "CC-BY-SA-4.0"
    note: "Derived independently by Sackur and Tetrode in 1912; failure at low temperature."
aliases: [entropia del gas ideale, entropia del gas perfetto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For most substances entropy has to be measured and looked up in tables. For an ideal gas it can be written down in one line. The result says that the entropy of a gas grows in two ways: by making it hotter, and by giving it more room. The two contributions simply add, and each is a logarithm, so what counts is by what *factor* the temperature or the volume changes, not by how much. Doubling the volume adds the same entropy whether it goes from one litre to two or from a thousand to two thousand. The picture to keep in mind is that each molecule has a range of speeds and a range of places open to it; heating widens the first and expansion the second.

## Derivation

Take $n$ moles of an ideal gas at absolute temperature $T$ (kelvins), volume $V$ (cubic metres) and pressure $p$ (pascals). Three facts are needed:

- the [fundamental relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md) for a fixed amount of gas, $T\,\dd S = \dd U + p\,\dd V$;
- the internal energy depends on temperature only, $\dd U = nC_V\,\dd T$, with $C_V$ the molar heat capacity at constant volume;
- the gas law $p = nRT/V$, with $R = 8.314\unit{J/(mol\,K)}$.

Substitute the last two in the first and divide by $T$:

$$
\dd S = nC_V\,\frac{\dd T}{T} + nR\,\frac{\dd V}{V} .
$$

Each term contains a single variable, so each can be integrated by itself. If $C_V$ is constant over the range considered, then between states 1 and 2

$$
\Delta S = nC_V\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1} .
$$

For wide ranges of temperature $C_V$ varies, and the first term becomes $n\int C_V(T)\,\dd T/T$; the second is unchanged.

**In terms of pressure.** From the gas law $V_2/V_1 = (T_2/T_1)(p_1/p_2)$. Insert this and use $C_V + R = C_p$, the molar heat capacity at constant pressure ([specific heats of gases](../first-law/specific-heats-of-gases.md)):

$$
\Delta S = nC_p\ln\frac{T_2}{T_1} - nR\ln\frac{p_2}{p_1} .
$$

At fixed temperature, compressing a gas lowers its entropy.

## The four basic processes

The formula depends only on the end states. It therefore holds for **any** process between them, reversible or not. For the simplest ones, one of the terms drops out or the two combine:

| Process | $\Delta S$ |
|---|---|
| isothermal | $nR\ln(V_2/V_1)$ |
| isochoric (constant $V$) | $nC_V\ln(T_2/T_1)$ |
| isobaric (constant $p$) | $nC_p\ln(T_2/T_1)$ |
| reversible adiabatic | $0$ |

![Entropy of 1 mol of a monatomic ideal gas against temperature on a logarithmic scale, for volumes of 10, 20 and 40 L. Starting from state A, arrow 1 is an isothermal expansion, 2 an isobaric heating to 600 K and 3 an isochoric heating. Arrow 4 is a reversible adiabatic expansion from 960 K, at constant entropy.](../../../figures/thermodynamics/second-law/ideal-gas-entropy-lines.svg)

The figure draws them all on one chart. Because the temperature axis is logarithmic, the states of equal volume lie on straight lines of slope proportional to $C_V$. Doubling the volume shifts the line up by $R\ln2 = 5.76\unit{J/K}$ per mole. An isobar is steeper, since it gains entropy both from heating and from expanding. An adiabat moves horizontally, from one volume line to the next at lower temperature.

**Check: Poisson's law.** Setting $\Delta S = 0$ gives $C_V\ln(T_2/T_1) = -R\ln(V_2/V_1)$, hence

$$
\frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{R/C_V} = \left(\frac{V_1}{V_2}\right)^{\gamma-1}, \qquad \gamma = \frac{C_p}{C_V},
$$

because $R/C_V = (C_p - C_V)/C_V = \gamma - 1$. This is the law of the reversible [adiabatic process](../first-law/adiabatic-process.md). In the figure, doubling the volume from $960\unit{K}$ gives $960/2^{2/3} = 605\unit{K}$.

## Worked example

Two moles of a diatomic gas, with $C_V = \frac52R$, go from $300\unit{K}$ and $20\unit{L}$ to $450\unit{K}$ and $30\unit{L}$. Both ratios equal $1.5$, and $\ln1.5 = 0.4055$:

$$
\Delta S = 2.0\times\tfrac52\times8.314\times0.4055 + 2.0\times8.314\times0.4055 = 16.9 + 6.7 = 23.6\unit{J/K} .
$$

Now the second formula. The pressure is $p = nRT/V = 2.0\times8.314\times300/0.020 = 2.49\times10^5\unit{Pa}$ at the start and the same at the end, so only the first term remains: $\Delta S = 2.0\times\frac72\times8.314\times0.4055 = 23.6\unit{J/K}$. The two agree, as they must.

If instead the gas had doubled its volume by [free expansion](../first-law/free-expansion.md) into a vacuum, with no heat and no change of temperature, the formula would give $2.0\times8.314\times\ln2 = 11.5\unit{J/K}$. No heat has flowed, but the entropy has grown.

## Dependence on the amount of gas

Integrating at fixed $n$ leaves a constant that may still depend on $n$. Writing $S = n(C_V\ln T + R\ln V) + \text{const}$ with one constant for all amounts would be wrong: doubling $n$ and $V$ together must double the entropy, and it would not. The dependence that works is

$$
S(T, V, n) = n\left(C_V\ln\frac{T}{T_0} + R\ln\frac{V/n}{v_0} + s_0\right),
$$

where $s_0$ is the molar entropy at a reference temperature $T_0$ and reference molar volume $v_0$. What appears is the volume *per mole*, which does not change when the system is doubled.

This settles a famous puzzle, the *Gibbs paradox*. Remove a partition between two samples of the same gas at equal temperature and pressure. With $\ln V$ in the formula each sample seems to gain entropy by expanding into the other half. With $\ln(V/n)$ nothing changes, as is right, since putting the partition back restores the initial state. For two *different* gases the increase is real; it is the [entropy of mixing](../open-and-chemical-systems/entropy-of-mixing.md).

## Absolute entropy: the Sackur–Tetrode equation

Classical thermodynamics cannot find $s_0$. Quantum statistics can, by counting states. In 1912 Otto Sackur and Hugo Tetrode independently obtained, for $N$ atoms of mass $m$ in a monatomic gas,

$$
S = Nk_\text{B}\left[\ln\left(\frac{V}{N\lambda^3}\right) + \frac52\right], \qquad \lambda = \frac{h}{\sqrt{2\pi mk_\text{B}T}},
$$

where $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$ and $h = 6.626\times10^{-34}\unit{J\,s}$ is Planck's constant. The length $\lambda$ is the *thermal wavelength*, a measure of the quantum size of an atom at that temperature. So $V/(N\lambda^3)$ is the space available per atom, counted in quantum cells.

**Example: argon** at $298.15\unit{K}$ and $1.00\unit{bar}$. With $m = 6.634\times10^{-26}\unit{kg}$, $\lambda = 1.60\times10^{-11}\unit{m}$. The volume per atom is $k_\text{B}T/p = 4.12\times10^{-26}\unit{m^3}$, so the ratio is $1.01\times10^7$ and

$$
S = R\,(16.12 + 2.5) = 154.8\unit{J/K}\ \text{per mole}.
$$

Entropies obtained from heat measurements, adding up $\delta Q/T$ from near absolute zero, agree with such values within experimental error.

**Check.** At constant $N$ the equation contains $\ln V$ and, through $\lambda^3 \propto T^{-3/2}$, $\frac32\ln T$. These are just the terms found above with $C_V = \frac32R$.

## Limits and common mistakes

- **Low temperature.** As $T \to 0$, $\ln T \to -\infty$, in conflict with the [third law](../thermodynamic-potentials/third-law.md). The Sackur–Tetrode value also turns negative when $V/N$ becomes much smaller than $\lambda^3$. The formula has left its domain: it needs $V/N \gg \lambda^3$. Real gases condense long before.
- **Using Celsius temperatures** in the logarithm. The ratio $T_2/T_1$ requires kelvins.
- **Taking $\ln T$ or $\ln V$ of a quantity with units.** Only ratios have a meaning; in differences the units cancel.
- **Setting $\Delta S = 0$ for every adiabatic process.** It holds only for reversible ones. Free expansion is adiabatic too.
- **Forgetting that both terms count.** A gas can cool and still gain entropy, if it expands enough.

## Connections

This page applies the definition of [entropy](entropy.md) to the simplest substance. Its formulas are used for [irreversible processes](entropy-change-in-irreversible-processes.md), for the curves on [temperature–entropy diagrams](temperature-entropy-diagrams.md) and for the entropy of mixing.
