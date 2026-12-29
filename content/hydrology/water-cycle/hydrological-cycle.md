---
id: hydrology/water-cycle/hydrological-cycle
title: "The hydrological cycle"
summary: "Reservoirs of water on Earth, the fluxes between them, residence times and the energy that drives the cycle."
prerequisites: []
tags: [hydrology, water-cycle, climate]
aliases: [ciclo idrologico, ciclo dell'acqua]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Water cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_cycle"
    license: "CC-BY-SA-4.0"
    note: "Annual fluxes of evaporation and precipitation over ocean and land, definition of residence time and the table of typical values."
  - title: "Water distribution on Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_distribution_on_Earth"
    license: "CC-BY-SA-4.0"
    note: "Volumes of the reservoirs: oceans, ice, groundwater, lakes, soil, atmosphere, rivers."
  - title: "Effects of climate change on the water cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Effects_of_climate_change_on_the_water_cycle"
    license: "CC-BY-SA-4.0"
    note: "Saturation vapour pressure +7% per degree; IPCC AR5 statement that tropospheric water vapour rose 3.5% over 40 years."
---

A river flows all year, yet its valley does not run dry, and the sea it empties into does not overflow. The water must be returning by another route. It does, invisibly: sunlight evaporates water, mostly from the ocean, winds carry the vapour, and part of it falls on land as rain or snow. Gravity then brings it back to the sea. This circulation is the **hydrological cycle**, or water cycle. The total amount of water hardly changes over human times, so the cycle can be studied like a set of accounts: how much water sits in each store, how much passes between stores each year, and how long it stays.

## The reservoirs

A **reservoir** is any store of water with a definable boundary. Its volume $S$ is usually given in cubic kilometres; $1\unit{km^3}$ of water has a mass of about $10^{12}\unit{kg}$. The table gives commonly quoted estimates.

| Reservoir | Volume ($\mathrm{km^3}$) | Share of all water |
|---|---|---|
| Oceans | $1.338\times10^{9}$ | $96.5\%$ |
| Glaciers and ice sheets | $2.41\times10^{7}$ | $1.74\%$ |
| Groundwater, fresh and saline | $2.34\times10^{7}$ | $1.69\%$ |
| Lakes, fresh and saline | $1.76\times10^{5}$ | $0.013\%$ |
| Soil moisture | $1.65\times10^{4}$ | $0.0012\%$ |
| Atmosphere | $1.29\times10^{4}$ | $0.0009\%$ |
| Rivers | $2.1\times10^{3}$ | $0.0002\%$ |

The total is about $1.386\times10^{9}\unit{km^3}$. Only some $2.5\%$ of it is fresh, and roughly two-thirds of that is ice. The water that people see and use most, in rivers and freshwater lakes, is a tiny fraction of the whole.

These numbers are not equally certain. The ocean volume follows from its measured area and depth. The volume of groundwater is a much rougher estimate, since it depends on the porosity of rocks to great depth and on where one decides to stop counting.

## The fluxes

A **flux** here is a volume of water transferred per unit time, in $\mathrm{km^3/yr}$. One set of long-term estimates is:

- evaporation from the ocean, $E_o = 434\,000$; precipitation on the ocean, $P_o = 398\,000$;
- precipitation on land, $P_l = 107\,000$; evaporation and transpiration from land, $E_l = 505\,000 - 434\,000 = 71\,000$.

If the stores are steady, the ocean loses $E_o - P_o = 36\,000\unit{km^3/yr}$ to the air, and the land gains $P_l - E_l = 36\,000\unit{km^3/yr}$. The two agree, as they must. This excess is carried inland as vapour and returns as **runoff** $R$, in rivers, groundwater and ice. It is an average flow of $36\,000\times10^9/(3.156\times10^7) \approx 1.1\times10^6\unit{m^3/s}$.

![Schematic of the annual water cycle. Arrows are fluxes in thousands of cubic kilometres per year; volumes are in cubic kilometres. The vapour carried from ocean to land equals the runoff returning to the ocean.](../../../figures/hydrology/water-cycle/global-water-cycle.svg)

The match is partly built in, because compilers of such budgets adjust uncertain terms to close them. Different compilations differ, and flows over the ocean are especially hard to measure.

**Depths.** Dividing by area gives a more familiar unit. The Earth has a radius of $6371\unit{km}$, hence an area of $5.10\times10^8\unit{km^2}$, so the mean precipitation is

$$
\frac{505\,000}{5.10\times10^8} = 9.9\times10^{-4}\unit{km/yr} \approx 0.99\unit{m/yr} .
$$

Over the $1.49\times10^8\unit{km^2}$ of land the same division gives about $720\unit{mm/yr}$ of precipitation, $480\unit{mm/yr}$ of evapotranspiration and $240\unit{mm/yr}$ of runoff. A typical square metre of land thus returns about two-thirds of its rain to the air, though deserts and rainforests are far from this mean. For a single river basin, the same accounts become the [water balance of a catchment](water-balance.md).

## Residence times

How long does water stay in a store? Let $I$ be the inflow and $O$ the outflow. Conservation of mass, at constant density, says

$$
\frac{\dd S}{\dd t} = I - O .
$$

In a steady state $I = O = F$ and $S$ is constant. The time needed to renew a volume equal to the whole store is the **mean residence time**

$$
\tau = \frac{S}{F} .
$$

It is also the average time between a particle's entry and its exit. To see this, note that during $\dd t$ a volume $F\,\dd t$ enters. If each particle stays on average $\tau$, the volume present at any moment is made of the arrivals of the past, and adds up to $F\tau$. No assumption about mixing is needed for this mean, but the *spread* of individual times does depend on mixing. If the store is well mixed, so that each particle has the same chance of leaving at any moment, the fraction still present after a time $t$ is $e^{-t/\tau}$.

**Worked example.** For the atmosphere, $S = 12\,900\unit{km^3}$ and $F = 505\,000\unit{km^3/yr}$, so

$$
\tau = \frac{12\,900}{505\,000}\unit{yr} = 0.0255\unit{yr} \approx 9.3\unit{days} .
$$

For the ocean, $\tau = 1.338\times10^9/434\,000 \approx 3100\unit{yr}$. **Check:** published tables give about $9$ days and $3200$ years. The vapour in the air, if all condensed, would form a layer of $12\,900/(5.10\times10^8)\unit{km} \approx 25\unit{mm}$. The air therefore holds little more than a week's mean rain, and must be refilled about forty times a year.

Other stores span an enormous range. Tables quote one to two months for soil moisture, $50$ to $100$ years for large lakes, $100$ to $200$ years for shallow groundwater and about $10\,000$ for deep groundwater, and some $20\,000$ years for the Antarctic ice. These are orders of magnitude, since each category mixes very different bodies. The residence time tells how fast a store can respond: a pollutant leaves the air with the rain in days, while a contaminated aquifer may need centuries. See [groundwater recharge](../groundwater/groundwater-recharge.md) and [lakes](../surface-water/lakes.md).

## The energy that drives the cycle

Lifting vapour and moving air takes little energy compared with evaporating the water in the first place. Evaporation absorbs the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md), about $\lambda = 2.45\unit{MJ/kg}$ at ordinary temperatures. A depth of $0.99\unit{m/yr}$ is $990\unit{kg}$ per square metre per year, so the mean flux of energy is

$$
\frac{990\times2.45\times10^6}{3.156\times10^7} \approx 77\unit{W/m^2} .
$$

The Earth absorbs on average about $239\unit{W/m^2}$ of sunlight, as shown in [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md). Evaporation thus uses the equivalent of about a third of it. The energy is not lost: it is released where the vapour condenses, often far away and high up, so the water cycle also carries heat from the surface to the atmosphere. Sunlight powers evaporation, condensation warms the air and helps to drive the winds, and gravity does the rest.

This link explains why the cycle responds to climate. The saturation vapour pressure of water rises by about $7\%$ per degree, by the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md). Observations agree broadly: the IPCC's Fifth Assessment Report concluded that water vapour in the troposphere had increased by about $3.5\%$ over the $40$ years before the report (2013), consistent with a warming of $0.5\unit{^\circ C}$. The *flux*, however, need not grow at the same rate as the vapour content, since it is limited by the energy available for evaporation. The evidence is reviewed in [changes in the water cycle](../../climate-science/observed-and-projected-change/changes-in-the-water-cycle.md).

## Common mistakes

- **Confusing size with importance.** Rivers hold very little water, but their annual flow is many times their content.
- **Reading $\tau$ as the age of every drop.** It is a mean. Some of the water evaporated today will rain out within hours.
- **Taking the $36\,000\unit{km^3/yr}$ as all the marine vapour that rains on land.** It is a *net* transport. Some vapour from land also falls on the sea, so the gross exchange is larger.
- **Thinking of a single loop.** Much water takes short cuts: most ocean evaporation falls straight back on the ocean.
- **Assuming a steady state everywhere.** Shrinking ice and pumped aquifers are stores that change, and the term $\dd S/\dd t$ must then be kept.
