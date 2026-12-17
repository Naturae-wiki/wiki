---
id: thermodynamics/thermodynamic-potentials/gibbs-free-energy
title: "Gibbs free energy"
summary: "G = H - TS and equilibrium at fixed T and p."
prerequisites: [thermodynamics/thermodynamic-potentials/helmholtz-free-energy, thermodynamics/thermodynamic-potentials/enthalpy]
tags: [thermodynamics, potentials, free-energy]
aliases: [energia libera di Gibbs, entalpia libera]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Gibbs free energy** is the potential for systems at constant temperature and pressure, the conditions of most laboratory, chemical and biological processes:

$$
G = H - TS = U + pV - TS
$$

## Differential

$$
\dd G = -S\,\dd T + V\,\dd p \;(+\mu\,\dd N)
$$

so $G$ is naturally a function of $T$ and $p$ (and $N$):

$$
S = -\left(\frac{\partial G}{\partial T}\right)_p, \qquad V = \left(\frac{\partial G}{\partial p}\right)_T
$$

## Equilibrium at fixed T and p

A system at constant $T$ and $p$ evolves so that $G$ decreases, and is in equilibrium at the **minimum** of $G$. A process is spontaneous if

$$
\Delta G = \Delta H - T\Delta S < 0
$$

- Exothermic ($\Delta H < 0$) and entropy-increasing ($\Delta S > 0$): always spontaneous.
- Endothermic but entropy-increasing: spontaneous above $T = \Delta H/\Delta S$ (ice melting above $0^\circ\mathrm{C}$).
- Exothermic but entropy-decreasing: spontaneous below that temperature (water freezing below $0^\circ\mathrm{C}$).

**Example.** For the melting of ice, $\Delta H = 6.01\unit{kJ/mol}$ and $\Delta S = 22.0\unit{J/(mol\,K)}$: $\Delta G = 0$ at $T = 6010/22.0 \approx 273\unit{K}$, the melting point.

## Maximum non-expansion work

At constant $T$ and $p$, $-\Delta G$ is the maximum work available **other than** $p\,\dd V$ work: electrical work in a battery or fuel cell, chemical work in a muscle. For a hydrogen fuel cell, $\Delta G = -237\unit{kJ}$ per mole of water formed, giving a maximum voltage of $237\,000/(2F) \approx 1.23\unit{V}$ ($F$ the Faraday constant).

## G and the chemical potential

$G$ is extensive and, for a one-component system, depends on $N$ only through the factor $N$: $G = N\mu(T, p)$. The [chemical potential](../open-and-chemical-systems/chemical-potential.md) is the Gibbs free energy per particle. For mixtures, $G = \sum_i N_i\mu_i$.

## Phase equilibrium

Two phases of a substance coexist when their chemical potentials, i.e. their molar Gibbs free energies, are equal. The phase with the lower $G$ is the stable one; [phase transitions](../thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md) occur where the $G$ curves cross.
