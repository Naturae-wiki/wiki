---
id: general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition
title: "Reaction quotient and equilibrium composition"
summary: "Comparing the reaction quotient with the equilibrium constant to find the direction of a reaction, and solving for the composition at equilibrium."
prerequisites: [general-chemistry/chemical-reactions/stoichiometry, thermodynamics/open-and-chemical-systems/chemical-equilibrium]
tags: [chemical-equilibrium, reaction-quotient, equilibrium-constant, ice-table]
aliases: ["quoziente di reazione", "composizione all'equilibrio", "costante di equilibrio"]
references:
  - title: "Chemistry 2e, Equilibrium Constants"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68798/index.cnxml
    license: CC-BY-4.0
    note: "Definition of Q and K, comparison of Q with K, relation between the pressure and concentration constants, combination of equilibria."
  - title: "Chemistry 2e, Equilibrium Calculations"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68801/index.cnxml
    license: CC-BY-4.0
    note: "Tables of initial, change and equilibrium values; constant for nitrogen monoxide at 2000 °C."
  - title: "Chemistry 2e, Shifting Equilibria: Le Châtelier's Principle"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68799/index.cnxml
    license: CC-BY-4.0
    note: "Value K = 50.0 at 400 °C for hydrogen iodide used in the first example."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Mix some reactants and products in a flask and ask two questions. Which way will the reaction go? And what will the flask contain when it has finished? Both answers come from comparing two numbers. The **reaction quotient** $Q$ describes the mixture as it is now; the **equilibrium constant** $K$ is the value that $Q$ takes at equilibrium, at the same temperature. If $Q$ is too small, more product forms and $Q$ rises; if it is too large, product turns back into reactant and $Q$ falls.

$Q$ is like a reading on an instrument and $K$ is the mark on the dial toward which the needle moves. The mixture may start on either side of the mark.

## Definition of the reaction quotient

Write the reaction as $\sum_i \nu_i \mathrm{A}_i = 0$, with $\nu_i$ positive for products and negative for reactants. Then

$$
Q = \prod_i a_i^{\nu_i}
$$

Here $a_i$ is the **activity** of species $i$, a number without units that measures how much the species counts in the equilibrium. In the simplest models it is

- for a gas in an ideal mixture, $a_i = p_i/p^\circ$, with $p_i$ the partial pressure and $p^\circ = 1\unit{bar}$;
- for a solute in an ideal dilute solution, $a_i = c_i/c^\circ$, with $c^\circ = 1\unit{mol/L}$;
- for a pure solid or a pure liquid, $a_i = 1$ to a good approximation at ordinary pressures, and also for the solvent of a dilute solution.

For a general reaction $a\mathrm{A} + b\mathrm{B} \rightleftharpoons c\mathrm{C} + d\mathrm{D}$ between solutes,

$$
Q = \frac{([\mathrm C]/c^\circ)^c\,([\mathrm D]/c^\circ)^d}{([\mathrm A]/c^\circ)^a\,([\mathrm B]/c^\circ)^b}
$$

where $[\mathrm A]$ is a concentration in $\mathrm{mol/L}$. Products stand above, reactants below, each raised to its coefficient. The factors $c^\circ$ are often left out in writing, and then the numbers in $\mathrm{mol/L}$ must be used. Since solids do not appear, $\mathrm{CaCO_3(s) \rightleftharpoons CaO(s) + CO_2(g)}$ has $Q = p_{\mathrm{CO_2}}/p^\circ$, whatever the amounts of the two solids, as long as both are present.

## Why comparing Q with K gives the direction

In a mixture at constant $T$ and $p$ the reaction runs in the direction that lowers $G$. The slope of $G$ with the extent of reaction $\xi$ is, from [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md),

$$
\Delta_r G = \frac{\dd G}{\dd \xi} = \sum_i \nu_i \mu_i
$$

The [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) of each species depends on its activity, $\mu_i = \mu_i^\circ + RT\ln a_i$. Insert this and use $\nu\ln a = \ln a^{\nu}$:

$$
\Delta_r G = \sum_i \nu_i\mu_i^\circ + RT\sum_i \ln a_i^{\nu_i} = \Delta_r G^\circ + RT\ln Q
$$

At equilibrium $\Delta_r G = 0$ and $Q$ has the value called $K$, so $\Delta_r G^\circ = -RT\ln K$. Putting this back,

$$
\Delta_r G = RT\ln\frac{Q}{K}
$$

The sign of the logarithm settles the direction:

- $Q < K$: $\Delta_r G < 0$, net reaction forward, toward the products;
- $Q > K$: $\Delta_r G > 0$, net reaction backward, toward the reactants;
- $Q = K$: $\Delta_r G = 0$, equilibrium.

In this expression $\Delta_r G^\circ$, and hence $K$, depends on the temperature and on how the equation is written, not on the composition. At equilibrium the molecules still react, but in both directions at equal rates.

## Which constant, for which equation

The value of $K$ belongs to one written equation. Because $K$ is a product of powers:

- reversing the equation gives $1/K$;
- multiplying all coefficients by $n$ gives $K^n$;
- adding two equations gives the product $K_1K_2$.

For gases one can use partial pressures ($K_p$) or concentrations ($K_c$). Since $p_i = c_iRT$ for an ideal gas, each factor $p_i/p^\circ$ equals $(c_i/c^\circ)(c^\circ RT/p^\circ)$, and therefore

$$
K_p = K_c\left(\frac{c^\circ RT}{p^\circ}\right)^{\Delta\nu}
$$

with $\Delta\nu$ the change in the number of moles of gas. The two are equal when $\Delta\nu = 0$.

## Worked example: hydrogen iodide

At $400\,^\circ\mathrm{C}$ the reaction $\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}$ has $K_c = 50.0$. A flask holds $0.020\unit{mol/L}$ of $\mathrm{H_2}$, $0.010\unit{mol/L}$ of $\mathrm{I_2}$ and $0.050\unit{mol/L}$ of $\mathrm{HI}$.

**Direction.**

$$
Q = \frac{0.050^2}{0.020\times0.010} = 12.5 < 50.0
$$

The reaction goes forward, although $\mathrm{HI}$ is already the most abundant species. The driving force is $\Delta_r G = RT\ln(12.5/50.0) = -7.8\unit{kJ/mol}$.

**Balance table.** [Stoichiometry](../chemical-reactions/stoichiometry.md) ties all the changes to one unknown $x$:

| in mol/L | $\mathrm{H_2}$ | $\mathrm{I_2}$ | $\mathrm{HI}$ |
|---|---|---|---|
| initial | $0.020$ | $0.010$ | $0.050$ |
| change | $-x$ | $-x$ | $+2x$ |
| equilibrium | $0.020-x$ | $0.010-x$ | $0.050+2x$ |

**Equation.**

$$
\frac{(0.050+2x)^2}{(0.020-x)(0.010-x)} = 50.0
$$

Multiplying out gives $46.0x^2 - 1.70x + 0.0075 = 0$, with roots $x = 0.0051$ and $x = 0.0318$. Concentrations cannot be negative, so $x$ must lie between $-0.025$ and $0.010$, and only the first root is possible. The equilibrium concentrations are $[\mathrm{H_2}] = 0.0149$, $[\mathrm{I_2}] = 0.0049$ and $[\mathrm{HI}] = 0.0602\unit{mol/L}$.

**Check.** With unrounded values the quotient is $0.06024^2/(0.01488\times0.00488) = 50.0$.

![Reaction quotient on a logarithmic scale against the change x for the mixture of the example. Q rises steadily from zero, when no HI is left, to infinity, when iodine runs out, and crosses the dashed line Q = K once, at x = 0.0051 mol/L. The start, Q = 12.5, lies to the left of the crossing, so the reaction goes forward.](../../../figures/general-chemistry/equilibrium-acids-and-bases/reaction-quotient-along-the-reaction.svg)

The figure shows why exactly one root makes sense. As $x$ grows, every product factor increases and every reactant factor decreases, so $Q$ rises steadily from zero to infinity and meets $K$ once.

## The same end from either side

The equilibrium composition depends on the temperature, on the volume and on how many atoms of each element the flask contains, not on how they were combined at the start. Suppose all the $\mathrm{HI}$ of the example had first been taken apart into the elements. The flask would then hold $0.045\unit{mol/L}$ of $\mathrm{H_2}$, $0.035\unit{mol/L}$ of $\mathrm{I_2}$ and no $\mathrm{HI}$, so $Q = 0$. Solving $(2x)^2 = 50.0\,(0.045-x)(0.035-x)$ gives $x = 0.0301$, and the final concentrations are again $0.0149$, $0.0049$ and $0.0602\unit{mol/L}$. In the figure this start is the left end of the same curve.

This freedom is useful in calculations. One may choose any convenient starting point on the curve, even an imaginary one, provided it is reached by the stoichiometry of the reaction. Experimentally it gives a test for true equilibrium: mixtures prepared from the two sides must end with the same value of $Q$. If they do not, the reaction has merely become too slow to follow.

## When K is small: an approximation and its test

At $2000\,^\circ\mathrm{C}$ the reaction $\mathrm{N_2(g) + O_2(g) \rightleftharpoons 2NO(g)}$ has $K_c = 4.1\times10^{-4}$. Start with $0.030\unit{mol/L}$ of $\mathrm{N_2}$ and $0.010\unit{mol/L}$ of $\mathrm{O_2}$. Little will react, so try $0.030 - x \approx 0.030$ and $0.010 - x \approx 0.010$:

$$
(2x)^2 \approx 4.1\times10^{-4}\times0.030\times0.010, \qquad x \approx 1.75\times10^{-4}
$$

The neglected $x$ is $1.8\%$ of the smaller initial concentration. A common rule accepts up to $5\%$. The full quadratic gives $x = 1.73\times10^{-4}$, so the shortcut errs by about $1\%$, and $[\mathrm{NO}] = 3.5\times10^{-4}\unit{mol/L}$.

If $K$ is very large, first let the reaction run completely until the limiting reactant is used up, then treat the small return from the products as the unknown. The approximation always neglects a small quantity *next to a larger one*; it never sets $x$ itself to zero.

## Common mistakes and limits

- **Confusing $\Delta_r G$ with $\Delta_r G^\circ$.** The direction depends on the first. A reaction with $K < 1$ still goes forward if $Q$ is smaller still.
- **Reading $K$ as a speed.** A huge $K$ says nothing about the time needed.
- **Taking $K > 1$ to mean "more product than reactant".** With $\Delta\nu \neq 0$ the ratio depends on the total concentration as well.
- **Forgetting the coefficients** both as exponents and in the row of changes.
- **Mixing constants**: $K_p$ with concentrations, or a $K$ for another way of writing the equation.
- **Ideal behaviour.** In concentrated ionic solutions or at high pressures the activity differs from $c_i/c^\circ$ or $p_i/p^\circ$, and results from bare concentrations are approximate.

## Connections

The page puts numbers into the condition of [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md), while the [law of mass action](../../thermodynamics/open-and-chemical-systems/law-of-mass-action.md) treats $K$ itself and its dependence on temperature. *Le Chatelier's principle* uses the comparison of $Q$ with $K$ to predict how a disturbed equilibrium responds. The same table of changes serves for *weak acids*, *solubility equilibria*, *complexes* and *extraction*, and $\Delta_r G = \Delta_r G^\circ + RT\ln Q$ leads directly to the *Nernst equation*.
