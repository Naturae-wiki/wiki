---
id: general-chemistry/chemical-reactions/concentration-and-dilution
title: "Concentration and dilution"
summary: "Molar concentration, molality, mass and mole fractions, how to convert between them and how to calculate dilutions."
prerequisites: [general-chemistry/atoms-and-amounts/amount-of-substance-and-the-mole]
tags: [chemistry, solutions, concentration, molality, mole-fraction, dilution]
aliases: [concentrazione delle soluzioni, molarità e molalità, diluizione]
references:
  - title: "Chemistry 2e, Molarity"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68703/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definitions of solution, solute, solvent and molar concentration; the dilution equation from constant amount of solute."
  - title: "Chemistry 2e, Other Units for Solution Concentrations"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68704/index.cnxml"
    license: "CC-BY-4.0"
    note: "Mass percentage, volume percentage, parts per million and per billion."
  - title: "Chemistry 2e, Composition of Commercial Acids and Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68864/index.cnxml"
    license: "CC-BY-4.0"
    note: "Density, mass percentage and molar concentration of commercial phosphoric acid, used to check the conversion."
  - title: "Chemistry 2e, Water Properties"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68863/index.cnxml"
    license: "CC-BY-4.0"
    note: "Density of water at 20, 25 and 30 °C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A solution is a homogeneous mixture: any two drops of it have the same composition. The component present in the largest amount is usually called the **solvent**, and the others, dispersed in it as separate molecules or ions, are the **solutes**. A concentration tells how much solute there is relative to the solution or to the solvent. It does not depend on the size of the sample, so a spoonful and a barrel of the same solution have the same concentration.

Several measures are in use because there are several ways to choose the "how much" and the "relative to what". Some are convenient with volumetric glassware, others with a balance, others in theory. This page defines the main ones, converts between them, and then treats dilution, where a single idea is enough: adding solvent does not change the amount of solute.

## Four measures of composition

Let the solution have volume $V$, mass $m$ and density $\rho = m/V$. The solute B has mass $m_\mathrm{B}$, molar mass $M_\mathrm{B}$ and amount $n_\mathrm{B} = m_\mathrm{B}/M_\mathrm{B}$; the solvent A has mass $m_\mathrm{A}$ and amount $n_\mathrm{A}$.

- The **molar concentration** (or amount concentration, often *molarity*) is the [amount](../atoms-and-amounts/amount-of-substance-and-the-mole.md) of solute per volume of *solution*, in $\mathrm{mol/L}$:

$$
c_\mathrm{B} = \frac{n_\mathrm{B}}{V}
$$

- The **molality** is the amount of solute per mass of *solvent*, in $\mathrm{mol/kg}$:

$$
b_\mathrm{B} = \frac{n_\mathrm{B}}{m_\mathrm{A}}
$$

- The **mass fraction** is the mass of solute per mass of solution. It has no unit and is often given in per cent:

$$
w_\mathrm{B} = \frac{m_\mathrm{B}}{m}
$$

- The **mole fraction** is the amount of the substance divided by the total amount of all components, also without unit:

$$
x_\mathrm{B} = \frac{n_\mathrm{B}}{n_\mathrm{A} + n_\mathrm{B}}
$$

The mass fractions of all components add up to 1, and so do the mole fractions. Square brackets, $[\mathrm{B}]$, denote the molar concentration of a species actually present in the solution, which can differ from the amount of substance weighed in if that substance reacts or dissociates. The old symbol M, as in "0.1 M", means $\mathrm{mol/L}$.

Traces are given as mass fractions in **parts per million** ($1\ \mathrm{ppm} = 10^{-6}$) or per billion ($10^{-9}$). In a dilute aqueous solution near room temperature one litre weighs about one kilogram, so $1\ \mathrm{ppm}$ is close to $1\unit{mg/L}$.

## Which measure to use

The molar concentration suits work with burettes and pipettes, since the amount in a measured volume is simply $n_\mathrm{B} = c_\mathrm{B}V$. Its weakness is that $V$ changes with temperature. Water has a density of $0.99821\unit{g/mL}$ at $20^\circ\mathrm{C}$ and $0.99565\unit{g/mL}$ at $30^\circ\mathrm{C}$, so a dilute aqueous solution expands by about $0.26\,\%$ over this range and its molar concentration falls by the same fraction, though nothing was added or removed.

Molality, mass fraction and mole fraction are built from masses and amounts alone. They do not change on heating, as long as nothing evaporates or reacts. Molality is therefore preferred for [colligative properties](../../thermodynamics/open-and-chemical-systems/colligative-properties.md) such as the lowering of the freezing point, and the mole fraction for the laws of [solutions](../../thermodynamics/open-and-chemical-systems/solutions.md) and of gas mixtures.

## Converting between them

Every conversion follows the same plan: choose a convenient quantity of solution, find the masses in it, and apply the definitions. Starting from the mass fraction, take a mass $m$ of solution. It contains a mass $w_\mathrm{B}m$ of solute and $(1-w_\mathrm{B})m$ of solvent (for a single solute), and its volume is $m/\rho$. Then

$$
c_\mathrm{B} = \frac{w_\mathrm{B}m/M_\mathrm{B}}{m/\rho} = \frac{w_\mathrm{B}\,\rho}{M_\mathrm{B}}, \qquad
b_\mathrm{B} = \frac{w_\mathrm{B}m/M_\mathrm{B}}{(1-w_\mathrm{B})m} = \frac{w_\mathrm{B}}{M_\mathrm{B}(1-w_\mathrm{B})}
$$

The chosen mass cancels, as it should. For the mole fraction, with $M_\mathrm{A}$ the molar mass of the solvent,

$$
x_\mathrm{B} = \frac{w_\mathrm{B}/M_\mathrm{B}}{w_\mathrm{B}/M_\mathrm{B} + (1-w_\mathrm{B})/M_\mathrm{A}}
$$

Only conversions to or from the molar concentration need the density, because only that measure involves a volume.

**Limiting case.** When the solution is very dilute, $1 - w_\mathrm{B} \approx 1$ and the first two results give $c_\mathrm{B} \approx \rho\,b_\mathrm{B}$, with $\rho$ close to the density of the solvent. In water at $25^\circ\mathrm{C}$, $\rho \approx 0.997\unit{kg/L}$, so molar concentration in $\mathrm{mol/L}$ and molality in $\mathrm{mol/kg}$ are almost the same number. In concentrated solutions, or in other solvents, they are not.

## Worked example: a concentrated acid

Commercial phosphoric acid is a solution in water with $w = 0.85$ of $\mathrm{H_3PO_4}$ ($M = 97.995\unit{g/mol}$) and a density of $1.70\unit{g/mL}$. Take $1\unit{L}$ of it.

- Its mass is $1700\unit{g}$: $0.85\times1700 = 1445\unit{g}$ of acid and $255\unit{g}$ of water.
- The amount of acid is $1445/97.995 = 14.75\unit{mol}$, so $c = 14.7\unit{mol/L}$. A table of commercial reagents gives the same value.
- The molality is $14.75\unit{mol}/0.255\unit{kg} = 57.8\unit{mol/kg}$, almost four times the number for $c$, because a litre of this solution holds only a quarter of a kilogram of water.
- The water amounts to $255/18.015 = 14.15\unit{mol}$, so $x = 14.75/(14.75+14.15) = 0.51$. In spite of the 85 per cent by mass, only about half of the molecules added are acid.

Four numbers, $14.7$, $57.8$, $0.85$ and $0.51$, describe one and the same liquid.

## Dilution

To dilute is to add solvent. The amount of solute stays the same while the volume grows from $V_1$ to $V_2$. With $n = cV$ before and after,

$$
c_1V_1 = c_2V_2
$$

The ratio $V_2/V_1$ is the **dilution factor**, and the concentration falls by exactly this factor. Volumes may be in any unit, provided it is the same on both sides.

![Dilution keeps the product of concentration and volume constant. The solid, dashed and dotted rectangles stand for the same 24 mmol of solute in 40, 80 and 200 mL of solution. Their corners lie on the hyperbola c = n/V.](../../../figures/general-chemistry/chemical-reactions/dilution-as-equal-areas.svg)

**Example.** What volume of a $0.500\unit{mol/L}$ solution of sodium chloride gives $250.0\unit{mL}$ at $0.0200\unit{mol/L}$?

$$
V_1 = \frac{c_2V_2}{c_1} = \frac{0.0200\times250.0\unit{mL}}{0.500} = 10.0\unit{mL}
$$

One transfers $10.0\unit{mL}$ with a pipette into a $250\unit{mL}$ volumetric flask and adds water up to the mark. The dilution factor is 25. Check: $0.500\times0.0100 = 5.00\times10^{-3}\unit{mol}$ taken, and $0.0200\times0.2500 = 5.00\times10^{-3}\unit{mol}$ in the flask.

For very low concentrations the operation is repeated. In a **serial dilution** each solution is made from the previous one, and the factors multiply: three steps of $1:10$ give a factor of $1000$, with volumes that can still be measured well. The errors accumulate as well, since each step inherits those of the steps before.

When two solutions of the same solute are mixed, the amounts add: $c = (c_1V_1 + c_2V_2)/V$, where $V$ is the final volume. Thus $100\unit{mL}$ at $0.20\unit{mol/L}$ with $300\unit{mL}$ at $0.040\unit{mol/L}$ give $0.080\unit{mol/L}$ if the final volume is $400\unit{mL}$. For dilute aqueous solutions this sum of volumes is a very good approximation. For concentrated solutions, or for ethanol and water, volumes are not additive and $V$ must be measured. Masses always add.

## Common mistakes

- **Volume of solvent instead of solution.** A solution of $1\unit{mol/L}$ contains one mole in a litre of finished solution. Adding one mole to a litre of water gives a volume that is, in general, different from a litre.
- **Confusing molarity and molality.** The first has the volume of solution in the denominator, the second the mass of solvent.
- **Reading $V_2$ as the volume to add.** In $c_1V_1 = c_2V_2$ it is the final volume. In the example about $240\unit{mL}$ of water is added, not 250.
- **Using $c_1V_1 = c_2V_2$ for reactions.** It says that the solute is conserved. When two substances react, the coefficients of the equation come in.
- **Mixing millilitres and litres.** With $c$ in $\mathrm{mol/L}$ and $V$ in $\mathrm{mL}$, the product is in millimoles.
- **Quoting a percentage without saying of what.** Per cent by mass and per cent by volume of the same mixture are different numbers.

## Connections

Concentrations are built on the [amount of substance](../atoms-and-amounts/amount-of-substance-and-the-mole.md). *Electrolytes in solution* asks which particles are present once a substance has dissolved, so that the concentration of an ion may be a multiple of the concentration weighed in. The *rate of reaction* is the change of a concentration with time, the *Beer-Lambert law* makes concentration measurable by light, and calibration curves in analysis rest on series of dilutions. In [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md) concentrations enter divided by the standard value $c^\circ = 1\unit{mol/L}$. In solutions that are not dilute, *activity* replaces them.
