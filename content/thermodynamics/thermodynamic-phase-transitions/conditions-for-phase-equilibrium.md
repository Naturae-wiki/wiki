---
id: thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium
title: "Conditions for phase equilibrium"
summary: "Equal temperature, pressure and chemical potential between coexisting phases."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/phase-diagrams, thermodynamics/open-and-chemical-systems/chemical-potential]
tags: [thermodynamics, phases, chemical-potential]
aliases: [condizioni di equilibrio tra fasi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two phases of a substance can coexist in equilibrium only if they have the same temperature, the same pressure and the same **chemical potential**.

## Derivation

Consider phases 1 and 2 of a pure substance in an isolated container. Energy, volume and particles can move between them, with totals fixed. Equilibrium is the maximum of total entropy $S_1 + S_2$. From $\dd S = \frac1T\dd U + \frac pT\dd V - \frac\mu T\dd N$ for each phase, with $\dd U_2 = -\dd U_1$ and so on:

$$
\dd S = \left(\frac1{T_1} - \frac1{T_2}\right)\dd U_1 + \left(\frac{p_1}{T_1} - \frac{p_2}{T_2}\right)\dd V_1 - \left(\frac{\mu_1}{T_1} - \frac{\mu_2}{T_2}\right)\dd N_1 = 0
$$

for all $\dd U_1$, $\dd V_1$, $\dd N_1$. Hence

$$
T_1 = T_2, \qquad p_1 = p_2, \qquad \mu_1 = \mu_2
$$

thermal, mechanical and **chemical** (or diffusive) equilibrium.

## Direction of transfer

If $\mu_1 > \mu_2$ at equal $T$ and $p$, the entropy increases when particles move from phase 1 to phase 2: matter flows from higher to lower chemical potential, as heat flows from higher to lower temperature.

## Coexistence curves

For a pure substance, $\mu = G/N$ is the molar Gibbs free energy, a function $\mu(T, p)$ for each phase. The condition $\mu_1(T, p) = \mu_2(T, p)$ is one equation in two variables: it defines a **curve** in the $p$–$T$ plane, the coexistence curve of the [phase diagram](phase-diagrams.md). Three phases coexist where $\mu_1 = \mu_2 = \mu_3$: two equations, a **point** (the triple point). Four phases of a pure substance cannot coexist in general. The general counting is the [Gibbs phase rule](gibbs-phase-rule.md).

## Mixtures

For several components, the condition holds for each component separately: $\mu_i^{(1)} = \mu_i^{(2)}$ for every species $i$ present in both phases. This governs boiling of mixtures, solubility, and partitioning of a solute between two solvents.
