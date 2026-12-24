---
id: general-chemistry/thermochemistry/gibbs-energy-of-reaction
title: "Gibbs energy of reaction"
summary: "Standard molar entropies, the balance of enthalpy and entropy that decides the direction of a reaction, and standard Gibbs energies of formation."
prerequisites: [general-chemistry/thermochemistry/hess-law-and-enthalpies-of-formation, thermodynamics/thermodynamic-potentials/gibbs-free-energy]
tags: [thermochemistry, gibbs-energy, entropy, spontaneity]
aliases: ["energia libera di Gibbs di reazione", "energia libera di formazione", "entropia molare standard"]
references:
  - title: "Chemistry 2e, Free Energy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68819/index.cnxml
    license: CC-BY-4.0
    note: "Relation to the entropy of the universe, Gibbs energies of formation, the four sign cases, coupled reactions."
  - title: "Chemistry 2e, The Second and Third Laws of Thermodynamics"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68818/index.cnxml
    license: CC-BY-4.0
    note: "Third law, definition of standard entropies and of the standard entropy change of a reaction."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml
    license: CC-BY-4.0
    note: "All enthalpies and Gibbs energies of formation and standard entropies used in the examples and the figure."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Many reactions that run by themselves give out heat, and it is tempting to conclude that chemical change simply runs downhill in enthalpy. Yet ice melts in a warm room and many salts dissolve in water while cooling it. Enthalpy is only half of the account. A reaction also changes the entropy of the substances themselves, and what counts is the total entropy, of the reacting system and of the surroundings that receive or supply the heat.

The Gibbs energy of reaction puts both effects into one number that refers to the system alone. If it is negative, the reaction can proceed as written at constant temperature and pressure; if it is positive, the reverse reaction can. This page shows how to get that number from tables, and how it changes with temperature.

## Standard molar entropies are absolute

Enthalpies can be measured only as differences, so tables list enthalpies of formation relative to the elements. Entropy is different. By the [third law](../../thermodynamics/thermodynamic-potentials/third-law.md) the entropy of a perfect crystal of a pure substance tends to zero as $T \to 0$, which fixes the zero of the scale. The entropy at a higher temperature is found by adding up the heat supplied reversibly divided by the temperature. For a substance that has no phase change on the way,

$$
S^\circ(T) = \int_0^T \frac{C_p^\circ(T')}{T'}\,\dd T'
$$

where $C_p^\circ$ is the molar heat capacity at $p^\circ = 1\unit{bar}$. Each phase change adds a term $\Delta H/T$ at its transition temperature. The result is the **standard molar entropy** $S^\circ$, in $\mathrm{J/(mol\,K)}$. Two consequences surprise beginners: elements do *not* have zero entropy at $298\unit{K}$, and the values for pure substances are positive. (For ions in solution the zero is a convention, $S^\circ = 0$ for $\mathrm{H^+(aq)}$, so negative values do occur.)

At $298.15\unit{K}$ graphite has $5.74\unit{J/(mol\,K)}$, liquid water $70.0$, water vapour $188.8$, hydrogen $130.7$ and nitrogen $191.6$. A gas has far more accessible arrangements than a condensed phase, so gases dominate the balance.

For a reaction $\sum_i \nu_i \mathrm{A}_i = 0$, with $\nu_i$ positive for products and negative for reactants, the **standard reaction entropy** is

$$
\Delta_r S^\circ = \sum_i \nu_i S_i^\circ
$$

Its sign usually follows the change in the amount of gas: more moles of gas in the products, $\Delta_r S^\circ > 0$.

## From total entropy to the Gibbs energy

Let a small amount of reaction take place at constant $T$ and $p$, with no work except that of expansion. Per mole of reaction the system changes its enthalpy by $\Delta_r H$. At constant pressure this is the heat it absorbs, so the surroundings lose the same heat. They are large and stay at temperature $T$, so their entropy changes by

$$
\Delta S_\text{surr} = -\frac{\Delta_r H}{T}
$$

The total entropy change is therefore

$$
\Delta S_\text{tot} = \Delta_r S - \frac{\Delta_r H}{T}
$$

Multiplying by $-T$ gives a quantity of the system alone:

$$
-T\Delta S_\text{tot} = \Delta_r H - T\Delta_r S = \Delta_r G
$$

The second law requires $\Delta S_\text{tot} > 0$ for a change that happens by itself, and this is the same as $\Delta_r G < 0$. The heat given out by an exothermic reaction matters because it raises the entropy of the surroundings. The lower the temperature, the more a given amount of heat counts.

When every substance is in its standard state (pure solids and liquids, gases at $1\unit{bar}$, solutes at $1\unit{mol/L}$, idealised) the result is the **standard reaction Gibbs energy**, in $\mathrm{kJ/mol}$:

$$
\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ
$$

"Per mole" means per mole of reaction *as written*. Doubling the coefficients doubles the value; reversing the equation changes its sign.

## Gibbs energies of formation

$G$ is a state function, so Hess's law applies to it as it does to enthalpy. The **standard Gibbs energy of formation** $\Delta_f G^\circ$ is the value of $\Delta_r G^\circ$ for making one mole of a substance from its elements in their reference states, and it is zero for those elements. Any reaction can be imagined as taking the reactants apart into elements and assembling the products, so

$$
\Delta_r G^\circ = \sum_i \nu_i\,\Delta_f G_i^\circ
$$

The two routes, $\Delta_f G^\circ$ values or $\Delta_f H^\circ$ and $S^\circ$ values, must agree. The first holds only at the temperature of the table; the second can be carried to other temperatures.

## Worked example: ammonia by both routes

Take $\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}$ at $298.15\unit{K}$. For ammonia $\Delta_f H^\circ = -45.9\unit{kJ/mol}$, $\Delta_f G^\circ = -16.5\unit{kJ/mol}$ and $S^\circ = 192.8\unit{J/(mol\,K)}$.

$$
\Delta_r H^\circ = 2(-45.9) = -91.8\unit{kJ/mol}
$$

$$
\Delta_r S^\circ = 2(192.8) - 191.6 - 3(130.7) = -198.1\unit{J/(mol\,K)}
$$

Four moles of gas become two, and the entropy of the system falls. Converting joules to kilojoules,

$$
\Delta_r G^\circ = -91.8 - 298.15\times(-0.1981) = -32.7\unit{kJ/mol}
$$

The formation values give $2(-16.5) = -33.0\unit{kJ/mol}$, the same within the rounding of the table. In terms of total entropy, the surroundings gain $91\,800/298.15 = 307.9\unit{J/(mol\,K)}$, more than the $198.1$ lost by the system. The balance is $+109.8\unit{J/(mol\,K)}$, so the reaction is favourable under standard conditions.

## Temperature decides when the signs agree

If $\Delta_r H^\circ$ and $\Delta_r S^\circ$ are treated as constant, $\Delta_r G^\circ$ is a straight line in $T$ with slope $-\Delta_r S^\circ$. The four combinations of signs give the four lines of the figure.

![Standard reaction Gibbs energy against temperature for four reactions, from data at 298 K taken as constant. A line slopes down when the reaction entropy is positive. Ammonia synthesis crosses zero near 463 K and is favourable below it; the reaction of graphite with steam crosses near 981 K and is favourable above it. The other two lines never cross zero.](../../../figures/general-chemistry/thermochemistry/reaction-gibbs-energy-against-temperature.svg)

When $\Delta_r H^\circ$ and $\Delta_r S^\circ$ have opposite signs, enthalpy and entropy push the same way and the sign of $\Delta_r G^\circ$ is the same at every temperature. When the signs agree they compete, and the balance tips at

$$
T_0 = \frac{\Delta_r H^\circ}{\Delta_r S^\circ}
$$

For ammonia, $T_0 = 91\,800/198.1 = 463\unit{K}$: an exothermic reaction that loses entropy is favoured by cold. For $\mathrm{C(s) + H_2O(g) \rightarrow CO(g) + H_2(g)}$ the same tables give $\Delta_r H^\circ = +131.3\unit{kJ/mol}$ and $\Delta_r S^\circ = +133.9\unit{J/(mol\,K)}$, so that $T_0 \approx 981\unit{K}$. This reaction needs a red-hot bed of carbon.

These temperatures are estimates. Both quantities change with temperature through the heat capacities, and the calculation becomes less reliable the further one goes from $298\unit{K}$ or if a substance melts or boils on the way.

## Adding reactions: a favourable one can carry another

Because Gibbs energies add, a reaction with $\Delta_r G^\circ > 0$ can proceed as part of a larger one. Copper(II) oxide does not split into its elements at $298\unit{K}$:

$$
\mathrm{CuO(s) \rightarrow Cu(s) + \tfrac12 O_2(g)} \qquad \Delta_r G^\circ = +129.7\unit{kJ/mol}
$$

The oxidation of graphite, $\mathrm{C(s) + \tfrac12 O_2(g) \rightarrow CO(g)}$, has $-137.2\unit{kJ/mol}$. In the sum the oxygen cancels:

$$
\mathrm{CuO(s) + C(s) \rightarrow Cu(s) + CO(g)} \qquad \Delta_r G^\circ = -7.5\unit{kJ/mol}
$$

The two steps must share a substance, here oxygen; two unrelated reactions in the same flask do not help each other. This is the principle behind the smelting of metals and, in cells, behind the use of ATP.

## Checks and limits

**Units.** $T\Delta_r S^\circ$ is $\mathrm{K}\times\mathrm{J/(mol\,K)} = \mathrm{J/mol}$, an energy per mole, as it must be. Forgetting the factor $1000$ between J and kJ is the commonest numerical error.

**Low temperature.** As $T \to 0$ the entropy term vanishes and $\Delta_r G^\circ \to \Delta_r H^\circ$. "Exothermic means favourable" is thus the low-temperature limit of the full rule.

**Common mistakes:**

- *Reading $\Delta_r G^\circ > 0$ as "nothing happens".* It refers to standard states. A real mixture has a different $\Delta_r G$, which depends on its composition and vanishes at equilibrium. Even an unfavourable reaction runs a little way from pure reactants in a gas mixture or a solution.
- *Confusing favourable with fast.* A mixture of hydrogen and nitrogen at room temperature has $\Delta_r G^\circ < 0$ and yet shows no visible change. The sign gives the direction, not the rate.
- *Judging by the entropy of the system alone.* The synthesis of ammonia lowers it and is still allowed.
- *Setting $S^\circ = 0$ for elements,* by analogy with $\Delta_f H^\circ$ and $\Delta_f G^\circ$.

## Connections

This page combines the tables of [Hess's law](hess-law-and-enthalpies-of-formation.md) with the [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md) as a criterion at constant $T$ and $p$. The next step is to go from standard states to real mixtures: the *reaction quotient* measures the composition, and the [law of mass action](../../thermodynamics/open-and-chemical-systems/law-of-mass-action.md) turns $\Delta_r G^\circ$ into an equilibrium constant. The same quantity gives the voltage of a galvanic cell in the *Nernst equation*, and lines like those of the figure, drawn for metal oxides, guide the *extraction of metals*.
