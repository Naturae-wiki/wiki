---
id: thermodynamics/open-and-chemical-systems/grand-potential
title: "Grand potential"
summary: "Omega = F - mu N, the potential for systems at fixed T, V and mu."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-potential]
tags: [thermodynamics, potentials, open-systems]
aliases: [granpotenziale, potenziale gran canonico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For a system that exchanges both energy and particles with a reservoir at fixed temperature $T$ and chemical potential $\mu$, the natural potential is the **grand potential** (or Landau free energy):

$$
\Omega = F - \mu N = U - TS - \mu N
$$

## Differential

$$
\dd\Omega = -S\,\dd T - p\,\dd V - N\,\dd\mu
$$

so $\Omega(T, V, \mu)$ gives

$$
S = -\left(\frac{\partial\Omega}{\partial T}\right)_{V,\mu}, \qquad p = -\left(\frac{\partial\Omega}{\partial V}\right)_{T,\mu}, \qquad N = -\left(\frac{\partial\Omega}{\partial\mu}\right)_{T,V}
$$

## Ω = −pV

By the [Euler relation](euler-relation-and-gibbs-duhem.md), $F = -pV + \mu N$, so

$$
\Omega = -pV
$$

For a homogeneous system the grand potential is simply minus pressure times volume.

## Equilibrium

A system in contact with a reservoir of heat and particles evolves so that $\Omega$ decreases, and is in equilibrium at its minimum. This is the setting for adsorption on surfaces, for a small region of a larger fluid, and for electrons in a metal connected to a circuit, whose chemical potential is fixed by the rest of the circuit.

## Statistical mechanics

$\Omega$ is what the grand canonical ensemble gives directly:

$$
\Omega = -k_\text{B}T\ln\mathcal Z
$$

where $\mathcal Z$ is the grand partition function. For quantum gases (Bose–Einstein and Fermi–Dirac statistics) the grand canonical ensemble is by far the most convenient, because it removes the constraint of a fixed particle number.

**Example.** For a classical ideal gas, $\Omega = -k_\text{B}T\,V\,e^{\mu/k_\text{B}T}/\lambda^3$, with $\lambda$ the thermal wavelength. Then $N = -\partial\Omega/\partial\mu = -\Omega/(k_\text{B}T)$ and $p = -\Omega/V$, so $pV = Nk_\text{B}T$.
