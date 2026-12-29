---
id: oceanography/ocean-chemistry-and-life/nutrients-in-the-ocean
title: "Nutrients in the ocean"
summary: "Nitrate, phosphate and silicate, the Redfield ratio, and vertical nutrient profiles shaped by uptake and remineralisation."
prerequisites: [environmental-chemistry/water-and-carbon/nitrogen-and-phosphorus-cycles]
tags: [oceanography, nutrients, redfield-ratio, remineralisation, marine-chemistry]
aliases: [nutrienti nell'oceano, sali nutritivi marini, rapporto di Redfield]
references:
  - title: "Redfield ratio"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Redfield_ratio"
    license: "CC-BY-SA-4.0"
    note: "C:N:P 106:16:1, median 163:22:1, N:P range 6 to 60, C:Si:N:P for diatoms, oxygen to carbon 138:106, residence times of N and P, mixing time near 1000 years."
  - title: "Silica cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Silica_cycle"
    license: "CC-BY-SA-4.0"
    note: "Biogenic silica production 240, surface dissolution 135, deep-sea burial 6.3, total inputs 15.6 Tmol/yr; biological residence time 400 years; 25 recyclings."
  - title: "Marine biogeochemical cycles"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_biogeochemical_cycles"
    license: "CC-BY-SA-4.0"
    note: "Ammonium preferred to nitrate, nitrification below the lit layer, nitrogen fixation by cyanobacteria, denitrification, nutrient return by mixing and upwelling."
  - title: "Ocean"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean"
    license: "CC-BY-SA-4.0"
    note: "Residence times of nitrate (10,000 years), phosphate (69,000 years) and silicon (20,000 years); ocean volume 1.335 billion cubic kilometres."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The sunlit surface of the open ocean is, over large areas, a kind of desert. Light and water are plentiful, but the elements needed to build living cells are almost used up. A few hundred metres below, in the dark, the same elements are abundant. The plankton itself makes this separation. Cells take up nutrients near the surface, die or are eaten, and sink; bacteria then take the remains apart at depth. Life in the sea depends on how fast the water brings those elements back up.

A **nutrient** here is a dissolved substance that phytoplankton need to grow. The *macronutrients* are fixed nitrogen, phosphorus and, for some groups, silicon. *Micronutrients* such as iron are needed in far smaller amounts and have [a page of their own](iron-and-trace-metals-in-the-ocean.md). The sources of these elements on land are described in [nitrogen and phosphorus cycles](../../environmental-chemistry/water-and-carbon/nitrogen-and-phosphorus-cycles.md).

## Which forms dissolve, and who uses them

**Nitrogen** is dissolved mostly as the gas $\mathrm{N_2}$, which most phytoplankton cannot use. They need *fixed* nitrogen: nitrate $\mathrm{NO_3^-}$, nitrite, ammonium $\mathrm{NH_4^+}$ or urea. Ammonium costs a cell least, because nitrogen already has the oxidation state it has in proteins; nitrate must first be reduced by an enzyme. Nitrate is nevertheless the larger store, since microbes oxidise ammonium to nitrate, mainly below the lit layer, where light inhibits them less and phytoplankton do not compete for the ammonium.

Some cyanobacteria turn $\mathrm{N_2}$ into ammonium (**nitrogen fixation**). Where oxygen is nearly exhausted, other microbes use nitrate as an oxidant and return $\mathrm{N_2}$ (**denitrification**). These two processes open the nitrogen cycle to the atmosphere.

**Phosphorus** is present mainly as the phosphate ions $\mathrm{HPO_4^{2-}}$ and $\mathrm{PO_4^{3-}}$. It has no important gas. It enters with rivers and dust and leaves in sediment.

**Silicon** is dissolved as silicic acid, $\mathrm{Si(OH)_4}$, often called silicate. Diatoms use it for their opal shells, as do radiolarians; many other phytoplankton do not need it. When silicate runs out, diatoms give way to other groups.

Concentrations are given in micromoles per kilogram, $\unit{\mu mol/kg}$, or in $\unit{mmol/m^3}$, which is the same as $\unit{\mu mol/L}$. The two differ by the density of seawater, about $2.5\%$.

## The Redfield ratio

In 1934 Alfred Redfield compared the composition of plankton with that of deep water, and found nitrogen and phosphorus in similar proportions in both. The canonical atomic ratio, the **Redfield ratio**, is

$$
\mathrm{C:N:P = 106:16:1}.
$$

For diatoms it is extended with silicon, $\mathrm{C:Si:N:P = 106:15:16:1}$. Respiring this organic matter uses about $138$ molecules of $\mathrm{O_2}$ per atom of phosphorus: $106$ to oxidise the carbon and $2\times16 = 32$ to turn ammonium into nitrate.

The ratio is an average, not a law. Single species grown with little nitrogen or little phosphorus show N:P from $6$ to $60$, and a more recent compilation gives a global median of $163:22:1$. Why the average lies near $16$ is still discussed.

Part of the agreement between plankton and water can be explained by feedback. If nitrate falls short relative to phosphate, nitrogen fixers have an advantage and add nitrogen. If nitrogen is in excess, they lose it. Mixing helps too: the ocean is stirred in roughly $1000$ years, while nitrogen stays in it for $2000$ to $10\,000$ years and phosphorus for $70\,000$ to $100\,000$ years, depending on the estimate. Residence times longer than the mixing time let the deep basins share a similar ratio.

## Why concentration increases with depth

Follow a parcel of water that leaves the surface with phosphate $P_0$, called *preformed*, and oxygen $O_0$. In the dark it receives sinking organic matter. Assume that (1) it does not mix with other water, (2) it exchanges no gas, and (3) the matter is respired with oxygen in Redfield proportions. If an amount $\Delta$ of phosphorus is released,

$$
P = P_0+\Delta,\qquad N = N_0+16\,\Delta,\qquad O = O_0-138\,\Delta .
$$

Eliminating $\Delta$ between the last two gives a straight line,

$$
N = N_0 + \frac{16}{138}\,(O_0-O),
$$

so nitrate rises by about $0.12$ for each unit of oxygen lost. The quantity $O_0-O$ is the **apparent oxygen utilisation** if $O_0$ is taken as the saturation value at the temperature and salinity of the water. It counts the respiration since the water was last at the surface; see [dissolved oxygen in the ocean](dissolved-oxygen-in-the-ocean.md).

![Changes in a parcel of deep water that receives organic matter with the composition 106:15:16:1 and respires it, calculated from the ratios. Left: carbon is added and oxygen removed. Right: nitrate, silicate and phosphate are added. The silicate line assumes that all the opal dissolves with the soft tissue; in reality it lags behind. Dots: the worked example.](../../../figures/oceanography/ocean-chemistry-and-life/redfield-remineralisation.svg)

*Worked example.* Suppose a deep sample has an apparent oxygen utilisation of $120\unit{\mu mol/kg}$ (an assumed, moderate value). Then $\Delta = 120/138 = 0.87\unit{\mu mol/kg}$ of phosphate, with $16\times0.87 = 13.9\unit{\mu mol/kg}$ of nitrate and $106\times0.87 = 92\unit{\mu mol/kg}$ of dissolved inorganic carbon. If the measured nitrate is $20\unit{\mu mol/kg}$, the remaining $6.1$ was preformed: it left the surface unused. *Check:* $92$ of carbon and $13.9$ of nitrogen are in the ratio $6.6 = 106/16$, as required.

A vertical profile shows three parts. At the surface, uptake keeps nitrate and phosphate low, except in the regions limited by iron. Below comes the **nutricline**, where concentration rises most steeply; it often lies near the base of the lit layer. Deeper still, values change slowly. Nitrate and phosphate commonly reach a maximum in mid-water, where much of the sinking organic matter is respired. Silicate tends to peak deeper, because opal shells dissolve more slowly than soft tissue decays.

The deep Pacific is richer than the deep Atlantic. Its water has been away from the surface longer along the [thermohaline circulation](../circulation/thermohaline-circulation.md) and has collected more respired matter.

## A budget: silicon

The budget of silicon shows how strongly the sea recycles. Diatoms and other organisms produce about $240\unit{Tmol}$ of opal per year ($1\unit{Tmol} = 10^{12}\unit{mol}$), with an uncertainty of $40$. Each silicon atom waits about $400$ years between one use and the next. In a steady state the stock equals flux times time:

$$
M = 240\times10^{12}\unit{mol/yr}\times400\unit{yr} = 9.6\times10^{16}\unit{mol}.
$$

Dividing by the ocean volume, $1.335\times10^{18}\unit{m^3}$, gives a mean concentration

$$
\overline{C} = \frac{9.6\times10^{16}}{1.335\times10^{18}}\unit{mol/m^3} = 0.072\unit{mol/m^3} = 72\unit{\mu mol/L}.
$$

World rivers carry on average $158\unit{\mu mol/L}$ of silicic acid. The sea, which has received river water for billions of years, is *more dilute* than its rivers: organisms remove silicon efficiently.

Burial in deep-sea sediment takes about $6.3\unit{Tmol/yr}$, only $2.6\%$ of production, in agreement with the figure of about $3\%$ quoted for permanent loss. Most of the rest dissolves again, $135\unit{Tmol/yr}$ of it already near the surface; smaller amounts are buried on continental margins or turned into clay. Dividing the stock by a total input of $15.6\unit{Tmol/yr}$ gives a residence time of $6000$ years. Older budgets, with smaller inputs, give $10\,000$ to $20\,000$ years; the inputs are still being revised.

## Limitation and measurement

A nutrient **limits** growth when adding it raises growth. In simple form, compare the supply with the demand: if water rising into the light carries $N/P < 16$, nitrate runs out first. Over much of the ocean surface nitrogen is exhausted first. Over geological time phosphorus is often considered the ultimate limit, since fixation can draw nitrogen from the huge store of $\mathrm{N_2}$, while phosphorus has no such gas and depends on rivers and dust. The balance between the two views is debated.

Nutrients are measured on water collected with bottles on a [CTD rosette](../observing-and-climate/ctd-and-hydrographic-surveys.md). Reagents form a coloured compound with phosphate, silicate or nitrite, and the absorbance gives the concentration; nitrate is first reduced to nitrite. Some moored and floating instruments detect nitrate by its ultraviolet absorption.

Common mistakes:

- **"Low concentration means low productivity."** Concentration is a stock. A fast supply that is used at once leaves little in the water.
- **"Deep water has nutrients because they sink."** Dissolved ions do not sink. Particles do, and then release them.
- **Applying 106:16:1 to a single sample of plankton.** It describes averages.
- **Attributing all deep nitrate to respiration.** A part is preformed.

How light and nutrients together control growth is the subject of [marine primary productivity](marine-primary-productivity.md); the carbon that travels with the nutrients feeds the [carbon pumps](ocean-carbon-pumps.md).
