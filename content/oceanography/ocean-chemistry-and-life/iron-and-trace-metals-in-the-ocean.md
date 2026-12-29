---
id: oceanography/ocean-chemistry-and-life/iron-and-trace-metals-in-the-ocean
title: "Iron and trace metals in the ocean"
summary: "Iron limitation in high-nutrient low-chlorophyll regions, dust and sediment sources, and iron fertilisation experiments."
prerequisites: [oceanography/ocean-chemistry-and-life/nutrients-in-the-ocean]
tags: [oceanography, iron-limitation, trace-metals, hnlc-regions, iron-fertilisation]
aliases: [ferro nell'oceano, metalli in traccia nell'oceano, fertilizzazione con ferro]
references:
  - title: "High-nutrient, low-chlorophyll regions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/High-nutrient,_low-chlorophyll_regions"
    license: "CC-BY-SA-4.0"
    note: "Three regions, 20% of the ocean, sources of iron, undercurrent 7-10 times dust, grazing hypothesis and combined view, less than 7-10% sequestered, 15-25 ppm."
  - title: "Iron cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Iron_cycle"
    license: "CC-BY-SA-4.0"
    note: "Dissolved iron 0.07 nmol/kg above 200 m and 0.76 nmol/kg below 500 m, turnover near 100 years, global dust 1000-2000 Tg/yr, removal by coagulation."
  - title: "Iron fertilization"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Iron_fertilization"
    license: "CC-BY-SA-4.0"
    note: "Thirteen experiments since 1990, LOHAFEX (6 t, 300 square km, 15 m) and EIFEX, carbon to iron ratios, dust with 3-5% iron, 25% of the ocean, Martin's tests."
  - title: "Ocean"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean"
    license: "CC-BY-SA-4.0"
    note: "Residence times of iron (200 years), aluminium (600) and manganese (1300); ocean volume."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Iron is one of the most abundant elements in the Earth's crust, and one of the scarcest in the sea. Oxygenated seawater hardly dissolves it: iron rusts, sticks to particles and sinks. Yet every phytoplankton cell needs some, to carry electrons in photosynthesis and to reduce nitrate. In large parts of the ocean the common nutrients lie unused at the surface because the cells have run out of iron.

This page asks why iron is so scarce, where it comes from, and what happens when some is added. It builds on [nutrients in the ocean](nutrients-in-the-ocean.md).

## Tiny concentrations

Averages of many measurements give for dissolved iron

- $0.07\pm0.04\unit{nmol/kg}$ in the upper $200\unit{m}$;
- $0.76\pm0.25\unit{nmol/kg}$ below $500\unit{m}$.

One nanomole is $10^{-9}\unit{mol}$, or $56\unit{ng}$ of iron. Nitrate and phosphate are counted in *micro*moles. For decades the published iron values were far too high, because the ship, its cables and the sampling bottles are themselves sources of iron. Reliable data came only with metal-free sampling and clean laboratories in the 1980s. Before then the hypothesis that iron limits plankton, already discussed in the 1930s, could not be tested.

Iron increases with depth, like a nutrient, because cells take it up near the surface and release it when they decay below. Unlike a nutrient, it does not keep accumulating along the deep circulation.

## Why it does not last

In oxygenated water at the pH of the sea the stable form is Fe(III). It forms hydroxides of very low solubility, and it adsorbs on sinking particles, a removal called **scavenging**. Fe(II), more soluble, is quickly oxidised. What remains in solution is largely held by organic molecules, called *ligands*, some of them released by bacteria to capture iron.

Let $C$ be the concentration of dissolved iron in a parcel of water, $S$ the supply per unit time, and assume that removal is proportional to concentration, with rate $1/\tau$:

$$
\frac{\dd C}{\dd t} = S-\frac{C}{\tau}.
$$

In a steady state $C = S\tau$. Without supply the equation separates, $\dd C/C = -\dd t/\tau$, and integration gives

$$
C(t) = C_0\,e^{-t/\tau}.
$$

Estimates of $\tau$ for iron are $100$ to $200$ years. The deep ocean needs about $1000$ years to mix. In that time the iron of a source falls to $e^{-1000/200} = 0.7\%$ or less. *Iron therefore cannot be spread evenly by the circulation: its distribution largely follows its sources.* Nitrate, with a residence time of thousands of years, can travel through all the deep basins.

Other metals behave in different ways. Zinc and cadmium follow the nutrients closely. Aluminium ($\tau\approx600$ years) and manganese ($1300$ years) are scavenged and tend to be highest near their sources. Iron combines both behaviours. Zinc and cobalt may limit growth together with iron in some places.

![Left: fraction of a dissolved element left in a water parcel after it has moved away from its source, for removal times of 100 and 200 years (iron) and 10000 years (an estimate for nitrate). Right: dissolved iron on a logarithmic scale: mean values above 200 m and below 500 m, with their quoted spread, and the value calculated in the text for a fertilised patch.](../../../figures/oceanography/ocean-chemistry-and-life/iron-removal-and-concentrations.svg)

## Sources

**Dust** from deserts contains $3$ to $5\%$ iron, but only a small part dissolves. A budget shows how small. Take $0.76\unit{nmol/kg}$ as the mean of the whole ocean, whose mass is about $1.37\times10^{21}\unit{kg}$. The stock is

$$
M = 0.76\times10^{-9}\times1.37\times10^{21}\unit{mol} = 1.0\times10^{12}\unit{mol},
$$

or $58$ million tonnes. With $\tau$ from $100$ to $200$ years the supply from all sources must be $M/\tau\approx5$ to $10\times10^{9}\unit{mol/yr}$. Global dust deposition, land included, is $1000$ to $2000$ million tonnes per year; $1500$ million tonnes with $4\%$ iron carry $1.1\times10^{12}\unit{mol}$. If all of it fell on the sea, a dissolved fraction of $0.5$ to $1\%$ would be enough. Only part does, and other sources share the work, so this is an order of magnitude.

**Continental margins.** Sediments with little oxygen release Fe(II) into the water above. Shallow shelves and islands feed their surroundings: around the Crozet, Kerguelen and South Georgia islands, plankton is richer than in the open Southern Ocean.

**Upwelling and currents.** In the equatorial Pacific the undercurrent is estimated to bring $7$ to $10$ times more iron to the surface than dust does.

**Rivers, glaciers, volcanic ash and [hydrothermal vents](../seafloor/hydrothermal-vents.md)** add more. After the eruption of Kasatochi, in August 2008, ash was followed by a bloom visible from space in the north-east Pacific.

## The high-nutrient, low-chlorophyll regions

In **HNLC regions** nitrate and phosphate are never strongly depleted at the surface, yet chlorophyll stays low. The three main ones are the subarctic North Pacific, the equatorial Pacific and the Southern Ocean, the largest. Together they cover $20$ to $25\%$ of the ocean. All are supplied with nutrients by water rising or mixing from below, and receive little dust.

Why does upwelled water run out of iron first? The needs of plankton are often written

$$
\mathrm{C:N:P:Fe} = 106:16:1:(0.001\ \text{to}\ 0.1),
$$

where the wide range reflects both real differences between species and contaminated early samples. Take the most frugal value. Deep water with $0.76\unit{nmol/kg}$ of iron can then support the use of $0.76\unit{\mu mol/kg}$ of phosphate, and of $16\times0.76 = 12\unit{\mu mol/kg}$ of nitrate. If it brings more nitrate than that, some is left over when the iron is gone. With a larger iron need the threshold is lower still. Dust from above can close the gap; where dust is scarce, it stays open.

Iron is not the whole story. Small cells cope better with little iron, and the microscopic animals that eat them multiply nearly as fast as they do, so **grazing** keeps their numbers low. Cold, and in winter poor light, also slow growth at high latitude. The accepted picture combines these controls in proportions that differ between regions.

## Adding iron: the experiments

John Martin and co-workers showed in the late 1980s that iron added to bottles of clean HNLC water stimulated growth. Bottles exclude large grazers and sinking, so the test was moved to the open sea. The first patch was fertilised near the Galápagos in 1993, and 13 major experiments had been done by 2012.

*Worked example.* LOHAFEX (2009) spread $6\unit{t}$ of ferrous sulfate over $300\unit{km^2}$, expected to mix through the upper $15\unit{m}$. Assume that the salt was the heptahydrate, $\mathrm{FeSO_4\cdot7H_2O}$, with molar mass $278\unit{g/mol}$, of which $55.8/278 = 20\%$ is iron: $1.2\unit{t}$. The volume is $3\times10^8\times15 = 4.5\times10^9\unit{m^3}$, so

$$
\Delta C = \frac{1.2\times10^{6}\unit{g}}{55.8\unit{g/mol}\times4.5\times10^{12}\unit{L}} = 4.8\unit{nmol/L}.
$$

*Check:* this is nearly $70$ times the mean surface value and about six times that of deep water. A dose of less than $0.3\unit{mg}$ per cubic metre is enough to change the conditions for growth.

The well-established result is that adding iron causes blooms, usually dominated by diatoms if silicic acid is available. In LOHAFEX it was not, and little carbon sank.

How much carbon reaches the deep sea is much less certain. The ratio $106:0.001$ would allow $106\,000$ atoms of carbon per atom of iron, but one figure quoted for the 2004 experiment EIFEX, in an eddy of the Southern Ocean, is about $3000$ exported. One tonne of iron is $1.79\times10^4\unit{mol}$, so at that ratio it carries down $5.4\times10^7\unit{mol}$ of carbon, or about $2400\unit{t}$ of $\mathrm{CO_2}$. The theoretical ratio would give $84\,000\unit{t}$. A full analysis of the same experiment, published in 2012, gave a much larger value: at least $13\,000$ carbon atoms per iron atom, with half or more of the bloom sinking below $1000\unit{m}$. The estimate thus depends on what is counted and for how long, and the result depends strongly on the site, as LOHAFEX shows. Several studies put the part of a bloom that is stored for long at less than $7$ to $10\%$, and the fall in atmospheric $\mathrm{CO_2}$ from sustained global fertilisation at $15$ to $25$ parts per million. Published opinions on its usefulness and side effects differ; the physical limits are treated in [carbon dioxide removal](../../climate-science/mitigation-physics/carbon-dioxide-removal.md).

Martin also proposed that dustier glacial climates fertilised the ocean and lowered $\mathrm{CO_2}$. [Ice cores](../../climate-science/paleoclimate/ice-cores.md) do show more dust in cold periods. Iron is regarded as one contributor among several to the glacial decrease; its share is debated, and in the equatorial Pacific upwelling may have mattered more.

## Common mistakes

- **"Deep water is rich in iron, so upwelling cures the deficit."** It is rich compared with the surface, but poor compared with its own nitrate.
- **"Low iron proves iron limitation."** Limitation is shown by a response to added iron.
- **"A bloom equals carbon storage."** Most of the new organic matter is respired near the surface, as explained in [the carbon pumps](ocean-carbon-pumps.md).
- **Quoting total iron in dust as available iron.** Little of it dissolves.
