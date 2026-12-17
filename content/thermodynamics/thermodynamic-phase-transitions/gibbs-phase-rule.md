---
id: thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule
title: "Gibbs phase rule"
summary: "F = C - P + 2 degrees of freedom for C components in P phases."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium]
tags: [thermodynamics, phases, mixtures]
aliases: [regola delle fasi di Gibbs, regola delle fasi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Gibbs phase rule** counts how many intensive variables can be varied independently in a system with several phases and components in equilibrium:

$$
F = C - P + 2
$$

where $C$ is the number of independent components, $P$ the number of coexisting phases and $F$ the number of **degrees of freedom**.

## Derivation

Each phase is described by its temperature, its pressure, and the $C - 1$ independent mole fractions of its composition: $2 + P(C - 1)$ intensive variables in total, if the phases are counted separately. Equilibrium requires:

- equal $T$ in all phases: $P - 1$ equations;
- equal $p$: $P - 1$ equations;
- equal chemical potential of each component in all phases: $C(P - 1)$ equations ([conditions for phase equilibrium](conditions-for-phase-equilibrium.md)).

Subtracting, $F = 2 + P(C - 1) - (P - 1)(2 + C) = C - P + 2$.

## Pure substance (C = 1)

- One phase: $F = 2$. $T$ and $p$ can both be varied: a region of the [phase diagram](phase-diagrams.md).
- Two phases: $F = 1$. Fixing $T$ fixes $p$: a coexistence curve (water boils at $100^\circ\mathrm{C}$ only at $1\unit{atm}$).
- Three phases: $F = 0$. A single point: the triple point.
- Four phases cannot coexist.

## Two components (C = 2)

Salt water: up to $F = 3$ in one phase ($T$, $p$, concentration). With ice, liquid solution and vapour coexisting, $F = 1$: at a given pressure the freezing temperature depends on the salt concentration, which is how salt melts ice on roads. At a **eutectic point** (ice, salt crystals, solution and vapour) $F = 0$.

## Chemical reactions

If $R$ independent chemical reactions are possible, the number of independent components is the number of species minus $R$ (minus any additional constraints such as stoichiometric ratios), and the rule is applied with this reduced $C$.

## Importance

The phase rule constrains the form of all phase diagrams and is used daily in metallurgy, geology (mineral assemblages in rocks) and chemical engineering. It needs no detailed knowledge of the substances: it follows from counting equations and unknowns.
