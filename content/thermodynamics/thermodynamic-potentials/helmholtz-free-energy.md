---
id: thermodynamics/thermodynamic-potentials/helmholtz-free-energy
title: "Helmholtz free energy"
summary: "F = U - TS, maximum work at constant temperature and equilibrium at fixed T and V."
prerequisites: [thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation, mechanics/hamiltonian-mechanics/legendre-transform]
tags: [thermodynamics, potentials, free-energy]
aliases: [energia libera di Helmholtz]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Helmholtz free energy** is the potential for systems held at constant temperature and volume:

$$
F = U - TS
$$

## Differential

$$
\dd F = -S\,\dd T - p\,\dd V
$$

so $F$ is naturally a function of $T$ and $V$, with

$$
S = -\left(\frac{\partial F}{\partial T}\right)_V, \qquad p = -\left(\frac{\partial F}{\partial V}\right)_T
$$

It is the [Legendre transform](../../mechanics/hamiltonian-mechanics/legendre-transform.md) of $U(S, V)$ with respect to $S$: it replaces the hard-to-control entropy by the easily controlled temperature.

## Maximum work

For a system in contact with a reservoir at temperature $T$, in a process from one state at $T$ to another at $T$,

$$
W \le -\Delta F
$$

The decrease in free energy is the maximum work the system can do; equality holds for reversible processes. "Free" energy is the part of the internal energy available as work at constant temperature; $TS$ is the part that is not.

**Proof.** From the [Clausius inequality](../second-law/clausius-inequality.md), $Q \le T\Delta S$; with $W = Q - \Delta U$, $W \le T\Delta S - \Delta U = -\Delta F$.

## Equilibrium at fixed T and V

A system at fixed $T$ and $V$ evolves spontaneously so that $F$ decreases, and reaches equilibrium at the **minimum** of $F$. This follows from the increase of the entropy of system plus reservoir.

Minimizing $F = U - TS$ shows the competition that governs equilibrium: low temperature favours low energy (order); high temperature favours high entropy (disorder). Phase transitions such as melting happen when the entropy term wins.

## Statistical mechanics

$F$ is the potential directly given by the canonical partition function $Z$:

$$
F = -k_\text{B}T\ln Z
$$

from which all other properties follow by differentiation.

**Example: ideal gas.** For $n$ moles at fixed $T$, $F(V) = -nRT\ln V + f(T)$, so $p = -\partial F/\partial V = nRT/V$. The work in a reversible isothermal expansion, $nRT\ln(V_2/V_1)$, equals $-\Delta F$.
