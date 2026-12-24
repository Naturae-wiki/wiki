---
id: general-chemistry/thermochemistry/hess-law-and-enthalpies-of-formation
title: "Hess's law and enthalpies of formation"
summary: "Enthalpy as a state function lets reaction enthalpies be added like equations, and tabulated from standard enthalpies of formation."
prerequisites: [general-chemistry/thermochemistry/reaction-enthalpy]
tags: [thermochemistry, hess-law, enthalpy-of-formation, state-function]
aliases: ["legge di Hess", "entalpia di formazione"]
references:
  - title: "Chemistry 2e, Enthalpy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68727/index.cnxml"
    license: "CC-BY-4.0"
    note: "Statement of Hess's law, definition of the standard enthalpy of formation, combustion enthalpies of carbon, hydrogen, carbon monoxide, methane and ethanol."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Every standard enthalpy of formation used in the table and in the examples."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Some reactions cannot be run cleanly in a calorimeter. Burn graphite with too little oxygen, hoping to make only carbon monoxide, and some carbon dioxide forms as well; the heat measured belongs to a mixture of two reactions. Yet the enthalpy of the clean reaction is known well, because it can be calculated from reactions that do run cleanly.

The reason is that enthalpy is a state function. The difference in height between a valley and a summit is the same for every path, so it can be found by adding the climbs and descents along any convenient one. In the same way, the enthalpy difference between reactants and products can be found along any chain of reactions that connects them, even a chain nobody would use in practice. This is Hess's law. Its most useful chain passes through the elements, and leads to one short table from which a huge number of reaction enthalpies can be computed.

## Hess's law: adding equations adds enthalpies

**Statement.** If a reaction can be written as a sum of other reactions, its enthalpy is the same sum of their enthalpies, all taken at the same temperature and with the same states of the substances.

To see why, let a system go from state A (reactants) to state C (products) through an intermediate state B, all at the same $T$ and $p$. Then

$$
\Delta H_\mathrm{A\to C} = H_\mathrm{C} - H_\mathrm{A} = (H_\mathrm{C} - H_\mathrm{B}) + (H_\mathrm{B} - H_\mathrm{A}) = \Delta H_\mathrm{A\to B} + \Delta H_\mathrm{B\to C}
$$

$H_\mathrm{B}$ cancels whatever its value. Nothing is assumed about mechanism or speed, and B need not occur in the real process.

Written for a combination of equations, with factors $a_k$ that may be fractions or negative numbers,

$$
\text{target} = \sum_k a_k\,(\text{reaction } k) \quad\Rightarrow\quad \Delta_\mathrm{r}H = \sum_k a_k\,\Delta_\mathrm{r}H_k
$$

This contains the rules met with the [reaction enthalpy](reaction-enthalpy.md): reversing an equation is $a = -1$, doubling it is $a = 2$. Each $\Delta_\mathrm{r}H$ is in $\mathrm{kJ/mol}$ of the equation as written, and the $a_k$ are pure numbers.

## Worked example: the enthalpy that cannot be measured directly

We want $\mathrm{C(graphite) + \tfrac12 O_2(g) \rightarrow CO(g)}$. Two combustions run cleanly at $298.15\unit{K}$:

$$
\begin{aligned}
(1)\quad &\mathrm{C(graphite) + O_2(g) \rightarrow CO_2(g)} & \Delta_\mathrm{r}H_1^\circ &= -393.5\unit{kJ/mol}\\
(2)\quad &\mathrm{CO(g) + \tfrac12 O_2(g) \rightarrow CO_2(g)} & \Delta_\mathrm{r}H_2^\circ &= -283.0\unit{kJ/mol}
\end{aligned}
$$

Carbon monoxide must end up on the right, so equation (2) is reversed. The sum $(1) - (2)$ has $\mathrm{CO_2}$ on both sides, which cancels, and $1 - \tfrac12 = \tfrac12$ mole of oxygen on the left: the target. Therefore

$$
\Delta_\mathrm{r}H^\circ = -393.5 - (-283.0) = -110.5\unit{kJ/mol}
$$

The left panel of the figure shows the same calculation as a difference of levels.

![Enthalpy levels at 298.15 K, each panel to its own scale. Left: graphite and oxygen reach carbon dioxide directly or through carbon monoxide, and the two routes give the same total. Right: the combustion of ethanol along a path through the elements, up 277.6 kJ/mol to take ethanol apart, then down 1644.5 kJ/mol to form the products; the net change is minus 1366.9 kJ/mol.](../../../figures/general-chemistry/thermochemistry/hess-cycles.svg)

## Standard enthalpies of formation

It would be impractical to tabulate every reaction. We tabulate one reaction for each compound instead. The **standard enthalpy of formation** $\Delta_\mathrm{f}H^\circ$ of a substance, in $\mathrm{kJ/mol}$, is the standard enthalpy of the reaction that forms *one mole* of it from the elements in their reference states. The reference state is normally the most stable form of the element at $1\unit{bar}$ and the temperature of the table: $\mathrm{H_2(g)}$, $\mathrm{O_2(g)}$, $\mathrm{N_2(g)}$, graphite, liquid bromine. (Phosphorus is a customary exception: many tables use white phosphorus, which is not its most stable form.) For ethanol the formation reaction is

$$
\mathrm{2\,C(graphite) + 3\,H_2(g) + \tfrac12 O_2(g) \rightarrow C_2H_5OH(l)}
$$

For an element already in its reference state, the formation reaction changes nothing, so $\Delta_\mathrm{f}H^\circ = 0$. This is a choice of zero, like sea level, and does not say that elements have no energy.

| Substance | $\Delta_\mathrm{f}H^\circ$ at $298.15\unit{K}$ ($\mathrm{kJ/mol}$) |
|---|---|
| $\mathrm{H_2O(l)}$ | $-285.83$ |
| $\mathrm{H_2O(g)}$ | $-241.82$ |
| $\mathrm{CO_2(g)}$ | $-393.51$ |
| $\mathrm{CO(g)}$ | $-110.52$ |
| $\mathrm{C_2H_5OH(l)}$ | $-277.6$ |
| $\mathrm{NO(g)}$ | $+90.25$ |
| $\mathrm{NO_2(g)}$ | $+33.2$ |
| $\mathrm{C(diamond)}$ | $+1.89$ |

A negative value means that the compound lies below its elements in enthalpy. A positive one, as for NO, means that it lies above.

## From formation enthalpies to any reaction enthalpy

Take a reaction with stoichiometric numbers $\nu_i$, positive for products and negative for reactants. Go from reactants to products in two imagined steps.

1. **Reactants to elements.** Each reactant undergoes its formation reaction backwards. A reactant with coefficient $|\nu_i|$ contributes $-|\nu_i|\,\Delta_\mathrm{f}H_i^\circ = \nu_i\,\Delta_\mathrm{f}H_i^\circ$.
2. **Elements to products.** Each product is formed, and contributes $\nu_i\,\Delta_\mathrm{f}H_i^\circ$.

The elements released in step 1 are exactly those needed in step 2, because the equation is balanced. They cancel, and Hess's law gives

$$
\Delta_\mathrm{r}H^\circ = \sum_i \nu_i\,\Delta_\mathrm{f}H_i^\circ
$$

that is, products minus reactants, each multiplied by its coefficient. Changing the zero chosen for an element would shift reactants and products by equal amounts and leave $\Delta_\mathrm{r}H^\circ$ alone.

**Example: burning ethanol.** For $\mathrm{C_2H_5OH(l) + 3\,O_2(g) \rightarrow 2\,CO_2(g) + 3\,H_2O(l)}$,

$$
\Delta_\mathrm{r}H^\circ = 2(-393.51) + 3(-285.83) - (-277.6) - 3(0) = -1366.9\unit{kJ/mol}
$$

The tabulated enthalpy of combustion is $-1366.8\unit{kJ/mol}$: the two agree within the rounding of the data.

**Example: oxidation of nitrogen monoxide.** For $\mathrm{NO(g) + \tfrac12 O_2(g) \rightarrow NO_2(g)}$ the result is $33.2 - 90.25 = -57.1\unit{kJ/mol}$. Both compounds have positive formation enthalpies, yet turning one into the other is exothermic. Only the difference counts.

## Ions in solution need one more convention

A solution containing just one kind of ion cannot be prepared, so the formation enthalpy of a single ion cannot be measured alone. The convention is to set $\Delta_\mathrm{f}H^\circ = 0$ for $\mathrm{H^+(aq)}$ and refer all other ions to it. Since charge is balanced, the arbitrary choice cancels in every complete equation. With $-230.0\unit{kJ/mol}$ for $\mathrm{OH^-(aq)}$, the neutralisation $\mathrm{H^+(aq) + OH^-(aq) \rightarrow H_2O(l)}$ has

$$
\Delta_\mathrm{r}H^\circ = -285.83 - 0 - (-230.0) = -55.8\unit{kJ/mol}
$$

This is why different strong acids and strong bases, in dilute solution, release nearly the same heat per mole of water formed: the net reaction is the same.

## A check, and a warning about small differences

Formation enthalpies often come from combustions. For methane, combine the combustions of graphite, of two moles of hydrogen, and of methane reversed:

$$
\Delta_\mathrm{f}H^\circ(\mathrm{CH_4}) = -393.5 + 2(-285.8) - (-890.8) = -74.3\unit{kJ/mol}
$$

The table used here gives $-74.6\unit{kJ/mol}$. The gap is only $0.3\unit{kJ/mol}$, but that is $0.03\,\%$ of the combustion enthalpy and $0.4\,\%$ of the result. A small number obtained by subtracting large ones inherits their absolute errors, so it needs very accurate measurements. For the same reason, all the values in one calculation should come from one consistent table.

## Common mistakes

- **Forgetting the coefficients.** Table values are for one mole; three moles of water count three times.
- **Subtracting the wrong way.** It is products minus reactants. For *combustion* enthalpies it is the reverse, reactants minus products, because there the common end point lies after the substances and not before.
- **Using the wrong state.** Liquid and gaseous water differ by $44.01\unit{kJ/mol}$.
- **Giving zero to every form of an element.** Ozone, diamond and free atoms are not reference states; $\Delta_\mathrm{f}H^\circ$ of $\mathrm{O_3(g)}$ is $+142.7\unit{kJ/mol}$.
- **Mixing temperatures.** The sum is valid at the temperature of the table. Correcting it is the task of *Kirchhoff's law of thermochemistry*.
- **Applying it to heat in general.** The heat of a reaction depends on the path. Hess's law for enthalpies works with heats measured at constant pressure without other work, since these equal $\Delta H$. (Heats measured at constant volume can be added too, but their sum is a $\Delta U$.)

## Connections

The law is the state-function property of [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) put to work. Replacing the elements by free gaseous atoms as the intermediate state leads to *bond enthalpies*. A longer cycle through gaseous ions gives the *lattice energy* of a salt. The same bookkeeping, with a table of formation values and a sum over $\nu_i$, returns for the *Gibbs energy of reaction*.
