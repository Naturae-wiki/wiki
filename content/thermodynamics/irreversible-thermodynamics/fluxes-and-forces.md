---
id: thermodynamics/irreversible-thermodynamics/fluxes-and-forces
title: "Thermodynamic fluxes and forces"
summary: "Entropy production as a sum of fluxes times forces, and linear phenomenological laws."
prerequisites: [thermodynamics/irreversible-thermodynamics/entropy-production]
tags: [thermodynamics, non-equilibrium, transport]
aliases: [flussi e forze termodinamiche]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The entropy production of a system near equilibrium can always be written as a sum of products of **fluxes** and conjugate **thermodynamic forces**. Near equilibrium, fluxes depend linearly on forces: this unifies the classical laws of transport.

## The bilinear form

From the [local entropy balance](entropy-production.md),

$$
\sigma = \sum_kJ_kX_k \ge 0
$$

The forces $X_k$ are gradients of intensive variables (divided by $T$) or chemical affinities; the fluxes $J_k$ are the rates of the corresponding irreversible processes. In equilibrium all forces and all fluxes vanish.

## Linear laws

For small departures from equilibrium, each flux is a linear function of **all** forces:

$$
J_k = \sum_lL_{kl}X_l
$$

The **phenomenological coefficients** $L_{kl}$ depend on the local state. The diagonal ones give the familiar laws:

| Law | Flux | Force | Coefficient |
|---|---|---|---|
| Fourier | heat | $\nabla(1/T)$ | thermal conductivity, $k = L_{qq}/T^2$ |
| Fick | particles | $-\nabla(\mu/T)$ | diffusion coefficient |
| Ohm | electric current | $\vec E/T$ | electrical conductivity |

The off-diagonal coefficients describe **coupled** effects: a temperature gradient driving an electric current (Seebeck effect, [thermoelectric effects](thermoelectric-effects.md)), a temperature gradient driving diffusion (Soret effect, thermal diffusion), a concentration gradient driving a heat flux (Dufour effect).

## Constraints

- The second law, $\sigma = \sum_{kl}L_{kl}X_kX_l \ge 0$ for all forces, requires the matrix of coefficients (its symmetric part) to be **positive semi-definite**. In particular all diagonal coefficients are non-negative: conductivities and diffusion coefficients cannot be negative.
- Onsager showed that the matrix is also **symmetric**, $L_{kl} = L_{lk}$, in the absence of magnetic fields and rotation ([Onsager reciprocal relations](onsager-relations.md)).
- Curie's principle: in an isotropic medium, fluxes and forces of different tensorial character do not couple; a scalar chemical affinity cannot directly drive a vector heat flux.

## Range of validity

The linear regime covers heat conduction, diffusion and electrical conduction in almost all practical situations. It fails far from equilibrium: chemical reactions are linear in the affinity only when $\mathcal A \ll RT$, and turbulent flows or strongly driven systems require nonlinear descriptions.
