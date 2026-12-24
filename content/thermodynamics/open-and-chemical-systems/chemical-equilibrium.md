---
id: thermodynamics/open-and-chemical-systems/chemical-equilibrium
title: "Chemical equilibrium"
summary: "Equilibrium of reactions, affinity and the condition sum nu_i mu_i = 0."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-potential]
tags: [thermodynamics, chemistry, equilibrium]
aliases: [equilibrio chimico]
references:
  - title: "Chemical equilibrium"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chemical_equilibrium"
    license: "CC-BY-SA-4.0"
    note: "Minimum of the Gibbs energy against extent of reaction, role of the entropy of mixing, and the reaction quotient."
  - title: "Dinitrogen tetroxide"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dinitrogen_tetroxide"
    license: "CC-BY-SA-4.0"
    note: "Enthalpy of dissociation and standard molar entropy."
  - title: "Nitrogen dioxide"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nitrogen_dioxide"
    license: "CC-BY-SA-4.0"
    note: "Standard molar entropy and colours of the two gases."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Seal some brown nitrogen dioxide in a glass tube and part of it turns into colourless dinitrogen tetroxide. Start with the tetroxide instead, and part of it turns brown. At the same temperature and pressure both tubes end with the same mixture. A reaction does not run until something is used up; it runs until it reaches **chemical equilibrium**, a composition from which neither direction leads downhill. The picture to keep in mind is a ball in a valley: the height is the Gibbs free energy $G$, the horizontal position is how far the reaction has gone, and the ball settles at the bottom from either side. This page finds the condition for the bottom, shows why it lies between the pure ends, and works out how it moves.

## Extent of reaction

Write a reaction as $\sum_i\nu_iA_i = 0$, where the $A_i$ are the species and the **stoichiometric coefficients** $\nu_i$ are negative for reactants and positive for products. For $\mathrm{N_2} + 3\mathrm{H_2} \rightleftharpoons 2\mathrm{NH_3}$ they are $-1$, $-3$ and $+2$. The amounts $n_i$, in moles, cannot change independently. All follow a single variable, the **extent of reaction** $\xi$, also in moles:

$$
\dd n_i = \nu_i\,\dd\xi .
$$

When $\xi$ grows by $1\unit{mol}$, one mole of N₂ and three of H₂ disappear and two of NH₃ appear.

## The equilibrium condition

At fixed temperature $T$ and pressure $p$, the direction of change is set by the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md), which can only decrease. For a mixture $\dd G = -S\,\dd T + V\,\dd p + \sum_i\mu_i\,\dd n_i$, with $\mu_i$ the [chemical potential](chemical-potential.md) of species $i$ in $\mathrm{J/mol}$. Setting $\dd T = \dd p = 0$ and inserting $\dd n_i$,

$$
\dd G = \Big(\sum_i\nu_i\mu_i\Big)\dd\xi, \qquad \mathcal A = -\left(\frac{\partial G}{\partial\xi}\right)_{T,p} = -\sum_i\nu_i\mu_i .
$$

The quantity $\mathcal A$, in $\mathrm{J/mol}$, is the **affinity**: the downhill slope of $G$. Since $\dd G = -\mathcal A\,\dd\xi$ must be negative, the reaction runs forward when $\mathcal A > 0$ and backward when $\mathcal A < 0$. It is in equilibrium when

$$
\sum_i\nu_i\mu_i = 0 .
$$

For the ammonia reaction this says $\mu_{\mathrm{N_2}} + 3\mu_{\mathrm{H_2}} = 2\mu_{\mathrm{NH_3}}$: what goes in has the same chemical potential as what comes out. A change of phase is the special case with one species on each side, and gives $\mu_1 = \mu_2$, the [condition for phase equilibrium](../thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md).

The condition does not depend on keeping $T$ and $p$ fixed. At fixed $T$ and $V$ the same argument with the Helmholtz free energy gives the same sum.

## Worked example: nitrogen tetroxide

Take $\mathrm{N_2O_4} \rightleftharpoons 2\mathrm{NO_2}$ at $298.15\unit{K}$, both as ideal gases, starting from $1\unit{mol}$ of N₂O₄. The standard enthalpy of reaction is $\Delta_rH^\circ = +57.23\unit{kJ/mol}$, and the standard entropies are $304.29$ for N₂O₄ and $240.1\unit{J/(mol\,K)}$ for NO₂. So

$$
\Delta_rS^\circ = 2\times240.1 - 304.29 = 175.9\unit{J/(mol\,K)}, \qquad \Delta_rG^\circ = 57.23 - 298.15\times0.1759 = 4.78\unit{kJ/mol} .
$$

At extent $\xi$ (in moles) there are $1 - \xi$ of N₂O₄ and $2\xi$ of NO₂, in total $1 + \xi$. Each ideal gas has $\mu_i = \mu_i^\circ + RT\ln(p_i/p^\circ)$, with $R = 8.314\unit{J/(mol\,K)}$, $p_i$ its partial pressure and $p^\circ = 1\unit{bar}$. The affinity becomes

$$
\mathcal A = -\Delta_rG^\circ - RT\ln Q, \qquad Q = \frac{(p_{\mathrm{NO_2}}/p^\circ)^2}{p_{\mathrm{N_2O_4}}/p^\circ} = \frac{4\xi^2}{1 - \xi^2}\,\frac{p}{p^\circ} .
$$

At $\xi = 0.10$ and $1\unit{bar}$, $Q = 0.0404$ and $\mathcal A = -4.78 + 7.95 = +3.17\unit{kJ/mol}$: more N₂O₄ dissociates. Equilibrium requires $\mathcal A = 0$, so $Q = e^{-\Delta_rG^\circ/(RT)} = 0.145$. Calling this number $K$ and solving for $\xi$,

$$
\xi = \sqrt{\frac{K}{K + 4p/p^\circ}} = \sqrt{\frac{0.145}{4.145}} = 0.187 .
$$

About $19\,\%$ of the tetroxide is dissociated, and $2\xi/(1 + \xi) = 32\,\%$ of the molecules are NO₂. That $Q$ has a fixed value at equilibrium is the [law of mass action](law-of-mass-action.md), which has a page of its own.

## Why reactions stop halfway

Here $\Delta_rG^\circ$ is positive, so pure NO₂ has a *higher* Gibbs energy than pure N₂O₄. Why does any form at all? Because the products do not stay apart from the reactants.

![Left: Gibbs energy of 1 mol of nitrogen tetroxide dissociating at 298 K and 1 bar against the extent of reaction. Without mixing it would follow the dotted straight line; the entropy of mixing lowers it to the solid curve, with its minimum at 0.19 mol. Right: affinity, the downhill slope of that curve, at 1 bar (solid) and 10 bar (dashed). Equilibrium is where it crosses zero; pressure moves it to the left.](../../../figures/thermodynamics/open-and-chemical-systems/dissociation-gibbs-and-affinity.svg)

If the two gases were kept separate, each at $1\unit{bar}$, $G$ would follow the dotted line and its lowest point would be at one end. The [entropy of mixing](entropy-of-mixing.md) adds the negative term $RT\sum_in_i\ln x_i$, with $x_i$ the mole fractions, and bends the line into a valley. At the minimum the straight line contributes $+0.90\unit{kJ}$ and mixing $-1.83\unit{kJ}$, in total $-0.94\unit{kJ}$.

This holds for every reaction in a single gas or solution. As $\xi \to 0$ the chemical potential of a missing product tends to $-\infty$, so $\mathcal A \to +\infty$, and at the other end $\mathcal A \to -\infty$. The minimum always lies inside, though it can be extremely close to one end. When the reactants or products are *separate pure phases*, such as ice and water, there is no mixing term, and one side can disappear completely.

![Gibbs free energy of a reacting mixture as a function of the extent of reaction: equilibrium is at the minimum, where $\sum\nu_i\mu_i = 0$.](../../../figures/thermodynamics/open-and-chemical-systems/reaction-gibbs.svg)

The second figure shows the opposite case, with products lower than reactants: the valley then lies on the product side.

## How the equilibrium moves

Change $T$ and $p$ slightly and let the mixture adjust so that $\mathcal A$ stays zero. Because $\partial\mu_i/\partial T$ and $\partial\mu_i/\partial p$ are minus the partial molar entropy and plus the partial molar volume,

$$
\dd\mathcal A = \Delta_rS\,\dd T - \Delta_rV\,\dd p - G''\,\dd\xi = 0, \qquad G'' = \left(\frac{\partial^2G}{\partial\xi^2}\right)_{T,p} > 0 ,
$$

where $\Delta_rS$ and $\Delta_rV$ are the changes of entropy and volume per mole of reaction. $G''$ is positive because $G$ has a minimum. At equilibrium $\Delta_rG = 0$, so $\Delta_rS = \Delta_rH/T$, and

$$
\left(\frac{\partial\xi}{\partial T}\right)_p = \frac{\Delta_rH}{T\,G''}, \qquad \left(\frac{\partial\xi}{\partial p}\right)_T = -\frac{\Delta_rV}{G''} .
$$

This is **Le Chatelier's principle** in exact form. Heating favours the direction that absorbs heat; compression favours the side with the smaller volume, for gases the one with fewer molecules. For N₂O₄, raising the pressure to $10\unit{bar}$ lowers $\xi$ from $0.19$ to $0.06$. Heating to $323\unit{K}$ at $1\unit{bar}$ raises it to $0.42$, if $\Delta_rH^\circ$ and $\Delta_rS^\circ$ are taken as constant, and the tube turns visibly browner.

## Common mistakes

- **Confusing equilibrium with speed.** Diamond has a higher $G$ than graphite at room conditions but survives for geological times. A catalyst speeds up both directions equally and leaves the equilibrium where it was.
- **Thinking the reaction has stopped.** Molecules keep reacting both ways at equal rates.
- **Reading $\Delta_rG^\circ > 0$ as "does not react".** It refers to separate substances at standard pressure. The sign of $\mathcal A$ at the *actual* composition decides.
- **Using Le Chatelier's principle as a slogan.** An inert gas added at constant volume leaves the partial pressures, and so the equilibrium of ideal gases, unchanged. Added at constant pressure it dilutes them and favours the side with more molecules.

## Connections

The page builds on the chemical potential. The sign of $G''$ is one of the [stability conditions](../thermodynamic-potentials/stability-conditions.md), and near equilibrium the affinity is the force that drives the reaction in [entropy production](../irreversible-thermodynamics/entropy-production.md).
