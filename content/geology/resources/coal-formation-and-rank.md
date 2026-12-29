---
id: geology/resources/coal-formation-and-rank
title: "Coal formation and rank"
summary: "Peat accumulation in swamps and its burial to lignite, bituminous coal and anthracite, and coal-bearing successions."
prerequisites: [geology/weathering-and-sedimentary-rocks/chemical-and-organic-sedimentary-rocks]
tags: [coal, peat, coalification, vitrinite-reflectance, cyclothem]
aliases: ["formazione e rango del carbone", "carbogenesi", "rango dei carboni fossili"]
references:
  - title: "Coal"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Coal
    license: CC-BY-SA-4.0
    note: "Checked: ranks, reactions, compositions of lignin, cellulose and bituminous coal, temperatures of ranks, Hilt's law, macerals, Carboniferous conditions, lignin debate, cyclothems."
  - title: "Peat"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Peat
    license: CC-BY-SA-4.0
    note: "Checked: waterlogged, acidic, oxygen-poor conditions, growth of about 1 mm per year, global volume (4 trillion cubic metres) and carbon store (up to 550 Gt)."
  - title: "Vitrinite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Vitrinite
    license: CC-BY-SA-4.0
    note: "Checked: origin from woody tissue, measurement of reflectance under oil, values for the oil and gas windows, absence before the Silurian."
  - title: "Permian–Triassic extinction event"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Permian%E2%80%93Triassic_extinction_event
    license: CC-BY-SA-4.0
    note: "Checked: the coal gap of the Early Triassic and the explanations proposed for it."
  - title: "Magma"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked: average geothermal gradient of about 25 degrees Celsius per kilometre in the upper crust."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A fallen tree in an ordinary forest is gone within decades: fungi and bacteria combine its carbon with oxygen and return it to the air. Coal exists because in some places this did not happen. Plants fell into stagnant water, where oxygen ran out before the decay was finished, and the remains piled up as peat. If the ground then sank and sediment covered the peat, heat did the rest, driving off water and gases over millions of years and leaving a solid richer and richer in carbon. Coal is therefore made in two stages, a biological one at the surface and a chemical one at depth.

## From swamp to peat

**Peat** is an accumulation of partly decayed plant matter. It needs three conditions.

1. **Plants must grow faster than their remains decay.** Standing water does most of this work, because oxygen diffuses through water about ten thousand times more slowly than through air. Below the water table microbes soon use up what is there, and decay slows. Acidic water slows it further.
2. **Little sand and mud may enter.** Mineral matter washed in by floods becomes ash when the coal is burnt. With too much of it the deposit is a carbonaceous mudstone, not coal.
3. **The water table must keep rising relative to the ground.** If it falls, the peat dries and is oxidised; if it rises too fast, the swamp drowns and becomes a lake or a sea.

The third condition explains why thick coal lies in subsiding [sedimentary basins](../tectonics-and-mountain-building/sedimentary-basins.md), in river plains, deltas and coastal lowlands.

**How much peat does a seam need?** Peat gains about $1\unit{mm}$ of thickness per year. Count carbon, which is easier to follow than volume. Bituminous coal with a density of $1300\unit{kg/m^3}$ and $10\%$ of ash, whose organic part is $84.4\%$ carbon, holds

$$
1300\times0.90\times0.844 = 990\unit{kg}
$$

of carbon per cubic metre. For peat the value varies widely. Global estimates of up to $550\times10^{12}\unit{kg}$ of carbon in about $4\times10^{12}\unit{m^3}$ of peat give at most about $140\unit{kg/m^3}$; a loose bog peat, with $100\unit{kg}$ of dry matter per cubic metre of which half is carbon, has $50\unit{kg/m^3}$. If no carbon were lost, one metre of coal would need between $990/140 = 7\unit{m}$ and $990/50 = 20\unit{m}$ of peat, that is, roughly 7,000 to 20,000 years of growth. Losses during burial raise these figures somewhat.

## Coalification: what burial removes

The change from peat to coal is called **coalification**. In terms of [chemical bonding](../../general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures.md) it is a sequence of losses:

- **dehydration**, the loss of $\mathrm{H_2O}$, for instance when two $\mathrm{OH}$ groups join into an oxygen bridge;
- **decarboxylation**, the loss of $\mathrm{CO_2}$ from $\mathrm{COOH}$ groups;
- **demethanation**, the loss of $\mathrm{CH_4}$, important only once the coal has reached bituminous rank.

The first two remove most of the oxygen, the third removes hydrogen. The carbon left behind rearranges into flat, linked rings, on the way towards the structure of [graphite](../../inorganic-chemistry/solid-state-chemistry/allotropes-of-carbon.md).

The composition is best shown as the atomic ratios $\mathrm{H/C}$ and $\mathrm{O/C}$ (a *van Krevelen diagram*). Mass percentages are divided by atomic masses. For bituminous coal, with $84.4\%$ C, $5.4\%$ H and $6.7\%$ O,

$$
\frac{\mathrm H}{\mathrm C}=\frac{5.4/1.008}{84.4/12.011}=0.76,\qquad
\frac{\mathrm O}{\mathrm C}=\frac{6.7/15.999}{84.4/12.011}=0.060 .
$$

Cellulose has $1.62$ and $0.84$; lignin, the stiffening material of wood, about $1.32$ and $0.42$.

![Left: atomic ratios of cellulose, lignin and bituminous coal, from their compositions by mass. The arrows show the calculated route from lignin to coal by loss of water and then carbon dioxide, and the direction, dashed, in which loss of methane moves the coal. Right: sketch of one coal-bearing cycle, not to scale; real successions are often incomplete.](../../../figures/geology/resources/coal-chemistry-and-cyclothem.svg)

**A mass balance.** Suppose lignin turns into this coal by losing water and carbon dioxide alone. Take $54\unit{g}$ of C, $6\unit{g}$ of H and $30\unit{g}$ of O, or $4.50$, $5.95$ and $1.88\unit{mol}$. Let $k$ be the moles of carbon kept, $w$ the moles of water lost and $4.50-k$ those of carbon dioxide. Hydrogen and oxygen give

$$
5.95 = 0.762\,k + 2w,\qquad 1.88 = 0.0596\,k + w + 2(4.50-k).
$$

The solution is $k=4.35$ and $w=1.32$. The $90\unit{g}$ become about $60\unit{g}$ of coal, $24\unit{g}$ of water and $6.5\unit{g}$ of carbon dioxide, and $97\%$ of the carbon stays. For cellulose the same calculation keeps $85\%$. Real peat has already lost much of its cellulose to microbes, so the true path is less tidy, but the main point holds. Carbon is not added during coalification; its share rises because oxygen and hydrogen leave.

## Rank, temperature and depth

**Rank** is the degree of coalification. The order is peat, **lignite** (brown coal), **sub-bituminous coal**, **bituminous coal**, **anthracite**. With rising rank the moisture and volatile matter fall, the carbon content rises, and the material turns from brown and dull to black and glossy. Heating value increases up to the bituminous range; from there to anthracite it changes little, because the lost hydrogen was itself a good fuel. Rank is not the same as quality: ash and sulfur depend mostly on the swamp.

Temperature controls rank far more than pressure or time. Sub-bituminous coal can form at temperatures as low as $35$ to $80\unit{^\circ C}$, while anthracite needs at least $180$ to $245\unit{^\circ C}$. With a surface at $15\unit{^\circ C}$ and a gradient of $25\unit{^\circ C/km}$, a typical average for the upper crust, the depths are

$$
\frac{35-15}{25}=0.8\unit{km}\ \text{to}\ \frac{80-15}{25}=2.6\unit{km},\qquad
\frac{180-15}{25}=6.6\unit{km}\ \text{to}\ \frac{245-15}{25}=9.2\unit{km}.
$$

The second range is very deep for a sedimentary basin. Anthracite is therefore a sign of unusual heating: burial in a mountain belt, hot fluids, a steep gradient or a nearby intrusion. With $50\unit{^\circ C/km}$ the same temperatures are reached at $3.3$ to $4.6\unit{km}$. Near Madrid, New Mexico, an igneous sill turned parts of bituminous seams into anthracite.

Time matters less but is not irrelevant. The reactions speed up steeply with temperature, as in the [Arrhenius equation](../../physical-chemistry/chemical-kinetics/arrhenius-equation.md). If, as a rough rule, a rate doubles every $10\unit{^\circ C}$, a rock that is $30\unit{^\circ C}$ hotter changes as much in one million years as the cooler one in eight.

**Hilt's law** says that within a small area deeper coal has higher rank. It fails near intrusions and where faults or folds have rearranged the layers after heating.

## How rank and origin are read

Under the microscope coal is made of **macerals**, the organic counterparts of minerals. *Vitrinite* comes from woody tissue, *liptinite* from spores and algae, and *inertinite* largely from wood that was charred or oxidised before burial. **Vitrinite reflectance**, the percentage of light reflected by a polished grain under oil, increases with rank. It records the highest temperatures reached, not the present one, so a coal of high rank at the surface shows that thick rock has been eroded. The same measurement is used for [petroleum source rocks](petroleum-source-rocks-and-maturation.md): oil generation starts at a reflectance of about $0.5$ to $0.6\%$ and gas generation at about $1.0$ to $1.3\%$.

Seams seldom occur alone. In many Carboniferous basins the same sequence is repeated many times: river or delta sandstone, mudstone, a *seat earth* (the old soil, with roots), coal, then marine shale and limestone. Such a cycle is a **cyclothem**. Each coal marks a coastal swamp, and the marine beds above show that the sea then flooded it. The favoured explanation is that ice sheets on the southern continents grew and melted, moving sea level up and down over broad, flat shelves. The shifting of delta lobes can also produce repetition, and separating these causes is a task of [sequence stratigraphy](../stratigraphy-and-dating/sequence-stratigraphy.md).

## Why so much coal in the late Paleozoic

The Carboniferous (359 to 299 Ma) is named after its coal, and one estimate assigns $90\%$ of all coal beds to the Carboniferous and Permian. One explanation is biological: trees had evolved lignin before fungi could decompose it, so wood piled up. Critics point to signs of lignin decay in rocks of that age and prefer climate and tectonics: wet equatorial lowlands beside the rising mountains of [Pangaea](../earth-history/assembly-of-pangaea.md), in basins that kept sinking. This does not cover the large Permian coals of the southern continents, which formed in cool, wet climates at high latitudes. Molecular estimates of when fungi gained the necessary enzymes have been used in favour of the first view. The question is not settled, and the causes may have acted together. After the [end-Permian extinction](../earth-history/end-permian-extinction.md) no coal is known from the Early Triassic, a "coal gap" that also has several proposed explanations.

## Common mistakes and limits

- **"Pressure makes coal."** Pressure compacts peat and expels water. Rank depends mainly on temperature.
- **"Older coal has higher rank."** Old coal that was never deeply buried can still be lignite.
- **"All coal is Carboniferous."** Coal is known from most periods since land plants spread, including large Cenozoic lignites.
- **"Coal is pure carbon."** It is a mixture of organic compounds with hydrogen, oxygen, nitrogen, sulfur and mineral ash.
- **The calculations.** The peat estimate assumes one density for each material, and the depths assume a constant gradient. Both change from basin to basin.

## Connections

Coal is the land-plant branch of the [organic sedimentary rocks](../weathering-and-sedimentary-rocks/chemical-and-organic-sedimentary-rocks.md), and its burial is an advanced form of [diagenesis](../weathering-and-sedimentary-rocks/diagenesis-and-lithification.md). Burning it returns carbon stored over millions of years to the [carbon cycle](../../environmental-chemistry/water-and-carbon/carbon-cycle.md), and the sulfur in it contributes to [acid rain](../../environmental-chemistry/atmosphere-and-climate/acid-rain.md).
