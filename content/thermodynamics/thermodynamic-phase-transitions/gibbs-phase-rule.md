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
Pure water and its vapour can coexist at many temperatures, but once the temperature is chosen, the pressure is no longer ours to choose. Add ice and even the temperature is taken away: the three coexist at one point only. Dissolve salt and some freedom comes back. How many quantities can be set at will? The **Gibbs phase rule** answers by plain counting. The picture to keep in mind is a set of knobs, one for each intensive variable, and of ties between them: every new phase adds more ties than knobs.

## Statement

For a system in equilibrium with $C$ independent components and $P$ coexisting phases,

$$
F = C - P + 2 .
$$

- A **phase** is a uniform part of the system. A gas mixture is one phase; oil and water are two; ten ice cubes count as one.
- The number of **components** $C$ is the smallest number of substances from which every phase can be made up.
- The number of **degrees of freedom** $F$ is how many *intensive* variables (temperature, pressure, compositions) can be varied independently without changing the number of phases.

All three are pure numbers. The $2$ stands for temperature and pressure. If the pressure is held fixed, one degree of freedom is spent and the rule becomes $F' = C - P + 1$.

## Derivation

Describe each phase by its temperature, its pressure and its composition. The composition is given by $C$ mole fractions, but they add up to $1$, so $C - 1$ are independent. Each phase has $2 + (C - 1) = C + 1$ variables, and $P$ phases together have

$$
P(C + 1) \quad\text{variables.}
$$

At equilibrium these are tied by the [conditions for phase equilibrium](conditions-for-phase-equilibrium.md). A quantity that is equal in $P$ phases gives $P - 1$ equations:

- equal temperature: $P - 1$;
- equal pressure: $P - 1$;
- equal chemical potential of each component: $C(P - 1)$.

That makes $(P - 1)(C + 2)$ equations. Each independent equation removes one freedom, so

$$
F = P(C + 1) - (P - 1)(C + 2) = PC + P - PC - 2P + C + 2 = C - P + 2 .
$$

If a component is absent from some phase, as salt is from ice, the rule still holds. That phase has one variable fewer, and there is also one equation fewer, because the chemical potential of the missing component need not match.

The argument uses no property of the substances. It does assume that the equations are independent, that the interfaces are flat, that all phases share one temperature and one pressure, and that no other variable, such as a magnetic field, matters.

## One component

With $C = 1$ the rule gives $F = 3 - P$, which is the anatomy of a $p$–$T$ [phase diagram](phase-diagrams.md).

| Phases $P$ | Freedom $F$ | In the diagram |
|---|---|---|
| 1 | 2 | a region: choose $T$ and $p$ |
| 2 | 1 | a curve: choose $T$, and $p$ follows |
| 3 | 0 | a point: the triple point |

Four phases would need $F = -1$, more equations than unknowns. A pure substance can have many triple points, as water does with its many forms of ice, but no stable point where four phases meet has to be expected.

**Check.** At $25^\circ\mathrm{C}$ water and its vapour coexist at $3.17\unit{kPa}$ and at no other pressure, as $F = 1$ requires. Compress the vapour at that temperature and it condenses at constant pressure until one phase is gone. Only then, with $F = 2$, can the pressure rise.

## Two components: salt and water

Water and sodium chloride make $C = 2$, so $F = 4 - P$. The figure is drawn at a pressure of one atmosphere, with no vapour phase, so the freedom left in each part of it is $F' = 3 - P$.

![Temperature against salt content for water and sodium chloride at one atmosphere. A solution alone has two degrees of freedom left, temperature and composition. Ice with solution has one: at −10 °C (dotted line) the solution must contain 14.1 per cent of salt. At the eutectic point (diamond), 23.3 per cent and −21.1 °C, ice, solution and the solid hydrohalite coexist and nothing can be varied.](../../../figures/thermodynamics/thermodynamic-phase-transitions/salt-water-phase-diagram.svg)

- **Solution alone**, $F' = 2$: temperature and concentration are both free.
- **Ice and solution**, $F' = 1$: choosing the temperature fixes the concentration of the solution, which lies on the freezing curve. Read the other way, the concentration fixes the freezing point, the subject of [colligative properties](../open-and-chemical-systems/colligative-properties.md).
- **Ice, solution and hydrohalite** ($\mathrm{NaCl\cdot2H_2O}$, the solid that crystallizes in the cold), $F' = 0$: this is the **eutectic point**, at $-21.1^\circ\mathrm{C}$ and $23.3\%$ salt by mass. If vapour is present as well, $P = 4$ and the full rule gives $F = 0$ without fixing the pressure by hand.

**Worked example.** Cool $1.00\unit{kg}$ of a $10\%$ salt solution, which holds $100\unit{g}$ of salt. Freezing starts near $-6.6^\circ\mathrm{C}$, and the ice that forms is pure water. At $-10^\circ\mathrm{C}$ there are two phases, so $F' = 1$: with the temperature chosen, the solution *must* contain $14.1\%$ salt. All the salt is still in it, so its mass is

$$
m_\text{solution} = \frac{100\unit{g}}{0.141} = 709\unit{g}, \qquad m_\text{ice} = 291\unit{g} .
$$

A sample with $5\%$ salt at the same temperature would have the same solution concentration and more ice. At $-21.1^\circ\mathrm{C}$ the solution has reached $23.3\%$ and weighs $429\unit{g}$. Now hydrohalite appears as a third phase, $F' = 0$, and the temperature stays fixed until all the liquid has frozen. Below the eutectic temperature no liquid is stable, so salt cannot melt ice there, however much is spread.

## Counting components when reactions occur

If the substances can react, their numbers are not independent. With $N$ chemical species, $R$ independent reactions and $K$ extra restrictions on the composition *within a phase*,

$$
C = N - R - K .
$$

Each reaction adds one equation, the condition of [chemical equilibrium](../open-and-chemical-systems/chemical-equilibrium.md).

- **Limestone in a closed vessel:** $\mathrm{CaCO_3 \rightleftharpoons CaO + CO_2}$. Here $N = 3$, $R = 1$, so $C = 2$. There are two solids and a gas, $P = 3$, and $F = 1$: at each temperature the carbon dioxide has a definite pressure. The equal amounts of $\mathrm{CaO}$ and $\mathrm{CO_2}$ are not a restriction of type $K$, because they are in different phases.
- **Solid ammonium chloride** heated in vacuum gives $\mathrm{NH_3}$ and $\mathrm{HCl}$ in equal amounts in the *same* gas. Now $K = 1$, so $C = 3 - 1 - 1 = 1$, and with $P = 2$ again $F = 1$. If extra $\mathrm{HCl}$ is added, the restriction goes, $C = 2$ and $F = 2$.

## Common mistakes and limits

- **Counting amounts as freedoms.** $F$ concerns intensive variables only. At the triple point of water $F = 0$, yet the *proportions* of ice, water and vapour can still vary.
- **Counting pieces as phases.** Crushing a crystal does not change $P$.
- **Forgetting the air.** Water open to the atmosphere is not a one-component system. That is why liquid water at $20^\circ\mathrm{C}$ can sit under a total pressure of one atmosphere, far above its vapour pressure, with vapour in the air above it.
- **Applying it out of equilibrium.** Diamond and graphite can lie side by side for ages at room conditions, but not in equilibrium.
- **Critical points.** There two phases become identical, which adds conditions beyond the counting above. For a pure substance the critical point is an isolated point although $C - P + 2$ is not zero.

## Connections

The rule generalizes the counting in [conditions for phase equilibrium](conditions-for-phase-equilibrium.md). It says how many variables are free, not what the values are: the slope of a two-phase curve comes from the [Clausius–Clapeyron equation](clausius-clapeyron-equation.md), and the composition of phases from the [chemical potentials](../open-and-chemical-systems/chemical-potential.md). Metallurgists and geologists use it to judge whether the phases found together in an alloy or a rock can be in equilibrium.
