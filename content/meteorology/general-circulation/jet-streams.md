---
id: meteorology/general-circulation/jet-streams
title: "Jet streams"
summary: "Subtropical and polar-front jets, their link to thermal wind and temperature contrasts, and jet streaks."
prerequisites: [meteorology/winds/thermal-wind, meteorology/general-circulation/three-cell-circulation]
tags: [jet-stream, thermal-wind, general-circulation, upper-air]
aliases: ["correnti a getto", "corrente a getto", "getto polare e subtropicale"]
references:
  - title: "Jet stream"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Jet_stream
    license: CC-BY-SA-4.0
    note: "Checked: heights, latitudes, widths and speeds, Oishi and Seilkopf, thermal wind and angular momentum causes, aviation, turbulence, debate on climate trends."
  - title: "Thermal wind"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Thermal_wind
    license: CC-BY-SA-4.0
    note: "Checked: thermal wind formula, strongest winter jets off the east coasts of North America and Eurasia, more symmetric jet in the south."
  - title: "Hadley cell"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hadley_cell
    license: CC-BY-SA-4.0
    note: "Checked: poleward air conserving angular momentum would reach 134 m/s at 30 degrees, eddies reduce it."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A jet stream is a river of fast air in the upper troposphere: thousands of kilometres long, a few hundred kilometres wide and usually less than five kilometres thick. An airliner crossing the Atlantic eastwards may ride it and arrive early, while the return flight goes out of its way to avoid it. Jets blow broadly from west to east in both hemispheres. They steer the storms of the middle latitudes and help to create them.

Two questions organise the subject. Why is the wind so strong at that height? And why is it gathered into narrow ribbons rather than spread over the whole hemisphere?

## The two main jets

Each hemisphere has two principal westerly jets.

- The **polar-front jet** lies above the boundary between polar and mid-latitude air, most often between $30^\circ$ and $60^\circ$ of latitude. Its core is near the $250$ to $300\unit{hPa}$ level, about $9$ to $10\unit{km}$ up. It meanders strongly and changes from day to day.
- The **subtropical jet** lies near $30^\circ$, at the poleward edge of the Hadley cell described in the [three-cell circulation](three-cell-circulation.md). It is somewhat higher, usually weaker, and steadier.

They are distinct in origin but not always in place: in some regions and seasons they merge. Winds often exceed $92\unit{km/h}$ ($26\unit{m/s}$), and $400\unit{km/h}$ ($111\unit{m/s}$) has been measured. Both jets move towards the pole in summer and towards the equator in winter, when they are strongest.

The name is also used for other currents, such as the polar-night jet of the [stratosphere](stratospheric-circulation.md) and the easterly jets of the [monsoons](monsoons.md). This page is about the two westerly jets near the tropopause.

## Why the wind increases with height

Warm air is less dense, so a warm column is thicker than a cold one between the same two pressures. Go from the subtropics to the pole: the pressure surfaces slope down, and the slope becomes steeper with height as the differences in thickness add up. The geostrophic wind is proportional to that slope. This is the [thermal wind](../winds/thermal-wind.md) relation. Between a lower pressure level $p_1$ and an upper one $p_2$,

$$
u(p_2) - u(p_1) = -\frac{R_d}{f}\,\frac{\partial\bar T}{\partial y}\,\ln\frac{p_1}{p_2},
$$

with $R_d = 287\unit{J/(kg\,K)}$, $f$ the Coriolis parameter, $y$ the distance northwards and $\bar T$ the mean temperature of the layer. Temperature falls towards the pole, so the westerly wind grows upwards. In the southern hemisphere both $f$ and the gradient change sign, and the result is again westerly.

**A broad contrast.** Let the temperature fall by $30\unit{K}$ over $3000\unit{km}$ at $45^\circ$, where $f = 1.03\times10^{-4}\unit{s^{-1}}$. From $1000$ to $250\unit{hPa}$ the gain is $39\unit{m/s}$.

**A concentrated contrast.** Let it fall by $20\unit{K}$ over $1000\unit{km}$, as in a frontal zone. The gain is $77\unit{m/s}$.

The growth stops near the tropopause. Above it, in the lower stratosphere, the polar side is often the warmer one. The gradient reverses, so the wind weakens with height. A maximum near the tropopause follows from the temperature field alone.

![Cross-section through an idealised front at 45 degrees north, computed from the thermal wind relation with calm air at the ground. Dashed: temperature. Solid: westerly wind blowing out of the page towards the reader, which peaks at J, near 79 m/s, above the sloping isotherms and at the level where the horizontal contrast vanishes](../../../figures/meteorology/general-circulation/jet-from-thermal-wind.svg)

## Why the wind is gathered into ribbons

The thermal wind relation links wind to temperature, but does not say why the contrast should be concentrated. The two jets have different answers.

**Subtropical jet: angular momentum.** Air that rises near the equator moves poleward in the upper branch of the Hadley cell, where friction is small. As it approaches the Earth's axis it tends to keep its angular momentum and so turns eastwards faster than the ground. For air starting at rest at the equator, conservation at latitude $\varphi$ requires

$$
(\Omega a\cos\varphi + u)\,a\cos\varphi = \Omega a^2
\quad\Longrightarrow\quad
u = \Omega a\,\frac{\sin^2\varphi}{\cos\varphi},
$$

where $\Omega = 7.292\times10^{-5}\unit{s^{-1}}$ and $a = 6.371\times10^6\unit{m}$. At $20^\circ$ this gives $58\unit{m/s}$, at $30^\circ$ $134\unit{m/s}$. Mean winds are much weaker, because eddies carry angular momentum away. The calculation is an upper bound for this process, but it explains why a westerly jet appears at the cell's poleward edge.

**Polar-front jet: fronts and eddies.** Where polar and subtropical air masses meet, converging flow squeezes the temperature contrast into a narrow [front](../weather-systems/fronts.md). The jet sits above it. Travelling cyclones and [Rossby waves](../winds/atmospheric-rossby-waves.md) in turn feed westerly momentum into the band, so the jet is partly maintained by the storms it breeds.

Geography adds a further pattern. In northern winter the greatest contrasts lie off the east coasts of Asia and North America, where cold continental air meets warm ocean. The strongest jets are found there. The southern hemisphere, with less land in middle latitudes, has a jet that varies less with longitude.

## Jet streaks and the weather below

Speed is not uniform along the jet. A region of especially fast wind is a **jet streak**. Air passes through it, speeding up in the entrance and slowing down in the exit, because the streak itself usually moves more slowly than the wind.

To speed up, the air must be slightly out of geostrophic balance. Along the flow, neglecting friction,

$$
\frac{\dd u}{\dd t} = f\,v_a,
$$

where $v_a$ is the wind across the jet that is not geostrophic, positive to the left of the flow in the northern hemisphere. Suppose the wind rises from $40$ to $70\unit{m/s}$ in $1000\unit{km}$. The acceleration is $u\,\partial u/\partial x \approx 55\times3\times10^{-5} = 1.65\times10^{-3}\unit{m/s^2}$, so $v_a = 16\unit{m/s}$, directed towards low pressure on the cold side.

This cross-flow is strong at the jet axis and fades away from it. If it fades over $500\unit{km}$, the air converges on the left of the entrance and diverges on the right at about $3\times10^{-5}\unit{s^{-1}}$. Upper-level divergence draws air up from below. In the exit all signs are reversed. Rising motion is therefore favoured in the **right entrance** and **left exit** (left and right are exchanged in the southern hemisphere), which are preferred places for [cyclones](../weather-systems/extratropical-cyclones.md) to deepen.

![Sketch of a straight jet streak in the northern hemisphere, seen from above, with darker shading for faster wind. Vertical arrows show the cross-stream wind at jet level: towards the cold side in the entrance, towards the warm side in the exit](../../../figures/meteorology/general-circulation/jet-streak-quadrants.svg)

The four-quadrant picture assumes a straight streak. Curved flow, with its own divergence ahead of troughs, often dominates.

## How jets were found and are observed

In the 1920s Wasaburo Oishi tracked pilot balloons from a site near Mount Fuji and measured very strong westerlies. He published in Esperanto, and the work was little noticed abroad. Heinrich Seilkopf introduced the German term *Strahlströmung* in 1939, and wartime flights made the winds widely known. Today jets are mapped from [radiosondes](../observation-and-forecasting/radiosondes-and-upper-air-observations.md), aircraft reports and satellites.

The effect on aviation is easy to estimate. An aircraft with an airspeed of $250\unit{m/s}$ covers $5500\unit{km}$ in $6.1$ hours in still air, $5.3$ hours with a $40\unit{m/s}$ tailwind and $7.3$ hours against it. Strong shear beside and below the core also causes clear-air turbulence.

## Common mistakes and limits

- **"The jet pushes the storms and causes the contrast."** Jet, temperature contrast and storms are coupled. In balance, neither wind nor temperature comes first.
- **"The jet is one closed ring."** It breaks, splits and merges, and parts may flow north or south.
- **Using geostrophic balance near the equator.** There $f$ tends to zero and the formula fails.
- **Overstating climate signals.** Models project a poleward shift with warming. Whether rapid Arctic warming makes the northern jet weaker and wavier is debated: some studies report a link, while others find a small effect compared with natural variability. The question is not settled.

## Connections

The page applies the balance derived in [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md). The shear beneath a jet is the energy source of [baroclinic instability](../weather-systems/baroclinic-instability.md), and large persistent meanders lead to [blocking](../weather-systems/anticyclones-and-blocking.md).
