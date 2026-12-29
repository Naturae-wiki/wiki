---
id: meteorology/weather-systems/fronts
title: "Fronts"
summary: "Cold, warm, stationary and occluded fronts, their structure and the weather sequence as one passes."
prerequisites: [meteorology/weather-systems/air-masses]
tags: [meteorology, fronts, air-masses, frontogenesis, mid-latitude-weather]
aliases: ["fronti meteorologici", "fronte freddo e fronte caldo", "fronte occluso"]
references:
  - title: "Weather front"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Weather_front
    license: CC-BY-SA-4.0
    note: "Checked: types of front, map symbols, relative speeds, anafronts and katafronts, dry lines, warm and cold occlusions."
  - title: "Cold front"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cold_front
    license: CC-BY-SA-4.0
    note: "Checked: table of changes at passage, contrasts that can exceed 30 degrees, lifting as part of the frontogenetical circulation."
  - title: "Warm front"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Warm_front
    license: CC-BY-SA-4.0
    note: "Checked: slope of 1 in 200, cloud sequence, rain once cloud base falls to about 2500 m, table of changes at passage."
  - title: "Occluded front"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Occluded_front
    license: CC-BY-SA-4.0
    note: "Checked: classical and modern views of occlusion, triple point, warm and cold types, trough of warm air aloft."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pour cold water gently beside warm water in a tank and the two do not mix at once: the cold water slides under the warm. Air does the same. When two [air masses](air-masses.md) with different temperatures meet, the change between them is squeezed into a narrow sloping zone instead of being spread over the whole continent. Where that zone meets the ground, a line can be drawn on the map: a **front**. Much of the changeable weather of middle latitudes happens near such lines, because warm moist air is made to rise there.

## What a front is, and the four types

A front is a boundary between air masses of different density, and so usually of different temperature and humidity. It is really a transition zone with some width. On a map the line is drawn along the *warm* edge of the zone, where the temperature starts to fall. The boundary surface tilts over the cold air, so that cold air always forms a wedge below and warm air lies above.

The type depends on which air mass is gaining ground:

- **Cold front**: cold air advances and replaces warm air. Drawn in blue with triangles pointing the way it moves.
- **Warm front**: warm air advances as the cold air ahead retreats. Red, with semicircles.
- **Stationary front**: neither gains. Blue triangles and red semicircles alternate on opposite sides.
- **Occluded front**: near a mature low, warm air has been lifted off the ground, and the line separates two cold air masses. Purple, with triangles and semicircles on the same side.

The warm air at the surface between a warm front and the cold front behind it is the **warm sector**. Cold fronts are steeper, sharper and faster, moving up to twice as fast as warm fronts, and the contrast across one can exceed $30\unit{^\circ C}$. A **dry line** is a related boundary, with a contrast in moisture instead of temperature.

![Top: section through a warm sector moving to the right, drawn with plane fronts of slope 1 in 75 (cold, solid) and 1 in 200 (warm, dashed). Heights are stretched more than a hundred times, so real fronts are almost flat; clouds are sketched. Bottom: the map symbols of the four types, here moving up the page except for the stationary one](../../../figures/meteorology/weather-systems/front-cross-section-and-symbols.svg)

## Why the boundary slopes

Cold water in a tank spreads until the boundary is flat. Fronts keep a slope for days because the Earth rotates. Suppose each air mass is in [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md) and blows along the front. Let $y$ point horizontally towards the cold air, $z$ upwards, and $u$ be the wind along the front (eastward if the cold air is to the north), with subscripts w and c for the warm and cold sides. In each air mass of density $\rho$,

$$
\frac{\partial p}{\partial y} = -\rho f u, \qquad \frac{\partial p}{\partial z} = -\rho g,
$$

where $f$ is the Coriolis parameter and $g$ gravity. Pressure must be the same on both sides of the boundary. Along a small step $(\dd y,\dd z)$ on the boundary, the pressure change computed in the warm air must therefore equal the one computed in the cold air:

$$
\rho_w f u_w\,\dd y + \rho_w g\,\dd z = \rho_c f u_c\,\dd y + \rho_c g\,\dd z .
$$

Solving for the slope, and using $\Delta\rho/\rho \approx \Delta T/\bar T$ at equal pressure, where $\Delta T$ is the temperature contrast and $\bar T$ the mean absolute temperature,

$$
\frac{\dd z}{\dd y} = \frac{f\,(\rho_w u_w - \rho_c u_c)}{g\,(\rho_c - \rho_w)} \approx \frac{f\,\bar T\,(u_w - u_c)}{g\,\Delta T}.
$$

This is **Margules' formula**. The slope is positive, with cold air beneath, only if $u_w > u_c$ (for $f>0$). The wind must therefore turn in a cyclonic sense across the line. That is why a front lies in a trough of low pressure and a wind shift marks its passage.

**Example.** At $45^\circ$, $f = 1.03\times10^{-4}\unit{s^{-1}}$. With $\bar T = 280\unit{K}$, $\Delta T = 10\unit{K}$ and $u_w - u_c = 15\unit{m/s}$, the slope is $4.4\times10^{-3}$, or 1 in 227. This is close to the 1 in 200 usually quoted for warm fronts. The formula assumes a steady front. Moving fronts depart from it, and friction near the ground steepens an advancing cold front.

## Lifting, cloud and rain

At a warm front the warm air glides up the retreating wedge. If it approaches the boundary at a relative speed of $5\unit{m/s}$, a slope of 1/200 lifts it at $2.5\unit{cm/s}$, or $90\unit{m}$ per hour. That is far too slow to feel, but it goes on for many hours over a huge area. The air expands, cools and condenses its vapour in layers.

How much rain is that? Take saturated air at $10\unit{^\circ C}$ and $900\unit{hPa}$, rising at $2.5\unit{cm/s}$ through a layer $4\unit{km}$ deep. Adding up the vapour condensed along the moist adiabat gives about $0.5\unit{mm}$ of water per hour, or $6\unit{mm}$ in twelve hours. This is typical steady light rain.

At a cold front the wedge is steeper and moves faster, so lifting is stronger and confined to a narrower band. If the warm air is [unstable](../clouds-and-precipitation/atmospheric-stability-and-convection.md), the push is enough to release showers and [thunderstorms](thunderstorms.md) in a narrow line.

The picture of a solid wedge is too simple, however. Fronts are actively sharpened, a process called **frontogenesis**. If winds converge towards the front as $v = -\alpha y$ and air keeps its temperature, the gradient $G = |\partial T/\partial y|$ grows as

$$
G(t) = G_0\,e^{\alpha t}.
$$

With $\alpha = 10^{-5}\unit{s^{-1}}$, the gradient grows 5.6 times in two days. A sharper gradient upsets [thermal wind](../winds/thermal-wind.md) balance. The atmosphere responds with a circulation across the front, rising on the warm side and sinking on the cold side. Much of the lifting belongs to this circulation. Where it is strong the front is called an *anafront*. A *katafront* has weak lifting and little rain.

## The weather as a front passes

For the Northern Hemisphere, with enough moisture:

| | Before | At passage | After |
|---|---|---|---|
| **Warm front:** wind | south to south-east | variable | south to south-west |
| pressure | falling steadily | levels off | slight rise, then falls |
| temperature | cool | rises | warmer, then steady |
| weather | cirrus, then lowering layers of cloud | persistent rain | drizzle, clearing |
| **Cold front:** wind | south-east to south-west | gusty, shifting | west to north |
| pressure | falling | lowest, then sharp rise | rising steadily |
| temperature | warm | drops suddenly | goes on falling |
| dew point | high | drops suddenly | falling |
| weather | patchy rain, sometimes thunderstorms | rain or thunderstorms | showers, then clearing |

The slope explains why a warm front gives long notice. With a slope of 1/200, the boundary is $2.5\unit{km}$ high $500\unit{km}$ ahead of the front and $8\unit{km}$ high $1600\unit{km}$ ahead. If the front moves at $8\unit{m/s}$, those points lie 17 and 56 hours ahead of it. Cirrus therefore comes first, followed by cirrostratus, altostratus and nimbostratus. Rain begins to reach the ground when the cloud base has come down to roughly $2.5\unit{km}$. These times are only a guide, since real fronts are not planes and cloud does not fill the whole slope.

## Occlusion

In the classical account, the faster cold front catches up with the warm front, starting near the centre of the [low](extratropical-cyclones.md). The warm air between them is lifted off the ground. The three fronts meet at the **triple point**. If the air behind is colder than the air ahead, it cuts under both (a *cold occlusion*). If it is less cold, it rides up over the air ahead (a *warm occlusion*). The heaviest cloud and rain follow the trough of warm air aloft, which may be displaced from the surface line.

A more recent view is that occluded fronts form directly, as the temperature zone is stretched and wrapped around the deepening cyclone, without one front needing to overtake another. Both descriptions appear in textbooks.

## Common mistakes

- **"A cold front means freezing weather."** The word refers to the change. In summer the air behind may be $20\unit{^\circ C}$.
- **"Every front brings rain."** Without enough moisture a front may pass with little or no cloud. The wind shift is a more reliable sign.
- **"The front is a wall."** Its slope is of the order of one degree or less, and its cloud can extend over a thousand kilometres.
- **"The symbols show the wind."** They point the way the front moves, while the wind is mostly along it.

## Connections

Fronts are found on [weather maps](../observation-and-forecasting/weather-maps-and-analysis.md) by combining wind, dew point, temperature and pressure, and with satellite and [radar](../observation-and-forecasting/weather-radar.md) images. They are the skeleton of [extratropical cyclones](extratropical-cyclones.md). Their energy comes from the same temperature contrast that drives [baroclinic instability](baroclinic-instability.md). Ahead of cold fronts, storms may organise into [squall lines](mesoscale-convective-systems.md).
