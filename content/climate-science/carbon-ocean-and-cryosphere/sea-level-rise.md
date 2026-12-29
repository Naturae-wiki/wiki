---
id: climate-science/carbon-ocean-and-cryosphere/sea-level-rise
title: "Sea level rise"
summary: "Thermal expansion, glacier and ice sheet melt and land water as contributors, tide gauge and satellite records, and regional patterns."
prerequisites: [climate-science/carbon-ocean-and-cryosphere/ocean-heat-uptake, climate-science/carbon-ocean-and-cryosphere/ice-sheet-mass-balance]
tags: [climate, sea-level, thermal-expansion, altimetry, tide-gauges]
aliases: [innalzamento del livello del mare, espansione termica degli oceani]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Sea level rise"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_level_rise"
    license: "CC-BY-SA-4.0"
    note: "Rise 1901-2018, rates since the 1970s and by altimetry, shares 1993-2018, land water, floating ice 4 cm, AR6 ranges for 2100, tide gauges, regional causes, Last Glacial Maximum."
  - title: "Retreat of glaciers since 1850"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Retreat_of_glaciers_since_1850"
    license: "CC-BY-SA-4.0"
    note: "Glacier loss of 5500 Gt in 1993-2018, excluding peripheral glaciers of the ice sheets."
  - title: "Post-glacial rebound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Post-glacial_rebound"
    license: "CC-BY-SA-4.0"
    note: "Uplift after the last deglaciation, typical present rates of the order of 1 cm per year or less, effects on sea level far from the former ice sheets."
---

The level of the sea rises for two reasons: the water already there expands as it warms, and water that was on land is added to it. Both are happening. The global mean rose by 15 to 25 cm between 1901 and 2018, and the rate has increased since. A mean over the whole ocean, however, hides much of what matters on a coast. There the sea is measured against land that may itself be sinking or rising, and winds, currents and even the gravitational attraction of the ice move water from one region to another.

## Expansion: the steric part

Consider a column of sea water of constant mass. If a layer of thickness $\dd z$ warms by $\Delta T(z)$, it becomes thicker by $\alpha\,\Delta T\,\dd z$, where $\alpha=-(1/\rho)\,\partial\rho/\partial T$ is the thermal expansion coefficient, at constant pressure and salinity, given by the [equation of state of seawater](../../oceanography/seawater/equation-of-state-of-seawater.md). Summing over the column, the **thermosteric** rise is

$$
\Delta\eta=\int_0^h\alpha\,\Delta T\,\dd z .
$$

The heat gained by the column per unit area is $\Delta H=\int\rho c_p\Delta T\,\dd z$. If $\alpha$ is replaced by a mean value $\bar\alpha$ weighted by the warming,

$$
\Delta\eta=\frac{\bar\alpha}{\rho c_p}\,\Delta H .
$$

The rise follows the heat, not the depth at which it sits, apart from the variation of $\alpha$. This coefficient is several times larger in warm tropical water than in cold water, and it increases with pressure. The same joule therefore raises the sea more in the tropics than near the poles. Redistribution of salt changes local levels but nearly cancels in the global mean.

**Example.** The upper $2000\unit{m}$ gained $9.3\times10^{21}\unit{J}$ per year in 2003-2018 (see [ocean heat uptake](ocean-heat-uptake.md)). Over an ocean of $3.62\times10^{14}\unit{m^2}$ this is $2.6\times10^7\unit{J/m^2}$. With $\rho c_p=1025\times3990=4.1\times10^6\unit{J\,m^{-3}\,K^{-1}}$ and an illustrative mean $\bar\alpha=1.7\times10^{-4}\unit{K^{-1}}$,

$$
\Delta\eta=\frac{1.7\times10^{-4}}{4.1\times10^6}\times2.6\times10^7\approx1.1\times10^{-3}\unit{m}
$$

per year: about one millimetre.

## Added water: the mass part

A mass $\Delta M$ of fresh water spread over the ocean raises it by $\Delta M/(\rho_\text{f}A_o)$, with $\rho_\text{f}=1000\unit{kg/m^3}$ and $A_o$ the ocean area, or $1\unit{mm}$ for every $362\unit{Gt}$. The sources are:

- **Glaciers**, which lost $5500\unit{Gt}$ in 1993-2018: $5500/(26\times362)=0.58\unit{mm}$ per year.
- **Greenland**, $3900\unit{Gt}$ in 1992-2018, which is $0.41\unit{mm}$ per year averaged over 26 years.
- **Antarctica**, $2720\pm1390\unit{Gt}$ in 1992-2017, that is $0.30\pm0.15\unit{mm}$ per year. The data are those of [ice sheet mass balance](ice-sheet-mass-balance.md).
- **Water on land.** Reservoirs keep water from the sea, and pumped groundwater ends up in it. Irrigation is estimated to have moved $2150\unit{Gt}$ from the ground to the sea in 1993-2010, equivalent to $6\unit{mm}$ in total. During the twentieth century the two effects roughly cancelled; since then fewer dams have been built.

Floating ice is not on the list. By Archimedes' principle a mass $m$ of floating ice displaces a volume $m/\rho_\text{sw}$ and melts into $m/\rho_\text{f}$. The relative difference, $1-\rho_\text{f}/\rho_\text{sw}$, is only about $2.5\,\%$ of the meltwater volume. All the floating ice shelves and icebergs would raise the sea by about $4\unit{cm}$.

**Closing the budget.** The land ice terms add up to $1.3\unit{mm}$ per year. Satellites measured a total of $3.0\pm0.4\unit{mm}$ per year for 1993-2017, so land ice made up about $43\,\%$. The assessed shares for 1993-2018 are $44\,\%$ for ice and $42\,\%$ for thermal expansion, the latter equal to $1.26\unit{mm}$ per year. The agreement of independent measurements (heat from floats, mass from gravity, height from altimeters) is strong evidence that the causes are correctly identified. The remainder, about $14\,\%$, contains land water and the errors.

![(a) Main contributions to global mean sea level rise in the 1990s to 2018, computed in the text. (b) Sea level change caused by a point loss of ice, relative to the global mean, against distance from the ice: rigid Earth covered by ocean, formula of the text](../../../figures/climate-science/carbon-ocean-and-cryosphere/sea-level-budget-and-fingerprint.svg)

## Two records

**Tide gauges** measure the height of the sea with respect to the ground on which they stand, that is, *relative* sea level. Some records cover centuries: the longest, at Amsterdam, goes back more than three hundred years. They lie on coasts, mostly northern ones before the 1970s, and include the vertical motion of the land, which has to be measured by satellite positioning or modelled. A global mean from gauges is a reconstruction.

**Satellites** have used [radar altimetry](../../oceanography/observing-and-climate/satellite-altimetry.md) since 1992. Subtracting the measured distance to the water from the height of the orbit gives the level relative to the Earth's centre, over most of the ocean, to a few centimetres for a single measurement. Averaging very many of them brings the trend of the mean down to tenths of a millimetre per year.

| Period | Global mean rate (mm per year) |
|---|---|
| Twentieth century, gauges | $1.7$ |
| 1993-2017, satellites | $3.0\pm0.4$ |
| 2013-2022, satellites | $4.62$ |

The rise has thus accelerated. For the longer view, the sea has risen by more than $125\unit{m}$ since the Last Glacial Maximum, about 20,000 years ago, and was nearly constant during the last 2,500 years before the modern rise.

## Regional patterns

Three effects make the rise uneven.

**Ocean dynamics.** Wind piles up warm water. Stronger trade winds raised the western tropical Pacific rapidly between 1993 and 2012. Such patterns can reverse with natural oscillations, so a regional trend over twenty years is not a forecast.

**Land motion.** Scandinavia is still rebounding from the ice of the last glaciation, by up to about a centimetre per year, and on the northern Baltic coast sea level is *falling* relative to the land. On the US Gulf Coast the land sinks in places by $2.5\unit{cm}$ every five to ten years, partly through [groundwater extraction](../../hydrology/groundwater/land-subsidence-from-groundwater.md), at a rate comparable to the global rise.

**Gravity.** An ice sheet attracts the sea around it. When it loses a mass $\Delta M$, that attraction weakens and water moves away. Take a rigid Earth of radius $R$, mass $M_E$ and mean density $\rho_E$, covered by ocean, and neglect the attraction of the moved water. The potential of the lost point mass at angular distance $\psi$ changes the equipotential height by $-(R\,\Delta M/M_E)/[2\sin(\psi/2)]$, whose mean over the sphere is $-R\,\Delta M/M_E$. Conservation of water fixes the mean rise at $s_0=\Delta M/(4\pi R^2\rho_w)$. Since $R/M_E=3/(4\pi R^2\rho_E)$, the local rise is

$$
\frac{s(\psi)}{s_0}=1-\frac{3\rho_w}{\rho_E}\left[\frac{1}{2\sin(\psi/2)}-1\right].
$$

With $3\rho_w/\rho_E=3\times1025/5513=0.56$ this vanishes at $\psi\approx21^\circ$, or $2300\unit{km}$. Nearer the ice the sea *falls*; at the opposite side of the globe it rises by $1.28$ times the mean. The uplift of the elastic Earth reinforces the fall close to the ice. This is why Greenland's melting contributes little to the rise in northern Europe and more in the southern hemisphere.

## Projections and common mistakes

The IPCC's Sixth Assessment Report (2021) gives *likely* ranges for 2100, relative to 1995-2014, that depend on emissions: $32$-$62\unit{cm}$ for the low scenario SSP1-2.6, $44$-$76\unit{cm}$ for SSP2-4.5, and a range reaching about $1\unit{m}$ for the very high SSP5-8.5. Higher values cannot be excluded, because the [dynamics of ice sheets](ice-sheet-dynamics.md) are poorly constrained. The rise continues for centuries after temperature stabilises, since the deep ocean and the ice respond slowly.

- **Adding sea ice to the budget.** It floats.
- **Comparing a gauge with a satellite without correcting for land motion.**
- **Reading a mean as a local value.** Planning for one coast needs the local terms, and the frequency of [storm surges](../../oceanography/waves-and-tides/storm-surges.md) on top of them.
- **Extrapolating a constant rate.** At $4.62\unit{mm}$ per year the rise in 78 years would be $36\unit{cm}$, near the lower end of the range for the low scenario; the higher values imply further acceleration.
