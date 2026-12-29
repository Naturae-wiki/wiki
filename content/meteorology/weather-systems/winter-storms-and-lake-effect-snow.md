---
id: meteorology/weather-systems/winter-storms-and-lake-effect-snow
title: "Winter storms and lake-effect snow"
summary: "Blizzards, ice storms, nor'easters and the snow bands that form when cold air crosses warm lakes."
prerequisites: [meteorology/weather-systems/extratropical-cyclones, meteorology/clouds-and-precipitation/precipitation-types]
tags: [winter-storm, blizzard, lake-effect, ice-storm, snow]
aliases: ["tempeste invernali", "neve da effetto lago", "bufera di neve"]
references:
  - title: "Lake-effect snow"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lake-effect_snow
    license: CC-BY-SA-4.0
    note: "Checked: 13 K rule, 100 km fetch, shear limits of 30 and 60 degrees, role of ice and relief, regions, Tug Hill snowfall and the February 2007 event."
  - title: "Blizzard"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Blizzard
    license: CC-BY-SA-4.0
    note: "Checked: United States and Canadian definitions, ground blizzards, that snowfall amount is not part of the definition."
  - title: "Nor'easter"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Nor%27easter
    license: CC-BY-SA-4.0
    note: "Checked: region, season November to March, role of the Gulf Stream and jet stream, usual track, Miller types A and B."
  - title: "Winter storm"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Winter_storm
    license: CC-BY-SA-4.0
    note: "Checked: general definition, freezing rain with a warm layer aloft, effects of ice accumulation, the 1998 North American ice storm."
  - title: "Explosive cyclogenesis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Explosive_cyclogenesis
    license: CC-BY-SA-4.0
    note: "Checked: the latitude-dependent threshold of Sanders and Gyakum (1980)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Heavy snow needs two things that do not easily go together: cold air, so that the flakes survive to the ground, and plenty of vapour, which cold air cannot hold. A winter storm solves the problem by bringing the two from different places. In a large cyclone, moist air from a warm sea climbs over cold air from a continent. In a lake-effect storm, the cold air itself crosses open water and is moistened from below. The first kind covers a region the size of a country for a day or two. The second can bury one town and leave the next, twenty kilometres away, in sunshine.

## Storms of the large scale

**Winter storm** is a general name for weather that combines wind with snow, sleet or freezing rain. Most large ones are [extratropical cyclones](extratropical-cyclones.md). Moist air rises over the warm front and wraps around the poleward side of the low. The heaviest snow usually falls in a band there, on the cold side of the track. A shift of the track by a hundred kilometres can replace snow with rain, which makes these storms hard to forecast for a given city.

A **nor'easter** is such a cyclone along the east coast of North America, named after the north-east wind that it drives onto the shore. Most, and the strongest, occur between November and March. Very cold air from Canada then lies close to the Gulf Stream, whose surface is near $21\unit{^\circ C}$ even in mid-winter. The contrast feeds the growing low through [baroclinic instability](baroclinic-instability.md), the sea supplies heat and vapour, and the [jet stream](../general-circulation/jet-streams.md) removes air aloft. A frequent path runs from North Carolina towards Cape Cod.

Some of these lows deepen explosively. The usual criterion for a meteorological "bomb" is a fall of central pressure in 24 hours of at least

$$
\Delta p = 24\unit{hPa}\times\frac{\sin\varphi}{\sin60^\circ},
$$

where $\varphi$ is the latitude. At $40^\circ$ this is $18\unit{hPa}$. The factor $\sin\varphi$ is there because, for the same pressure gradient, the [geostrophic wind](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md) is stronger at lower latitude.

A **blizzard** is defined by wind and visibility, not by the amount of snow. In the United States it requires sustained winds or frequent gusts of at least $56\unit{km/h}$ ($16\unit{m/s}$), with falling or blowing snow that reduces visibility to about $400\unit{m}$ or less, normally for three hours or more. Canada uses $40\unit{km/h}$ and at least four hours over most of the country. In a *ground blizzard* no snow falls at all: the wind lifts what already lies there.

## Ice storms

If a layer of air above $0\unit{^\circ C}$ slides over a shallow layer of freezing air, snow melts on its way down. The drops then have no time to freeze again and arrive as *supercooled* water. (A deeper cold layer gives ice pellets; see [precipitation types](../clouds-and-precipitation/precipitation-types.md).) This often happens ahead of a warm front, where cold air is trapped at the ground.

A drop does not freeze completely on impact. The water warms to $0\unit{^\circ C}$ as part of it freezes. For a drop at $-3\unit{^\circ C}$ that part is $c_w\times3/L_f = 4220\times3/(3.34\times10^5) = 3.8\%$, with $c_w$ the specific heat of water and $L_f$ its latent heat of fusion. The rest freezes only as the air removes heat, so it has time to spread into a clear, dense coat, called *glaze*.

The danger is weight. A cable of radius $10\unit{mm}$ with $25\unit{mm}$ of glaze all round carries, per metre,

$$
917\times\pi\left(0.035^2 - 0.010^2\right) = 3.2\unit{kg/m} .
$$

A $50\unit{m}$ span then holds $160\unit{kg}$ of ice, before any wind load. In the ice storm of 1998 in eastern Canada and the north-eastern United States three million people lost power, some for up to six weeks.

## Lake-effect snow: heating from below

In early winter a deep lake is still several degrees above freezing while Arctic air may be at $-15\unit{^\circ C}$. When that air crosses the lake, four things happen in turn.

1. Heat and vapour pass from the water into the lowest air.
2. The air becomes unstable and overturns, so the heat and vapour spread through a layer one to a few kilometres deep, often limited by an inversion.
3. Clouds form and the wind organises them into bands. Wind along a long lake can produce one intense band; wind across it tends to produce many weaker ones.
4. At the far shore friction slows the air and hills lift it, and the snow falls in a *snowbelt*, usually within about $40\unit{km}$ of the water.

Forecasters use a simple threshold: the water should be at least $13\unit{K}$ warmer than the air at $850\unit{hPa}$, about $1.5\unit{km}$ up. This is a mean lapse rate of $8.7\unit{K/km}$. It is less than the dry adiabatic rate of $9.8$ but well above the saturated rate, about $7\unit{K/km}$ at these temperatures. Cloudy air is therefore unstable through the whole layer, and air next to the warm water is unstable even before it saturates.

Other conditions matter as well. The **fetch**, the distance travelled over water, should normally be at least $100\unit{km}$. The wind direction should change by less than $30^\circ$ between the surface and $700\unit{hPa}$; beyond $60^\circ$ only flurries are expected. A frozen lake supplies little heat or vapour, so shallow Lake Erie often switches off late in the season.

![Left: sketch of cold air crossing a warmer lake, with heights strongly stretched. Heat and vapour rise from the water, the mixed layer deepens, clouds grow and the snow falls on the far shore. Right: change computed with the model in the text for a layer 1.5 km deep, showing the warming in kelvins (solid) and the water gained per square metre (dashed) against fetch](../../../figures/meteorology/weather-systems/lake-effect-fetch.svg)

## A budget for a snowband

Treat the air as a well-mixed layer of depth $H$ moving at speed $U$ over water at temperature $T_w$. The heat flux from the surface is $\rho c_pCU(T_w - T)$, with $C$ an exchange coefficient of about $1.5\times10^{-3}$. Balancing it against the warming of the layer, $\rho c_pHU\,\dd T/\dd x$, the wind speed cancels:

$$
\frac{\dd T}{\dd x} = \frac{C}{H}(T_w - T)\quad\Rightarrow\quad T_w - T = (T_w - T_0)\,e^{-Cx/H},
$$

where $T_0$ is the temperature at the upwind shore. The same equation holds for specific humidity $q$ if nothing falls out. For $H = 1.5\unit{km}$ the length $H/C$ is $1000\unit{km}$, so $200\unit{km}$ of lake close only $18\%$ of the gap. An initial difference of $15\unit{K}$ shrinks by $2.7\unit{K}$.

For water at $5\unit{^\circ C}$ and air entering with $1.2\unit{g/kg}$ of vapour, the humidity gap is $4.2\unit{g/kg}$. Over $200\unit{km}$ the layer gains $0.76\unit{g/kg}$, or $1.5\unit{kg}$ of water per square metre. At $U = 12\unit{m/s}$, if all of it fell within $40\unit{km}$ of the shore, the rate would be

$$
\frac{1.5\unit{kg/m^2}\times12\unit{m/s}}{4\times10^4\unit{m}} = 4.5\times10^{-4}\unit{kg/(m^2\,s)} = 1.6\unit{mm/h}
$$

of liquid water, or $1.6\unit{cm/h}$ of fresh snow with a density of $100\unit{kg/m^3}$. This is an estimate, not a forecast. Still, it is close to the average over the event of February 2007 on the Tug Hill plateau, east of Lake Ontario: $358\unit{cm}$ in ten days, or $1.5\unit{cm/h}$. Peak rates of many centimetres an hour need converging winds that gather vapour from a wide strip of lake into one narrow band.

## Where it happens, and common mistakes

The clearest evidence is the snowfall map. The snowiest parts of Tug Hill average more than $7.6\unit{m}$ a year. Duluth, on the usually upwind western shore of Lake Superior, gets about $2.0\unit{m}$. The same process acts wherever cold air crosses open water: over the Sea of Japan, the Black Sea, the Baltic and the North Sea. [Satellites](../observation-and-forecasting/weather-satellites.md) show the cloud streets, and radar the bands, though these are shallow and distant beams pass over them.

- **"It is too cold to snow."** Cold air holds little vapour, but the lake can supply it.
- **"A blizzard is a very heavy snowfall."** Wind and visibility define it.
- **"Freezing rain is frozen rain."** It is liquid until it touches a surface. Ice pellets are the frozen form.
- **"Snowbelts are snowy only because they are cold."** The opposite shore can be as cold and much less snowy.
- **"A warmer climate ends lake-effect snow."** Less ice and warmer water could increase it for a time; with further warming more may fall as rain.

## Connections

Lake-effect bands use the instability of [stability and convection](../clouds-and-precipitation/atmospheric-stability-and-convection.md), and the hills add [orographic precipitation](../clouds-and-precipitation/orographic-precipitation.md). The change of the cold air over water is a rapid case of [air-mass modification](air-masses.md).
