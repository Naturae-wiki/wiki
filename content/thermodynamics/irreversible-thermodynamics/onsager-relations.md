---
id: thermodynamics/irreversible-thermodynamics/onsager-relations
title: "Onsager reciprocal relations"
summary: "Symmetry of the phenomenological coefficients from microscopic reversibility."
prerequisites: [thermodynamics/irreversible-thermodynamics/fluxes-and-forces]
tags: [thermodynamics, non-equilibrium, symmetry]
aliases: [relazioni di reciprocità di Onsager, relazioni di Onsager]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Lars Onsager proved in 1931 that, near equilibrium, the matrix of coefficients linking thermodynamic fluxes to forces is **symmetric**:

$$
L_{kl} = L_{lk}
$$

The effect of force $l$ on flux $k$ equals the effect of force $k$ on flux $l$. He received the 1968 Nobel Prize in Chemistry for this result.

## Statement

With the linear laws $J_k = \sum_lL_{kl}X_l$ ([fluxes and forces](fluxes-and-forces.md)), and fluxes and forces chosen so that the entropy production is $\sigma = \sum_kJ_kX_k$, the reciprocal relations hold provided the underlying microscopic dynamics is invariant under time reversal. In a magnetic field $\vec B$ or a rotating frame with angular velocity $\vec\Omega$, they become the Onsager–Casimir relations $L_{kl}(\vec B) = L_{lk}(-\vec B)$.

## Origin: microscopic reversibility

The proof uses the regression hypothesis: spontaneous fluctuations in equilibrium decay, on average, according to the same linear laws as macroscopic deviations. Since the microscopic equations of motion are reversible, the correlation of a fluctuation of $a_k$ at time $0$ with $a_l$ at time $t$ equals that of $a_l$ at $0$ with $a_k$ at $t$. Expressing both through the decay laws gives $L_{kl} = L_{lk}$. The result is one of the first general links between equilibrium fluctuations and non-equilibrium transport, later generalized by the fluctuation–dissipation theorem.

## Examples

- **Thermoelectricity.** The Peltier coefficient $\Pi$ (heat carried per unit electric current) and the Seebeck coefficient $S$ (voltage per unit temperature difference) are related by the Kelvin relation $\Pi = TS$ ([thermoelectric effects](thermoelectric-effects.md)). Kelvin had guessed it in 1854; Onsager's theory proves it.
- **Anisotropic heat conduction.** In a crystal the conductivity tensor is symmetric, $k_{ij} = k_{ji}$: heat flowing along $x$ because of a gradient along $y$ equals heat flowing along $y$ because of a gradient along $x$. This has been checked experimentally.
- **Thermal diffusion.** The Soret coefficient (diffusion driven by a temperature gradient) and the Dufour coefficient (heat flow driven by a concentration gradient) are related.
- **Electrokinetics.** Streaming potential (voltage produced by pressure-driven flow through a porous medium) and electro-osmosis (flow produced by a voltage) are reciprocal.

## Importance

The relations reduce the number of independent transport coefficients and provide checks on experimental data. They show that symmetry at the microscopic level (time reversal) leaves an imprint on irreversible, macroscopic behaviour.
