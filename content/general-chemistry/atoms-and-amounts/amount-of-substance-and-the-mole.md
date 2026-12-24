---
id: general-chemistry/atoms-and-amounts/amount-of-substance-and-the-mole
title: "Amount of substance and the mole"
summary: "The mole as a fixed number of entities, the Avogadro constant and molar mass, which link weighed masses to numbers of atoms and molecules."
prerequisites: [general-chemistry/atoms-and-amounts/relative-atomic-mass]
tags: [general-chemistry, mole, avogadro-constant, molar-mass, amount-of-substance]
aliases: [quantità di sostanza, mole e massa molare, costante di Avogadro]
references:
  - title: "Chemistry 2e, Formula Mass and the Mole Concept"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68700/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of the mole with 6.02214076e23 entities, molar mass and its numerical link with formula mass, conversions between mass, moles and number."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Atoms combine by number: two hydrogen atoms for each oxygen atom make water, whatever they weigh. A balance, however, reports mass, and atoms of different elements have different masses. To mix substances in the right proportions a chemist must count particles by weighing them.

A bank does the same with coins. If one coin of a certain type weighs $5\unit{g}$, a bag with $2\unit{kg}$ of them holds $400$ coins, and nobody needs to count. For atoms the idea is identical, but the numbers are so large that the count itself needs a unit. That unit is the **mole**, and the quantity it measures is the **amount of substance**.

## Definition of the mole

One **mole** (symbol $\mathrm{mol}$) contains exactly $6.02214076\times10^{23}$ specified entities. The entities may be atoms, molecules, ions, electrons or any other stated group of particles.

The number of entities in a sample, $N$, and its amount of substance, $n$, are proportional:

$$
N = n\,N_\text{A}, \qquad N_\text{A} = 6.02214076\times10^{23}\unit{mol^{-1}} .
$$

Here $N$ is a pure number, $n$ is in moles, and $N_\text{A}$, the **Avogadro constant**, is in "per mole". The value has been exact since 2019, when the units of the SI were redefined by fixing constants (see [SI units](../../experimental-methods/measurement-and-uncertainty/si-units.md)).

Two features of the definition matter in practice. First, the mole is a number of things, not a mass: a mole of lead and a mole of hydrogen molecules contain equally many entities and differ in mass by a factor of about $100$. Second, the entity must be named. "One mole of oxygen" is ambiguous: one mole of oxygen molecules, $\mathrm{O_2}$, contains two moles of oxygen atoms.

## Molar mass

The **molar mass** $M$ of a substance is its mass per amount of substance:

$$
M = \frac{m}{n},
$$

with the sample mass $m$ in grams, $n$ in moles and $M$ in $\mathrm{g/mol}$ (the coherent SI unit is $\mathrm{kg/mol}$).

It is found from the relative atomic masses of the periodic table. A sample of $N$ entities, each with mean mass $\bar m = A_\mathrm{r}\,m_\text{u}$, where $m_\text{u}$ is the unified atomic mass unit, has mass $m = N A_\mathrm{r} m_\text{u}$. Substituting $N = nN_\text{A}$ and dividing by $n$,

$$
M = A_\mathrm{r}\,(N_\text{A}\,m_\text{u}) .
$$

The factor in brackets is the same for every substance. Its value is

$$
N_\text{A}\,m_\text{u} = 6.02214076\times10^{23}\unit{mol^{-1}}\times1.66053907\times10^{-24}\unit{g} = 1.00000000\unit{g/mol} .
$$

So the molar mass in grams per mole has the same numerical value as the relative atomic mass. This is not luck. Before 2019 the mole was *defined* as the amount containing as many entities as there are atoms in $12\unit{g}$ of carbon-12, which made the product exactly $1\unit{g/mol}$. The number adopted in 2019 was chosen to keep that agreement; the product is now a measured quantity, equal to $1\unit{g/mol}$ within about one part in $10^9$, a difference without practical effect.

For a compound the relative atomic masses are added, each multiplied by its number of atoms in the formula. For water, $M = 2\times1.008 + 15.999 = 18.015\unit{g/mol}$. A salt such as sodium chloride has no molecules; the entity is then the **formula unit**, one $\mathrm{Na^+}$ and one $\mathrm{Cl^-}$, with $M = 22.990 + 35.45 = 58.44\unit{g/mol}$. The mass of the electrons moved to form the ions cancels, since the cation loses what the anion gains.

## From mass to number

The two proportionalities form a chain with the amount of substance in the middle:

$$
m \;\xrightarrow{\;\div M\;}\; n \;\xrightarrow{\;\times N_\text{A}\;}\; N .
$$

![Mass against amount of substance: straight lines through the origin whose slopes are the molar masses of lead, sodium chloride, aluminium and water. A dashed horizontal line at 50 grams meets them at 0.24, 0.86, 1.85 and 2.78 moles, so equal masses contain different numbers of entities, read on the upper axis.](../../../figures/general-chemistry/atoms-and-amounts/mass-against-amount.svg)

In the figure each substance is a straight line, $m = Mn$, with slope $M$. The horizontal dashed line compares equal masses: $50\unit{g}$ of water contains $2.78\unit{mol}$ of molecules, $50\unit{g}$ of lead only $0.24\unit{mol}$ of atoms, because each lead atom is much heavier. A vertical line would compare equal amounts, and therefore equal numbers of entities, with different masses.

## Worked examples

**Sucrose in a sugar cube.** A cube weighs $4.00\unit{g}$; sucrose is $\mathrm{C_{12}H_{22}O_{11}}$. Its molar mass is

$$
M = 12\times12.011 + 22\times1.008 + 11\times15.999 = 342.30\unit{g/mol} .
$$

The amount is $n = 4.00/342.30 = 0.0117\unit{mol}$, and the number of molecules $N = 0.0117\times6.022\times10^{23} = 7.04\times10^{21}$ (keeping the unrounded $n$). Each molecule has twelve carbon atoms, so the cube contains $12\times0.011686 = 0.140\unit{mol}$ of carbon, with a mass of $0.1402\times12.011 = 1.68\unit{g}$.

**Ions in a salt.** How many ions are there in $2.50\unit{g}$ of calcium chloride, $\mathrm{CaCl_2}$, with $M = 110.98\unit{g/mol}$? The amount of formula units is $2.50/110.98 = 0.02253\unit{mol}$. Each one supplies one $\mathrm{Ca^{2+}}$ and two $\mathrm{Cl^-}$, so there are $0.0225\unit{mol}$ of calcium ions and $0.0451\unit{mol}$ of chloride ions, $0.0676\unit{mol}$ in all, or $4.07\times10^{22}$ ions.

**From amount to mass.** A reaction needs $0.150\unit{mol}$ of sodium hydrogencarbonate, $\mathrm{NaHCO_3}$, with $M = 84.006\unit{g/mol}$. The mass to weigh is $m = nM = 0.150\times84.006 = 12.6\unit{g}$.

In each case the units guide the operation: grams divided by grams per mole leave moles, and moles times "per mole" leave a pure number.

## Checks: counting atoms in a crystal

Is $N_\text{A}$ consistent with what can be measured directly? Silicon crystals allow a sharp test. X-ray diffraction shows that a silicon crystal repeats in cubes with an edge of $a = 543.102\unit{pm}$, each containing eight atoms. The volume per atom is therefore $a^3/8$. The volume of one mole of atoms, molar mass divided by density, is $V_\text{m} = 12.05883\unit{cm^3/mol}$. Dividing one by the other,

$$
N_\text{A} = \frac{8\,V_\text{m}}{a^3} = \frac{8\times12.05883\unit{cm^3/mol}}{(5.43102\times10^{-8}\unit{cm})^3} = 6.0221\times10^{23}\unit{mol^{-1}} .
$$

Measurements of this kind, on silicon spheres of extreme quality, helped to settle the value fixed in 2019.

A rougher check uses water. One mole occupies $18.015\unit{g}/0.997\unit{g/cm^3} = 18.07\unit{cm^3}$ at $25\,^\circ\mathrm{C}$. Shared among $6.022\times10^{23}$ molecules, that is $3.00\times10^{-23}\unit{cm^3}$ each, a cube with an edge of $0.31\unit{nm}$: the right size for a molecule of three atoms.

## Common mistakes and limits

- **Not naming the entity.** For $1.00\unit{g}$ of oxygen gas, the amount is $0.0313\unit{mol}$ of $\mathrm{O_2}$ but $0.0625\unit{mol}$ of $\mathrm{O}$ atoms.
- **Confusing mass ratios with number ratios.** Equal masses of two substances contain equal numbers of entities only if their molar masses are equal.
- **Mixing $A_\mathrm{r}$, $m$ and $M$.** For carbon the relative atomic mass is $12.011$ (no unit), the mean mass of an atom is $12.011\unit{u}$, and the molar mass is $12.011\unit{g/mol}$. The digits agree, but the last two differ by a factor of about $6\times10^{23}$ per mole.
- **Calling $N_\text{A}$ a pure number.** With its unit $\mathrm{mol^{-1}}$ it converts between two quantities, and the unit is a useful check.
- **Rounding too early.** Carry one or two extra digits until the last step.

The molar mass is an average property. It assumes the natural mixture of isotopes, and for a polymer, whose chains have different lengths, a single value of $M$ describes the mean only.

## Connections

The page rests on [relative atomic mass](relative-atomic-mass.md), which supplies the numbers that become molar masses. *Empirical and molecular formulas* runs the calculation backwards, from measured masses to a formula. *Stoichiometry* uses moles because chemical equations relate numbers of particles, and *concentration and dilution* divides an amount by a volume. In thermodynamics, the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) connects $n$ with the pressure, volume and temperature of a gas.
