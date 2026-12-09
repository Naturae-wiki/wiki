---
id: thermodynamics/open-and-chemical-systems/solutions
title: "Solutions"
summary: "Ideal and dilute solutions, Raoult's and Henry's laws."
prerequisites: [thermodynamics/open-and-chemical-systems/entropy-of-mixing]
tags: [thermodynamics, mixtures, solutions]
aliases: [soluzioni]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **solution** is a homogeneous mixture, usually of a **solute** dissolved in a **solvent**. Its thermodynamics generalizes the [entropy of mixing](entropy-of-mixing.md) of ideal gases to liquids.

## Ideal solutions

A solution is **ideal** if every component has chemical potential

$$
\mu_i = \mu_i^*(T, p) + RT\ln x_i
$$

where $\mu_i^*$ is the chemical potential of the pure component and $x_i$ its mole fraction. Ideal solutions form with no heat of mixing and no volume change; the molecules of the different components interact like those of the same component. Mixtures of similar molecules (benzene and toluene) are nearly ideal.

## Raoult's law

At equilibrium with the vapour, $\mu_i$ in the liquid equals $\mu_i$ in the gas. For an ideal solution and an ideal vapour this gives

$$
p_i = x_i\,p_i^*
$$

The partial vapour pressure of each component is its mole fraction times the vapour pressure of the pure liquid.

![Raoult's law for an ideal binary solution: the partial pressures are linear in the mole fraction and add up to the total vapour pressure.](../../../figures/thermodynamics/open-and-chemical-systems/raoult.svg)

**Example.** An equimolar benzene–toluene solution at $80^\circ\mathrm{C}$ ($p^*_\text{benzene} \approx 101\unit{kPa}$, $p^*_\text{toluene} \approx 39\unit{kPa}$): total vapour pressure $\approx 70\unit{kPa}$. The vapour contains benzene with mole fraction $50.5/70 \approx 0.72$: it is richer in the more volatile component, which is the basis of **distillation**.

## Dilute solutions and Henry's law

For a solute at low concentration in a solvent, even non-ideal solutions follow simple laws:

- the **solvent** obeys Raoult's law, $p_\text{solvent} = x_\text{solvent}\,p^*$;
- the **solute** obeys **Henry's law**, $p_\text{solute} = k_\text{H}\,x_\text{solute}$, with a constant $k_\text{H}$ different from $p^*_\text{solute}$.

Henry's law governs how much gas dissolves in a liquid: CO₂ in a soda bottle, oxygen in blood and water, nitrogen in a diver's blood (which comes out as bubbles on fast decompression).

## Non-ideal solutions

Real solutions deviate: the chemical potential is written with an **activity** $a_i = \gamma_ix_i$, where the activity coefficient $\gamma_i$ measures the deviation. Strong positive deviations lead to immiscibility (oil and water); deviations of either sign can produce azeotropes, mixtures that boil without changing composition (ethanol–water at about $96\,\%$ ethanol), which cannot be separated by simple distillation.

## Colligative properties

Dissolving a non-volatile solute lowers the solvent's chemical potential by $RT\ln x_\text{solvent}$. The consequences depend only on the number of solute particles: [colligative properties](colligative-properties.md) and [osmotic pressure](osmotic-pressure.md).
