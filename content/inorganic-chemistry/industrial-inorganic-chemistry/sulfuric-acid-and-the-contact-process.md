---
id: inorganic-chemistry/industrial-inorganic-chemistry/sulfuric-acid-and-the-contact-process
title: "Sulfuric acid and the contact process"
summary: "The catalytic oxidation of sulfur dioxide as an equilibrium problem, its staged converters, and the properties and uses of the acid."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle, inorganic-chemistry/main-group-elements/oxygen-group, physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis]
tags: [industrial-chemistry, sulfuric-acid, chemical-equilibrium, heterogeneous-catalysis, vanadium]
aliases: [acido solforico, processo di contatto, processo a contatto]
references:
  - title: "Chemistry 2e, Occurrence, Preparation, and Compounds of Oxygen"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68837/index.cnxml"
    license: "CC-BY-4.0"
    note: "Slow exothermic oxidation of sulfur dioxide, constant-boiling acid of 98.33 %, dehydrating and oxidising action, second acid constant."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation and entropies of the sulfur oxides and of sulfuric acid, basis of all computed equilibria and heats."
  - title: "Chemistry 2e, Catalysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68795/index.cnxml"
    license: "CC-BY-4.0"
    note: "Sulfuric acid among the products made on heterogeneous catalysts."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Sulfuric acid is made in larger amounts than any other manufactured compound. It rarely appears in the final product: it dissolves phosphate rock, leaches ores, dries gases, and catalyses reactions. The raw materials are sulfur, air and water, and two of the three steps are easy. The one in the middle, adding a third oxygen atom to sulfur dioxide, is the subject of the **contact process**, named after the contact of the gas with a solid catalyst.

$$
\mathrm{S + O_2 \rightarrow SO_2},\qquad \mathrm{SO_2 + \tfrac12 O_2 \rightleftharpoons SO_3},\qquad \mathrm{SO_3 + H_2O \rightarrow H_2SO_4}
$$

The middle step has the same conflict as *ammonia synthesis*: it is exothermic, so that heat spoils the equilibrium, and slow, so that cold stops it. The solution is different and elegant. Instead of high pressure one uses several stages, and lets the reaction climb towards completion in steps.

## The equilibrium

From tabulated data at $25\unit{^\circ C}$, for one mole of $\mathrm{SO_2}$,

$$
\Delta_rH^\circ = -395.72 + 296.83 = -98.9\unit{kJ/mol}
$$

$$
\Delta_rS^\circ = 256.8 - 248.2 - \tfrac12(205.2) = -94.0\unit{J/(mol\,K)}
$$

Both hardly change with temperature, because the heat capacities of the two sides are nearly equal. The constant is then

$$
\ln K = -\frac{\Delta_rH^\circ}{RT} + \frac{\Delta_rS^\circ}{R},\qquad K = \frac{p_\mathrm{SO_3}}{p_\mathrm{SO_2}\,(p_\mathrm{O_2}/p^\circ)^{1/2}}
$$

with $R$ the gas constant, $T$ the absolute temperature and $p^\circ = 1\unit{bar}$. It gives $K = 2.6\times10^{12}$ at $25\unit{^\circ C}$, $170$ at $450$, $59$ at $500$, $10$ at $600$ and $2.5$ at $700\unit{^\circ C}$. The temperature at which $K = 1$ is $98\,900/94.0 \approx 1050\unit{K}$, near $780\unit{^\circ C}$. In the flame of burning sulfur, hotter still, little trioxide can form.

**The conversion.** A burner gas might contain $10\%$ $\mathrm{SO_2}$, $11\%$ $\mathrm{O_2}$ and $79\%$ $\mathrm{N_2}$. For $100\unit{mol}$ of it let $x$ be the fraction of $\mathrm{SO_2}$ converted. Then there are $10(1-x)$ moles of $\mathrm{SO_2}$, $10x$ of $\mathrm{SO_3}$, $11-5x$ of $\mathrm{O_2}$, and $100-5x$ in all. At total pressure $p$

$$
K = \frac{x}{1-x}\left(\frac{100-5x}{11-5x}\,\frac{p^\circ}{p}\right)^{1/2}
$$

At $450\unit{^\circ C}$ and $1\unit{bar}$ the solution is $x = 0.977$. Check: $0.977/0.023 = 42.5$ and $(95.1/6.1)^{1/2} = 3.95$, whose product, $168$, agrees with $170$ within rounding. At $600\unit{^\circ C}$ only $x = 0.74$ is possible.

**What helps and what does not.** Pressure enters through a square root, and at $450\unit{^\circ C}$ it raises $x$ only from $0.977$ to $0.993$ when multiplied by ten. Since the conversion is high anyway, compressing a corrosive gas is seldom worth it, and most plants work slightly above atmospheric pressure. An excess of oxygen helps: the feed above has more than twice the oxygen required.

## The catalyst: a liquid on a solid

Without a catalyst the reaction is imperceptible at $450\unit{^\circ C}$. Platinum works, but it is expensive and easily poisoned by arsenic. Since the first half of the twentieth century vanadium(V) oxide with alkali sulfates, on porous silica, has taken its place. At working temperature the active material is a thin film of *molten* salt in the pores of the support. Vanadium passes oxygen on by changing its oxidation number:

$$
\mathrm{2\,V^{5+} + O^{2-} + SO_2 \rightarrow 2\,V^{4+} + SO_3}
$$

$$
\mathrm{2\,V^{4+} + \tfrac12 O_2 \rightarrow 2\,V^{5+} + O^{2-}}
$$

The sum is the reaction wanted, and vanadium comes back unchanged. The ions stand for vanadium oxosulfate species in the melt; the real mechanism has more steps. This differs from the picture of adsorption sites on a metal used for [heterogeneous catalysis](../../physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis.md), although the general scheme of a cycle that restores the catalyst is the same.

The melt sets a lower limit to the temperature. Below roughly $400\unit{^\circ C}$ vanadium(IV) compounds crystallise out and activity drops. Above about $600$ to $650\unit{^\circ C}$ the catalyst degrades. The window is narrow, and the reaction itself tries to leave it.

## Why the converter has stages

The heat of reaction stays in the gas if a catalyst bed is insulated. The rise of temperature follows from an energy balance. With a mean heat capacity of $33\unit{J/(mol\,K)}$, $100\unit{mol}$ of gas need $3320\unit{J}$ per kelvin, and full conversion of $10\unit{mol}$ of $\mathrm{SO_2}$ would release $989\unit{kJ}$:

$$
\Delta T = \frac{989\,000}{3320}\,x = (298\unit{K})\,x
$$

In a graph of $x$ against $T$ the gas moves along a straight line upwards and to the right, while the equilibrium curve comes down to meet it.

![Conversion of sulfur dioxide against temperature at 1 bar, computed for a gas with 10 percent sulfur dioxide and 11 percent oxygen. In bed 1 the reaction heats the gas from 430 to 620 °C and stops near the equilibrium curve at 64 percent. Cooling and two more beds bring 91 and 98 percent. After absorption of the trioxide the equilibrium for the remaining gas is the dashed line, and bed 4 reaches 99.9 percent.](../../../figures/inorganic-chemistry/industrial-inorganic-chemistry/sulfur-dioxide-conversion-in-stages.svg)

Follow the figure from the bottom.

1. **Bed 1.** The gas enters at $430\unit{^\circ C}$. At first it is far from equilibrium and the hot gas reacts fast. It arrives at $620\unit{^\circ C}$ with $x = 0.64$ and can go no further: equilibrium there allows $0.68$.
2. **Cooling.** A heat exchanger brings the gas back to $430\unit{^\circ C}$ without changing its composition. It is again far below the curve, and the heat makes steam.
3. **Beds 2 and 3.** Two more steps give $0.91$ and $0.98$. Each is shorter than the one before, since less $\mathrm{SO_2}$ remains.
4. **Absorption, then bed 4.** The equilibrium itself is in the way now. If the $\mathrm{SO_3}$ is removed, the reaction quotient falls to zero and the remaining $\mathrm{SO_2}$ can react almost completely. This is the principle of [Le Châtelier](../../general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle.md) used at its best.

The last arrangement is called **double absorption**. Its purpose is mostly the environment. For each tonne of acid, a conversion of $97.6\%$ would send $16\unit{kg}$ of $\mathrm{SO_2}$ up the chimney, and $99.9\%$ less than $1\unit{kg}$.

The calculation is a thermodynamic sketch. It assumes insulated beds and lets each go $97\%$ of the way to its equilibrium; real beds are sized by rate laws, and their number and temperatures vary.

## From trioxide to acid

One would expect the trioxide to be passed into water. The reaction is favourable and violent ($\Delta H^\circ = -132\unit{kJ/mol}$), and this is the trouble. Water vapour above the liquid meets the $\mathrm{SO_3}$ in the gas and forms a mist of fine acid droplets that is very hard to collect. The gas is therefore absorbed in acid of about $98\%$. Over a liquid of this composition the vapour pressures of both water and $\mathrm{SO_3}$ are very low; weaker acid gives off water, stronger acid $\mathrm{SO_3}$. Water is added separately to keep the concentration constant. With more trioxide the liquid becomes *oleum*, which contains disulfuric acid, $\mathrm{H_2S_2O_7}$.

The three steps together release a great deal of heat,

$$
\mathrm{S(s) + \tfrac32 O_2(g) + H_2O(l) \rightarrow H_2SO_4(l)}\qquad \Delta H^\circ = -814.0 + 285.8 = -528\unit{kJ/mol}
$$

or $5.4\unit{GJ}$ per tonne of acid. While an ammonia plant consumes energy, a sulfuric acid plant that burns sulfur exports steam and electricity.

## Properties of the acid

- **Strong in the first step, weaker in the second.** In dilute solution the first proton is lost completely, and the second with $K_\mathrm a = 1.2\times10^{-2}$. In a $0.10\unit{mol/L}$ solution, let $h$ be the amount of second protons per litre: $h(0.10+h)/(0.10-h) = 0.012$ gives $h = 0.0098$, so $[\mathrm{H^+}] = 0.110$ and $\mathrm{pH} = 0.96$. Counting two full protons would give $0.70$.
- **Greedy for water.** Mixing with water gives out so much heat that the liquid may boil and spatter. The acid must be poured slowly into the water, never the reverse. It dries gases and even removes the elements of water from sugar, leaving carbon.
- **Oxidising when hot and concentrated.** It attacks copper, $\mathrm{Cu + 2\,H_2SO_4 \rightarrow CuSO_4 + SO_2 + 2\,H_2O}$. Dilute acid does not.
- **Involatile and viscous.** Molecules are linked by many hydrogen bonds. The pure liquid conducts electricity, because it ionises itself: $\mathrm{2\,H_2SO_4 \rightleftharpoons H_3SO_4^+ + HSO_4^-}$.

The commercial acid, $96\%$ with a density of $1.84\unit{g/mL}$, has a concentration of $1840\times0.96/98.08 = 18.0\unit{mol/L}$.

## Uses

More than half of the production goes to fertilisers. Phosphate rock is insoluble; the acid turns it into phosphoric acid and gypsum:

$$
\mathrm{Ca_3(PO_4)_2 + 3\,H_2SO_4 + 6\,H_2O \rightarrow 2\,H_3PO_4 + 3\,CaSO_4{\cdot}2H_2O}
$$

Other uses are the leaching of ores, the refining of petroleum, the manufacture of detergents and pigments, and lead batteries. Much of the sulfur is now a by-product of cleaning oil and gas, and smelters of sulfide ores make acid from gas that would otherwise pollute the air.

## Common mistakes and limits

- **"A higher temperature gives more $\mathrm{SO_3}$."** It gives it faster, up to a lower ceiling.
- **"Cooling between the beds slows the plant down for nothing."** It moves the gas away from equilibrium, and this distance drives the next bed.
- **Ascribing the high yield to the catalyst.** The position of the curve is a matter of $K$ alone.
- **Using concentrations of strong acid as activities.** In concentrated solutions water is scarce, and pH loses its simple meaning.

## Connections

The chemistry of the oxides was introduced in the [oxygen group](../main-group-elements/oxygen-group.md). *Ammonia synthesis* solves the same conflict with pressure and recycling. The changes of oxidation number that make vanadium a catalyst are typical of the *transition metals*.
