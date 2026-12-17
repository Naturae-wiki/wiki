---
id: thermodynamics/open-and-chemical-systems/entropy-of-mixing
title: "Entropy of mixing"
summary: "Mixing of ideal gases, partial pressures and the entropy increase."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-potential, thermodynamics/second-law/entropy-of-an-ideal-gas]
tags: [thermodynamics, entropy, mixtures]
aliases: [entropia di mescolamento]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When two different gases are allowed to mix at the same temperature and pressure, the entropy increases, even though no heat flows and the energy does not change. This **entropy of mixing** drives diffusion and is the reason mixtures form spontaneously.

## Ideal gases

Gas A ($n_A$ moles) and gas B ($n_B$ moles) are in two compartments at the same $T$ and $p$. The partition is removed. Each gas expands into the whole volume $V = V_A + V_B$, and, the gases being ideal, behaves as if the other were not there. For each, the entropy increase is that of an isothermal expansion:

$$
\Delta S = n_AR\ln\frac{V}{V_A} + n_BR\ln\frac{V}{V_B} = -nR\left(x_A\ln x_A + x_B\ln x_B\right)
$$

with $n = n_A + n_B$ and mole fractions $x_i = n_i/n = V_i/V$. Since $0 < x_i < 1$, $\Delta S > 0$. For $k$ components, $\Delta S = -nR\sum_ix_i\ln x_i$.

![Molar entropy of mixing of two ideal gases as a function of the mole fraction: maximum $R\ln2$ for an equimolar mixture.](../../../figures/thermodynamics/open-and-chemical-systems/mixing-entropy.svg)

**Example.** Mixing $1\unit{mol}$ of N₂ with $1\unit{mol}$ of O₂: $\Delta S = 2R\ln2 \approx 11.5\unit{J/K}$. At $298\unit{K}$, the Gibbs energy decreases by $T\Delta S \approx 3.4\unit{kJ}$: this is the minimum work needed to separate the mixture again.

## Partial pressures

After mixing, each gas has partial pressure $p_i = x_ip$, and its chemical potential drops from $\mu_i^\circ(T, p)$ to $\mu_i^\circ + RT\ln x_i$. The Gibbs energy of mixing is

$$
\Delta G_\text{mix} = nRT\sum_ix_i\ln x_i < 0, \qquad \Delta H_\text{mix} = 0
$$

Ideal mixing is driven entirely by entropy.

## The Gibbs paradox

If A and B are identical, removing the partition changes nothing, and $\Delta S$ must be $0$. Yet the formula does not depend on how similar the gases are: it jumps discontinuously from $nR\ln2$ to $0$ when they become identical. The resolution is that identical particles are fundamentally indistinguishable; counting states correctly (dividing by $N!$ in statistical mechanics, as quantum mechanics requires) removes the entropy of "mixing" identical gases.

## Separation costs

The entropy of mixing sets the minimum energy for separation processes: desalination of seawater requires at least about $1\unit{kWh}$ per cubic metre of fresh water, and capturing CO₂ from air, where its mole fraction is $4\times10^{-4}$, at least about $20\unit{kJ}$ per mole.
