---
id: thermodynamics/irreversible-thermodynamics/local-equilibrium
title: "Local equilibrium"
summary: "The assumption that thermodynamic variables are defined locally in a system out of equilibrium."
prerequisites: [thermodynamics/second-law/entropy]
tags: [thermodynamics, non-equilibrium, continuum]
aliases: [equilibrio locale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Classical thermodynamics deals with equilibrium states. To describe systems in which heat and matter are flowing, such as a rod with its ends at different temperatures, one assumes **local equilibrium**: each small region is in equilibrium on its own, with its own temperature, pressure and chemical potentials, even though these vary from place to place and in time.

## The hypothesis

Divide the system into cells small enough that $T$, $p$ and composition are nearly uniform inside each, yet large enough to contain very many molecules. Assume that within each cell the usual thermodynamic relations hold, for example

$$
T\,\dd s = \dd u + p\,\dd v - \sum_i\mu_i\,\dd c_i
$$

for the densities per unit mass. Then $T(\vec r, t)$, $p(\vec r, t)$, $\mu_i(\vec r, t)$ become **fields**, and the entropy density $s(\vec r, t)$ is defined everywhere.

## When it is valid

Local equilibrium requires a separation of scales:

- spatial: the variables must change little over a molecular mean free path, $\lambda\,|\nabla T| \ll T$;
- temporal: they must change little over a molecular collision time.

For a gas at room conditions, $\lambda \approx 70\unit{nm}$, so even a gradient of $1000\unit{K/mm}$ changes $T$ by only $0.07\unit{K}$ over a mean free path: the hypothesis is excellent for ordinary heat conduction, diffusion and fluid flow. It fails inside shock waves, in very rarefied gases, in nanoscale devices with ballistic transport, and on time scales shorter than collision times.

## What it allows

With local equilibrium, the balance equations of mass, momentum and energy can be combined with the Gibbs relation to give a **local entropy balance**, which separates entropy flowing in or out of each cell from entropy **produced** inside it ([entropy production](entropy-production.md)). This is the foundation of linear irreversible thermodynamics: [fluxes and forces](fluxes-and-forces.md), [Onsager relations](onsager-relations.md), and the derivation of the heat and diffusion equations from thermodynamic principles.

## Justification

Kinetic theory supports the hypothesis: in a gas, collisions relax the velocity distribution towards a local Maxwell distribution within a few collision times, much faster than macroscopic gradients evolve. The Chapman–Enskog expansion of the Boltzmann equation treats departures from local equilibrium as small corrections, and yields the transport coefficients.
