---
id: thermodynamics/open-and-chemical-systems/law-of-mass-action
title: "Law of mass action"
summary: "Equilibrium constants for gas reactions and van 't Hoff's equation."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-equilibrium]
tags: [thermodynamics, chemistry, equilibrium]
aliases: [legge di azione di massa, "legge dell'azione di massa"]
references:
  - title: "Law of mass action"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Law_of_mass_action"
    license: "CC-BY-SA-4.0"
    note: "Proposal by Guldberg and Waage in 1864; the derivation from rates holds only for single-step reactions."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Mix nitrogen, hydrogen and ammonia in any proportions, let them react, and measure what is left. The amounts differ from one experiment to the next, but one particular combination of them always comes out with the same value, as long as the temperature is the same. That regularity is the **law of mass action**, proposed by Cato Guldberg and Peter Waage in 1864. Its constant condenses everything about the substances that matters for the equilibrium into a single number. The picture to keep in mind is a balance with several weights that may be shifted among the pans in many ways, but where each shift must be compensated by the others. This page derives the law for ideal gases, shows how the constant changes with temperature, and uses it to see why ammonia is made under great pressure.

## Statement

Write a reaction as $\sum_i\nu_iA_i = 0$, with stoichiometric coefficients $\nu_i$ negative for reactants and positive for products. For ideal gases with partial pressures $p_i$, in chemical equilibrium at temperature $T$,

$$
\prod_i\left(\frac{p_i}{p^\circ}\right)^{\nu_i} = K(T) .
$$

Here $p^\circ = 1\unit{bar}$ is the standard pressure, and $K$, a pure number, is the **equilibrium constant**. For $\mathrm{N_2} + 3\mathrm{H_2} \rightleftharpoons 2\mathrm{NH_3}$,

$$
K = \frac{(p_{\mathrm{NH_3}}/p^\circ)^2}{(p_{\mathrm{N_2}}/p^\circ)\,(p_{\mathrm{H_2}}/p^\circ)^3} .
$$

Products stand above, reactants below, each to the power with which it appears in the reaction. $K$ depends on temperature, but not on the total pressure or on the initial amounts.

## Derivation

The condition of [chemical equilibrium](chemical-equilibrium.md) is $\sum_i\nu_i\mu_i = 0$. In a mixture of ideal gases each species has the [chemical potential](chemical-potential.md) $\mu_i = \mu_i^\circ(T) + RT\ln(p_i/p^\circ)$, in $\mathrm{J/mol}$, with $R = 8.314\unit{J/(mol\,K)}$. Substitute:

$$
\sum_i\nu_i\mu_i^\circ + RT\sum_i\nu_i\ln\frac{p_i}{p^\circ} = 0 .
$$

The first sum depends on temperature alone. It is the **standard reaction Gibbs energy**, $\Delta_rG^\circ = \sum_i\nu_i\mu_i^\circ$: the change of $G$ per mole of reaction when separate reactants at $1\unit{bar}$ become separate products at $1\unit{bar}$. In the second sum, $\nu_i\ln y = \ln y^{\nu_i}$, and a sum of logarithms is the logarithm of a product. So

$$
RT\ln\prod_i\left(\frac{p_i}{p^\circ}\right)^{\nu_i} = -\Delta_rG^\circ \quad\Longrightarrow\quad K(T) = \exp\left(-\frac{\Delta_rG^\circ}{RT}\right) .
$$

**Check.** $\Delta_rG^\circ$ and $RT$ are both in joules per mole, so the exponent is a pure number.

Away from equilibrium the same product, formed with the actual pressures, is the *reaction quotient* $Q$. If $Q < K$ the reaction runs forward, if $Q > K$ backward, until $Q = K$.

There is also a well-known argument from speeds: at equilibrium the forward and backward rates are equal. If each rate is proportional to a product of concentrations, their ratio gives $K$. But rates are sure to have this simple form only for reactions that take place in a single step. The thermodynamic derivation needs no knowledge of the mechanism.

## Reading the constant

- If $\Delta_rG^\circ < 0$, then $K > 1$; if $\Delta_rG^\circ > 0$, then $K < 1$. A positive value does not forbid the reaction: it only means less product at equilibrium.
- At $298\unit{K}$, $RT\ln10 = 5.7\unit{kJ/mol}$. Every $5.7\unit{kJ/mol}$ in $\Delta_rG^\circ$ changes $K$ by a factor of ten, so modest energies produce enormous ratios.
- $K$ belongs to the reaction *as written*. Halve all the coefficients and $K$ becomes $\sqrt K$. Reverse the reaction and it becomes $1/K$.

## Temperature: the van 't Hoff equation

Divide $\Delta_rG^\circ = \Delta_rH^\circ - T\,\Delta_rS^\circ$ by $T$ and differentiate, with $\Delta_rH^\circ$ and $\Delta_rS^\circ$ the standard enthalpy and entropy of reaction:

$$
\frac{\dd}{\dd T}\left(\frac{\Delta_rG^\circ}{T}\right) = -\frac{\Delta_rH^\circ}{T^2} + \frac1T\frac{\dd\Delta_rH^\circ}{\dd T} - \frac{\dd\Delta_rS^\circ}{\dd T} .
$$

At constant pressure $\dd H = C_p\,\dd T$ and $\dd S = C_p\,\dd T/T$ for each substance, so the last two terms cancel. Since $\ln K = -\Delta_rG^\circ/(RT)$,

$$
\frac{\dd\ln K}{\dd T} = \frac{\Delta_rH^\circ}{RT^2} .
$$

This is the **van 't Hoff equation**. For an endothermic reaction, $\Delta_rH^\circ > 0$, heating raises $K$; for an exothermic one it lowers it. If $\Delta_rH^\circ$ is nearly constant, integration gives

$$
\ln\frac{K_2}{K_1} = -\frac{\Delta_rH^\circ}{R}\left(\frac1{T_2} - \frac1{T_1}\right),
$$

so $\ln K$ against $1/T$ is a straight line. Its slope yields the reaction enthalpy without a calorimeter. The form is that of the integrated [Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md), where evaporation plays the part of the reaction.

![$\ln K$ versus $1/T$ for an exothermic and an endothermic reaction: straight lines with slope $-\Delta_rH^\circ/R$.](../../../figures/thermodynamics/open-and-chemical-systems/van-t-hoff.svg)

## Worked example: ammonia

For the reaction above, $\Delta_rH^\circ = -91.8\unit{kJ/mol}$ and $\Delta_rS^\circ = -198.1\unit{J/(mol\,K)}$ at $298\unit{K}$. Hence $\Delta_rG^\circ = -91.8 + 298.15\times0.1981 = -32.7\unit{kJ/mol}$ and

$$
K(298\unit{K}) = e^{32\,736/(8.314\times298.15)} = 5\times10^5 .
$$

The equilibrium favours ammonia, but the reaction is far too slow at room temperature. A catalyst of iron needs something like $700\unit{K}$ to work quickly. With constant $\Delta_rH^\circ$ the exponent changes by $11\,042\times(1/298.15 - 1/700) = 21.3$, so $K$ falls to $3\times10^{-4}$. Over so wide a range the enthalpy is not constant. Allowing for the heat capacities of the three gases, taken as constant, brings $K$ down further, to $6.9\times10^{-5}$.

![Left: base-10 logarithm of the equilibrium constant of ammonia synthesis against 1000/T, with constant reaction enthalpy (dashed) and with heat capacities included (solid). It falls from 5.7 at 298 K to −4.2 at 700 K. Right: ammonia at equilibrium against pressure from a mixture of one part nitrogen and three parts hydrogen, treated as ideal gases, at 600, 700 and 800 K. At 700 K and 200 bar it is 28 %.](../../../figures/thermodynamics/open-and-chemical-systems/ammonia-equilibrium.svg)

Now use the law. Start from one part nitrogen and three parts hydrogen, and let $x$ be the mole fraction of ammonia at equilibrium. The other gases keep the ratio 1 : 3, so $p_{\mathrm{N_2}} = \frac14(1 - x)p$ and $p_{\mathrm{H_2}} = \frac34(1 - x)p$. At $200\unit{bar}$ the solution is $x = 0.28$. **Check:** the partial pressures are $56$, $36$ and $108\unit{bar}$, and $56^2/(36\times108^3) = 6.9\times10^{-5}$, as required. At $1\unit{bar}$ the same equation gives only $x = 0.003$.

This is the logic of the Haber–Bosch process. Four molecules become two, so pressure pushes the reaction towards ammonia. $K$ itself is unchanged; what changes is the composition that satisfies it. At $200\unit{bar}$ the gases are no longer quite ideal, so $28\,\%$ is an estimate.

## In solution

For dilute solutes the partial pressures are replaced by concentrations $c_i$ divided by $c^\circ = 1\unit{mol/L}$. The solvent, nearly pure, is left out of the product, as are pure solids: their chemical potentials hardly change.

**Example: a weak acid.** Acetic acid splits as $\mathrm{HA} \rightleftharpoons \mathrm{H^+} + \mathrm{A^-}$ with $K_a = 1.75\times10^{-5}$ at $25^\circ\mathrm{C}$. If the total concentration is $0.10\unit{mol/L}$ and $y$ is that of H⁺, in $\mathrm{mol/L}$, then $y^2/(0.10 - y) = K_a$, whose positive root is $y = 1.31\times10^{-3}$. So $1.3\,\%$ of the molecules are split, and the pH is $2.88$. Diluted a hundred times, $12\,\%$ are split: with fewer particles per litre, recombination is rarer.

## Common mistakes

- **Leaving out $p^\circ$.** With pressures in pascals the number obtained is not $K$, unless the $\nu_i$ add up to zero. A tabulated $K$ belongs to its standard pressure, here $1\unit{bar}$.
- **Thinking that pressure or a catalyst changes $K$.** For ideal gases only temperature does. A catalyst speeds up both directions.
- **Reading a large $K$ as a fast reaction.** Ammonia at room temperature is the counterexample.
- **Using the ideal form at high density.** In dense gases or concentrated salt solutions, pressures and concentrations must be replaced by *fugacities* and *activities*.

## Connections

This page turns the condition of chemical equilibrium into numbers. The response of the composition to temperature and pressure is derived in general form there, as Le Chatelier's principle. The value of $\Delta_rG^\circ$ comes from tables of the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md).
