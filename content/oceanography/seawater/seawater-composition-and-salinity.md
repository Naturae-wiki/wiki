---
id: oceanography/seawater/seawater-composition-and-salinity
title: "Seawater composition and salinity"
summary: "Major ions, the principle of constant proportions, sources and sinks of salt, and the global pattern of surface salinity."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/solubility-equilibria]
tags: [oceanography, salinity, major-ions, constant-proportions, residence-time]
aliases: [composizione dell'acqua di mare, salinità, legge di Dittmar]
references:
  - title: "Seawater"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Seawater"
    license: "CC-BY-SA-4.0"
    note: "Molar composition at salinity 35, range 31-38 g/kg, bicarbonate in seawater and rivers, Halley, origin of sodium and chloride, sinks of salt."
  - title: "Ocean"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean"
    license: "CC-BY-SA-4.0"
    note: "Residence times of ions, ocean area, link of surface salinity with evaporation and precipitation, Mediterranean mean 38, observed salinity changes 1950-2019."
  - title: "Water distribution on Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_distribution_on_Earth"
    license: "CC-BY-SA-4.0"
    note: "Volume of the oceans, 1.338 billion cubic kilometres; 6500 cubic kilometres per year of runoff given as 15 percent of the world total."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Evaporate a kilogram of seawater and about $35\unit{g}$ of salts remain. Do it with water from the tropical Atlantic, the deep Pacific or the Southern Ocean: the amount changes a little, but the *recipe* of the salt is almost exactly the same. These two facts are the subject of this page. The amount, called **salinity**, varies because fresh water is added or removed at the surface. The recipe is constant because the ocean is stirred much faster than its main salts are renewed.

Salinity matters beyond chemistry. With temperature and pressure it fixes the density of seawater, and so helps to drive the circulation described in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md).

## What is dissolved

The **absolute salinity** $S$ is the mass of dissolved material per unit mass of seawater, in $\mathrm{g/kg}$. Most of the open ocean lies between $31$ and $38\unit{g/kg}$. Six ions make up more than $99\%$ of the mass. The table gives their amounts in seawater of practical salinity $35$, which holds $35.17\unit{g/kg}$ of salt; the masses are the molar values multiplied by the molar masses.

| Ion | mol/kg | g/kg | share of salt by mass |
|---|---|---|---|
| chloride, $\mathrm{Cl^-}$ | 0.546 | 19.36 | 55.0% |
| sodium, $\mathrm{Na^+}$ | 0.469 | 10.78 | 30.7% |
| sulfate, $\mathrm{SO_4^{2-}}$ | 0.0282 | 2.71 | 7.7% |
| magnesium, $\mathrm{Mg^{2+}}$ | 0.0528 | 1.28 | 3.6% |
| calcium, $\mathrm{Ca^{2+}}$ | 0.0103 | 0.41 | 1.2% |
| potassium, $\mathrm{K^+}$ | 0.0102 | 0.40 | 1.1% |

Inorganic carbon, bromide, borate, strontium and fluoride supply most of the rest. Dissolved gases, nutrients and trace metals are vital for life but add almost nothing to the mass.

**A check by charge.** Seawater must be electrically neutral. Per kilogram, the positive charge is

$$
0.469 + 0.0102 + 2(0.0528+0.0103+0.0001) = 0.6056\unit{mol}
$$

and the negative charge of chloride, sulfate, bromide and fluoride is

$$
0.546 + 2(0.0282) + 0.0008 + 0.0001 = 0.6033\unit{mol} .
$$

The missing $0.0023\unit{mol}$, about $0.4\%$, is not an error. It is carried by bicarbonate, carbonate and borate, whose charges adjust to the pH. This small excess of strong cations is the *alkalinity*, which allows the ocean to store carbon dioxide as bicarbonate. The value is only indicative, being a small difference between two large rounded numbers.

## The principle of constant proportions

The **principle of constant proportions** states that the ratios between the major ions are nearly the same throughout the open ocean, whatever the salinity. For a major ion $i$,

$$
\frac{C_i}{S} = \text{constant} .
$$

The reason is a comparison of times. For a substance in steady state, the **residence time** is

$$
\tau = \frac{M}{F}
$$

with $M$ the mass in the ocean and $F$ the mass supplied (or removed) per unit time. It is the average time a particle spends in the sea. Published estimates are $100$ million years for chloride, $68$ million for sodium, $13$ million for magnesium and $1$ million for calcium. Ocean circulation mixes the basins in the order of a thousand years. Chloride is therefore stirred about $10^5$ times before it is replaced, and local differences are erased.

Adding or removing pure water multiplies every $C_i$ by the same factor, so it changes $S$ but not the ratios. This is why measuring one ion, or the electrical conductivity, is enough to obtain the whole salinity: see [measuring salinity](measuring-salinity.md).

The principle has limits. It fails near river mouths, in brines, in vent fluids, in ice-forming regions to a small extent, and in the pore water of sediments. Calcium varies slightly because organisms use it for shells. For iron or aluminium, with residence times of a few centuries, and for [nutrients](../ocean-chemistry-and-life/nutrients-in-the-ocean.md), it does not hold at all.

![Estimated residence times of dissolved substances in the ocean, on a logarithmic scale; the values are those of the source. The dashed line marks a thousand years, the order of magnitude of the mixing time. Substances far to its right are well mixed.](../../../figures/oceanography/seawater/ocean-residence-times.svg)

## Sources and sinks of salt

In 1715 Halley proposed that rivers bring salt to the sea and that evaporation leaves it there. This is part of the truth. Weathering of rocks supplies sodium, calcium, magnesium and bicarbonate. Chloride came mainly from gases released by the Earth's interior. [Hydrothermal vents](../seafloor/hydrothermal-vents.md) add some elements and remove others, such as magnesium.

If rivers were the whole story, the sea would be concentrated river water. It is not. Bicarbonate is about half of the dissolved ions of an average river but well under $1\%$ of those of seawater. What accumulates is decided by the sinks. Calcium and bicarbonate are removed quickly as [carbonate shells](../seafloor/biogenous-oozes-and-carbonate-compensation.md). Sodium and chloride leave slowly: in evaporite deposits, in water buried with sediment, and, for sodium, by reaction with basalt.

*Example: bicarbonate.* World runoff follows from the figure of $6500\unit{km^3/yr}$ for $15\%$ of it: $Q = 4.3\times10^4\unit{km^3/yr}$. The ocean volume is $V = 1.338\times10^9\unit{km^3}$, so rivers would fill the ocean in $V/Q = 3.1\times10^4$ years. Seawater holds about $2.8$ times more bicarbonate per litre than river water. Hence

$$
\tau = \frac{C_{\mathrm{sea}}V}{C_{\mathrm{river}}Q} = 2.8\times3.1\times10^4\unit{yr} \approx 9\times10^4\unit{yr} .
$$

*Check.* The estimate quoted for carbonate is $1.1\times10^5$ years, in agreement within the accuracy of the data.

A residence time is not the age of the ocean. Dividing the sodium in the sea by the river supply was once tried as a way of dating the Earth. It gives an age of the order of a hundred million years, far too short, because sodium is also removed. Ocean salinity appears to have stayed roughly stable over very long times, which requires supply and removal to balance.

How much salt is there? The mass is $1.338\times10^{18}\unit{m^3}\times1025\unit{kg/m^3}\times0.035 = 4.8\times10^{19}\unit{kg}$. Spread over the ocean area, $3.61\times10^{14}\unit{m^2}$, with a density near $2170\unit{kg/m^3}$, it would form a layer about $60\unit{m}$ thick.

## The map of surface salinity

Salt does not evaporate, so surface salinity follows the exchange of fresh water. Consider a mixed layer of thickness $h$ with evaporation $E$ and precipitation $P$, in metres of water per year. Take a column with constant density. The water balance with no lateral flow is $\dd h/\dd t = P-E$, while the salt content $hS$ stays constant:

$$
h\frac{\dd S}{\dd t} + S\frac{\dd h}{\dd t} = 0 \quad\Longrightarrow\quad \frac{\dd S}{\dd t} = \frac{S\,(E-P)}{h} .
$$

With an illustrative $E-P = 1\unit{m/yr}$ and $h = 100\unit{m}$, $S$ would rise by $0.35\unit{g/kg}$ per year. The real ocean does not run away, because currents and mixing import fresher water. The pattern that remains is:

- **subtropics**: dry sinking air, strong evaporation, highest open-ocean salinity;
- **near the equator**: heavy rain, a relative minimum;
- **high latitudes**: more precipitation than evaporation, melting ice, low salinity;
- **river plumes and enclosed seas**: large departures in both directions.

*Example: a sea that evaporates.* Water enters a basin through a strait at rate $Q_1$ with salinity $S_1$ and leaves at rate $Q_2$ with salinity $S_2$. In steady state $Q_1 = Q_2 + X$, where $X$ is the net evaporation, and $Q_1S_1 = Q_2S_2$. Therefore

$$
S_2 = \frac{S_1}{1-X/Q_1} .
$$

The Mediterranean has a mean salinity near $38$. If the inflow has $S_1 = 36$, then $X/Q_1 = 1-36/38 = 5\%$. A loss of one twentieth of the inflow is enough. In the limit $X\to0$ the two salinities coincide, as they must.

Between 1950 and 2019 salty regions became saltier and fresh regions fresher. Human-caused climate change has contributed to this, through a stronger [water cycle](../../hydrology/water-cycle/hydrological-cycle.md). The global mean salinity hardly changes over such a time, since the mass of salt is constant and the ocean volume varies very little.

## Common mistakes

- **Taking salinity for the amount of $\mathrm{NaCl}$.** Sodium and chloride are about $86\%$ of the salt; the rest is what makes the sea bitter and hard.
- **Explaining a high salinity by a supply of salt.** In the open ocean differences come from water added or removed.
- **Treating the ocean as saturated with salt.** Sodium chloride is far from saturation; surface water is instead supersaturated with calcite, whose [solubility equilibrium](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md) helps to control the removal of calcium.
