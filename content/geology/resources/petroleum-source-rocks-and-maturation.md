---
id: geology/resources/petroleum-source-rocks-and-maturation
title: "Petroleum source rocks and maturation"
summary: "Organic matter burial, kerogen types, the oil and gas windows and the generation of hydrocarbons with depth."
prerequisites: [geology/weathering-and-sedimentary-rocks/chemical-and-organic-sedimentary-rocks]
tags: [petroleum, source-rock, kerogen, oil-window, thermal-maturity]
aliases: ["rocce madri del petrolio", "maturazione termica della materia organica", "finestra a olio"]
references:
  - title: "Kerogen"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Kerogen
    license: CC-BY-SA-4.0
    note: "Checked: definition, bitumen, types I-IV with H/C and O/C limits, Green River composition, global carbon, density and surface area with maturity, windows of 50-150 and 150-200 degrees C."
  - title: "Source rock"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Source_rock
    license: CC-BY-SA-4.0
    note: "Checked: types of source rock and their environments, expulsion by overpressure and compaction, kitchens, Kimmeridge Clay, Hanifa, Bakken and Carboniferous coal examples."
  - title: "Petroleum geology"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Petroleum_geology
    license: CC-BY-SA-4.0
    note: "Checked: most oil generated at 60-120 degrees C, gas continuing to perhaps 200 degrees C, and the use of thermal history and basin modelling."
  - title: "Shale"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Shale
    license: CC-BY-SA-4.0
    note: "Checked: about 1 per cent organic matter in typical shale and up to 40 per cent in the richest source rocks."
  - title: "Vitrinite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Vitrinite
    license: CC-BY-SA-4.0
    note: "Checked: reflectance at the start and end of oil and gas generation, record of the highest temperature, and scarcity in marine shales with little land input."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Oil does not begin as oil. It begins as a small amount of dead algae, plankton or plant debris mixed into mud. Buried with the mud, this matter turns into a solid that dissolves in no ordinary solvent. If the layer then sinks to a few kilometres, the Earth's heat slowly breaks the solid into smaller molecules, first mainly liquids, later gas. A **source rock** is a rock that has done this, or could. It must contain enough organic matter, of the right kind, and it must have been heated enough but not too much. Failing any one of the three, there is no oil.

## Burying organic matter

Nearly all organic matter is eaten or oxidised soon after death. It survives in mud where two conditions hold: a good supply of it, from productive water or nearby vegetation, and little oxygen at the bottom. Oxygen is low where the water is stagnant or where decay uses it faster than currents bring it. Fine sediment helps, because little fresh water moves through it. How much of the credit belongs to high productivity and how much to lack of oxygen is debated, and it probably differs from basin to basin.

A typical shale has about $1\%$ organic matter. The richest source rocks may reach $40\%$. In the first few hundred metres of burial, during [diagenesis](../weathering-and-sedimentary-rocks/diagenesis-and-lithification.md), proteins, carbohydrates and lipids are broken up, and the fragments recombine into very large molecules. The result has two parts:

- **kerogen**, the solid part, insoluble in ordinary organic solvents;
- **bitumen**, the part that dissolves.

Kerogen is not a compound with a formula. It is a mixture, and the most abundant form of organic matter on Earth, with about $10^{16}$ tonnes of carbon.

## Kerogen types

What a kerogen can yield depends mainly on its hydrogen. Oil has nearly two hydrogen atoms per carbon atom, and methane has four. The types are therefore defined by the atomic ratios $\mathrm{H/C}$ and $\mathrm{O/C}$, before heating.

| Type | Main origin | $\mathrm{H/C}$ | $\mathrm{O/C}$ | Yields mainly |
|---|---|---|---|---|
| I | algae in oxygen-poor lakes | above $1.25$ | below $0.15$ | oil |
| II | marine plankton and bacteria | below $1.25$ | $0.03$ to $0.18$ | oil and gas |
| III | land plants | below $1$ | $0.03$ to $0.3$ | gas, some oil |
| IV | oxidised or recycled matter | below $0.5$ | varies | nothing |

Type II rich in sulfur is called II-S. Most [coals](coal-formation-and-rank.md) are type III. The Green River oil shale of western North America has carbon, hydrogen and oxygen atoms in the proportions $215:330:12$, so $\mathrm{H/C} = 1.53$ and $\mathrm{O/C} = 0.056$: type I.

**A hydrogen budget.** How much of the carbon can become oil? Suppose one mole of carbon in kerogen, with $h$ moles of hydrogen, splits into a fraction $x$ of oil, with $\mathrm{H/C} = 1.8$, and a residue with $\mathrm{H/C} = 0.5$, which is inert. Conservation of hydrogen gives

$$
h = 1.8\,x + 0.5\,(1 - x) \quad\Rightarrow\quad x = \frac{h - 0.5}{1.3}.
$$

For $h = 1.5$, $1.25$ and $0.8$ the fraction is $0.77$, $0.58$ and $0.23$. If the last kerogen made only methane, $x = (0.8 - 0.5)/(4 - 0.5) = 0.09$. These are upper limits, because some hydrogen leaves as water. They show why land-plant kerogen is a poor source of oil, and why every kerogen leaves a carbon-rich residue.

## Maturation: heat, and also time

**Maturation** is the change of kerogen by heat. It has three stages. In *diagenesis* the rock is cool, and mostly oxygen is lost, as water and carbon dioxide. In *catagenesis* carbon-carbon bonds break (**cracking**) and oil forms, then increasing amounts of gas. In *metagenesis* only dry gas, mostly methane, is produced, from the last side chains and from oil still in the rock. What remains approaches graphite.

The depth range where most oil forms is the **oil window**. A common range is $60$ to $120\unit{^\circ C}$; others quote $50$ to $150\unit{^\circ C}$. Gas can continue to perhaps $200\unit{^\circ C}$. With $15\unit{^\circ C}$ at the surface and a gradient of $25\unit{^\circ C/km}$,

$$
z = \frac{T - 15}{25}:\qquad 1.8\unit{km}\ (60\unit{^\circ C}),\quad 4.2\unit{km}\ (120\unit{^\circ C}),\quad 7.4\unit{km}\ (200\unit{^\circ C}).
$$

In a hot basin with $40\unit{^\circ C/km}$ the depths are $1.1$, $2.6$ and $4.6\unit{km}$. The window is thus a range of temperature, not a fixed depth.

**Why a window at all.** Breaking bonds is a thermally activated process. For each group of bonds the unreacted amount $c$ follows

$$
\frac{\dd c}{\dd t} = -k\,c,\qquad k = A\,e^{-E/RT},
$$

the [Arrhenius equation](../../physical-chemistry/chemical-kinetics/arrhenius-equation.md). Take $A = 10^{14}\unit{s^{-1}}$ and $E = 208\unit{kJ/mol}$, values of the usual order for this process. The half-life $\ln 2/k$ is $90$ billion years at $60\unit{^\circ C}$, $29$ million years at $100\unit{^\circ C}$ and $0.95$ million years at $120\unit{^\circ C}$. Near $100\unit{^\circ C}$ the rate grows almost sixfold for $10\unit{^\circ C}$. So for a given heating time the reaction is negligible, then quickly completed, over a limited range of temperature. Real kerogen has bonds of many strengths. The weak ones break first, which widens the range.

![Left: sketch of the paths of kerogen types I to III towards low hydrogen and oxygen as they mature; the band marks the inert type IV and the dot is the measured composition of Green River kerogen. Right: a model, not data, for burial at 50 metres per million years and 25 degrees Celsius per kilometre. The solid curve is the fraction of kerogen already converted, the dashed curve the fraction that oil left in the rock would lose by cracking to gas. The band spans 60 to 120 degrees Celsius.](../../../figures/geology/resources/kerogen-types-and-oil-window.svg)

The right panel uses the same $A$ and a spread of energies, $208 \pm 8\unit{kJ/mol}$ for kerogen and $232 \pm 4\unit{kJ/mol}$ for oil. With a heating rate of $1.25\unit{^\circ C}$ per million years, $10\%$ of the kerogen has reacted at $89\unit{^\circ C}$, half at $110\unit{^\circ C}$ and $90\%$ at $130\unit{^\circ C}$. Heating eight times faster moves the halfway point only to $122\unit{^\circ C}$. Time matters, but an error of a factor of eight in time equals about $12$ degrees in temperature. The same constants give a half-life of half an hour at $350\unit{^\circ C}$. This is why heating in the laboratory can test in minutes what nature does in millions of years.

## How much oil can one square kilometre make?

Take $50\unit{m}$ of shale of density $2400\unit{kg/m^3}$ with $4\%$ organic carbon, type II. Each square metre of ground covers

$$
50 \times 2400 \times 0.04 = 4800\unit{kg}
$$

of carbon. At most $0.58$ of it, $2770\unit{kg}$, becomes oil. Adding the hydrogen of the oil gives $3190\unit{kg}$, or $3.8\unit{m^3}$ at $850\unit{kg/m^3}$. A square kilometre could make $3.8$ million cubic metres, about $24$ million barrels. Giant fields need rich source rock over hundreds of square kilometres, because the budget is an upper limit and most of the oil never reaches a trap.

**Expulsion.** Oil and gas take more room than the kerogen they come from. The pressure rises in a rock that is nearly impermeable, and together with compaction this drives fluid out into porous beds or faults. The area where a source rock is generating is called a **kitchen**. What happens next belongs to [petroleum migration, reservoirs and traps](petroleum-reservoirs-and-traps.md). Oil that never left can be produced from the source rock itself: this is shale oil and shale gas, where much of the pore space lies inside the kerogen. **Oil shale** is different: it is a source rock still immature, whose kerogen must be heated artificially.

## Reading maturity in rocks

- **Pyrolysis.** A crushed sample is heated in a controlled way. The hydrocarbons released show how much potential is left, and the temperature of fastest release rises with maturity.
- **Vitrinite reflectance.** Plant fragments reflect more light as they are heated. Oil generation starts at about $0.5$ to $0.6\%$ and ends at $0.85$ to $1.1\%$; the gas window begins at $1.0$ to $1.3\%$ and ends near $3\%$. The limits depend on kerogen type. The method fails in marine shales with little plant debris and in rocks older than land plants.
- **Colour and structure.** Spores darken from yellow to orange, brown and black. The density of kerogen rises from about $1.1$ to $1.7\unit{g/cm^3}$ as its carbon becomes aromatic.

These record the highest temperature reached. *When* it was reached comes from a model of burial and heat flow in the [sedimentary basin](../tectonics-and-mountain-building/sedimentary-basins.md). Timing is decisive: a trap that formed after the oil had passed is empty.

Known examples are the Upper Jurassic Kimmeridge Clay, source of most North Sea oil, and the Upper Jurassic Hanifa Formation, which fed the Ghawar field in Saudi Arabia. Upper Carboniferous coals generated most of the gas in the southern North Sea.

## Common mistakes and limits

- **"Oil comes from dinosaurs."** It comes mostly from algae, plankton and bacteria.
- **"Oil lies in underground lakes."** It fills pores and cracks in rock.
- **"Deeper means more oil."** Below the window, oil is cracked to gas.
- **"A black shale is a source rock in action."** It may be immature, spent, or rich only in inert kerogen.
- **Limits of the model.** Activation energies differ between kerogens, burial is seldom steady, and uplift can stop generation altogether.

## Connections

The page continues [evaporites, chert and organic sedimentary rocks](../weathering-and-sedimentary-rocks/chemical-and-organic-sedimentary-rocks.md) into the subsurface. Buried organic carbon is also the slow branch of the [carbon cycle](../../environmental-chemistry/water-and-carbon/carbon-cycle.md): by burning it, we return in decades what took millions of years to store.
