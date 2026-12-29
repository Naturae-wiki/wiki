---
id: ecology/ecosystems-and-biosphere/aquatic-ecosystems
title: "Aquatic ecosystems"
summary: "Lakes, rivers, estuaries, reefs and the open ocean, sorted by light, depth, salt and nutrients."
prerequisites: [ecology/ecosystems-and-biosphere/primary-production]
tags: [aquatic-ecology, limnology, marine-ecology, stratification, estuaries]
aliases: [ecosistemi acquatici, biomi acquatici, ambienti acquatici]
references:
  - title: "Biology 2e, Aquatic Biomes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66417/index.cnxml"
    license: "CC-BY-4.0"
    note: "Zones by depth and distance from shore; reefs, their latitudes and symbiosis; estuaries and closing bivalves; streams against slow rivers; wetlands and bogs."
  - title: "Biology 2e, Biogeography"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66411/index.cnxml"
    license: "CC-BY-4.0"
    note: "Maximum density of water at 4 °C, spring and autumn turnover of lakes, thermocline, oxygen use under winter ice."
  - title: "Ocean"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean"
    license: "CC-BY-SA-4.0"
    note: "Mean depth 3688 m, typical salinity 35 per mille (mean 34.7), photic zone as the 1% light level, twilight zone, depth zones, oxygen in deep water."
  - title: "Planktonic events may cause polymictic-dimictic regime shifts in temperate lakes"
    author: "Tom Shatwell, Rita Adrian, Georgiy Kirillin"
    url: "https://doi.org/10.1038/srep24361"
    license: "CC-BY-4.0"
    note: "Deep dimictic lakes mix in spring and autumn and stratify in summer; shallow polymictic lakes mix repeatedly; mentions monomictic lakes."
  - title: "Pyrosequencing analysis of the protist communities in a High Arctic meromictic lake: DNA preservation and change"
    author: "Sophie Charvet, Warwick F. Vincent, André Comeau, Connie Lovejoy"
    url: "https://doi.org/10.3389/fmicb.2012.00422"
    license: "CC-BY-3.0"
    note: "Full text: lakes permanently stratified, with oxygenated fresh water above a saline layer without oxygen."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
On land, ecosystems are sorted mostly by temperature and rainfall. Under water, drought is rarely the problem, and temperature varies less. Four other quantities do most of the sorting: how much **light** reaches a place, how **deep** the water is, how much **salt** it holds and how fast **nutrients** are supplied. A useful picture is a building lit only through its roof, whose supplies sink to the cellar. Producers need the light at the top and the nutrients that collect below, and much of aquatic ecology concerns how the two are brought together.

## Light and depth divide the water

Light fades with depth approximately as $I(z) = I_0 e^{-kz}$, where $k$ is the attenuation coefficient, as explained in [primary production](primary-production.md). The **photic zone** is commonly taken to end where 1% of the surface light is left. Setting $I/I_0 = 0.01$ gives

$$
z_{1\%} = \frac{\ln 100}{k} = \frac{4.61}{k} .
$$

Illustrative values show the range. Very clear ocean water with $k = 0.025\unit{m^{-1}}$ has $z_{1\%} = 184\unit{m}$; a lake with $k = 0.5\unit{m^{-1}}$ has $9.2\unit{m}$; a muddy estuary with $k = 2\unit{m^{-1}}$ has $2.3\unit{m}$. The often quoted $200\unit{m}$ therefore belongs to clear ocean, not to water in general. Nor is it a sharp edge: in the **twilight zone** below, light is too weak for net photosynthesis but enough for many animals to see by.

Two pairs of terms follow. Water away from the bottom is the **pelagic** realm, home of drifting **plankton** and of swimmers; the bottom is the **benthic** realm. Where the bottom lies within the photic zone, rooted plants, seaweeds or corals can grow on it. Where it does not, bottom communities depend mainly on matter that sinks from above.

At sea, the **intertidal zone** lies between the tide marks, the **neritic zone** covers the continental shelf to a depth of about $200\unit{m}$, and the **oceanic zone** lies beyond. The ocean is on average $3688\unit{m}$ deep, so the upper $200\unit{m}$ make up only $200/3688 = 5.4\%$ of an average water column. Most of the ocean's living space is dark. Hydrothermal vents, where microbes fix carbon with chemical energy, are a local and partial exception to its dependence on the surface: many vent animals still use oxygen that came from photosynthesis above.

## Why lakes form layers

Fresh water is densest near $4\,^\circ\mathrm{C}$. In summer the Sun warms the upper water, which becomes lighter and floats. The lake separates into a warm mixed layer, the **epilimnion**, a zone of rapid temperature change, the **thermocline**, and a cool deep layer, the **hypolimnion**.

![Left: density of fresh water against temperature, with a maximum near 4 °C; one degree of warming costs 0.008 kg per cubic metre at 4 °C but 0.25 at 24 °C. Right: illustrative temperature profiles of a deep temperate lake; in spring and autumn the column is uniform at 4 °C, in summer a thermocline separates warm water from cool deep water, and in winter the coldest water lies just under the ice.](../../../figures/ecology/ecosystems-and-biosphere/water-density-and-lake-layers.svg)

How firmly do the layers resist mixing? Let the upper layer have thickness $h_1$ and density $\rho_1$, and the lower one $h_2$ and $\rho_2$, with $H = h_1 + h_2$. Per unit area of lake, the potential energy measured from the bottom is, before mixing,

$$
E_\text{i} = \tfrac12 g\rho_2 h_2^2 + g\rho_1 h_1\left(h_2 + \tfrac12 h_1\right),
$$

because each layer's mass acts at its mid-height. After mixing, the whole mass is centred at $H/2$:

$$
E_\text{f} = \tfrac12 g(\rho_1 h_1 + \rho_2 h_2)(h_1 + h_2).
$$

Expanding $E_\text{f}$ gives $\tfrac12 g(\rho_1h_1^2 + \rho_1h_1h_2 + \rho_2h_1h_2 + \rho_2h_2^2)$. Subtracting $E_\text{i}$, the squared terms cancel and

$$
W = E_\text{f} - E_\text{i} = \tfrac12 g\,(\rho_2 - \rho_1)\,h_1 h_2 .
$$

This is the work the wind must do to spread both waters evenly. (The slight contraction when they blend is neglected.) Take $h_1 = 8\unit{m}$ and $h_2 = 12\unit{m}$. In summer, at $22$ and $8\,^\circ\mathrm{C}$, the densities are $997.80$ and $999.88\unit{kg/m^3}$, and $W \approx 980\unit{J/m^2}$. In early spring, at $5$ and $4\,^\circ\mathrm{C}$, the difference is $0.0081\unit{kg/m^3}$ and $W \approx 3.8\unit{J/m^2}$, about 260 times less. A spring breeze can stir the whole lake; a summer storm often cannot.

As a check, $W$ vanishes when $\rho_1 = \rho_2$ or when either layer has no thickness, and its units are $\mathrm{(m/s^2)(kg/m^3)m^2 = J/m^2}$.

## Turnover, nutrients and oxygen

Many deep temperate lakes that freeze mix twice a year, in the **spring and autumn turnovers**, when the column passes through a uniform temperature near $4\,^\circ\mathrm{C}$. Mixing carries oxygen down and nutrients up. Between turnovers the layers drift apart chemically. Producers strip nutrients from the lit layer, dead matter sinks, and decomposers in the deep layer release the nutrients while using up oxygen that the air cannot replace.

Suppose deep water starts the summer with $11.5\unit{g/m^3}$ of oxygen, and decay consumes $0.8\unit{g}$ per square metre of lake per day. A hypolimnion $12\unit{m}$ thick holds $138\unit{g/m^2}$, enough for $173$ days. One only $4\unit{m}$ thick holds $46\unit{g/m^2}$ and is exhausted after $58$ days, well before autumn. The same sinking matter leaves one lake habitable for deep-water fish and the other not. More nutrients mean more sinking matter and a shorter time, the starting point of *eutrophication*.

Not every lake follows this calendar. Shallow ones may mix whenever the wind blows, some warm ones mix once a year, and a few keep a salty bottom layer that hardly ever mixes.

## Rivers: time matters as much as light

In running water, plankton is carried away while it grows. Assume a current of $0.5\unit{m/s}$ and algae that double every 2 days. A $20\unit{km}$ stream is crossed in $11$ hours, during which a population grows by a factor of only $1.2$. A $300\unit{km}$ river takes $6.9$ days, enough for a factor of $11$ if losses are ignored. Producers of small streams are therefore mostly algae attached to stones, while long, slow rivers can support phytoplankton if mud does not block the light.

Headwaters are often cool, clear and rich in oxygen. Under a forest canopy they may receive more organic carbon as fallen leaves than their own algae produce, so their food webs run partly on imported matter. Downstream the channel widens, the water warms and sediment settles. **Wetlands**, where soil is saturated permanently or periodically, stand between water and land; waterlogged soil is short of oxygen, which slows decay.

## Estuaries: where salt changes by the hour

An **estuary** is where river water mixes with the sea. Salt is neither produced nor consumed there, so salinity records the mixture. With river water at about $0$ and seawater at $35\unit{g/kg}$, a sample at $14\unit{g/kg}$ is $14/35 = 40\%$ seawater. If a dissolved nutrient lies below the straight line joining the two sources on a plot against salinity, something in the estuary has removed it.

Salinity also gives a residence time. Take an estuary of $2.0\times10^8\unit{m^3}$ with mean salinity $21\unit{g/kg}$, fed by a river of $100\unit{m^3/s}$. Its freshwater fraction is $1 - 21/35 = 0.40$, or $8.0\times10^7\unit{m^3}$, which the river replaces in $8.0\times10^5\unit{s} = 9.3$ days. Algae doubling every 2 days could multiply about 25 times before being flushed out. If a flood cut the time to one day, they could not even double.

Many estuaries are productive, because rivers and tides deliver nutrients to shallow water. Few species, however, tolerate the swings of salinity: some bivalves shut their shells and stop feeding when the water turns too fresh. The physiology is described in [osmoregulation in animals](../../zoology/comparative-physiology/osmoregulation-in-animals.md).

## Reefs and the open ocean compared

Far from land, the warm surface ocean is lit but poor in nutrients, because its thermocline persists and sinking matter is lost to the depths. Where winds draw deep water up, as off Peru, production is high.

Most tropical **coral reefs** grow in similarly clear, nutrient-poor water, yet teem with life. Reef-building corals house photosynthetic algae in their tissues: the algae supply sugars and receive nitrogen and phosphorus from the animal's waste. The scarce nutrients are thus recycled at close range instead of sinking away. The bargain requires light, which keeps these reefs shallow, and it fails when overheated corals lose their algae, the **bleaching** treated in *climate change and species*. Other corals live in cold, dark water without algae and feed by catching prey.

| System | Light at the bottom | Salt | Nutrient supply |
|---|---|---|---|
| Deep lake | near the shore only | usually low | turnover, inflow |
| Small stream | often shaded by trees | low | land, fallen leaves |
| Estuary | varies with mud | fluctuating | river and tides |
| Coral reef | strong | about 35 g/kg | tight recycling, currents |
| Open ocean | none | about 35 g/kg | mixing, upwelling |

## Common mistakes and limits

- **"The deep sea has no oxygen."** Most deep ocean water carries enough for animals, because it sank from the cold surface. Oxygen-poor water occurs in particular basins and depths.
- **"Cold water always sinks."** Below $4\,^\circ\mathrm{C}$ fresh water becomes lighter as it cools, which is why ice forms over warmer water. Seawater of ordinary salinity has no such maximum above its freezing point.
- **"Clear water is healthy, green water is rich in life."** Clear water may be naturally poor in nutrients, and a clear reef holds more species than a green pond.
- **Taking zones as walls.** Many animals cross them daily, and the calculations above use two uniform layers, constant flows and no grazing.

## Connections

This page applies the light and nutrient limits of [primary production](primary-production.md) to real water bodies. [Physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md) explains the currents and upwelling. *Terrestrial biomes* gives the corresponding classification on land, *decomposition and nutrient cycling* follows sinking matter, and *sponges and cnidarians* describes the animals that build reefs.
