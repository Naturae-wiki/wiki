---
id: meteorology/winds/sea-and-land-breezes
title: "Sea and land breezes"
summary: "Thermally driven circulations at coasts and lakes, sea-breeze fronts and their effect on convection."
prerequisites: [meteorology/winds/forces-on-air-parcels, meteorology/atmosphere/surface-energy-balance]
tags: [local-winds, sea-breeze, mesoscale, thermal-circulation, convection]
aliases: ["brezza di mare e brezza di terra", "brezze costiere", "fronte di brezza"]
references:
  - title: "Sea breeze"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sea_breeze
    license: CC-BY-SA-4.0
    note: "Checked: heat capacities, pressure change aloft, depth 1-2 km and reach 10-100 km, 8-knot opposing wind, front, Florida collisions, southerly buster, weaker land breeze."
  - title: "Balanced flow"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Balanced_flow
    license: CC-BY-SA-4.0
    note: "Checked: antitriptic flow, in which friction balances the pressure gradient, as a description of sea breezes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On a fine summer day at the coast the morning is still. Around midday a cool wind starts to blow from the sea, grows through the afternoon and dies at dusk. Late at night a weaker wind may blow the other way, from land to sea. No weather system has passed. The coast has made its own wind, out of nothing more than sunshine and the different ways in which land and water warm up. Sea and land breezes are the simplest example of a *thermally driven circulation*. The same mechanism works along the shores of large lakes, on mountain slopes and, on a far larger scale, in the monsoons.

## Why land warms faster than the sea

Land and sea receive about the same sunlight but spend it differently, as the [surface energy balance](../atmosphere/surface-energy-balance.md) shows.

- Soil conducts heat poorly, so in one day only a thin layer warms. Sunlight enters water to a depth of metres, and waves stir the heat down further.
- Water has a large heat capacity per unit volume.
- Over the sea a large part of the energy goes into evaporation.

**An estimate.** Suppose that the land passes $250\unit{W/m^2}$ to the air for $5$ hours, that is $4.5\times10^6\unit{J/m^2}$. Mixed by convection through a layer $1\unit{km}$ deep, with $\rho = 1.2\unit{kg/m^3}$ and $c_p = 1004\unit{J/(kg\,K)}$, it warms the air by

$$
\Delta T = \frac{4.5\times10^6}{1.2\times1004\times1000}\unit{K} = 3.7\unit{K} .
$$

The same heat stirred into the top $10\unit{m}$ of the sea raises its temperature by $0.11\unit{K}$. By early afternoon the air over land is several degrees warmer than the air over the sea, whose temperature has hardly changed.

## How a temperature difference becomes a wind

The chain has four steps, and it starts *aloft*, not at the ground.

1. **The warm column expands.** Pressure falls with height as $\partial p/\partial z = -\rho g$. Warm air is less dense, so over land it falls more slowly. At a given height above the ground the pressure is now *higher* over land than over sea. At the ground nothing has changed yet, because the same mass lies overhead.
2. **Air flows out aloft**, from land to sea.
3. **Surface pressure changes.** The column over land has lost mass, so the pressure at the ground falls there and rises a little over the sea.
4. **Air flows in at low level**, from sea to land. This is the sea breeze. Rising motion over land and sinking motion over the sea close the loop.

In reality the steps overlap within minutes, because pressure adjusts at the speed of fast waves.

**The size of the pressure difference.** For a layer of depth $h$, warmer by $\Delta T$ than the air at temperature $T$ over the sea, the [hydrostatic](../atmosphere/hypsometric-equation.md) difference that builds up at its top is

$$
\Delta p \approx \rho gh\,\frac{\Delta T}{T} .
$$

With $h = 1\unit{km}$, $\Delta T = 4\unit{K}$ and $T = 290\unit{K}$ it is $162\unit{Pa}$, or $1.6\unit{hPa}$. If outflow and inflow are to balance within the lowest $2\unit{km}$, about three quarters of this appears at the ground as lower pressure over land: $1.2\unit{hPa}$. Spread over $30\unit{km}$, this is

$$
G = \frac{122\unit{Pa}}{1.2\unit{kg/m^3}\times3.0\times10^4\unit{m}} = 3.4\times10^{-3}\unit{m/s^2} ,
$$

four times the pressure force of a gradient of $1\unit{hPa}$ per $100\unit{km}$. Acting alone it would produce $5\unit{m/s}$ in 25 minutes.

![Left: section across a coast in the afternoon (a sketch, heights strongly exaggerated). Cool sea air flows inland under the warm air, which rises at the front and returns aloft. Right: pressure over land minus pressure over sea, for air 4 K warmer over land up to 1 km. Before air moves the excess is aloft and the surface difference is zero; after outflow aloft the pressure at the ground is lower over land. The shift between the two lines assumes that flow in and out balance below 2 km](../../../figures/meteorology/winds/sea-breeze-section-and-pressure.svg)

## The sea-breeze front

Sea breezes are typically $1$ to $2\unit{km}$ deep, return flow included, and reach $10$ to $100\unit{km}$ from the coast. The leading edge of the cool air is often sharp, like a small [cold front](../weather-systems/fronts.md). Behind it the temperature drops, the humidity rises and the wind turns onshore, sometimes within minutes.

The front advances as a **density current**: heavy fluid spreading under lighter fluid. The kinetic energy per unit mass that it can gain is of the order of the energy released by its extra weight, which leads to

$$
V \approx c\,\sqrt{g\,\frac{\Delta T}{T}\,h_c} ,
$$

where $h_c$ is the depth of the cool layer and $c$ a number of order one. With $\Delta T = 4\unit{K}$, $h_c = 500\unit{m}$ and $c = 0.6$, a value of the size found for such currents, $V = 4.9\unit{m/s}$. In six hours the front would cover about $110\unit{km}$. Observed fronts usually get less far, since they start weak, meet friction and warm up over the hot ground.

**Effect of the general wind.** A wind blowing from land to sea sharpens the front but holds it back. If it exceeds about $8$ knots ($4\unit{m/s}$), a sea breeze is unlikely to develop at all. An onshore wind carries the cool air inland and blurs the boundary.

**Effect of rotation.** The scale is such that the Rossby number is about one. At $45^\circ$ the [Coriolis force](forces-on-air-parcels.md) needs $1/f = 2.7$ hours to act. The breeze first blows straight in from the sea. In the northern hemisphere it then turns to the right, so that by evening it may blow almost along the coast, with the land on its left.

## Sea breezes and convection

Sea air is cool and stable, so skies often clear over the coastal strip and over the water. At the front it is different. Suppose that air $500\unit{m}$ deep arrives at $5\unit{m/s}$ and is stopped over a distance of $2\unit{km}$. By conservation of mass it must rise at $500\times5/2000 = 1.25\unit{m/s}$, about a hundred times the centimetre per second or so typical of large weather systems. If the inland air is moist, a line of cumulus marks the front, and if it is also [unstable](../clouds-and-precipitation/atmospheric-stability-and-convection.md), [thunderstorms](../weather-systems/thunderstorms.md) can follow.

The effect is strongest where two breezes meet. Florida has the sea on both sides. On calm summer afternoons the breezes from the Atlantic and the Gulf of Mexico can collide in the middle of the peninsula and set off severe storms. Large Lake Okeechobee adds a lake breeze of its own. This is one reason why Florida is the part of the United States most often struck by lightning. Similar collisions occur over Cuba.

## The land breeze

After sunset the land cools quickly while the sea stays almost as warm as before. When the land is the cooler of the two, the whole circulation reverses. The land breeze is normally shallower and weaker. At night the ground cools only the lowest air, and no convection spreads the change upwards. With $\Delta T = 1.5\unit{K}$ and $h_c = 200\unit{m}$ the formula for $V$ gives $1.9\unit{m/s}$. Where the land breeze lifts warm, moist air over the water, showers or thunderstorms can form offshore before dawn.

## How they are observed

A coastal station sees the breeze as a repeated daily pattern: a jump of the wind from offshore to onshore, a fall in temperature and a rise in dew point. Comparing stations at different distances from the shore gives the speed of the front. Satellite images show it as a line of cumulus parallel to the coast, with clear sky on the seaward side.

## Common mistakes and limits

- **"Hot air rises and leaves a vacuum that sucks in the sea air."** There is no vacuum. The surface pressure falls by about one part in a thousand, because air has flowed out aloft.
- **"The sea is cold, so the wind blows."** A cold sea alone does nothing; what counts is the *difference* between the air over land and over water.
- **Calling every onshore wind a sea breeze.** A true one follows the daily cycle. The *southerly buster* of south-eastern Australia is often described as an intense sea breeze, but it is a shallow cold front channelled along the coast by the mountains.
- **Assuming a two-dimensional coast.** Bays spread the flow apart, headlands and peninsulas bring it together.
- **Overusing the estimates.** The numbers for heating and speed are orders of magnitude. The value of $c$ is empirical, and real layers have no sharp top.

## Connections

The page applies the [forces on air](forces-on-air-parcels.md) at the scale where all of them count. The same chain, with slopes in place of a coast, gives [mountain and valley winds](mountain-and-valley-winds.md); with a continent and a season it is part of the [monsoons](../general-circulation/monsoons.md). Cities make a related circulation, discussed in [urban climate](../applied-meteorology/urban-climate-and-microclimates.md), and the shallow layer of sea air matters for [air pollution](../applied-meteorology/air-pollution-meteorology.md).
