---
id: meteorology/atmosphere/vertical-structure-of-the-atmosphere
title: "Vertical structure of the atmosphere"
summary: "Troposphere, stratosphere, mesosphere and thermosphere, the temperature profile that defines them, and the tropopause."
prerequisites: [meteorology/atmosphere/composition-of-the-atmosphere, aerospace-engineering/aerodynamics/standard-atmosphere]
tags: [troposphere, stratosphere, tropopause, temperature-profile, ozone]
aliases: ["struttura verticale dell'atmosfera", "strati dell'atmosfera", "tropopausa"]
references:
  - title: "Atmosphere of Earth"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Atmosphere_of_Earth
    license: CC-BY-SA-4.0
    note: "Checked: layer limits, mesopause near -85 °C, thermosphere up to 1500 °C, mean free path, share of mass with height, total mass, homosphere, ozone maximum."
  - title: "Tropopause"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Tropopause
    license: CC-BY-SA-4.0
    note: "Checked: the 2 °C/km definition, 9 km at the poles and 17 km at the equator, the cold trap, dynamic tropopause, rise since 1980."
  - title: "Stratosphere"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Stratosphere
    license: CC-BY-SA-4.0
    note: "Checked: discovery by Teisserenc de Bort and Assmann in 1902, ozone heating, stratopause near 270 K, stability."
  - title: "Lapse rate"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lapse_rate
    license: CC-BY-SA-4.0
    note: "Checked: near-surface lapse rate of about 40 °C/km without convection, reduced to about 6.5 °C/km by convection."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An airliner climbs through cloud and bumps, and then, at ten or eleven kilometres, the ride often becomes smooth, the sky dark blue, and the clouds stay below. Nothing solid has been crossed. What has changed is the way temperature varies with height. Below, it fell steadily; here it stops falling, and higher up it rises.

That profile divides the atmosphere into layers. Pressure and density decrease smoothly all the way up and offer no natural borders, but the temperature turns round three times. Each turn marks a change in *what heats the air*. The picture to keep in mind is of three heaters: the ground, warmed by sunlight; the ozone near $50\unit{km}$, which absorbs ultraviolet light; and the thin gas above $90\unit{km}$, which absorbs the most energetic rays. Temperature falls with distance from each heater.

## The four layers and their boundaries

| Layer | Approximate height | Temperature with height | Upper boundary |
|---|---|---|---|
| **Troposphere** | $0$ to $12\unit{km}$ | falls, on average $6.5\unit{K/km}$ | tropopause |
| **Stratosphere** | $12$ to $50\unit{km}$ | steady at first, then rises | stratopause, about $270\unit{K}$ |
| **Mesosphere** | $50$ to $80$ or $85\unit{km}$ | falls | mesopause, about $-85\unit{^\circ C}$ |
| **Thermosphere** | above $80$ or $85\unit{km}$ | rises, up to about $1500\unit{^\circ C}$ | thermopause, $500$ to $1000\unit{km}$ |

Beyond the thermopause lies the **exosphere**, where atoms are so far apart that many follow free paths like tiny projectiles, and some escape.

![Left: temperature against height in the piecewise linear profile of a standard atmosphere, with the layers and their boundaries; the dotted arrow only indicates the rise in the thermosphere. Right: percentage of the air's mass that lies above each height, on a logarithmic scale, computed from the same profile. Half of the air lies below 5.5 km](../../../figures/meteorology/atmosphere/layers-of-the-atmosphere.svg)

The curve is an agreed average, the same kind of model as the [standard atmosphere](../../aerospace-engineering/aerodynamics/standard-atmosphere.md) used for aircraft, continued upwards. The real profile changes with latitude, season and weather.

The [composition](composition-of-the-atmosphere.md) gives a different division. Up to about $100\unit{km}$ turbulence keeps the main gases in nearly constant proportions (the **homosphere**). Higher up they separate by weight. The **ozone layer** and the **ionosphere** are also named for composition and electric charge, and overlap the layers defined by temperature.

## How much air is in each layer

In hydrostatic balance, the pressure at a level is the weight of the air above it per unit area. So the mass above is $p/g$, and the *fraction* of the mass above a level is simply $p/p_0$. At sea level $p_0/g_0 = 101\,325/9.81 = 1.03\times10^4\unit{kg/m^2}$: ten tonnes of air stand on each square metre.

Integrating the hydrostatic law through the profile of the figure gives $226\unit{hPa}$ at $11\unit{km}$, $54.7\unit{hPa}$ at $20\unit{km}$ and $0.76\unit{hPa}$ at $50\unit{km}$. Therefore

- the troposphere holds $1 - 226/1013 = 78\,\%$ of the mass;
- $99\,\%$ lies below $31\unit{km}$;
- everything above the stratopause amounts to less than $0.1\,\%$.

The weather, the stratosphere's ozone shield and the glow of the upper atmosphere thus belong to very unequal amounts of air.

## Why the temperature turns round

**Troposphere.** Most of the sunlight that is absorbed is absorbed at the surface, so the air is heated from below and cools by radiating to space. Radiation alone would give a fall of about $40\unit{K/km}$ near the ground, far more than the roughly $10\unit{K/km}$ at which rising dry air cools. Such a column overturns at once. [Convection](../clouds-and-precipitation/atmospheric-stability-and-convection.md), helped by the heat released in clouds, carries energy upwards and brings the average down to about $6.5\unit{K/km}$. *Tropos* is Greek for turning.

**Stratosphere.** [Ozone](../../environmental-chemistry/atmosphere-and-climate/stratospheric-ozone.md) absorbs ultraviolet light, and the energy ends up as heat. The ozone is most abundant well below the stratopause: its share of the air peaks near $32\unit{km}$. Why then is the maximum temperature near $50\unit{km}$? First, the strongest ultraviolet light is used up as it descends. Second, the air higher up is thin, so little energy warms it a lot. If a layer with pressure difference $\Delta p$ absorbs a net flux $F$, it warms at the rate

$$
\frac{\dd T}{\dd t} = \frac{F}{c_p\,\Delta p/g} .
$$

Suppose $5\unit{W/m^2}$, a round value chosen for illustration, were absorbed between $10$ and $1\unit{hPa}$. That layer has a mass of $92\unit{kg/m^2}$ and would warm by $4.7\unit{K}$ per day. The same flux spread over the troposphere, between $1013$ and $226\unit{hPa}$, would warm it by $0.05\unit{K}$ per day. In a steady state the warm layer loses the same energy by infrared radiation, mainly from carbon dioxide.

**Mesosphere.** There is little ozone left to heat it, and carbon dioxide goes on radiating. The mesopause is the coldest region of the atmosphere, cold enough for the faint ice clouds called noctilucent clouds.

**Thermosphere.** Extreme ultraviolet and X-rays from the Sun split and ionise the gas. Temperature here measures the speed of the molecules, and it is high. But at $86\unit{km}$ the density is already about $1/176\,000$ of that at sea level, and an oxygen molecule in the thermosphere may travel a kilometre between collisions. A thermometer would receive almost no heat from the gas.

## The tropopause as a lid

The meteorological definition is practical. The **tropopause** is the lowest level at which the lapse rate falls to $2\unit{K/km}$ or less, provided that the average lapse rate between that level and every level within the next $2\unit{km}$ also stays at or below $2\unit{K/km}$. The second condition rejects thin inversions.

**Example.** An invented sounding reads $-47$, $-54$, $-57$, $-57.5$ and $-58\unit{^\circ C}$ at $9$, $10$, $11$, $12$ and $13\unit{km}$. The lapse rates between levels are $7$, $3$, $0.5$ and $0.5\unit{K/km}$. The first level that qualifies is $11\unit{km}$, and from there to $13\unit{km}$ the mean is $0.5\unit{K/km}$. The tropopause is at $11\unit{km}$, although the temperature goes on falling slightly above it.

Why does it act as a lid? Displaced air oscillates about its level with the [Brunt–Väisälä frequency](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md), $N^2 = (g/T)(\Gamma_d - \Gamma)$, with $\Gamma_d = 9.8\unit{K/km}$. For the standard troposphere at the surface $N = 0.011\unit{s^{-1}}$; for the lower stratosphere, with $\Gamma = 0$ and $T = 217\unit{K}$, $N = 0.021\unit{s^{-1}}$. The restoring force per metre, proportional to $N^2$, is four times larger. Storm clouds spread out into anvils there, and only the strongest updraughts overshoot by a short distance.

The height averages about $9\unit{km}$ near the poles and $17\unit{km}$ near the equator, because a [warm column is thicker](hypsometric-equation.md) and deep tropical convection reaches higher. This has a surprising consequence. Tropical air goes on cooling through eight more kilometres, so the coldest air near the tropopause lies over the *equator*. Air entering the stratosphere there is freeze-dried to about $3$ or $4$ parts per million of water. Radiosonde records show that the Northern Hemisphere tropopause rose between 1980 and 2020.

## How the layers were found

In 1902 Léon Teisserenc de Bort and Richard Assmann published the results of years of instrumented balloon flights. The temperature stopped falling at $11$ to $14\unit{km}$, against the expectation that it would go on decreasing. Today [radiosondes](../observation-and-forecasting/radiosondes-and-upper-air-observations.md) measure up to about $30\unit{km}$. Higher regions are studied with rockets, laser radar and [satellites](../observation-and-forecasting/weather-satellites.md) that measure the infrared light emitted at different depths.

## Common mistakes and limits

- **"It gets colder as you go up."** This is the average rule of the troposphere and the mesosphere. It also fails locally near the ground, in [night inversions](atmospheric-boundary-layer.md).
- **"The stratosphere is warm because it is closer to the Sun."** Fifty kilometres are nothing against the $150$ million to the Sun. Absorption is what counts.
- **Treating boundaries as fixed heights.** The tropopause moves with every weather system and can break near [jet streams](../general-circulation/jet-streams.md). Other definitions, based on ozone or on potential vorticity, are used to study exchange of air.
- **"The stratosphere is still."** It has little vertical mixing, but strong winds and a slow [overturning circulation](../general-circulation/stratospheric-circulation.md).

## Connections

Pressure as the weight of the column is treated in [atmospheric pressure](atmospheric-pressure-and-its-measurement.md). The balance between sunlight absorbed and infrared emitted, seen for the whole planet, is [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md).
