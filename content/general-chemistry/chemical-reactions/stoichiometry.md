---
id: general-chemistry/chemical-reactions/stoichiometry
title: "Stoichiometry and limiting reactants"
summary: "Mole ratios from a balanced equation, the limiting reactant, and theoretical and percentage yields."
prerequisites: [general-chemistry/chemical-reactions/chemical-equations, general-chemistry/atoms-and-amounts/amount-of-substance-and-the-mole]
tags: [chemistry, stoichiometry, limiting-reactant, reaction-yield, extent-of-reaction]
aliases: [stechiometria, reagente limitante, resa di reazione]
references:
  - title: "Chemistry 2e, Reaction Stoichiometry"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68713/index.cnxml"
    license: "CC-BY-4.0"
    note: "Stoichiometric factors from the coefficients and the route from mass to amount to mass."
  - title: "Chemistry 2e, Reaction Yields"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68714/index.cnxml"
    license: "CC-BY-4.0"
    note: "Limiting and excess reactants, theoretical and percent yield, reasons for losses, definition of atom economy."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A balanced equation counts particles, but in the laboratory one weighs samples. Stoichiometry is the bridge between the two: from the mass of one substance it finds the mass of another that reacts with it or can be made from it. The route always passes through the [amount of substance](../atoms-and-amounts/amount-of-substance-and-the-mole.md), because equal amounts contain equal numbers of particles, whereas equal masses in general do not.

The second idea of the page is that reactants are rarely mixed in exactly the right proportion. One of them then runs out first and stops the reaction. This *limiting reactant* fixes how much product can form, however much there is of the others.

## Mole ratios

Take a [balanced equation](chemical-equations.md) $a\,\mathrm{A} + b\,\mathrm{B} \rightarrow c\,\mathrm{C} + d\,\mathrm{D}$. Whenever $a$ units of A are consumed, $b$ units of B are consumed with them and $c$ units of C form. Repeat this event a great many times and divide the numbers of particles by the Avogadro constant: the amounts consumed and formed are in the same ratio as the coefficients,

$$
\frac{n_\mathrm{A}^\text{used}}{a} = \frac{n_\mathrm{B}^\text{used}}{b} = \frac{n_\mathrm{C}^\text{formed}}{c} = \frac{n_\mathrm{D}^\text{formed}}{d}
$$

with each $n$ in moles. A ratio such as $c/a$ is called a **mole ratio** or stoichiometric factor. With $n = m/M$, where $m$ is the mass and $M$ the molar mass (in $\mathrm{g/mol}$ if $m$ is in grams), the mass of C formed from a mass $m_\mathrm{A}$ of A that reacts completely is

$$
m_\mathrm{C} = \frac{m_\mathrm{A}}{M_\mathrm{A}}\cdot\frac{c}{a}\cdot M_\mathrm{C}
$$

Read from left to right, the three factors are three steps: mass to amount, amount of one substance to amount of the other, amount to mass. The balanced equation enters in the middle step alone. The units confirm the form: grams divided by $\mathrm{g/mol}$ give moles, and moles times $\mathrm{g/mol}$ give grams.

## The extent of reaction

A single variable can describe the progress of the whole reaction. Use the signed stoichiometric numbers $\nu_\mathrm{B}$, negative for reactants and positive for products, and let $n_{\mathrm{B},0}$ be the amount of B at the start. The common ratio above is the **extent of reaction** $\xi$ (the Greek letter xi), measured in moles:

$$
n_\mathrm{B} = n_{\mathrm{B},0} + \nu_\mathrm{B}\,\xi
$$

All amounts are straight lines when plotted against $\xi$, with slopes equal to the stoichiometric numbers. An extent of $1\unit{mol}$ means that the reaction *as written* has taken place $6.022\times10^{23}$ times. The value of $\xi$ therefore depends on how the equation is written: doubling every coefficient halves it. The amounts $n_\mathrm{B}$ are unaffected.

## The limiting reactant

No amount can become negative. For a reactant B, $n_\mathrm{B} \geq 0$ requires $\xi \leq n_{\mathrm{B},0}/|\nu_\mathrm{B}|$. This must hold for every reactant at once, so the largest possible extent is the smallest of these quotients:

$$
\xi_\text{max} = \min_\text{reactants}\frac{n_{\mathrm{B},0}}{|\nu_\mathrm{B}|}
$$

The reactant that gives the minimum is the **limiting reactant**. The others are **in excess**, and the amount $n_{\mathrm{B},0} - |\nu_\mathrm{B}|\,\xi_\text{max}$ of each remains even if the reaction goes as far as it can. When all the quotients are equal the reactants are in **stoichiometric proportion** and all run out together. That condition, $n_\mathrm{A}/a = n_\mathrm{B}/b$, is what a titration looks for.

![Amounts of substance against the extent of reaction for 50.0 mmol of calcium carbonate and 82.3 mmol of hydrogen chloride. HCl (solid line) falls twice as steeply as calcium carbonate (dashed) and reaches zero first, at 41.1 mmol. There the reaction must stop, with 41.1 mmol of carbon dioxide formed (dash-dotted) and 8.8 mmol of carbonate left.](../../../figures/general-chemistry/chemical-reactions/amounts-against-extent-of-reaction.svg)

## Worked example: carbonate and acid

Calcium carbonate dissolves in hydrochloric acid with release of carbon dioxide:

$$
\mathrm{CaCO_3(s)} + 2\,\mathrm{HCl(aq)} \rightarrow \mathrm{CaCl_2(aq)} + \mathrm{CO_2(g)} + \mathrm{H_2O(l)}
$$

Suppose $5.00\unit{g}$ of $\mathrm{CaCO_3}$ ($M = 100.09\unit{g/mol}$) meets a solution containing $3.00\unit{g}$ of $\mathrm{HCl}$ ($M = 36.461\unit{g/mol}$). How much $\mathrm{CO_2}$ ($M = 44.010\unit{g/mol}$) can form?

**Amounts.** $n(\mathrm{CaCO_3}) = 5.00/100.09 = 0.0500\unit{mol}$ and $n(\mathrm{HCl}) = 3.00/36.461 = 0.0823\unit{mol}$.

**Limiting reactant.** The quotients are $0.0500/1 = 0.0500\unit{mol}$ for the carbonate and $0.0823/2 = 0.0411\unit{mol}$ for the acid. The acid is limiting, although there are more moles of it, and $\xi_\text{max} = 0.0411\unit{mol}$.

**Product.** $n(\mathrm{CO_2}) = 0.0411\unit{mol}$, a mass of $1.81\unit{g}$.

**What is left.** $0.04996 - 0.04114 = 0.0088\unit{mol}$ of carbonate (one more digit is kept for the subtraction), or $0.88\unit{g}$, stays undissolved.

**Check by mass.** Besides the $1.81\unit{g}$ of $\mathrm{CO_2}$, the reaction forms $4.57\unit{g}$ of $\mathrm{CaCl_2}$ and $0.74\unit{g}$ of water. Together with the leftover carbonate this makes $1.81 + 4.57 + 0.74 + 0.88 = 8.00\unit{g}$, equal to the $5.00 + 3.00\unit{g}$ of reactants. The figure shows the same calculation as a graph.

A second check is the limiting case. If much more acid were used, the carbonate would become limiting and the $\mathrm{CO_2}$ would level off at $0.0500\unit{mol}$, or $2.20\unit{g}$. Beyond that point extra acid changes nothing.

## Theoretical and percentage yield

The amount of product that corresponds to $\xi_\text{max}$ is the **theoretical yield**. It is an upper bound set by the conservation of atoms. The amount actually isolated is the **actual yield**, and their ratio is the **percentage yield**:

$$
\text{percentage yield} = \frac{m_\text{actual}}{m_\text{theoretical}}\times100\,\%
$$

Amounts may be used in place of masses, since the molar mass cancels. If $1.68\unit{g}$ of $\mathrm{CO_2}$ is collected in the example, the yield is $1.68/1.81 = 0.93$, or $93\,\%$. Part of the gas has probably stayed dissolved in the liquid.

Yields fall short for several distinct reasons. The reaction may come to equilibrium before the limiting reactant is used up; reactants may be diverted into side reactions; product may be lost in filtration, transfer or purification. A yield above $100\,\%$ cannot be real. It usually means that the product is wet or impure, or that a mass was misread.

In a synthesis of several steps, the product of each is the reactant of the next, so the fractional yields multiply. Five steps at $90\,\%$ each give $0.90^5 = 0.59$ overall: a respectable yield at each stage still loses two fifths of the material.

A high yield does not mean little waste, because by-products are also part of the equation. The **atom economy** measures this: the mass of the desired product divided by the total mass of the reactants, both taken in the stoichiometric amounts of the equation. For the formation of ethyl ethanoate,

$$
\mathrm{CH_3COOH} + \mathrm{C_2H_5OH} \rightarrow \mathrm{CH_3COOC_2H_5} + \mathrm{H_2O}
$$

it is $88.105/(60.052 + 46.069) = 0.830$, or $83.0\,\%$, whatever yield is obtained. The remaining $17.0\,\%$ of the mass goes into water.

## Common mistakes

- **Choosing the limiting reactant by mass, or by amount alone.** In the example the acid has the larger number of moles and still runs out first. Divide each amount by its coefficient before comparing.
- **Using mole ratios on masses.** The ratio $1:2$ between $\mathrm{CaCO_3}$ and $\mathrm{HCl}$ holds for moles; the masses that react together are in the ratio $100.09 : 72.92$.
- **Starting from an unbalanced equation.** Every number after the first step is then wrong, even with careful arithmetic.
- **Computing the yield from the reactant in excess.** The theoretical yield refers to the limiting reactant.
- **Ignoring purity.** If a sample of limestone is $92\,\%$ $\mathrm{CaCO_3}$ by mass, only that fraction of the weighed mass enters the calculation.

The calculation also has a limit of principle. It assumes one known reaction, or several known ones treated separately, and it gives the largest possible extent. How far the reaction really goes is a question of equilibrium, and how soon it gets there one of kinetics.

## Connections

Stoichiometry combines [balanced equations](chemical-equations.md) with the [mole](../atoms-and-amounts/amount-of-substance-and-the-mole.md). When the reactants are in solution, amounts come from volumes and concentrations, the subject of *concentration and dilution*; when they are gases, from pressure and volume, as in *gas mixtures and gas stoichiometry*. *Acid-base titrations* and *gravimetric analysis* use the same ratios to measure an unknown amount, and *electrolysis and Faraday's laws* extends them to electrons. In [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md) the extent $\xi$ becomes the unknown to solve for, with a value between zero and $\xi_\text{max}$ when the reaction starts from the reactants alone.
