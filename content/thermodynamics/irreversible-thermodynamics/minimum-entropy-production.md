---
id: thermodynamics/irreversible-thermodynamics/minimum-entropy-production
title: "Minimum entropy production"
summary: "Prigogine's principle for linear non-equilibrium steady states."
prerequisites: [thermodynamics/irreversible-thermodynamics/onsager-relations]
tags: [thermodynamics, non-equilibrium, steady-states]
aliases: [principio di minima produzione di entropia, teorema di Prigogine]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In equilibrium, entropy is maximum. For non-equilibrium **steady states** near equilibrium, Ilya Prigogine (1945) found a complementary principle: the steady state is the one that **minimizes the entropy production** compatible with the imposed constraints.

## Statement

Consider a system in which some thermodynamic forces are held fixed by the boundary conditions (for example the temperature difference between the ends of a bar), while others are free. If

- the linear laws $J_k = \sum_lL_{kl}X_l$ hold,
- the coefficients $L_{kl}$ are constant and satisfy the [Onsager relations](onsager-relations.md),

then in the steady state the fluxes conjugate to the free forces vanish, and the entropy production $\sigma = \sum_{kl}L_{kl}X_kX_l$ is at a minimum with respect to the free forces.

## Proof

Minimize $\sigma$ with respect to a free force $X_m$: $\partial\sigma/\partial X_m = \sum_l(L_{ml} + L_{lm})X_l = 2\sum_lL_{ml}X_l = 2J_m$, using symmetry. Setting the derivative to zero gives $J_m = 0$, which is exactly the steady-state condition for an unconstrained process. Positivity of $L$ makes it a minimum.

## Example: thermal diffusion

A gas mixture in a container whose walls are held at different temperatures. The temperature difference is the fixed force. Initially there is a heat flux and also a diffusion flux (Soret effect), which builds up a concentration gradient. In the steady state the diffusion flux vanishes: the concentration gradient exactly balances the thermal diffusion. The entropy production then has its minimum value consistent with the temperature difference.

## Stability

Because the entropy production can only decrease towards its minimum, the linear steady state is stable: small perturbations decay. Prigogine used this as a Lyapunov function for the linear regime.

## Limits

The principle is restricted to the linear regime with constant coefficients. Far from equilibrium it does not hold in general, and steady states can lose stability: convection rolls appear in a fluid heated from below (see [convection](../temperature-and-heat/convection.md)), chemical reactions can oscillate (the Belousov–Zhabotinsky reaction), and spatial patterns can form. Prigogine called such ordered structures, sustained by a flow of energy and matter, **dissipative structures**, and received the 1977 Nobel Prize in Chemistry for their study.
