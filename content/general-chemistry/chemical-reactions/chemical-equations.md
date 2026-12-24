---
id: general-chemistry/chemical-reactions/chemical-equations
title: "Chemical equations and balancing"
summary: "A chemical equation as a statement of the conservation of atoms and charge, and how to balance it by inspection or as a linear system."
prerequisites: [general-chemistry/atoms-and-amounts/chemical-formulas-and-nomenclature]
tags: [chemistry, chemical-equations, balancing, conservation-laws, stoichiometric-numbers]
aliases: [equazioni chimiche, bilanciamento delle equazioni chimiche, coefficienti stechiometrici]
references:
  - title: "Chemistry 2e, Writing and Balancing Chemical Equations"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68709/index.cnxml"
    license: "CC-BY-4.0"
    note: "Meaning of coefficients, smallest whole numbers, state symbols, balancing by inspection with provisional fractions. The matrix method was checked with sympy instead."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In a chemical reaction atoms change partners. Bonds break, new bonds form, electrons may pass from one species to another, but no atom turns into an atom of another element and none appears or disappears. A chemical equation is the balance sheet of this rearrangement: it lists what is there before and after, and in what proportions, so that every atom on the left can be found again on the right.

The proportions are the difficult part. The formulas of the substances come from experiment, through analysis of what was consumed and what was formed. Once they are known, the numbers in front of them follow from counting alone.

## What an equation says

The general form, for reactants A, B and products C, D, is

$$
a\,\mathrm{A} + b\,\mathrm{B} \rightarrow c\,\mathrm{C} + d\,\mathrm{D}
$$

The **coefficients** $a, b, c, d$ are positive numbers without units. They give the relative numbers of molecules, ions or [formula units](../atoms-and-amounts/chemical-formulas-and-nomenclature.md) that react and form; a coefficient of 1 is not written. An arrow $\rightarrow$ stands for a reaction in the direction considered, and $\rightleftharpoons$ for one treated as an equilibrium. The state of each substance can follow its formula: $\mathrm{(s)}$ solid, $\mathrm{(l)}$ liquid, $\mathrm{(g)}$ gas, $\mathrm{(aq)}$ dissolved in water.

An equation is **balanced** when two conditions hold:

1. for each element, the number of atoms is the same on both sides;
2. the total electric charge is the same on both sides.

The number of atoms of an element contributed by a substance is its coefficient times the number of those atoms in its formula. The charge contributed by an ion is its coefficient times its charge number, sign included. Neutral substances contribute nothing to the second condition, which is why it often goes unmentioned until ions appear.

![Nine molecules become ten, but the atoms are the same. Left: four ammonia molecules (blue N with three small white H) and five oxygen molecules (red O pairs). Right: four nitrogen monoxide and six water molecules. The table below counts the atoms of each element on the two sides.](../../../figures/general-chemistry/chemical-reactions/atom-ledger-ammonia-oxidation.svg)

The figure shows the oxidation of ammonia to nitrogen monoxide,

$$
4\,\mathrm{NH_3(g)} + 5\,\mathrm{O_2(g)} \rightarrow 4\,\mathrm{NO(g)} + 6\,\mathrm{H_2O(g)}
$$

There are 4 nitrogen, 12 hydrogen and 10 oxygen atoms on each side. The number of *molecules* is not conserved: it goes from 9 to 10. Conservation concerns atoms and charge, not molecules.

Because the atoms are the same, so is the mass, to any precision a balance can reach. With molar masses in $\mathrm{g/mol}$, the left side weighs $4\times17.031 + 5\times31.999 = 228.12$ and the right side $4\times30.006 + 6\times18.015 = 228.11$; the difference in the last digit comes from rounding the molar masses.

## Signed coefficients

It is often useful to move everything to one side and write a reaction as

$$
0 = \sum_\mathrm{B} \nu_\mathrm{B}\,\mathrm{B}
$$

where the sum runs over all substances B. The **stoichiometric number** $\nu_\mathrm{B}$ (dimensionless) is the coefficient with a sign: negative for reactants, positive for products. In the example $\nu(\mathrm{NH_3}) = -4$, $\nu(\mathrm{O_2}) = -5$, $\nu(\mathrm{NO}) = +4$ and $\nu(\mathrm{H_2O}) = +6$. The sign says whether the substance is used up or formed. Let $a_{k\mathrm{B}}$ be the number of atoms of element $k$ in one unit of B, and $z_\mathrm{B}$ its charge number. The two conditions become

$$
\sum_\mathrm{B} \nu_\mathrm{B}\,a_{k\mathrm{B}} = 0 \quad\text{for each element } k, \qquad \sum_\mathrm{B} \nu_\mathrm{B}\,z_\mathrm{B} = 0
$$

These are linear equations in the unknowns $\nu_\mathrm{B}$. All methods of balancing are ways of solving them.

## Balancing by inspection

For simple reactions one solves the equations one at a time, in a good order. Three habits help:

- begin with an element that occurs in a single substance on each side;
- leave until last any element that occurs as a free element, such as $\mathrm{O_2}$, because its coefficient can then be adjusted without disturbing the rest;
- treat a polyatomic ion that survives the reaction, such as $\mathrm{SO_4^{2-}}$, as one unit.

**Example.** Start from $\mathrm{NH_3} + \mathrm{O_2} \rightarrow \mathrm{NO} + \mathrm{H_2O}$.

1. Nitrogen: one atom on each side, so give $\mathrm{NH_3}$ and $\mathrm{NO}$ the coefficient 1.
2. Hydrogen: 3 atoms on the left, so $\mathrm{H_2O}$ needs $\tfrac32$.
3. Oxygen: the right side has $1 + \tfrac32 = \tfrac52$ atoms, so $\mathrm{O_2}$ needs $\tfrac54$.
4. Multiply everything by 4 to clear the fractions: $4, 5, 4, 6$.

Fractions are a legitimate intermediate step, and thermochemistry sometimes keeps them on purpose. If all the coefficients are multiplied by the same positive number the equation stays balanced, since each condition is a sum equal to zero. By convention one gives the smallest whole numbers.

## Balancing as a linear system

When several elements occur in several substances each, trial and error becomes slow, and it is better to write the equations down. Consider copper metal oxidised by nitrate ions in acidic solution, with coefficients still unknown:

$$
x_1\,\mathrm{Cu} + x_2\,\mathrm{H^+} + x_3\,\mathrm{NO_3^-} \rightarrow x_4\,\mathrm{Cu^{2+}} + x_5\,\mathrm{NO} + x_6\,\mathrm{H_2O}
$$

Each conserved quantity gives one equation:

$$
\begin{aligned}
\text{Cu:}\quad & x_1 = x_4 \\
\text{H:}\quad & x_2 = 2x_6 \\
\text{N:}\quad & x_3 = x_5 \\
\text{O:}\quad & 3x_3 = x_5 + x_6 \\
\text{charge:}\quad & x_2 - x_3 = 2x_4
\end{aligned}
$$

Fix one unknown, say $x_3 = 1$. The nitrogen equation gives $x_5 = 1$; oxygen gives $x_6 = 3 - 1 = 2$; hydrogen gives $x_2 = 4$; charge gives $x_4 = (4-1)/2 = \tfrac32$; copper gives $x_1 = \tfrac32$. Multiplying by 2:

$$
3\,\mathrm{Cu} + 8\,\mathrm{H^+} + 2\,\mathrm{NO_3^-} \rightarrow 3\,\mathrm{Cu^{2+}} + 2\,\mathrm{NO} + 4\,\mathrm{H_2O}
$$

Check: 3 Cu, 8 H, 2 N and 6 O on each side; the charge is $8 - 2 = +6$ on the left and $3\times2 = +6$ on the right.

Why could one unknown be fixed freely? There are $S = 6$ substances and $C = 5$ independent equations, all with zero on one side once the terms are collected, so the solutions form a [vector space](../../algebra/linear-algebra/vector-spaces.md) of dimension $S - C = 1$. One dimension means one reaction, up to a common factor. The number $S - C$ has a meaning in general:

- $S - C = 0$: the only solution is all zeros. No reaction among these substances can conserve atoms and charge, so one is missing or a formula is wrong.
- $S - C = 1$: the balanced equation is unique apart from the common factor. If the solution makes a presumed product come out with a negative coefficient, it belongs on the other side.
- $S - C \geq 2$: several independent reactions are possible, and balancing alone cannot choose among them.

Without the charge equation, the copper example would fall in the last case. The solutions would then include "$\mathrm{Cu} \rightarrow \mathrm{Cu^{2+}}$" on its own, which conserves atoms but not charge.

## When balancing does not give one answer

Carbon burning to a mixture of oxides involves four substances, $\mathrm{C}$, $\mathrm{O_2}$, $\mathrm{CO}$ and $\mathrm{CO_2}$, but only two elements, so $S - C = 2$. Both

$$
2\,\mathrm{C} + \mathrm{O_2} \rightarrow 2\,\mathrm{CO} \qquad\text{and}\qquad \mathrm{C} + \mathrm{O_2} \rightarrow \mathrm{CO_2}
$$

are balanced, and so is any sum of positive multiples of them, for example $3\,\mathrm{C} + 2\,\mathrm{O_2} \rightarrow 2\,\mathrm{CO} + \mathrm{CO_2}$. The proportion of the two products depends on the conditions, such as the supply of oxygen, and must be measured. In such cases one writes the separate equations rather than a single one.

This shows the limits of a balanced equation. It does not say whether the reaction happens, how fast, how far it goes before reaching equilibrium, or by which steps. The equation with $4\,\mathrm{NH_3}$ and $5\,\mathrm{O_2}$ does not claim that nine molecules collide at once. It is a net account.

## Common mistakes

- **Changing subscripts to balance.** Turning $\mathrm{H_2O}$ into $\mathrm{H_2O_2}$ supplies an extra oxygen atom, but it describes hydrogen peroxide, another substance. Only the coefficients are free.
- **Forgetting the charge.** In $\mathrm{Al} + 2\,\mathrm{H^+} \rightarrow \mathrm{Al^{3+}} + \mathrm{H_2}$ the atoms balance, but the charge is $+2$ on the left and $+3$ on the right. The correct equation is $2\,\mathrm{Al} + 6\,\mathrm{H^+} \rightarrow 2\,\mathrm{Al^{3+}} + 3\,\mathrm{H_2}$, with $+6$ on both sides.
- **Reading coefficients as masses.** They count particles. Four molecules of ammonia and five of oxygen are not in the mass ratio $4:5$, because the molecules have different masses.
- **Writing free elements as single atoms.** Hydrogen, nitrogen, oxygen and the halogens occur as diatomic molecules under ordinary conditions, so oxygen gas enters as $\mathrm{O_2}$, not $\mathrm{O}$.
- **Applying the rule to nuclear reactions.** There elements do change. What balances is the total charge and the number of nucleons, not the atoms of each element.

## Connections

This page uses [chemical formulas](../atoms-and-amounts/chemical-formulas-and-nomenclature.md) as given and adds the bookkeeping between them. *Stoichiometry and limiting reactants* turns the coefficients into ratios of measurable amounts and masses. *Precipitation reactions and net ionic equations* removes the ions that do not take part, and *oxidation-reduction reactions* splits equations like the copper one into two halves joined by electrons. The signed numbers $\nu_\mathrm{B}$ return in the *rate of reaction*, in *reaction enthalpy* and in the equilibrium constant of [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md).
