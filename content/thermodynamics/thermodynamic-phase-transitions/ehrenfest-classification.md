---
id: thermodynamics/thermodynamic-phase-transitions/ehrenfest-classification
title: "Ehrenfest classification"
summary: "First- and second-order phase transitions from discontinuities in derivatives of G."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium]
tags: [thermodynamics, phase-transitions, critical-phenomena]
aliases: [classificazione di Ehrenfest]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Paul Ehrenfest (1933) classified phase transitions according to which derivative of the Gibbs free energy is discontinuous at the transition.

## First-order transitions

The Gibbs free energy $G(T, p)$ is continuous, but its **first** derivatives jump:

$$
S = -\left(\frac{\partial G}{\partial T}\right)_p, \qquad V = \left(\frac{\partial G}{\partial p}\right)_T
$$

A jump in entropy means a [latent heat](../temperature-and-heat/latent-heat.md) $L = T\Delta S$; a jump in volume means a change of density. Melting, boiling and sublimation are first-order. The two phases coexist at the transition, and their coexistence curve obeys the [Clausius–Clapeyron equation](clausius-clapeyron-equation.md).

## Second-order transitions

$G$ and its first derivatives are continuous; the **second** derivatives jump:

$$
C_p = -T\left(\frac{\partial^2G}{\partial T^2}\right)_p, \qquad \kappa_T = -\frac1V\left(\frac{\partial^2G}{\partial p^2}\right)_T, \qquad \beta = \frac1V\frac{\partial^2G}{\partial T\,\partial p}
$$

No latent heat, no coexistence of phases. Ehrenfest derived analogues of the Clapeyron equation relating the jumps, for example $\dd p/\dd T = \Delta C_p/(TV\Delta\beta)$. The transition of a metal to the superconducting state in zero magnetic field is a good example: the heat capacity jumps.

![Gibbs free energy, entropy and heat capacity near a first-order transition (kink in $G$, jump in $S$) and near a second-order transition (jump in $C_p$).](../../../figures/thermodynamics/thermodynamic-phase-transitions/ehrenfest.svg)

## Limits of the classification

Many continuous transitions do not fit Ehrenfest's scheme. At the liquid–gas critical point, the Curie point of a ferromagnet, or the lambda point of helium, the heat capacity does not simply jump but diverges, often logarithmically or as a power law. Modern usage therefore distinguishes only:

- **first-order** (discontinuous) transitions, with latent heat;
- **continuous** transitions, without latent heat, where an **order parameter** (density difference, magnetization, superfluid fraction) grows continuously from zero below the transition, and response functions diverge with universal critical exponents.

Their theory, Landau's mean-field theory and the renormalization group, belongs to statistical mechanics.
