---
id: environmental-chemistry/sustainable-chemistry/green-chemistry
title: "Green chemistry"
summary: "Principles for making chemicals with less waste and hazard, and measures such as atom economy and the E factor."
prerequisites: [general-chemistry/chemical-reactions/stoichiometry, physical-chemistry/chemical-kinetics/catalysis]
tags: [environmental-chemistry, green-chemistry, atom-economy, e-factor, catalysis, waste]
aliases: [chimica verde, chimica sostenibile, economia atomica]
references:
  - title: "How Efficient Is My (Medicinal) Chemistry?"
    author: "Jean Jacques Vanden Eynde"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4932544/"
    license: "CC-BY-4.0"
    note: "Twelve principles of Anastas and Warner (1998), definitions of atom economy, reaction mass efficiency, process mass intensity and E factor, typical E factors, life cycle analysis."
  - title: "Chemistry 2e, Reaction Yields"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68714/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of green chemistry, atom economy compared with percent yield, the two ibuprofen processes and their atom economies."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A factory that makes a tonne of product may also make several tonnes of something else: salts, spent solvents, contaminated water. For a long time the usual answer was to treat this waste after it had formed. **Green chemistry** asks an earlier question: can the synthesis be designed so that the waste, and the dangerous substances, never appear?

The answer has two sides. One is a set of design principles. The other is a set of numbers that make it possible to compare two routes to the same product. The numbers are simple mass balances, and they can overturn first impressions: a reaction with a yield of $100\%$ can still turn most of its raw materials into waste.

## The principles, grouped by idea

Paul Anastas and John Warner published twelve principles in 1998. They are design guidelines, not laws of nature, and they fall into four groups.

- **Waste.** Preventing waste is better than cleaning it up. As many atoms of the reactants as possible should end in the product. Temporary modifications of a molecule, such as protecting groups, add steps and waste and should be avoided where possible. Catalysts are preferable to reagents consumed in stoichiometric amounts.
- **Hazard.** Choose syntheses that use and generate substances of low toxicity; design products that do their job and are as harmless as possible; choose safer solvents and auxiliaries, or none; choose substances and physical forms that make fires, explosions and releases less likely.
- **Resources.** Use little energy, working near room temperature and pressure when possible, and use renewable raw materials where practicable.
- **Fate and control.** Products should break down into harmless substances after use, and processes should be monitored in real time so that pollutants are caught before they form.

A common thread is that **risk** depends on both hazard and exposure. Protective equipment reduces exposure, and it can fail. Reducing the hazard itself removes the problem at the source.

## Atom economy: the waste written in the equation

[Stoichiometry](../../general-chemistry/chemical-reactions/stoichiometry.md) fixes a minimum amount of waste. For a balanced equation with stoichiometric coefficients $\nu_i$ and molar masses $M_i$, the **atom economy** is

$$
\mathrm{AE} = \frac{\nu_P M_P}{\sum_\text{reactants}\nu_iM_i}
$$

where $P$ is the desired product. Since mass is conserved, $1-\mathrm{AE}$ is the mass fraction of the reactants that must become by-products even at $100\%$ yield. AE is a property of the equation, not of the skill of the chemist.

The type of reaction already says much. In an addition or a rearrangement all the atoms enter the product, and $\mathrm{AE}=100\%$. A substitution expels a leaving group and an elimination expels a small molecule, so both fall below.

**Worked example.** Compare ways of oxidising cyclohexanol, $\mathrm{C_6H_{12}O}$ ($100.16\unit{g/mol}$), to cyclohexanone, $\mathrm{C_6H_{10}O}$ ($98.14\unit{g/mol}$). The classical oxidant is chromium(VI):

$$
\mathrm{3\,C_6H_{12}O + 2\,CrO_3 + 3\,H_2SO_4 \rightarrow 3\,C_6H_{10}O + Cr_2(SO_4)_3 + 6\,H_2O}
$$

The reactants weigh $3(100.16)+2(99.99)+3(98.08) = 794.70\unit{g}$ and the desired product $3(98.14)=294.4\unit{g}$, so $\mathrm{AE} = 37\%$. With hydrogen peroxide or oxygen and a suitable catalyst the equations are

$$
\mathrm{C_6H_{12}O + H_2O_2 \rightarrow C_6H_{10}O + 2\,H_2O}, \qquad \mathrm{C_6H_{12}O + \tfrac12\,O_2 \rightarrow C_6H_{10}O + H_2O}
$$

with $\mathrm{AE} = 98.14/134.17 = 73\%$ and $98.14/116.16 = 84\%$.

![Mass of by-products per kilogram of cyclohexanone required by three balanced equations at full yield. Chromium trioxide with sulfuric acid gives 1.33 kg of chromium sulfate and 0.37 kg of water; hydrogen peroxide gives 0.37 kg of water; oxygen gives 0.18 kg of water. Atom economies are 37, 73 and 84 per cent.](../../../figures/environmental-chemistry/sustainable-chemistry/oxidation-waste-comparison.svg)

As a check, the by-products per kilogram of product must equal $1/\mathrm{AE}-1$. For chromium, $1/0.3705-1 = 1.70\unit{kg}$, which is the sum $1.33+0.37\unit{kg}$ in the figure.

The masses do not tell the whole story. The chromium route leaves $1.33\unit{kg}$ of a chromium salt per kilogram of ketone and starts from a toxic oxidant that causes cancer. The other two leave only water. Kilograms of water and of chromium waste are not equivalent.

## The E factor: the waste that is really there

Atom economy ignores yield, excess reagents, solvents and the materials used in purification. The **E factor** (*environmental factor*) counts them:

$$
E = \frac{\text{mass of waste}}{\text{mass of product}}
$$

Waste is everything that went in and did not come out as product or get recovered. If $m_\text{in}$ is the total mass of materials consumed and $m_P$ that of the product, conservation of mass gives

$$
E = \frac{m_\text{in}-m_P}{m_P} = \mathrm{PMI}-1, \qquad \mathrm{PMI}=\frac{m_\text{in}}{m_P}
$$

PMI is the **process mass intensity**. The ideal values are $E=0$ and $\mathrm{PMI}=1$. In the limit of exact stoichiometric amounts, full yield and no other material, $E$ becomes $1/\mathrm{AE}-1$, the minimum found above. A real process lies higher.

**Worked example.** Imagine a peroxide oxidation in which $1000\unit{g}$ of cyclohexanol is converted in $92\%$ yield, with an excess of $20\%$ of $\mathrm{H_2O_2}$, $20\unit{g}$ of a catalyst not recovered, and $2000\unit{g}$ of solvent of which $90\%$ is recovered. The numbers are chosen for illustration.

1. Amount of alcohol: $1000/100.16 = 9.984\unit{mol}$. Theoretical product: $979.9\unit{g}$; actual: $0.92\times979.9 = 901.5\unit{g}$.
2. Peroxide: $1.20\times9.984\times34.01 = 407.5\unit{g}$.
3. Materials consumed: $1000+407.5+20+200 = 1627.5\unit{g}$.
4. $E = (1627.5-901.5)/901.5 = 0.81$.

The equation alone would give $1/0.7315-1 = 0.37$. If none of the solvent were recovered, $1800\unit{g}$ more would be lost and $E$ would rise to $2.8$. Recovering the solvent does more here than any improvement in yield could. This is typical of fine chemicals, where solvents often make up most of the mass handled.

The water that carries the peroxide was left out of the calculation. Conventions differ on this point, so an E factor should always say whether water is included.

Reported values run from about $0.1$ for oil refining to more than $25$ for pharmaceuticals. The contrast does not make refineries green. Their total waste is large because production is enormous, and drugs need many steps, each with its own solvents and purification.

## Why catalysis is central

A [catalyst](../../physical-chemistry/chemical-kinetics/catalysis.md) acts on several of the principles together.

- It appears on neither side of the equation, so it does not lower the atom economy. A small amount serves many cycles.
- It makes cheap, clean reagents usable. Oxygen reacts very slowly with most alcohols at room temperature; a catalyst opens a path and turns it into a practical oxidant.
- A lower barrier permits lower temperatures, which saves energy.
- A *selective* catalyst speeds up the desired reaction more than its competitors and reduces by-products.

A catalyst cannot change the position of the equilibrium. If the equilibrium yield is poor, one must change the conditions, remove a product or find another reaction. And a catalyst is not free of cost: a rare metal has its own mining waste, and traces of it may have to be removed from the product. A high turnover number and easy recovery matter as much as activity.

The industrial synthesis of ibuprofen shows the ideas together. The first commercial route had six steps and an atom economy of $40\%$. A later one has three steps and about $80\%$, uses less hazardous materials that can be recycled, and produces much less waste.

## Common mistakes and limits

- **Confusing yield with atom economy.** Yield compares the product obtained with the maximum the equation allows; atom economy judges the equation. A process needs both to be high.
- **Ranking routes by mass alone.** The E factor counts a kilogram of salt water like a kilogram of a persistent poison. It must be read together with toxicity and fate.
- **Calling a process green in the absolute.** Green chemistry compares alternatives. Oxygen has the best atom economy above, but oxygen with a flammable solvent brings a fire hazard that has to be designed out.
- **Assuming that "natural" or "renewable" means harmless.** Origin and toxicity are separate questions.
- **Stopping at the factory gate.** Reactants have a history and products an end. Energy and emissions from raw materials to disposal need a *life cycle assessment*.

## Connections

The measures are applied [stoichiometry](../../general-chemistry/chemical-reactions/stoichiometry.md), and the main tool is [catalysis](../../physical-chemistry/chemical-kinetics/catalysis.md). *Organic synthesis* chooses between routes with these criteria among others, *heterogeneous catalysis* offers catalysts that are easy to separate, and *life cycle assessment* extends the balance to energy and to the whole life of a product.
