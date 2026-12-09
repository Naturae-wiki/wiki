---
id: thermodynamics/open-and-chemical-systems/chemical-equilibrium
title: "Chemical equilibrium"
summary: "Equilibrium of reactions, affinity and the condition sum nu_i mu_i = 0."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-potential]
tags: [thermodynamics, chemistry, equilibrium]
aliases: [equilibrio chimico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A chemical reaction at fixed temperature and pressure proceeds until the Gibbs free energy of the mixture reaches its minimum. The condition is a simple relation among the chemical potentials of the species.

## Extent of reaction

Write a reaction as $\sum_i\nu_iA_i = 0$, with stoichiometric coefficients $\nu_i$ negative for reactants and positive for products. For example $\mathrm{N_2} + 3\mathrm{H_2} \rightleftharpoons 2\mathrm{NH_3}$ has $\nu = (-1, -3, +2)$. As the reaction advances, all amounts change together: $\dd n_i = \nu_i\,\dd\xi$, where $\xi$ is the **extent of reaction**.

## Equilibrium condition

At fixed $T$ and $p$,

$$
\frac{\dd G}{\dd\xi} = \sum_i\nu_i\mu_i
$$

The negative of this quantity is the **affinity** $\mathcal A$. The reaction proceeds forward when $\mathcal A > 0$ ($\dd G/\dd\xi < 0$), backward when $\mathcal A < 0$, and is at equilibrium when

$$
\sum_i\nu_i\mu_i = 0
$$

the same form as the condition for phase equilibrium, which is the special case of a "reaction" turning one phase into another.

![Gibbs free energy of a reacting mixture as a function of the extent of reaction: equilibrium is at the minimum, where $\sum\nu_i\mu_i = 0$.](../../../figures/thermodynamics/open-and-chemical-systems/reaction-gibbs.svg)

## Why reactions do not go to completion

Even if the products have lower standard Gibbs energy than the reactants, $G$ of the mixture has a minimum at an intermediate composition, because the [entropy of mixing](entropy-of-mixing.md) makes the curve dip below the straight line joining pure reactants and pure products. Equilibrium compositions are given by the [law of mass action](law-of-mass-action.md).

## Le Chatelier's principle

If an equilibrium is disturbed, it shifts to partly undo the disturbance: increasing the pressure favours the side with fewer gas molecules (ammonia synthesis: 4 moles of gas give 2, so high pressure helps); raising the temperature favours the endothermic direction. Both follow from the dependence of the equilibrium constant on $T$ and $p$ and from the [stability conditions](../thermodynamic-potentials/stability-conditions.md).

## Rates are a different question

Thermodynamics says where a reaction will end, not how fast it gets there. Diamond is thermodynamically unstable relative to graphite at room conditions but survives for geological times because the conversion is extremely slow. Catalysts speed up reactions without changing the equilibrium.
