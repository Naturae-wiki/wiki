---
id: meteorology/applied-meteorology/climate-classification
title: "Climate classification"
summary: "The Koppen-Geiger scheme and other systems for grouping climates by temperature and precipitation, and world climate zones."
prerequisites: [meteorology/general-circulation/three-cell-circulation, ecology/ecosystems-and-biosphere/terrestrial-biomes]
tags: [climate, koppen, aridity, climate-zones]
aliases: ["classificazione dei climi", "classificazione climatica di Köppen"]
references:
  - title: "Köppen climate classification"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/K%C3%B6ppen_climate_classification
    license: CC-BY-SA-4.0
    note: "Checked: dates, thresholds of all groups, dryness formula, latitudes of the zones, Trewartha's revision, 14.2% hot desert, 5.7% land shift 1950-2010."
  - title: "Desert"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Desert
    license: CC-BY-SA-4.0
    note: "Checked: water budget with potential evapotranspiration, Tucson (300 mm of rain, 2500 mm potential evaporation), dry cold regions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The climate of a place is a long list of numbers: twelve monthly temperatures, twelve monthly rainfalls, their averages over decades. No two places have the same list. A climate classification replaces the list with a short label, so that places which work alike share a name even when they are oceans apart. Central Chile and southern Italy, for instance, both have wet winters and dry summers. The price is that lines must be drawn through something that varies continuously. The skill lies in choosing lines that matter for something, and the most widely used scheme chose plants.

## Köppen's idea

Wladimir Köppen (1846-1940) published his first version in 1884 and revised it several times, notably in 1918 and 1936. Rudolf Geiger made further changes in 1954 and 1961, hence the name **Köppen-Geiger**. Köppen had a botanist's experience, and his main groups follow the large types of vegetation, the [terrestrial biomes](../../ecology/ecosystems-and-biosphere/terrestrial-biomes.md). Plants record the climate all year round: whether the cold season stops tropical species, whether the summer is warm enough for trees, whether water runs short.

The scheme is **empirical**: it uses the monthly means of temperature and precipitation, and nothing about their causes. That made it usable everywhere with simple station records.

## The rules

There are five main groups. They are tested in an order, because the definitions of some groups overlap: polar first, then dry, then the other three.

| Group | Condition |
|---|---|
| **E**, polar | warmest month below $10\unit{^\circ C}$ |
| **B**, dry | not E, and annual precipitation below a dryness limit |
| **A**, tropical | not B, and coldest month at least $18\unit{^\circ C}$ |
| **C**, temperate | not B or E, coldest month from $0$ to $18\unit{^\circ C}$ |
| **D**, continental | not B or E, coldest month below $0\unit{^\circ C}$ |

Many authors put the border between C and D at $-3\unit{^\circ C}$ instead of $0\unit{^\circ C}$, so a map should say which it uses.

**Group E** splits by the warmest month: tundra (ET) from $0$ to $10\unit{^\circ C}$, ice cap (EF) below $0\unit{^\circ C}$.

**Group A** splits by the driest month. In a rainforest climate (Af) every month has at least $60\unit{mm}$. Otherwise, with $P$ the annual precipitation in millimetres, the climate is monsoonal (Am) if the driest month has at least $100 - P/25$ millimetres, and savanna (Aw, or As if the dry season is in summer) if it has less. The formula lets a very wet year make up for a short dry season: with $P = 2000\unit{mm}$ the driest month needs only $20\unit{mm}$.

**Groups C and D** get two more letters. The second is the rainfall season:

- *s*, dry summer: the driest summer month has under $40\unit{mm}$ and at most a third of the wettest winter month;
- *w*, dry winter: the driest winter month has at most a tenth of the wettest summer month;
- *f*: neither.

The third letter is the summer heat: *a* if the warmest month exceeds $22\unit{^\circ C}$; otherwise *b* if at least four months exceed $10\unit{^\circ C}$, and *c* if one to three do. In group D, *d* replaces *c* if the coldest month is below $-38\unit{^\circ C}$.

![(a) The main groups on a plane of coldest and warmest month, for places that are not dry; the lower right is empty because the coldest month cannot be warmer than the warmest. (b) Dryness limits against annual mean temperature: below the blue line for its rainfall season a place is dry (group B). The red line is half the limit for even rain. The point is the invented station of the worked example](../../../figures/meteorology/applied-meteorology/koppen-temperature-and-dryness-limits.svg)

## When is a climate dry?

Low rainfall alone does not make a climate dry. What counts is rainfall compared with what the air could evaporate, the **potential evapotranspiration**. Tucson, Arizona, receives about $300\unit{mm}$ a year, while some $2500\unit{mm}$ could evaporate, about eight times as much. The same $300\unit{mm}$ in cold Alaska, where evaporation is slow, leaves the ground moist.

Potential evapotranspiration is hard to measure, so Köppen's scheme uses temperature as a stand-in. With $T$ the annual mean in degrees Celsius, the dryness limit in millimetres is

$$
P_\text{dry} = 20\,T + c,
$$

where $c = 280$ if at least $70\%$ of the precipitation falls in the summer half-year, $c = 0$ if less than $30\%$ does, and $c = 140$ in between. The constant is larger for summer rain because water that falls in the hot season evaporates sooner and does less for plants. A place with $P < P_\text{dry}$ is in group B: steppe (BS) if $P$ is at least half the limit, desert (BW) if it is less. A final *h* means an annual mean above $18\unit{^\circ C}$, *k* one below.

The limit is an index matched to vegetation, not a value of the evaporation itself: at $20\unit{^\circ C}$ with even rain it is $540\unit{mm}$, far below what a hot, dry atmosphere can evaporate.

**Worked example.** Take an invented northern station with these monthly means, January to December:

- temperature: 8, 9, 12, 15, 19, 24, 27, 27, 23, 18, 13, 9 $\unit{^\circ C}$, mean $17.0\unit{^\circ C}$;
- precipitation: 80, 70, 60, 50, 30, 12, 4, 6, 30, 70, 90, 90 $\unit{mm}$, total $592\unit{mm}$.

1. The warmest month is above $10\unit{^\circ C}$: not E.
2. April to September bring $132\unit{mm}$, or $22\%$ of the total. So $c = 0$ and $P_\text{dry} = 340\unit{mm}$. As $592 > 340$, it is not B.
3. The coldest month, $8\unit{^\circ C}$, gives C. The driest summer month ($4\unit{mm}$) is below $40\unit{mm}$ and below a third of $90\unit{mm}$: *s*. The warmest month exceeds $22\unit{^\circ C}$: *a*.

The label is **Csa**, the hot-summer Mediterranean climate. Now keep the temperatures and shift the rain by six months. The total is unchanged, but $78\%$ falls in summer, so $P_\text{dry} = 340 + 280 = 620\unit{mm}$ and the station becomes **BSk**, a cold steppe. The same water at another season gives another climate.

## The zones on the map

The labels were made without any theory of winds, yet their pattern follows the [three-cell circulation](../general-circulation/three-cell-circulation.md).

- **Af** lies mostly within $10^\circ$ of the equator, under the rising air of the [intertropical convergence zone](../general-circulation/trade-winds-and-the-itcz.md). **Aw** lies on the outer margins of the tropics, which that rain belt visits for part of the year.
- **BWh** is typical between about $20^\circ$ and $33^\circ$, where air sinks in the subtropical highs. Hot desert covers $14.2\%$ of the land.
- **Cs** occupies western sides of continents from $30^\circ$ to $45^\circ$: under the subtropical high in summer, under the westerlies and their storms in winter. **Cfa** lies at similar latitudes on eastern sides, where summer winds bring moist tropical air.
- **Cfb** follows poleward on western coasts, mild and cloudy because the winds come off the sea.
- **D** fills continental interiors, mostly north of $40^\circ$ N. It is extremely rare in the Southern Hemisphere, which has very little land between $40^\circ$ and $60^\circ$ S.
- **EF** covers Antarctica and inner Greenland; height can produce E climates at low latitudes too.

## Other systems

Glenn Trewartha's version of 1966, revised in 1980, answers a common criticism: Köppen's group C is too broad, and he divided the middle latitudes more finely. Thornthwaite's approach drops the vegetation limits and compares precipitation with an estimate of potential evapotranspiration, a water budget month by month. **Genetic** schemes classify by cause, for example by the [air masses](../weather-systems/air-masses.md) that dominate each season. They explain more, but are harder to apply with only a thermometer and a rain gauge.

## Common mistakes and limits

- **Reading borders as real edges.** A station at $17.9\unit{^\circ C}$ and one at $18.1\unit{^\circ C}$ in the coldest month get different letters and have nearly the same climate.
- **"Desert means hot."** BWk deserts such as the Gobi have freezing winters.
- **Assuming permanence.** Labels depend on the averaging period. One study found that about $5.7\%$ of the land moved to warmer and drier types between 1950 and 2010. In the formula above, each kelvin of warming raises the dryness limit by $20\unit{mm}$ even if the rain does not change.
- **Forgetting what is left out.** Wind, humidity, extremes and year-to-year variability do not appear. Two places with one label can differ in all of them, and [local microclimates](urban-climate-and-microclimates.md) are far below the scale of the map.

## Connections

The scheme is a compact test for [climate models](../../geophysics/climate-and-energy/climate-models.md): a model that puts the letters in the right places has both temperature and rainfall roughly right. The seasonal letters connect to [monsoons](../general-circulation/monsoons.md), and the borders on mountain ranges to [orographic precipitation](../clouds-and-precipitation/orographic-precipitation.md).
