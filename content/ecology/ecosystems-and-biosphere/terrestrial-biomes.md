---
id: ecology/ecosystems-and-biosphere/terrestrial-biomes
title: "Terrestrial biomes"
summary: "How temperature and rainfall sort vegetation into tundra, forest, grassland and desert."
prerequisites: [ecology/ecosystems-and-biosphere/primary-production, geophysics/climate-and-energy/earths-radiative-balance]
tags: [biomes, climate, vegetation, evapotranspiration, biogeography]
aliases: [biomi terrestri, grandi biomi, formazioni vegetali]
references:
  - title: "Biology 2e, Terrestrial Biomes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66420/index.cnxml"
    license: "CC-BY-4.0"
    note: "The eight biomes; rainfall ranges of forests, grassland, chaparral and desert; needle leaves, permafrost, fire, grassland and forest soils."
  - title: "Concepts of Biology, Terrestrial Biomes"
    author: "Samantha Fowler, Rebecca Roush, James Wise"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m45560/index.cnxml"
    license: "CC-BY-4.0"
    note: "Rainfall ranges of rainforest, savanna and tundra; tropical dry forest; descending dry air and rain shadows as causes of deserts; leached rainforest soils."
  - title: "Holdridge life zones"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Holdridge_life_zones"
    license: "CC-BY-SA-4.0"
    note: "Definition of biotemperature, use of evapotranspiration and rainfall as axes, aridity index with limits 0.2 (arid) and 0.5 (dry), limits of the scheme."
  - title: "Evaluation of Limiting Climatic Factors and Simulation of a Climatically Suitable Habitat for Chinese Sea Buckthorn"
    author: "Guoqing Li, Sheng Du, Ke Guo"
    url: "https://doi.org/10.1371/journal.pone.0131659"
    license: "CC-BY-4.0"
    note: "Table of climatic factors: potential evapotranspiration rate = 58.93 x annual biotemperature / annual precipitation."
  - title: "Tipping points induced by palaeo-human impacts can explain presence of savannah in Malagasy and global systems where forest is expected"
    author: "Grant S. Joseph, Andrinajoro R. Rakotoarivelo, Colleen L. Seymour"
    url: "https://doi.org/10.1098/rspb.2021.2771"
    license: "CC-BY-4.0"
    note: "Savanna and forest as alternate stable states; roles of rainfall, fire, herbivory, soil fertility and past human action."
  - title: "Regional opportunities for tundra conservation in the next 1000 years"
    author: "Stefan Kruse, Ulrike Herzschuh"
    url: "https://doi.org/10.7554/eLife.75163"
    license: "CC-BY-4.0"
    note: "Siberian treeline formed by larch; simulated migration lags the climate by hundreds of years."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Fly over California and then over the Mediterranean coast, and similar evergreen shrublands appear below, though most of the plant species are different. The likeness comes from the climate. A **biome** is a large class of ecosystems recognised by the form of its vegetation (forest, shrubland, grassland, sparse cover) and found wherever a similar climate occurs. The idea to keep in mind is a budget with two entries: warmth, which sets how long and how fast plants can grow, and water, which sets how much leaf area they can keep supplied.

## Why climate is laid out in belts

The [radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) treats the Earth as a whole, but sunlight is not shared equally. At noon on an equinox, a horizontal surface at latitude $\varphi$ intercepts a fraction $\cos\varphi$ of the beam that an equatorial surface intercepts: at $60^\circ$ it is one half. High latitudes are therefore colder on average, and their long winter nights make them strongly seasonal.

Rainfall follows the motion of the air. Warm, moist air rises near the equator, cools as it expands, and drops its water there. The dried air moves poleward and sinks around $15^\circ$ to $30^\circ$ of latitude, warming as it is compressed, and this suppresses rain. Many of the great deserts, the Sahara among them, lie in this belt. Mountains add a local version: air forced up the windward side loses its rain, leaving a dry **rain shadow** behind. Mountains also cool the air with height, so that climbing one can cross a series of vegetation belts resembling those met on a journey towards a pole.

## Rainfall means little without temperature

The same $400\unit{mm}$ of rain a year may support forest in the far north and only dry shrubland or grass in the tropics, because warm air and strong sunlight evaporate more. The useful comparison is between supply and demand. **Potential evapotranspiration** $E_\text{p}$ is the water that would evaporate from soil and leaves if water were never short. Energy sets its scale. Evaporating $1\unit{kg}$ of water takes about $L = 2.45\unit{MJ}$, and $1\unit{kg}$ spread over $1\unit{m^2}$ is a layer $1\unit{mm}$ deep. If a surface has a mean net radiation $R_\text{n} = 80\unit{W/m^2}$ available, in one year ($3.16\times10^7\unit{s}$) it can evaporate at most about

$$
\frac{R_\text{n}\,t}{L} = \frac{80 \times 3.16\times10^{7}}{2.45\times10^{6}} \approx 1030\unit{kg/m^2} = 1030\unit{mm}.
$$

Net radiation is seldom measured, so simple schemes estimate $E_\text{p}$ from temperature. In the scheme of Holdridge the measure of warmth is the **biotemperature** $T_\text{b}$, a yearly mean in which values below $0\,^\circ\mathrm{C}$ or above $30\,^\circ\mathrm{C}$ count as zero, since most plants are inactive then. The empirical rule used with it, in its commonly quoted form, is

$$
E_\text{p} \approx 58.93\,T_\text{b},
$$

with $E_\text{p}$ in millimetres per year and $T_\text{b}$ in degrees Celsius. The ratio of annual rainfall $P$ to demand, the **aridity index**

$$
A = \frac{P}{E_\text{p}},
$$

has no units. Values below $0.2$ are usually called arid and those between $0.2$ and $0.5$ semi-arid.

**Example.** A continental northern site has monthly means of $-18$, $-15$, $-8$, $1$, $8$, $14$, $17$, $15$, $9$, $2$, $-8$ and $-15\,^\circ\mathrm{C}$. The ordinary mean is $0.2\,^\circ\mathrm{C}$. Counting negative months as zero gives $T_\text{b} = 66/12 = 5.5\,^\circ\mathrm{C}$, hence $E_\text{p} \approx 324\unit{mm}$. With $500\unit{mm}$ of precipitation, $A = 1.5$: the site is moist enough for boreal forest. In a tropical lowland with $T_\text{b} = 25\,^\circ\mathrm{C}$, $E_\text{p} \approx 1470\unit{mm}$ and the same $500\unit{mm}$ gives $A = 0.34$, a semi-arid climate.

## Eight biomes in climate space

![Rainfall ranges of eight biomes, as vertical bars, placed at a representative biotemperature; both scales are logarithmic. Sloping lines join climates with equal ratio of rainfall to potential evapotranspiration. The forests and the tundra lie above the line for 1, the desert mostly below 0.2, and chaparral, most of savanna and the drier part of grassland between 0.5 and 1.](../../../figures/ecology/ecosystems-and-biosphere/biomes-in-climate-space.svg)

The bars are textbook ranges of rainfall; the temperatures at which they are drawn are only typical.

- **Tropical rainforest**: warm and wet all year. The bar starts at $2500\unit{mm}$, but some rainforests receive much less. Broad evergreen leaves stand in several layers. Heavy rain leaches the soil, so many of the nutrients are held in the vegetation.
- **Savanna**: warm all year, with a long dry season. Grasses with scattered trees burn often and resprout from their roots. Where the dry season is shorter, tropical dry forest, which sheds leaves in the drought, may stand instead.
- **Subtropical desert**: less than about $300\unit{mm}$, unpredictable. Plants store water, root deeply, or wait as seeds.
- **Chaparral**, or Mediterranean shrubland: mild wet winters and dry summers. Tough-leaved shrubs survive fire by resprouting or from seed.
- **Temperate grassland**: $250$ to $750\unit{mm}$, with hot summers and cold winters. Dense roots and their decay make deep, fertile soils.
- **Temperate forest**: $750$ to $1500\unit{mm}$ spread over the year. Many of the trees are deciduous and drop their leaves in winter.
- **Boreal forest**: long cold winters and short summers. Conifers dominate much of it; they keep needles for years, which saves scarce nitrogen and allows photosynthesis early in spring. Parts of Siberia are covered by larch, a conifer that sheds its needles.
- **Arctic tundra**: growing season of only about two to three months. **Permafrost**, ground that stays frozen all year, keeps roots shallow and drainage poor. Shrubs, sedges, mosses and lichens stay low, where the air is warmer and snow protects them.

[Net primary production](primary-production.md) falls from rainforest through temperate to boreal forest, and is low in tundra and in desert, for different reasons: cold and a short season in one, lack of water in the other. Tundra shows why rainfall alone misleads. It receives as little as some deserts, about $150$ to $250\unit{mm}$, but demand is so small and drainage so poor that the summer soil is often waterlogged.

## The same rain at the wrong time

Annual totals hide the calendar. Take two invented climates with equal monthly temperatures, from $8\,^\circ\mathrm{C}$ in January to $25\,^\circ\mathrm{C}$ in July, giving $E_\text{p} = 938\unit{mm}$, and equal rain, $600\unit{mm}$. The aridity index is $0.64$ in both. In the first, rain falls mostly in winter; in the second, the pattern is shifted by six months.

Follow the water month by month. The soil can store up to $S_\text{max} = 100\unit{mm}$ for plants. In a month with rain $p$, demand $e_\text{p}$ and store $S$, the water evaporated is $e = \min(e_\text{p}, S + p)$; what remains stays in the soil up to $S_\text{max}$, and the excess runs off. Repeating the year until it closes on itself gives the figure.

![Monthly rain, potential evapotranspiration and unmet demand in two climates with the same annual rain and temperature. With winter rain, demand far exceeds supply from June to September and 526 mm evaporate in the year; with summer rain, the shortfall is spread thinly over all months and all 600 mm evaporate. A red bar that starts above the rain, as in June on the left, shows that stored water met part of the demand.](../../../figures/ecology/ecosystems-and-biosphere/seasonal-water-balance.svg)

With winter rain, the store overflows in the cool months and $74\unit{mm}$ run off. In July, when almost no rain falls, the shortfall reaches $121\unit{mm}$. With summer rain, no month falls short by more than $39\unit{mm}$ and all the rain is used. The first climate suits drought-hardy evergreen shrubs that grow in spring; the second can suit grasses that are green in summer. One pair of annual numbers thus covers two different biomes.

As a check, water must be conserved: in the first case $526 + 74 = 600\unit{mm}$. With unlimited soil storage the timing would matter much less, which is why deep-rooted plants cope better with seasonal drought.

## Common mistakes and limits

- **"Deserts are hot."** They are defined by dryness. The Gobi has freezing winters.
- **"Climate decides everything."** In parts of the tropics with intermediate rainfall, both savanna and closed forest occur. Frequent fire kills young trees and favours grass, while closed forest shades out the grass that feeds fire. Soil and large grazers matter too.
- **"A rich forest means a rich soil."** Many rainforest soils are poor; many grassland soils are fertile.
- **Taking the borders as lines.** Biomes grade into one another, and the number of classes, eight here, is a choice; other schemes use many more.
- **Trusting potential vegetation.** Such diagrams show what climate would allow. Farming, grazing and towns have replaced much of it, especially in temperate grassland and forest.
- **Trusting the temperature rule.** $E_\text{p}$ also depends on wind, humidity and cloud, so $58.93\,T_\text{b}$ is a rough average.

Because biomes follow climate, they move when it changes, though trees spread slowly and may lag far behind: in simulations of the Siberian treeline, by hundreds of years.

## Connections

The page combines the control of [primary production](primary-production.md) by warmth and water with the uneven heating behind the [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md). [Atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md) explains the circulation that creates the dry belts. *Aquatic ecosystems* sorts life in water by other variables, *latitudinal diversity gradient* asks why the warm, wet biomes hold so many species, and *climate change and species* follows shifting ranges.
