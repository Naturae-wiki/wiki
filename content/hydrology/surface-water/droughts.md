---
id: hydrology/surface-water/droughts
title: "Droughts"
summary: "Meteorological, agricultural and hydrological drought, drought indices such as SPI and PDSI, and how droughts propagate."
prerequisites: [hydrology/water-cycle/water-balance]
tags: [hydrology, drought, water-balance, indices]
aliases: [siccità, siccità meteorologica, siccità idrologica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Drought"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Drought"
    license: "CC-BY-SA-4.0"
    note: "Definitions, categories, list of indices, causes and ENSO, quotations of IPCC AR6, Millennium Drought and Horn of Africa."
  - title: "Palmer drought index"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Palmer_drought_index"
    license: "CC-BY-SA-4.0"
    note: "Origin (Palmer 1965), supply and demand water balance, classes, time scale and criticisms."
---

A drought is a shortage of water compared with what is normal for the place and the season. It has no sharp beginning. Rain fails for some weeks, then the topsoil dries, then crops wilt, and months later springs and rivers run low. When the rain comes back, the soil recovers first and the aquifers last. A drought is thus a signal that travels through the water cycle, and it looks different depending on where one stands to watch it. That is why there are several kinds of drought and many indices.

## Drought, aridity and scarcity

The reference is always the *normal* state, usually a long-term average for the same season. A desert is **arid**, which is a permanent feature of its climate; it is in drought only when it is drier than usual for a desert. **Water scarcity** means that demand exceeds the available supply, and it can occur without any anomaly of the weather. Definitions still differ between fields: over 150 had been published by the early 1980s.

The usual classification follows the store or flux in which the deficit appears.

- **Meteorological drought**: precipitation below normal for a prolonged time.
- **Agricultural or ecological drought**: too little water in the root zone, so that plants are stressed. High evaporative demand can cause it even with modest rain deficits.
- **Hydrological drought**: low streamflow, lake and reservoir levels, or groundwater.

Some authors add *socioeconomic* drought, when a shortage of water limits the supply of some good.

The causes of the initial deficit lie in the atmosphere. Persistent high pressure suppresses rising air and diverts storms, and winds from a continent bring little vapour. Slow changes in sea surface temperature shift the odds for whole seasons: El Niño, for example, favours drier conditions in parts of southeast Asia and northern Australia, and La Niña in the southwestern United States ([ENSO teleconnections](../../climate-science/variability-and-natural-forcing/enso-teleconnections.md)). Dry soil can prolong the event, because less evaporation leaves the air hotter and drier.

## How a drought propagates

The [water balance](../water-cycle/water-balance.md) explains the order of events. Let $S$ be the water in a store, $R$ its inflow and $Q$ its outflow, with

$$
\frac{\dd S}{\dd t} = R - Q .
$$

Assume that the store is *linear*, $Q = S/k$, where $k$ is a time constant. This is a fair description of many soils and aquifers over a limited range, and no more than that. Let a bar denote the normal steady state, $\bar R = \bar Q$, and define the relative anomalies $r = (R - \bar R)/\bar R$ and $q = (Q - \bar Q)/\bar Q$. Substituting $S = kQ$ and dividing by $\bar Q$,

$$
k\,\frac{\dd q}{\dd t} = r - q .
$$

If the inflow drops at $t = 0$ by a constant fraction, $r = -r_0$, then

$$
q(t) = -r_0\left(1 - e^{-t/k}\right) .
$$

The store follows its input with a delay of order $k$. A dry spell much shorter than $k$ barely reaches it, and one much longer reaches it in full. After the inflow recovers, the anomaly fades as $e^{-t/k}$. For stores in series, the output of one is the input of the next.

**Example.** Let rain fall to half its normal amount for $12$ months, and let it pass through a soil store with $k = 3$ months and then a groundwater store with $k = 12$ months that feeds the baseflow of a river. The soil anomaly reaches $-50\,(1 - e^{-4}) = -49\,\%$ at the end of the dry year. The baseflow anomaly is smaller, $-27\,\%$, and is reached nearly two months *after* the rain has returned. Count as drought the time spent below a threshold of $-20\,\%$. The soil is in drought from month $1.5$ to month $14.7$, the river from month $9.3$ to month $20.4$.

![Model of drought propagation: rain halved for twelve months (shaded) passes through two linear stores in series, soil and groundwater. Each store smooths, weakens and delays the signal. The dotted line is the drought threshold of the example](../../../figures/hydrology/surface-water/drought-propagation-cascade.svg)

Three features of real droughts appear here: *delay*, *attenuation*, and persistence after the rain returns. A fourth, *pooling*, is easy to imagine: several short dry spells merge into one long groundwater drought. The model misses one important effect. Evaporation takes its share of the rain first, so recharge generally falls by a larger fraction than rainfall. Taking the same percentage for both, as here, therefore tends to underestimate the hydrological drought. Pumping makes it deeper still.

## Standardised indices: the SPI

A deficit of $100\unit{mm}$ is trivial in one climate and extreme in another. The **standardised precipitation index** (SPI) removes this difference by expressing the deficit as a probability. It is computed in four steps:

1. Choose an accumulation time, for example $3$ months, and compute the total of each such period in a long record, for one time of year.
2. Fit a distribution to the totals, commonly a gamma distribution, since rain is non-negative and skewed.
3. Find the cumulative probability $F(x)$ of the total observed now.
4. Convert it to the value of a standard normal variable with the same probability: $\text{SPI} = \Phi^{-1}[F(x)]$, where $\Phi$ is the normal cumulative distribution function.

By construction the SPI has mean $0$ and standard deviation $1$ over the reference period, so values below $-1$ occur about $16\,\%$ of the time and values below $-2$ about $2.3\,\%$, in any climate.

**Example.** Suppose the 3-month totals follow a gamma distribution with shape $4$ and scale $50\unit{mm}$: mean $4\times50 = 200\unit{mm}$, standard deviation $50\sqrt4 = 100\unit{mm}$. The observed total is $75\unit{mm}$. With $z = 75/50 = 1.5$,

$$
F = 1 - e^{-z}\left(1 + z + \frac{z^2}{2} + \frac{z^3}{6}\right) = 0.066 ,
$$

and $\text{SPI} = \Phi^{-1}(0.066) = -1.5$. So dry a period is expected about once in fifteen years for this season. Dividing the deficit by the standard deviation would have given $-1.25$, which understates the rarity because the distribution is skewed.

A short accumulation, of one to three months, reflects conditions relevant to topsoil, and a long one, of a year or more, those relevant to aquifers and large reservoirs. This is the propagation argument again: the best accumulation time is comparable with the $k$ of the store of interest. The same recipe applied to streamflow gives a standardised runoff index, and applied to precipitation minus potential [evapotranspiration](../water-cycle/evapotranspiration.md) it gives the **SPEI**, which responds to a warmer, thirstier atmosphere as well as to missing rain.

## The Palmer index

The **Palmer drought severity index** (PDSI), published by Wayne Palmer in 1965, starts from a simple soil water balance driven by precipitation and temperature. Each month the precipitation is compared with the amount that would have been appropriate for the conditions of the place, and the scaled difference $Z$ feeds an index with memory. In schematic form,

$$
X_i = a\,X_{i-1} + b\,Z_i, \qquad 0 < a < 1 ,
$$

which is the discrete version of the linear store above. If $a = 0.9$, for illustration, an anomaly fades by a factor $e$ in $-1/\ln0.9 = 9.5$ months. Zero is normal; $-2$ is moderate, $-3$ severe and $-4$ or less extreme drought.

The PDSI includes demand as well as supply, and it has been reconstructed from tree rings for North America over some two thousand years. Its weaknesses are a fixed, built-in time scale, too slow for droughts that develop in weeks, a partly arbitrary standardisation, and the neglect of snow and frozen ground. Versions that estimate evaporation from temperature alone can also exaggerate drying in a warming climate, so the choice of formula matters in trend studies.

## Observed droughts and climate change

The Millennium Drought in Australia lasted from 1997 to 2009 and led to a crisis of water supply in much of the country. In the Horn of Africa, below-average rain fell in six consecutive rainy seasons between 2020 and 2023.

On trends, the kind of drought must be named. The Sixth Assessment Report of the IPCC (2021) states that warming over land increases atmospheric evaporative demand and the severity of drought events, and that greater plant water stress leads to agricultural and ecological drought. It attributes increases of such droughts in *some* regions to human-induced warming, with medium confidence. Changes in rainfall deficits are much less uniform, and differ in sign between regions. See [changes in the water cycle](../../climate-science/observed-and-projected-change/changes-in-the-water-cycle.md).

## Common mistakes

- **Declaring a drought over when it rains.** This may be true for the topsoil and false for the aquifer.
- **Comparing SPI values of different accumulation times or reference periods** as if they were the same quantity.
- **Fitting an SPI to a short record.** The tail of the distribution is then poorly known, as in [flood frequency analysis](flood-frequency-analysis.md).
- **Attributing every water shortage to drought.** The decline of the Aral Sea was due mainly to the diversion of its rivers for irrigation.
