---
id: inorganic-chemistry/solid-state-chemistry/extraction-of-metals
title: "Extraction of metals and Ellingham diagrams"
summary: "Which reducing agent can free a metal from its oxide at a given temperature, read from Gibbs energies, with iron and aluminium as examples."
prerequisites: [general-chemistry/thermochemistry/gibbs-energy-of-reaction, physical-chemistry/electrochemistry/electrolysis]
tags: [solid-state-chemistry, metallurgy, ellingham-diagram, gibbs-energy, reduction, electrolysis]
aliases: ["estrazione dei metalli", "diagramma di Ellingham", "metallurgia estrattiva"]
references:
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation and entropies of metals, oxides, CO and CO2 used for every line and example."
  - title: "Chemistry 2e, Occurrence, Preparation, and Properties of Transition Metals and Their Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68842/index.cnxml"
    license: "CC-BY-4.0"
    note: "Zones and reactions of the blast furnace, limestone and slag, roasting of sulfide ores."
  - title: "Chemistry 2e, Occurrence and Preparation of the Representative Metals"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68830/index.cnxml"
    license: "CC-BY-4.0"
    note: "Hall-Héroult cell of 1886: alumina from bauxite dissolved in molten cryolite, gases at the anode."
  - title: "Ellingham diagram"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ellingham_diagram"
    license: "CC-BY-SA-4.0"
    note: "Harold Ellingham, 1944; slopes of the lines, crossing of the CO and CO2 lines near 700 °C, carbide formation with chromium, purely thermodynamic character."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Gold can be picked up from a river bed as metal. Iron has to be won from its ore in a furnace, and aluminium, although more abundant in the Earth's crust than iron, was a rarity until the end of the nineteenth century. The reason is how strongly each metal holds oxygen. To extract a metal from its oxide, something else must take the oxygen away, and it must want it more than the metal does at the temperature of the furnace.

This makes extraction a competition, and Gibbs energy is the referee. An **Ellingham diagram** puts the competitors on a single sheet: one line for each element, showing how its attraction for oxygen changes with temperature. Two lines are enough to say who wins.

## From ore to metal

Metals are found in nature mainly as oxides, sulfides, carbonates and chlorides, mixed with worthless rock. The usual sequence has three stages:

1. **Preparation.** The mineral is concentrated. Sulfides are often *roasted*, that is, heated in air to turn them into oxides, with sulfur dioxide as a by-product. Carbonates give oxides on heating.
2. **Reduction** of the compound to the metal, by a chemical agent or by a current.
3. **Refining**, to remove impurities.

This page is about the second stage, for oxides.

## The Ellingham diagram: definition

To compare elements fairly, write each oxidation so that it consumes *one mole of $\mathrm{O_2}$*. For a metal $\mathrm M$ with oxide $\mathrm{M}_a\mathrm{O}_b$,

$$
\mathrm{\frac{2a}{b}\,M + O_2(g) \rightarrow \frac2b\,M}_a\mathrm{O}_b .
$$

The diagram plots its standard Gibbs energy, in $\mathrm{kJ}$ per mole of $\mathrm{O_2}$, against the absolute temperature $T$:

$$
\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ .
$$

If $\Delta_r H^\circ$ and $\Delta_r S^\circ$ are taken as constant, as on the page about the [Gibbs energy of reaction](../../general-chemistry/thermochemistry/gibbs-energy-of-reaction.md), each line is straight. It starts from $\Delta_r H^\circ$ at $T=0$ and has slope $-\Delta_r S^\circ$. The lower the line, the more stable the oxide toward metal and oxygen. Harold Ellingham introduced these diagrams in 1944.

**Why the metal lines are nearly parallel.** Solid metal plus one mole of gas becomes solid oxide. The entropy lost is mostly that of the oxygen, $205\unit{J/(mol\,K)}$ at $298\unit{K}$, partly offset by the difference between the solids. So $\Delta_r S^\circ$ lies between about $-130$ and $-215\unit{J/(mol\,K)}$ for the oxides considered here, and all these lines rise.

**Why carbon is different.** In

$$
\mathrm{2\,C(s) + O_2(g) \rightarrow 2\,CO(g)}, \qquad \Delta_r H^\circ = -221.0\unit{kJ}, \quad \Delta_r S^\circ = +178.7\unit{J/K},
$$

one mole of gas becomes two. The entropy rises, and the line goes *down*. The oxidation to $\mathrm{CO_2}$ has almost no change in the amount of gas ($\Delta_r S^\circ = +2.9\unit{J/K}$) and a nearly horizontal line. The two cross at $981\unit{K}$, about $710\unit{^\circ C}$. Above it carbon burns preferably to the monoxide.

## Reading the diagram: subtract two lines

Take two oxidations, of metal $\mathrm M$ and of a reducing agent $\mathrm R$, each with one mole of $\mathrm{O_2}$. The second minus the first is

$$
\text{oxide of M} + \mathrm{R} \rightarrow \mathrm{M} + \text{oxide of R}, \qquad \Delta G^\circ = \Delta G^\circ_\mathrm{R} - \Delta G^\circ_\mathrm{M} .
$$

The oxygen cancels because both use the same amount. The reduction is favourable, under standard conditions, if $\Delta G^\circ_\mathrm{R} < \Delta G^\circ_\mathrm{M}$. In words: **an element can reduce the oxides whose lines lie above its own.** The vertical distance between the lines is the Gibbs energy released, and a crossing is the temperature where the balance changes sign.

![Ellingham diagram from data at 298 K, taken as constant. Solid lines for silver, copper, iron, chromium, aluminium and calcium rise from left to right, with silver at the top and calcium at the bottom. The dashed line of carbon burning to carbon monoxide falls, and passes below iron at 1019 K, chromium at 1490 K and aluminium at 2312 K; the crossings are circled.](../../../figures/inorganic-chemistry/solid-state-chemistry/ellingham-diagram-of-common-oxides.svg)

**A line above zero** means that the oxide decomposes by itself in oxygen at $1\unit{bar}$. For silver oxide,

$$
T = \frac{62.1\unit{kJ}}{0.1328\unit{kJ/K}} \approx 468\unit{K},
$$

so moderate heating is enough. For copper the estimate is above $2200\unit{K}$, and a reducing agent is needed. The line of carbon burning to $\mathrm{CO}$ lies below copper from about $350\unit{K}$ on, and that to $\mathrm{CO_2}$ at every temperature, which means that reduction of copper oxide is limited by its rate and not by its thermodynamics. It is no surprise that copper was smelted long before iron.

## Iron: how hot must the furnace be?

For iron(II) oxide the data give, per mole of $\mathrm{O_2}$,

$$
\mathrm{2\,Fe + O_2 \rightarrow 2\,FeO}: \qquad \Delta_r H^\circ = -544.0\unit{kJ}, \quad \Delta_r S^\circ = -138.3\unit{J/K} .
$$

The lines of iron and carbon meet where $-544.0 + 0.1383\,T = -221.0 - 0.1787\,T$:

$$
T = \frac{544.0-221.0}{0.1383+0.1787}\unit{K} = 1019\unit{K} \approx 750\unit{^\circ C} .
$$

Above this temperature $\mathrm{FeO + C \rightarrow Fe + CO}$ is favourable. At $1500\unit{K}$ the lines are at $-336.5$ and $-489.1$, and the reaction as written, with half a mole of $\mathrm{O_2}$ exchanged, has $\Delta G^\circ = -152.6/2 = -76\unit{kJ}$.

In a **blast furnace** the ore, coke (nearly pure carbon) and limestone enter at the top, and hot air is blown in at the bottom. Two solids touch only at a few points, so most of the reduction higher up is done by a gas:

- near the air inlet, $\mathrm{C + O_2 \rightarrow CO_2}$ gives the heat, and then $\mathrm{CO_2 + C \rightarrow 2\,CO}$ makes the reducing gas;
- as it rises, $\mathrm{Fe_2O_3 + 3\,CO \rightarrow 2\,Fe + 3\,CO_2}$, in several steps through $\mathrm{Fe_3O_4}$ and $\mathrm{FeO}$;
- limestone gives $\mathrm{CaO}$, which combines with the silica of the rock to form a liquid **slag**, $\mathrm{CaSiO_3}$, that floats on the molten iron.

The last step, $\mathrm{FeO + CO \rightarrow Fe + CO_2}$, is delicate. At $1000\unit{K}$ the data give $\Delta G^\circ = -10.99 + 17.35 = +6.4\unit{kJ/mol}$, positive, and $K = e^{-\Delta G^\circ/RT} = 0.47$. The step still proceeds if $p_\mathrm{CO_2}/p_\mathrm{CO}$ is kept below $0.47$, that is, if at least $68\%$ of the two gases is $\mathrm{CO}$. (The measured limit is nearer $60\%$: a few $\mathrm{kJ/mol}$ of error in $\Delta G^\circ$, from taking $\Delta H^\circ$ and $\Delta S^\circ$ as constant, matter here.) This is why excess carbon monoxide is needed and why the gas that leaves the furnace still contains some.

The iron that flows out has dissolved about $4\%$ of carbon and is brittle. Making steel means burning most of this carbon away.

## Aluminium: when carbon is not enough

The aluminium line lies far below that of iron: $-1117.3 + 0.2090\,T$. It meets the carbon line at

$$
T = \frac{1117.3-221.0}{0.2090+0.1787}\unit{K} = 2312\unit{K} .
$$

A furnace above $2000\unit{^\circ C}$ is very expensive, and at such temperatures aluminium partly vaporises and forms carbides. The industrial solution, found in 1886 by Hall and independently by Héroult, is [electrolysis](../../physical-chemistry/electrochemistry/electrolysis.md). Purified alumina is dissolved in molten cryolite, $\mathrm{Na_3AlF_6}$, which allows the cell to work at about $960\unit{^\circ C}$ although alumina melts above $2000\unit{^\circ C}$. Liquid aluminium collects at the cathode, and the carbon anode is consumed:

$$
\mathrm{2\,Al_2O_3 + 3\,C \rightarrow 4\,Al + 3\,CO_2} .
$$

**What voltage?** Divide by 3 to refer to one mole of $\mathrm{O_2}$, which corresponds to four electrons. At $1233\unit{K}$ the aluminium line is at $-859.7\unit{kJ}$ and that of $\mathrm{C\rightarrow CO_2}$ at $-397.1\unit{kJ}$, so $462.6\unit{kJ}$ must be supplied:

$$
|E| = \frac{462\,600}{4\times96\,485} = 1.20\unit{V} .
$$

With an anode that did not react, $859\,700/(4\times96\,485) = 2.23\unit{V}$ would be needed. The carbon supplies almost half of the Gibbs energy. Real cells work at about $4\unit{V}$, because of overpotentials and the resistance of the melt; the excess becomes the heat that keeps the bath liquid.

**Aluminium as a reducing agent.** Since its line is so low, aluminium can take oxygen from the oxides of iron, chromium and manganese. For $\mathrm{2\,Al + Fe_2O_3 \rightarrow Al_2O_3 + 2\,Fe}$, $\Delta H^\circ = -851.8\unit{kJ}$, so much that the iron is obtained molten. Chromium free of carbon is made in this way.

## Checks and limits

- **Dimensions.** $\mathrm{kJ/(kJ/K)=K}$ for a crossing. Since $T\to0$ makes each line reach its $\Delta_r H^\circ$, the order at low temperature is that of the enthalpies.
- **Straight lines are an approximation.** A line changes slope where a metal or oxide melts or boils; when a metal vaporises, more entropy is lost on oxidation and the line becomes much steeper. Crossings computed from data at $298\unit{K}$ can be wrong by some tens of kelvin or more.
- **Standard pressures.** The lines refer to gases at $1\unit{bar}$. Removing $\mathrm{CO}$ or metal vapour by pumping makes a reduction possible at a lower temperature.
- **Thermodynamics is silent about rates.** At room temperature aluminium should reduce iron oxide, yet the mixture is inert until it is strongly heated.
- **Other products.** With chromium carbon forms carbides, so a favourable line does not guarantee a pure metal.

Two common mistakes are to compare values per mole of *metal*, which breaks the cancellation of oxygen, and to read "lower line" as "easier to reduce", when it is the opposite.

## Connections

The page is the graphical form of adding reactions through their [Gibbs energies](../../general-chemistry/thermochemistry/gibbs-energy-of-reaction.md), and uses [electrolysis](../../physical-chemistry/electrochemistry/electrolysis.md) where no convenient chemical agent exists. The metals themselves are described in *transition metals*, *boron group* and *alkali metals*. The reverse process, by which iron returns to its oxide, is *corrosion*.
