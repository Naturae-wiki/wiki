---
id: climate-science/observed-and-projected-change/changes-in-the-water-cycle
title: "Changes in the water cycle"
summary: "Wet-get-wetter patterns, heavier rainfall, drying of subtropics and changes in snowpack as the climate warms."
prerequisites: [climate-science/feedbacks-and-sensitivity/water-vapour-feedback, climate-science/observed-and-projected-change/climate-projections]
tags: [climate, water-cycle, precipitation, evaporation]
aliases: [cambiamenti del ciclo dell'acqua, intensificazione del ciclo idrologico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Effects of climate change on the water cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Effects_of_climate_change_on_the_water_cycle"
    license: "CC-BY-SA-4.0"
    note: "7 % per degree, 3.5 % more tropospheric vapour in 40 years (AR5), salinity contrast 1960-2017, regions projected to dry, lack of long evaporation records."
  - title: "Earth's energy budget"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Earth%27s_energy_budget"
    license: "CC-BY-SA-4.0"
    note: "Simplified budget in units of 340 W/m2 = 100: latent 19, convection 9, infrared 6, sunlight absorbed by the air 14, emitted by the air 48."
  - title: "Snowmelt"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Snowmelt"
    license: "CC-BY-SA-4.0"
    note: "Earlier melt in mountain regions; decline of spring snowpack in the western United States since the mid-1900s, largest at low elevations."
---
Warm air can hold more water vapour than cold air. From this one fact follow most of the changes that a warmer climate brings to rain, drought and snow, but not in the obvious way. The vapour in the air increases quickly with temperature. The total amount of rain increases much more slowly, because it is limited by energy and not by the supply of vapour. The difference between the two rates explains why heavy showers become heavier while light rain, on average, becomes rarer, and why some regions gain water while others lose it.

## How much more vapour

The saturation vapour pressure $e_s$ is the partial pressure of vapour in equilibrium with liquid water. The [Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md), with vapour treated as an ideal gas and the volume of the liquid neglected, gives its relative growth:

$$
\alpha\equiv\frac1{e_s}\frac{\dd e_s}{\dd T}=\frac{L}{R_vT^2},
$$

with $L=2.5\times10^6\unit{J/kg}$ the latent heat of vaporization and $R_v=461.5\unit{J\,kg^{-1}\,K^{-1}}$ the gas constant of vapour. At $273\unit{K}$, $\alpha=7.3\,\%$ per kelvin; at $288\unit{K}$, $6.5\,\%$; at $300\unit{K}$, $6.0\,\%$. The usual round number is $7\,\%$.

The actual vapour content follows the saturation value if relative humidity changes little. This is a good approximation over the ocean and less good over land. It is supported by observation: the Fifth Assessment Report of the IPCC (2013) found that tropospheric vapour had increased by about $3.5\,\%$ in 40 years, during a warming of about $0.5\unit{K}$. The ratio is $7\,\%$ per kelvin. The same increase drives the [water vapour feedback](../feedbacks-and-sensitivity/water-vapour-feedback.md).

## Why total precipitation grows more slowly

When vapour condenses it releases heat into the air. Averaged over the globe and over some years, the atmosphere stores little heat, so the gains must equal the net radiative cooling $R$:

$$
LP+H=R,
$$

where $P$ is the mean precipitation in $\mathrm{kg\,m^{-2}\,s^{-1}}$ and $H$ the sensible heat flux from the surface. A simplified budget assigns to these terms the following shares of the mean incoming sunlight, $340\unit{W/m^2}$. The air emits $48\,\%$ to space and absorbs $14\,\%$ from the Sun and $6\,\%$ from surface infrared, so $R=28\,\%$. This is balanced by $19\,\%$ of latent heat and $9\,\%$ of sensible heat.

**Estimate.** The latent term is $0.19\times340=65\unit{W/m^2}$. Dividing by $L$ and multiplying by the seconds in a year,

$$
P=\frac{65}{2.5\times10^6}\times3.16\times10^7\approx820\unit{kg\,m^{-2}}\text{ per year},
$$

that is $820\unit{mm}$ of rain. The budget is schematic, and more detailed ones give a somewhat larger value, but the order of magnitude is right.

If precipitation rose by $7\,\%$ per kelvin and $H$ stayed the same, the atmosphere would have to lose an extra $0.07\times65=4.5\unit{W/m^2}$ for each kelvin. Its radiative cooling does not increase that fast. The Sixth Report (2021) gives a very likely range of $1$ to $3\,\%$ per kelvin for global precipitation ([chapter 8](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-8/)), or $0.6$ to $1.9\unit{W/m^2}$ per kelvin in our budget. Global evaporation increases by the same amount, since the air stores little water.

Two consequences follow. Take $2\,\%$ for precipitation and $7\,\%$ for vapour.

- The mean residence time of vapour, content divided by precipitation, is multiplied by $1.07/1.02=1.05$. Water stays in the air about $5\,\%$ longer per kelvin: the cycle carries more water but turns over more slowly.
- A storm draws in the vapour already present around it, so its rain rate can rise by about $7\,\%$. If all rain became $7\,\%$ more intense while the total rose by only $2\,\%$, the time during which it rains would have to fall by about $5\,\%$.

The last point is a simple bound on averages, not a statement about every place. The projected growth of extreme daily precipitation, about $7\,\%$ per kelvin, is assessed with high confidence; see [extreme events](extreme-events-in-a-warming-climate.md).

![(a) Growth with warming of saturation vapour at $7\,\%$ per kelvin and of global precipitation at $1$ to $3\,\%$ per kelvin (band), as given in the text. (b) Schematic profile of precipitation minus evaporation over an ocean-covered planet (solid) and the same profile amplified for a warming of $3\unit{K}$ at $7\,\%$ per kelvin (dashed). The profile is idealised, not observed.](../../../figures/climate-science/observed-and-projected-change/vapour-rain-and-p-minus-e.svg)

## Wet gets wetter, dry gets drier

Let $E$ be evaporation. In a steady state, the difference $P-E$ at a place equals the net import of vapour by the winds. If $\vec Q$ is the horizontal vapour transport, integrated over the height of the air column,

$$
P-E=-\nabla\cdot\vec Q .
$$

Most vapour lies near the surface, so $\vec Q\approx q\,\vec U$, with $q$ the specific humidity of the lower air and $\vec U$ the mass transport of the wind in that layer. Assume that the circulation $\vec U$ and the relative humidity do not change, and that the warming $\delta T$ is roughly uniform. Then $\delta\vec Q=\alpha\,\delta T\,\vec Q$, and taking the divergence,

$$
\delta(P-E)\approx\alpha\,\delta T\,(P-E).
$$

The existing pattern is amplified. The rainy belt near the equator and the middle and high latitudes, which import vapour, gain more. The subtropics, where evaporation exceeds rain, lose more. For $\delta T=2\unit{K}$, an ocean region with $P-E=-1000\unit{mm}$ per year changes by about $-140\unit{mm}$ per year. The global mean of $P-E$ remains zero, as it must.

The ocean records the change as salt. Where evaporation wins, surface water is salty; where rain wins, it is fresh. An index of the salinity contrast in the upper $2000\unit{m}$ rose by $5.2\pm0.6\,\%$ between 1960 and 2017: salty regions became saltier and fresh ones fresher.

**Limits.** In practice the circulation does change. The tropical overturning tends to weaken in models, which offsets part of the amplification, and the dry belts shift. Over land the rule fails for a further reason. In the long-term mean, $P-E$ over land equals [runoff](../../hydrology/surface-water/runoff-generation.md) and cannot be negative, so the formula would never predict a loss of water. Yet many dry regions are projected to become drier.

## Drying on land

Land can dry even if rain stays the same. Warmer air has a larger saturation deficit, the gap between $e_s$ and the actual vapour pressure, and at constant relative humidity this gap also grows by $7\,\%$ per kelvin. Over land it grows faster, because relative humidity falls. The demand for [evapotranspiration](../../hydrology/water-cycle/evapotranspiration.md) increases and soils lose water sooner.

The Sixth Report projects with high confidence a decrease of soil moisture in the Mediterranean, south-western North America, southern Africa, south-western South America and south-western Australia. In the Mediterranean, less rain and a higher demand act together. In central and northern Europe, soils may dry in the warm season even where total rain changes little. For many other regions models disagree about the sign.

## Less snow, earlier melt

Precipitation falls as snow when the lower air is near or below $0\,^\circ\mathrm{C}$. With a mean decrease of $6.5\unit{K}$ per kilometre of height, a warming of $1\unit{K}$ raises the freezing level by $1000/6.5\approx150\unit{m}$. The loss is greatest where winter temperature is already close to freezing, and small on high, cold mountains, which may even receive more snow. The observed decline of spring snowpack in the western United States since the middle of the twentieth century shows this dependence on elevation.

The timing changes too. A [snowpack](../../hydrology/water-cycle/snow-hydrology.md) is a reservoir that delivers winter water in spring and summer. The Sixth Report assesses with high confidence that melt will come earlier, with higher peak flows at the expense of summer flow. Total annual water may be unchanged while the dry season becomes drier.

## Observation and common mistakes

Vapour is measured well by satellites and radiosondes. Precipitation is harder, because it is intermittent and gauges are sparse over the ocean. Evaporation has no long and accurate global record. Trends in total precipitation are therefore less certain than those in vapour.

- **"Rain increases by $7\,\%$ per degree."** That is the rate for vapour and, approximately, for extremes; global totals grow by $1$ to $3\,\%$.
- **"Air holds water like a sponge."** The limit $e_s$ depends on temperature; it would be the same without the air.
- **Applying "wet gets wetter" to any place.** It describes averages over oceans and wide latitude belts.
- **Reading one flood or drought as the trend.** Variability from year to year is large.

The regional side of the question continues in [regional climate change and downscaling](regional-climate-and-downscaling.md).
