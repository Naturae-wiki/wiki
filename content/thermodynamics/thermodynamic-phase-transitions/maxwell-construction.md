---
id: thermodynamics/thermodynamic-phase-transitions/maxwell-construction
title: "Maxwell construction"
summary: "The equal-area rule that replaces the unstable part of van der Waals isotherms."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation, thermodynamics/thermodynamic-potentials/gibbs-free-energy]
tags: [thermodynamics, phase-transitions, van-der-waals]
aliases: [costruzione di Maxwell, regola delle aree di Maxwell]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Below the critical temperature, the [van der Waals](van-der-waals-equation.md) isotherms have an S-shaped loop that does not describe real behaviour. Maxwell (1875) showed where to draw the horizontal line representing liquid–vapour coexistence: the **equal-area rule**.

## The problem

In the loop there are states with $(\partial p/\partial V)_T > 0$, mechanically unstable. A real fluid compressed isothermally below $T_c$ follows the gas branch until it reaches the vapour pressure $p_\text{v}$, then condenses at constant pressure, then follows the liquid branch. Which pressure is $p_\text{v}$?

## Equal-area rule

Liquid (state $l$) and vapour (state $g$) coexist when their chemical potentials, i.e. molar Gibbs free energies, are equal ([conditions for phase equilibrium](conditions-for-phase-equilibrium.md)). Along an isotherm $\dd\mu = v\,\dd p$, so

$$
\mu_g - \mu_l = \int_l^g v\,\dd p = 0
$$

integrated along the van der Waals curve. Integrating by parts, this is equivalent to

$$
\int_{V_l}^{V_g}p_\text{vdW}(V)\,\dd V = p_\text{v}\,(V_g - V_l)
$$

The horizontal line at $p_\text{v}$ must cut the loop so that the two areas between it and the curve are **equal**.

![Maxwell construction: the coexistence pressure is the horizontal line that cuts the van der Waals loop into two equal areas.](../../../figures/thermodynamics/thermodynamic-phase-transitions/maxwell-construction.svg)

## Metastable and unstable parts

- Between the coexistence points and the extrema of the loop, the van der Waals curve describes **metastable** states: supersaturated vapour (on the gas side) and superheated or stretched liquid (on the liquid side). They are realized in clean systems: cloud chambers detect particles through droplets condensing on ions in supersaturated vapour; bubble chambers use superheated liquid.
- Between the two extrema, the **spinodal** points, the states are absolutely unstable.

## The coexistence dome

Repeating the construction at each temperature gives the coexistence pressure $p_\text{v}(T)$ and the volumes $V_l(T)$, $V_g(T)$, which trace the dome in the $p$–$V$ plane. As $T \to T_c$ the two volumes merge at the critical point. The lever rule gives the fraction of liquid at a volume $V$ inside the dome: $x_l = (V_g - V)/(V_g - V_l)$.

## Generality

The same construction applies to any mean-field theory with a loop: it replaces a non-convex free energy by its convex envelope, the common-tangent construction on the free energy $F(V)$.
