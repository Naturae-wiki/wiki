---
id: general-chemistry/atoms-and-amounts/relative-atomic-mass
title: "Relative atomic mass"
summary: "The unified atomic mass unit, isotopic abundances, and why the tabulated atomic mass of an element is an average over its natural isotopes."
prerequisites: [general-chemistry/atoms-and-amounts/atoms-elements-and-isotopes]
tags: [general-chemistry, atomic-mass, isotopic-abundance, atomic-mass-unit, isotopes]
aliases: [massa atomica relativa, peso atomico, unità di massa atomica]
references:
  - title: "Chemistry 2e, Atomic Structure and Symbolism"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68692/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of the unit from carbon-12, atomic mass as abundance-weighted mean, mass spectrometry, variation of boron with its source."
  - title: "periodictable (Python package), module mass.py"
    author: "Paul Kienzle"
    url: "https://github.com/python-periodictable/periodictable"
    license: "public-domain"
    note: "Isotopic masses (AME 2020), CIAAW abundances, conventional values and intervals for B, C, Si, Cl, Br and Pb."
  - title: "Standard atomic weight"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Standard_atomic_weight"
    license: "CC-BY-SA-4.0"
    note: "Definition as an abundance-weighted mean for terrestrial sources, intervals and abridged values for boron and lead."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Every box of the periodic table carries a number such as $35.45$ for chlorine. It looks like the mass of a chlorine atom, but no chlorine atom has that mass. Natural chlorine is a mixture of two isotopes, one with mass close to $35$ and one close to $37$ on the usual scale, and $35.45$ is their average, weighted by how common each is. It is like the statement that a family has $1.6$ children: true of the population, false of every member.

The average is nevertheless the number a chemist needs. A visible grain of salt holds more than $10^{16}$ chlorine atoms, a fair sample of the mixture, so its mass is the number of atoms times the average. This page builds that number in three steps: a unit of mass suited to atoms, the masses of the single isotopes, and the average over their abundances.

## The unified atomic mass unit

Atoms weigh between about $10^{-27}$ and $10^{-24}\unit{kg}$, and it is easier to compare two atomic masses with each other than either with a kilogram. So one atom serves as the reference. The **unified atomic mass unit**, symbol $\mathrm{u}$, also called the dalton ($\mathrm{Da}$), is one twelfth of the mass of a free neutral atom of carbon-12 in its ground state:

$$
1\unit{u} = m_\text{u} = \frac{m(^{12}\mathrm{C})}{12} = 1.66053907\times10^{-27}\unit{kg}.
$$

The mass of $\mathrm{^{12}C}$ is $12\unit{u}$ exactly, by definition, while the value of the unit in kilograms is measured. A twelfth is chosen because carbon-12 contains $12$ protons and neutrons, so that any nuclide with mass number $A$ has a mass near $A\unit{u}$.

Near, but not equal. A free proton weighs $1.0073\unit{u}$, a free neutron $1.0087\unit{u}$, and part of that mass is lost as energy when they bind into a nucleus. The loss is different for each nucleus (see [nuclear mass](../../nuclear-physics/nuclear-properties/nuclear-mass.md)), so chlorine-35 has a mass of $34.96885\unit{u}$ and silicon-28 of $27.97693\unit{u}$. Only for carbon-12 is the agreement exact.

## Relative masses: one atom, and one element

The **relative isotopic mass** of a nuclide $i$ is its atomic mass $m_i$ divided by the unit:

$$
A_{\mathrm{r},i} = \frac{m_i}{m_\text{u}} .
$$

It is a ratio of two masses, so it has no unit. "The mass is $34.97\unit{u}$" and "the relative mass is $34.97$" say the same thing.

For an element $\mathrm{E}$ we want the average over the atoms in a sample. Suppose the sample contains $N_1$ atoms of isotope $1$, $N_2$ of isotope $2$ and so on, $N = \sum_i N_i$ in total. The total mass is the sum of the parts, and the mean mass per atom is that total divided by $N$:

$$
\bar m = \frac{N_1 m_1 + N_2 m_2 + \dots}{N} = \sum_i \frac{N_i}{N}\,m_i .
$$

The ratio $x_i = N_i/N$ is the **isotopic abundance**: the fraction of the atoms that are isotope $i$, a pure number between $0$ and $1$. Dividing by $m_\text{u}$ gives the **relative atomic mass** of the element, also called its atomic weight:

$$
A_\mathrm{r}(\mathrm{E}) = \frac{\bar m}{m_\text{u}} = \sum_i x_i\,A_{\mathrm{r},i}, \qquad \sum_i x_i = 1 .
$$

Isotopic masses and abundances both come from a mass spectrometer. Atoms or molecules are turned into ions, sorted by the ratio of mass to charge, and counted; the position of each peak gives a mass, its height an abundance.

![Atoms in every hundred against relative isotopic mass. Silicon has a tall line at 28 (92.25 per cent) and two small ones at 29 and 30, and the mean, 28.085, lies just above the tall line. Bromine has two nearly equal lines at 79 and 81, and the mean, 79.904, falls between them where no isotope exists.](../../../figures/general-chemistry/atoms-and-amounts/relative-atomic-mass-as-balance-point.svg)

The figure gives a mechanical picture. If each line is a weight, proportional to the abundance and placed on a ruler at the isotopic mass, then $A_\mathrm{r}$ is the point where the ruler balances. For silicon the balance point is close to the heavy weight at $28$. For bromine it falls almost midway, near $80$, although natural bromine contains no bromine-80.

## Worked examples

**Silicon, from abundances to the mean.** The three isotopes have the following data.

| Isotope | Relative isotopic mass | Abundance $x_i$ | Contribution |
|---|---|---|---|
| $\mathrm{^{28}Si}$ | $27.97693$ | $0.92255$ | $25.8100$ |
| $\mathrm{^{29}Si}$ | $28.97649$ | $0.04672$ | $1.3538$ |
| $\mathrm{^{30}Si}$ | $29.97377$ | $0.03074$ | $0.9212$ |

The sum is $A_\mathrm{r}(\mathrm{Si}) = 28.085$, the tabulated value. (The products were computed with one more digit in the abundances than is shown.)

**Silver, from the mean to the abundances.** Silver has two stable isotopes, with relative masses $106.90509$ and $108.90476$, and $A_\mathrm{r} = 107.8682$. Let $x$ be the abundance of the lighter one; the other must then be $1 - x$:

$$
107.8682 = 106.90509\,x + 108.90476\,(1 - x)
$$

$$
x = \frac{108.90476 - 107.8682}{108.90476 - 106.90509} = \frac{1.03656}{1.99967} = 0.5184 .
$$

So $51.84\,\%$ of the atoms are silver-107 and $48.16\,\%$ silver-109. The method works because two abundances that add up to one contain a single unknown; with three isotopes the mean alone is not enough.

**A molecule.** For a molecule the relative masses of its atoms are added, which gives the **relative molecular mass** $M_\mathrm{r}$. For carbon dioxide, $M_\mathrm{r} = 12.011 + 2\times15.999 = 44.009$. Strictly, the molecule is lighter than its separate atoms by the mass equivalent of the bond energy, but that is tiny: for $\mathrm{H_2}$, with $436\unit{kJ/mol}$, the correction $E/c^2$ is about $2$ parts in $10^9$ of the mass.

## Why some values are ranges

The formula contains the abundances of a particular sample, so $A_\mathrm{r}$ is not a constant of nature. For most purposes it behaves like one, because geological and chemical processes mix isotopes thoroughly and hardly separate them. For some elements modern measurements are good enough to see differences between sources, and IUPAC then publishes an interval beside a conventional value.

Boron is a clear case: its conventional value is $10.81$, with an interval from $10.806$ to $10.821$. The isotopes have relative masses $10.01294$ and $11.00931$, so the calculation used for silver gives a boron-10 abundance between $20.4\,\%$ and $18.9\,\%$. The lighter boron is richer in the lighter isotope, as it must be.

Lead varies more, from $206.14$ to $207.94$ in normal materials, about $0.9\,\%$, because three of its isotopes are end products of the radioactive decay of uranium and thorium, and their amounts depend on the history of the rock. At the other extreme, elements with one stable isotope and no long-lived radioactive one, such as fluorine and gold, have no mixture to vary, and their values are known to many digits.

Two checks follow from the formula. With a single isotope, $x_1 = 1$ and $A_\mathrm{r} = A_{\mathrm{r},1}$. And since a weighted mean with positive weights always lies between the smallest and the largest value, a result outside the range of the isotopic masses signals an arithmetic error.

## Common mistakes

- **Averaging without weights.** The plain mean of $35$ and $37$ is $36$, not $35.45$, because about three chlorine atoms in four are the lighter isotope.
- **Using mass fractions as abundances.** The $x_i$ count atoms. Chlorine has $75.8\,\%$ of its atoms as $\mathrm{^{35}Cl}$, but these make up $74.8\,\%$ of the mass.
- **Expecting to find the average atom.** A mass spectrum of $\mathrm{Cl_2}$ has lines near $70$, $72$ and $74$, for the pairs 35–35, 35–37 and 37–37, and none at the mean value $70.9$. With single molecules, use isotopic masses; with weighed samples, use $A_\mathrm{r}$.
- **Rounding $A_\mathrm{r}$ to get the commonest isotope.** For bromine that would give $80$, an isotope absent from nature.
- **Using the table for enriched materials.** Isotopically enriched boron, lithium or uranium needs the formula with its own abundances.

## Connections

The page builds on [atoms, elements and isotopes](atoms-elements-and-isotopes.md), where mass number and isotope are defined. The next step is *amount of substance and the mole*: it turns relative atomic masses into molar masses in grams per mole, which lets a balance count atoms. In analytical chemistry, *mass spectrometry* uses the isotope pattern in the opposite direction, to recognise chlorine or bromine in an unknown molecule.
