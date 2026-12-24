---
id: general-chemistry/atoms-and-amounts/empirical-and-molecular-formulas
title: "Empirical and molecular formulas"
summary: "From mass percentages or combustion data to the simplest ratio of atoms, and from the molar mass to the true molecular formula."
prerequisites: [general-chemistry/atoms-and-amounts/amount-of-substance-and-the-mole, general-chemistry/atoms-and-amounts/chemical-formulas-and-nomenclature]
tags: [general-chemistry, empirical-formula, molecular-formula, combustion-analysis, elemental-analysis]
aliases: [formula minima e formula molecolare, formula empirica, analisi elementare]
references:
  - title: "Chemistry 2e, Determining Empirical and Molecular Formulas"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68702/index.cnxml"
    license: "CC-BY-4.0"
    note: "Percent composition, conversion of masses to mole ratios, scaling to whole numbers, molecular formula from the molar mass."
  - title: "Chemistry 2e, Quantitative Chemical Analysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68716/index.cnxml"
    license: "CC-BY-4.0"
    note: "Principle of combustion analysis: water and carbon dioxide are collected on separate absorbers and weighed."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Nobody reads a formula off a sample of white powder. What an instrument or a balance can provide is the mass of each element in it, and a formula has to be worked out from those masses. The difficulty is that a formula counts atoms while a balance weighs them, and atoms of different elements have different masses. The mole removes the difficulty: dividing each mass by a molar mass turns grams into numbers of atoms, up to a common factor.

That common factor is the reason the work has two stages. The masses of the elements give the *ratio* of the atoms, which is the **empirical formula**. They cannot give the size of the molecule, because two molecules hold the same proportions as one. A separate measurement, the molar mass, settles that and gives the **molecular formula**.

## Mass fractions and atom ratios

The **mass fraction** of an element $\mathrm{E}$ in a compound is

$$
w_\mathrm{E} = \frac{m_\mathrm{E}}{m},
$$

where $m_\mathrm{E}$ is the mass of the element in a sample of mass $m$. It is a pure number, often given as a percentage. For a pure compound it does not depend on the size of the sample.

Suppose the formula is $\mathrm{A}_a\mathrm{B}_b$, with molar masses $M_\mathrm{A}$ and $M_\mathrm{B}$ of the elements and $M = aM_\mathrm{A} + bM_\mathrm{B}$ of the compound. An amount $n$ of compound contains $an$ of element $\mathrm{A}$, with mass $m_\mathrm{A} = anM_\mathrm{A}$, in a total mass $m = nM$. Hence

$$
w_\mathrm{A} = \frac{a\,M_\mathrm{A}}{M}, \qquad w_\mathrm{B} = \frac{b\,M_\mathrm{B}}{M} .
$$

This predicts percentages from a known formula. To go backwards, divide each mass fraction by the molar mass of its element:

$$
\frac{w_\mathrm{A}}{M_\mathrm{A}} : \frac{w_\mathrm{B}}{M_\mathrm{B}} = \frac{a}{M} : \frac{b}{M} = a : b .
$$

The unknown $M$ cancels. This is why the ratio $a:b$ can be found without knowing $M$, and also why $M$ cannot be found from percentages alone: multiplying $a$ and $b$ by the same number multiplies $M$ too and leaves every $w$ unchanged. The argument is the same for three or more elements.

## The procedure, with an iron oxide

An oxide of iron is found to contain $72.4\,\%$ of iron and $27.6\,\%$ of oxygen by mass.

**1. Take a convenient mass.** In $100\unit{g}$ there are $72.4\unit{g}$ of iron and $27.6\unit{g}$ of oxygen.

**2. Convert to amounts.**

$$
n_\mathrm{Fe} = \frac{72.4\unit{g}}{55.845\unit{g/mol}} = 1.296\unit{mol}, \qquad n_\mathrm{O} = \frac{27.6\unit{g}}{15.999\unit{g/mol}} = 1.725\unit{mol} .
$$

**3. Divide by the smallest.** The ratio $\mathrm{Fe}:\mathrm{O}$ is $1 : 1.331$.

**4. Look for whole numbers.** The value $1.331$ is close to $4/3$. Multiplying by $3$ gives $3 : 3.99$, so the empirical formula is $\mathrm{Fe_3O_4}$.

Rounding $1.331$ to $1$ would have given $\mathrm{FeO}$, which contains $77.7\,\%$ of iron, far from the data; $\mathrm{Fe_2O_3}$ would have $69.9\,\%$. The formula found gives $72.36\,\%$, in agreement. Calculating the percentages back from the result is the best check of the whole procedure.

Decimal parts worth recognising are $0.5$ (multiply by $2$), $0.33$ and $0.67$ (by $3$), $0.25$ and $0.75$ (by $4$). This oxide is an ionic solid without molecules, so its empirical formula is the final answer.

## Combustion analysis

For organic compounds the classical source of data is combustion. A weighed sample is burned completely in excess oxygen, so that all the carbon becomes $\mathrm{CO_2}$ and all the hydrogen becomes $\mathrm{H_2O}$. The gases pass through one tube that retains water and then another that retains carbon dioxide, and the gain in mass of each tube is measured. Modern instruments separate and detect the gases instead of weighing them, but the reasoning is the same.

Each molecule of $\mathrm{CO_2}$ carries one carbon atom and each molecule of $\mathrm{H_2O}$ carries two hydrogen atoms:

$$
n_\mathrm{C} = \frac{m_\mathrm{CO_2}}{M_\mathrm{CO_2}}, \qquad n_\mathrm{H} = \frac{2\,m_\mathrm{H_2O}}{M_\mathrm{H_2O}} .
$$

Oxygen must be treated differently, because the oxygen in the products comes partly from the sample and partly from the gas supplied. If the compound contains only $\mathrm{C}$, $\mathrm{H}$ and $\mathrm{O}$, the oxygen is what is left of the sample mass $m$:

$$
m_\mathrm{O} = m - n_\mathrm{C}M_\mathrm{C} - n_\mathrm{H}M_\mathrm{H} .
$$

![Combustion analysis of a 0.2500 gram sample: it burns in oxygen in a furnace, the first absorber gains 0.1144 grams of water and the second 0.3727 grams of carbon dioxide. Below, the masses and amounts of oxygen, hydrogen and carbon give the ratio C to H to O of 1 to 1.5 to 1, the empirical formula C2H3O2 and, with the molar mass, C4H6O4.](../../../figures/general-chemistry/atoms-and-amounts/combustion-analysis.svg)

## Worked example: from tube masses to a molecule

A white solid containing only carbon, hydrogen and oxygen is burned. From $0.2500\unit{g}$ of sample the tubes gain $0.3727\unit{g}$ of $\mathrm{CO_2}$ and $0.1144\unit{g}$ of $\mathrm{H_2O}$. The amounts are

$$
n_\mathrm{C} = \frac{0.3727}{44.009} = 8.469\times10^{-3}\unit{mol}, \qquad n_\mathrm{H} = \frac{2\times0.1144}{18.015} = 1.270\times10^{-2}\unit{mol} .
$$

The corresponding masses are $0.1017\unit{g}$ of carbon and $0.0128\unit{g}$ of hydrogen. The remainder is oxygen:

$$
m_\mathrm{O} = 0.2500 - 0.1017 - 0.0128 = 0.1355\unit{g}, \qquad n_\mathrm{O} = \frac{0.1355}{15.999} = 8.47\times10^{-3}\unit{mol} .
$$

The ratio $\mathrm{C}:\mathrm{H}:\mathrm{O}$ is $1 : 1.5 : 1$. Multiplying by $2$ gives the empirical formula $\mathrm{C_2H_3O_2}$.

Now the size of the molecule. The molecular formula is a whole multiple $k$ of the empirical one, so

$$
k = \frac{M}{M_\text{emp}}, \qquad (\mathrm{C_2H_3O_2})_k .
$$

Here $M_\text{emp} = 2\times12.011 + 3\times1.008 + 2\times15.999 = 59.04\unit{g/mol}$. A separate measurement, for example by mass spectrometry, gives $M = 118\unit{g/mol}$. Then $k = 118/59.04 = 2.00$ and the molecular formula is $\mathrm{C_4H_6O_4}$. This is the composition of butanedioic (succinic) acid.

Because $k$ must be a whole number, a rough molar mass is enough: any value between $115$ and $121\unit{g/mol}$ would give $k$ between $1.95$ and $2.05$, and the answer would still be $2$.

## How good must the data be?

Whole numbers forgive small errors, up to a point. For the iron oxide, an error of $+0.5$ in the percentage of iron, $72.9\,\%$ instead of $72.4\,\%$, moves the ratio from $1.33$ to $1.30$, still closer to $4/3$ than to $5/4$. When the formula contains larger numbers the margin shrinks. The alkanes $\mathrm{C_{10}H_{22}}$ and $\mathrm{C_{11}H_{24}}$ contain $84.41\,\%$ and $84.52\,\%$ of carbon. Only $0.11$ separates them, and an analysis uncertain by a few tenths of a percent cannot choose. In the limit of a very long chain the composition tends to that of $\mathrm{CH_2}$, $85.63\,\%$ of carbon, whatever the length. The molar mass is then the measurement that decides.

## Common mistakes and limits

- **Using mass percentages as subscripts.** The oxide above is not $\mathrm{Fe_{72.4}O_{27.6}}$: divide by the molar masses first.
- **Dividing by $M(\mathrm{H_2})$ or $M(\mathrm{O_2})$.** The formula counts atoms, so use $1.008$ and $15.999\unit{g/mol}$.
- **Forgetting the factor $2$ for hydrogen** in the water collected.
- **Rounding too soon.** Values such as $1.33$ and $1.5$ carry information; do not force them to $1$ or $2$.
- **Taking oxygen by difference when other elements are present.** Nitrogen, sulfur or a halogen would be counted as oxygen. They must be determined separately. All the errors of the other results also end up in the oxygen.
- **Analysing an impure or damp sample.** Absorbed water lowers the carbon, usually raises the hydrogen (water itself has $11.2\,\%$), and yields a plausible but false formula.

Even a correct molecular formula does not identify a compound. Methanal, $\mathrm{CH_2O}$, ethanoic acid, $\mathrm{C_2H_4O_2}$, and glucose, $\mathrm{C_6H_{12}O_6}$, share one empirical formula; the molar mass ($30.03$, $60.05$ and $180.16\unit{g/mol}$) tells them apart. But methyl methanoate is $\mathrm{C_2H_4O_2}$ as well, an isomer of ethanoic acid. How the atoms are connected must come from other evidence, chiefly spectroscopy.

## Connections

The calculation joins two earlier pages: [amount of substance and the mole](amount-of-substance-and-the-mole.md) for the step from mass to number, and [chemical formulas and nomenclature](chemical-formulas-and-nomenclature.md) for what a formula means. *Stoichiometry* applies the same conversions to reactions. In analytical chemistry, *mass spectrometry* supplies the molar mass, and in organic chemistry the *degree of unsaturation* is the first structural information extracted from a molecular formula.
