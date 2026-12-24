---
id: general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle
title: "Le Chatelier's principle"
summary: "How an equilibrium shifts when concentration, pressure or temperature changes, derived from the reaction quotient, and the cases where the verbal rule misleads."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition]
tags: [chemical-equilibrium, le-chatelier, reaction-quotient, van-t-hoff]
aliases: ["principio di Le Châtelier", "principio dell'equilibrio mobile", "principio di Le Chatelier-Braun"]
references:
  - title: "Chemistry 2e, Shifting Equilibria: Le Châtelier's Principle"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68799/index.cnxml
    license: CC-BY-4.0
    note: "Effects of concentration, volume, temperature and catalyst; enthalpy of dissociation of dinitrogen tetroxide, 57.20 kJ/mol."
  - title: "Chemistry 2e, Equilibrium Constants"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68798/index.cnxml
    license: CC-BY-4.0
    note: "Equilibrium concentrations of NO2 and N2O4 at 25 °C (giving K = 0.15) and Kc = 0.50 for ammonia at 400 °C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A mixture at equilibrium looks finished, but it can be set in motion again: add a substance, squeeze the container, warm it. **Le Chatelier's principle** is the rule of thumb for what follows: *an equilibrium that is disturbed shifts in the direction that partly counteracts the disturbance*. More reactant is partly consumed, compression favours the side with fewer gas molecules, and heating favours the direction that absorbs heat.

The sentence is easy to remember and easy to misuse, because "disturbance" and "counteract" are vague. Behind it stands an exact statement about two numbers. A disturbance changes either the [reaction quotient](reaction-quotient-and-equilibrium-composition.md) $Q$ or the equilibrium constant $K$, and the reaction then runs in the direction that makes them equal again. This page derives the usual rules from that comparison and shows where the words fail.

## The exact statement

For a reaction $\sum_i \nu_i\mathrm{A}_i = 0$ at constant temperature and pressure,

$$
\Delta_r G = RT\ln\frac{Q}{K}, \qquad Q = \prod_i a_i^{\nu_i}
$$

Here $a_i$ is the activity ($p_i/p^\circ$ for an ideal gas, $c_i/c^\circ$ for an ideal solute, $1$ for a pure solid or liquid), $R$ the gas constant and $T$ the temperature. The ratio $Q/K$ also gives the direction in a closed vessel of constant volume. At equilibrium $Q = K$. Just after a disturbance, before any reaction has taken place:

- if $Q/K$ has fallen below $1$, the shift is **forward**, toward products;
- if $Q/K$ has risen above $1$, the shift is **backward**, toward reactants;
- if $Q/K$ is still $1$, there is no shift.

Everything reduces to one question: what did the disturbance do to $Q$, and what did it do to $K$? Since $K$ depends only on temperature, all disturbances at constant temperature act through $Q$.

## Adding or removing a substance

Change the activity of one species while the others stay the same, as when a solute is added to a solution or a gas is let into a rigid vessel. From $\ln Q = \sum_i \nu_i\ln a_i$,

$$
\frac{\partial \ln Q}{\partial \ln a_j} = \nu_j
$$

More of a reactant ($\nu_j < 0$) lowers $Q$, so the reaction goes forward; more of a product raises $Q$ and it goes backward. Removing a product lowers $Q$ again and again, and this is how a reaction with a modest $K$ can be driven nearly to completion: let a gas escape, distil off a volatile product, or trap the water that is formed.

Adding more of a pure solid or liquid that is already present changes nothing, since its activity stays equal to $1$.

## Changing the pressure or the volume

Compress a mixture of ideal gases from total pressure $p_1$ to $p_2$. Every partial pressure is multiplied by $p_2/p_1$, so

$$
\frac{Q}{K} = \left(\frac{p_2}{p_1}\right)^{\Delta\nu}
$$

where $\Delta\nu$ is the sum of the coefficients of the gases, products minus reactants. If the reaction makes gas ($\Delta\nu > 0$), compression raises $Q$ and the shift is toward the reactants. If it consumes gas, the shift is toward the products. If $\Delta\nu = 0$, as in $\mathrm{H_2 + I_2 \rightleftharpoons 2HI}$, compression has no effect on the composition in this ideal model.

**Example.** The gas $\mathrm{N_2O_4}$ dissociates into two molecules, $\mathrm{N_2O_4(g) \rightleftharpoons 2NO_2(g)}$, with $K = 0.15$ at $25\,^\circ\mathrm{C}$. Let a fraction $\alpha$ of one mole be dissociated. There are then $1-\alpha$ moles of $\mathrm{N_2O_4}$, $2\alpha$ of $\mathrm{NO_2}$ and $1+\alpha$ in all. Multiplying mole fractions by the pressure $p$,

$$
K = \frac{\left(\dfrac{2\alpha}{1+\alpha}\right)^2}{\dfrac{1-\alpha}{1+\alpha}}\,\frac{p}{p^\circ} = \frac{4\alpha^2}{1-\alpha^2}\,\frac{p}{p^\circ}
\quad\Rightarrow\quad
\alpha = \sqrt{\frac{K}{K + 4p/p^\circ}}
$$

At $1\unit{bar}$, $\alpha = 0.190$, with partial pressures $0.319\unit{bar}$ of $\mathrm{NO_2}$ and $0.681\unit{bar}$ of $\mathrm{N_2O_4}$. Now halve the volume at constant temperature. Both pressures double at once, $Q$ doubles to $0.30$, and the reaction runs backward. Solving for the new equilibrium gives $0.466\unit{bar}$ of $\mathrm{NO_2}$ and a total of $1.913\unit{bar}$.

Look at what "partly counteracts" means here. The total pressure ends below the $2\unit{bar}$ reached by compression but well above the original $1\unit{bar}$. The pressure of $\mathrm{NO_2}$ jumps from $0.319$ to $0.639\unit{bar}$, then falls to $0.466$, still higher than at the start, although the *fraction* dissociated has fallen to $0.139$.

## Changing the temperature

Temperature is different in kind, because it changes $K$ itself. The van 't Hoff equation, derived with the [law of mass action](../../thermodynamics/open-and-chemical-systems/law-of-mass-action.md), says

$$
\frac{\dd\ln K}{\dd T} = \frac{\Delta_r H^\circ}{RT^2}
$$

Heating increases $K$ for an endothermic reaction ($\Delta_r H^\circ > 0$), so that $Q < K$ and the shift is forward. For an exothermic reaction it lowers $K$ and the shift is backward. Treating heat as a "reactant" or a "product" gives the right sign, but heat is not a substance and does not appear in $Q$.

For the dissociation of $\mathrm{N_2O_4}$, $\Delta_r H^\circ = +57.2\unit{kJ/mol}$. If this is constant between $25$ and $50\,^\circ\mathrm{C}$,

$$
K(50\,^\circ\mathrm{C}) = 0.15\,\exp\left[\frac{57\,200}{8.314}\left(\frac{1}{298.15}-\frac{1}{323.15}\right)\right] = 0.89
$$

and at $1\unit{bar}$ the fraction dissociated grows from $0.19$ to $0.43$. Panel A of the figure shows both effects.

![Panel A: fraction of dinitrogen tetroxide dissociated against pressure at 0, 25 and 50 °C; each curve falls with pressure, and warmer curves lie higher. Panel B: ammonia at equilibrium when nitrogen is added to 1 mol of nitrogen and 3 mol of hydrogen at 400 °C. At constant volume the amount keeps rising. At constant pressure, 100 bar, it passes through a maximum when half of the molecules are nitrogen, then falls.](../../../figures/general-chemistry/equilibrium-acids-and-bases/equilibrium-shifts-computed.svg)

## Where the verbal rule misleads

**An inert gas.** Pump argon into a rigid vessel holding the equilibrium mixture. The total pressure rises, and the rule seems to call for a shift. But the partial pressures of the reacting gases are unchanged, so $Q$ is unchanged and nothing happens (for ideal gases). If argon is added at constant *total pressure*, the vessel must expand, all reacting partial pressures fall, and the equilibrium shifts toward the side with *more* gas.

**Adding a reactant at constant pressure.** For $\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}$ with amounts $n_i$ and total $n$, the partial pressures are $p_i = n_ip/n$, and

$$
\ln Q = 2\ln n_{\mathrm{NH_3}} - \ln n_{\mathrm{N_2}} - 3\ln n_{\mathrm{H_2}} + 2\ln n - 2\ln\frac{p}{p^\circ}
$$

Adding nitrogen changes both $n_{\mathrm{N_2}}$ and $n$, by the same amount:

$$
\frac{\partial\ln Q}{\partial n_{\mathrm{N_2}}} = -\frac{1}{n_{\mathrm{N_2}}} + \frac{2}{n}
$$

This is negative, as the rule suggests, only while nitrogen is less than half of the mixture. Beyond that point added nitrogen *raises* $Q$ and ammonia decomposes: diluting the other gases matters more than supplying a reactant. Panel B shows the maximum. At constant volume the surprise disappears.

**A catalyst.** It speeds up the forward and the reverse reaction and changes neither $Q$ nor $K$. Equilibrium comes sooner, at the same composition.

## Common mistakes and limits

- **Thinking the disturbance is cancelled.** In the compression above, the total pressure ends between its disturbed value and the old one, and the pressure of $\mathrm{N_2O_4}$ even moves further from where it started ($0.68$, then $1.36$, then $1.45\unit{bar}$); the original concentrations do not return.
- **Saying that adding reactant "increases $K$".** At constant temperature $K$ is unchanged; the composition moves until $Q$ equals $K$ again.
- **Asking what pressure does without saying what is held constant.** The two cases of argon differ only in this.
- **Expecting speed.** The principle gives a direction. Cooling an exothermic reaction favours the products and also slows the reaction down.
- **Reality beyond the ideal gas.** At hundreds of bars activities are no longer $p_i/p^\circ$, and even an inert gas has some effect.

A check that covers most cases: write $Q$, put in the disturbed values, compare with $K$. If the words and the quotient disagree, trust the quotient.

## Connections

This page applies the [comparison of $Q$ with $K$](reaction-quotient-and-equilibrium-composition.md) and gives a quantitative form to the principle introduced with [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md). The compromise between a favourable $K$ at low temperature and a useful rate at high temperature shapes *ammonia synthesis* and the *contact process* for sulfuric acid. Removing water drives the formation of *acetals and imines*, and the common-ion effect in *solubility equilibria* is the rule for adding a product.
