---
id: environmental-chemistry/water-and-carbon/carbon-cycle
title: Global carbon cycle
summary: Where Earth's carbon is stored, in air, ocean, living things, soils and rocks, how fast it moves between these reservoirs, why the fast and slow cycles differ by millions of years, and how fossil emissions are shared out.
prerequisites: [environmental-chemistry/water-and-carbon/carbonate-system-and-ocean-acidification]
tags: [environmental-chemistry, biogeochemistry, climate]
aliases: [ciclo del carbonio, ciclo biogeochimico del carbonio]
references:
  - title: "Biogeochemical Cycles (Biology 2e)"
    author: OpenStax
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66705/index.cnxml
    license: CC-BY-4.0
    note: Checked the two sub-cycles, the list of reservoirs, over 90 percent of ocean carbon as bicarbonate, limestone as the largest reservoir, subduction and volcanic return.
  - title: "Climate and the Effects of Global Climate Change (Biology 2e)"
    author: OpenStax
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66419/index.cnxml
    license: CC-BY-4.0
    note: Checked the ice-core range of 180 to 300 ppm, the 392 ppm of 2011 and the human sources of carbon dioxide.
  - title: "Low latency carbon budget analysis reveals a large decline of the land carbon sink in 2023"
    author: Ke, Ciais et al.
    url: https://arxiv.org/abs/2407.12447
    license: CC-BY-4.0
    note: Checked 2023 fossil emissions 10.20 GtC, Mauna Loa growth 3.37 ppm, ocean sink 2.60 and net land sink 0.44 GtC (weakest since 2003), drought, Canadian fires, 0.59 ppm and 1.26 GtC.
  - title: "Representation of the Terrestrial Carbon Cycle in CMIP6"
    author: Gier, Schlund, Friedlingstein et al.
    url: https://arxiv.org/abs/2402.05671
    license: CC-BY-4.0
    note: Checked observation-based global photosynthesis of 93 to 108 PgC per year, vegetation carbon of 478 PgC and soil carbon of 1561 PgC.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Carbon on Earth is not used up; it is moved around. The same atoms pass from the air into a leaf, from the leaf into a soil, from the soil back to the air, and on much longer timescales from seawater into limestone and, through plate tectonics and volcanoes, back again. The **global carbon cycle** is the bookkeeping of this traffic: a set of reservoirs, each holding a stock of carbon, joined by fluxes. Two numbers decide the behaviour of each reservoir: how much it holds and how quickly carbon passes through it. Their ratio, the turnover time, separates a fast cycle that runs in years to centuries from a slow, geological one that runs over millions of years. Burning fossil fuels short-circuits the two, moving carbon that the slow cycle had set aside straight into the fast one.

## Reservoirs and their sizes

Carbon stocks are measured in petagrams of carbon, $1\unit{PgC} = 10^{15}\unit{g}$ of carbon, the same as one gigatonne (GtC). Only the carbon atoms are counted, whatever molecule they sit in.

The **atmosphere** holds carbon mainly as carbon dioxide. Its content is quoted as a mole fraction in parts per million, and the conversion follows from the mass of the air. The weight of the atmosphere equals the surface pressure times Earth's area, so its mass is $M = p_\text{s}\,4\pi R^2/g$. With $p_\text{s} = 1.013\times10^5\unit{Pa}$, $R = 6.371\times10^6\unit{m}$ and $g = 9.81\unit{m/s^2}$, $M = 5.27\times10^{18}\unit{kg}$. Dividing by the molar mass of dry air, $0.02897\unit{kg/mol}$, gives $1.82\times10^{20}\unit{mol}$ of air. One ppm of that is $1.82\times10^{14}\unit{mol}$ of carbon dioxide, carrying $1.82\times10^{14}\times12.01\unit{g} = 2.2\unit{PgC}$. Mountains lower the true mean surface pressure a little, so the value used in carbon budgets is close to $2.1\unit{PgC}$ per ppm. Ice cores show that over the last several hundred thousand years the concentration swung between about 180 and 300 ppm; by 2011 it had reached 392 ppm, which is about $830\unit{PgC}$.

**Land vegetation** holds about $480\unit{PgC}$ according to observation-based estimates, and **soils** about $1560\unit{PgC}$, three times as much, as dead organic matter at various stages of decay.

The **ocean** is a major carbon reservoir, and its exchange with the air strongly influences how much carbon dioxide the atmosphere holds. As shown in the [carbonate system](carbonate-system-and-ocean-acidification.md) page, dissolved carbon dioxide reacts to bicarbonate and carbonate, and the equilibria put more than 90 percent of the ocean's dissolved carbon in bicarbonate. Only the small dissolved $\mathrm{CO_2}$ fraction exchanges directly with the air, which is why the ocean's huge store is not all available at once.

**Rocks** dwarf everything else. Limestone and other carbonate rocks, built largely from the shells of marine organisms that settled as sediment, are the largest carbon reservoir on Earth. Organic carbon buried in sediments, including the small fraction concentrated as coal, oil and gas, and carbon in Earth's interior complete the slow reservoirs.

![Box diagram of the main carbon reservoirs with approximate stocks, and the fate of the 10.2 PgC of fossil carbon emitted in 2023: 7.2 PgC stayed in the atmosphere, 2.6 PgC went into the ocean and a net 0.4 PgC into the land. The dashed arrow marks the much larger two-way exchange by photosynthesis and respiration, which nearly cancels.](../../../figures/environmental-chemistry/water-and-carbon/carbon-cycle-budget.svg)

## Fluxes and turnover times

If a reservoir of stock $S$ is in steady state, with equal inflow and outflow $F$, an atom entering it stays on average for the turnover time

$$
\tau = \frac{S}{F}.
$$

This follows from counting: in time $\tau$ the flux replaces an amount $F\tau = S$, the whole content. Global photosynthesis, the gross primary production of land plants, is estimated from observations at roughly $93$ to $108\unit{PgC}$ per year. Against the atmospheric stock of about $830\unit{PgC}$ this gives $\tau \approx 830/100 \approx 8$ years: a carbon atom in the air is taken up by a plant within a decade on average, and respiration and decay return almost exactly as much. Living vegetation, $480\unit{PgC}$ fed by the same flux, turns over in about five years on this crude count, although wood lasts decades and leaves months.

The slow cycle runs on fluxes that are tiny by comparison. Rainwater with dissolved carbon dioxide weathers silicate and carbonate rocks; rivers carry bicarbonate and calcium to the sea; organisms build calcium carbonate shells; sediments are buried and eventually subducted, and volcanoes and hydrothermal vents release the carbon again as carbon dioxide. Because the rock reservoirs are enormous and these fluxes small, their turnover times run to millions of years. Over such times the balance between volcanic release and the uptake by weathering, which speeds up in a warmer, wetter climate, acts as a thermostat on atmospheric carbon dioxide; it is far too slow to matter for human timescales.

## Worked example: where fossil carbon went in 2023

Fossil fuel combustion and industry released $E = 10.20\unit{PgC}$ in 2023. If all of it had stayed in the air, the concentration would have risen by

$$
\frac{10.20\unit{PgC}}{2.13\unit{PgC/ppm}} = 4.8\unit{ppm}.
$$

The measured growth at Mauna Loa was $3.37\unit{ppm}$, or $3.37\times2.13 = 7.18\unit{PgC}$. The airborne fraction for that year was therefore $7.18/10.20 = 0.70$. The rest was absorbed: the ocean took up about $2.60\unit{PgC}$ and the land a net $0.44\unit{PgC}$. The budget closes to within its uncertainty:

$$
7.18 + 2.60 + 0.44 = 10.22\unit{PgC} \approx E .
$$

The year was unusual. The land sink was the weakest in two decades because drought in the tropics, as El Niño developed in the second half of the year, and record forest fires in Canada released carbon, so the airborne fraction was higher than in most years, when land and ocean together take up roughly half of the emissions. The example shows why the growth rate of carbon dioxide varies from year to year even when emissions change little: the sinks fluctuate.

## Checks

The turnover-time formula has the right dimensions, mass divided by mass per time. Its limits behave sensibly: a reservoir with no outflow keeps its carbon forever ($F \to 0$, $\tau \to \infty$), and a tiny reservoir with a large throughput turns over almost instantly. The conversion of $2.1$ to $2.2\unit{PgC}$ per ppm can be checked against the 2023 budget study itself, where a gap of $0.59\unit{ppm}$ between the bottom-up budget and the growth rate at marine stations is converted into $1.26\unit{PgC}$, a ratio of $2.14$.

## Common misconceptions

The eight-year turnover of atmospheric carbon does not mean that an excess of carbon dioxide disappears in eight years. Turnover measures how fast individual atoms are exchanged, while an excess decays only as fast as the net uptake by ocean and land, which is limited by the slow mixing of surface water into the deep ocean and by the buffering of seawater chemistry. Part of an emission pulse remains in the air for many centuries, and only the slow rock cycle removes the last of it.

Natural fluxes are much larger than fossil emissions, but that does not make emissions negligible. The natural fluxes come in nearly balanced pairs, photosynthesis against respiration and uptake against outgassing, while fossil carbon is a one-way addition that the fast cycle has no mechanism to return to rock quickly. Volcanoes are part of the natural slow cycle and do not explain the recent rise, which ice cores show to be far outside the range of the last several hundred thousand years.

The ocean is not just a passive sponge. The more carbon dioxide it absorbs, the more acidic it becomes and the less additional carbon it can take, as the [carbonate system](carbonate-system-and-ocean-acidification.md) page explains.

## Connections

This page builds on the [carbonate system](carbonate-system-and-ocean-acidification.md), which sets how much carbon the ocean can hold for a given atmospheric concentration. The [nitrogen and phosphorus cycles](nitrogen-and-phosphorus-cycles.md) use the same reservoir and flux language and limit how fast plants can take up carbon. The radiative consequences of the atmospheric stock belong to the greenhouse effect and climate sensitivity, and the long-term thermostat of weathering returns in planetary science, where it helps explain why Earth, Venus and Mars ended up with such different atmospheres.
