---
id: meteorology/clouds-and-precipitation/fog
title: "Fog"
summary: "Radiation, advection, upslope, steam and frontal fog, the conditions that form and clear each, and dew and frost."
prerequisites: [meteorology/atmosphere/atmospheric-humidity-variables, meteorology/atmosphere/atmospheric-boundary-layer]
tags: [meteorology, fog, visibility, dew, humidity]
aliases: ["nebbia", "nebbia da irraggiamento", "rugiada e brina"]
references:
  - title: "Fog"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Fog
    license: CC-BY-SA-4.0
    note: "Checked: the 1 km limit, types of fog and their conditions, freezing and ice fog, Grand Banks (about 200 days a year), other foggy regions, fog drip in redwood forests."
  - title: "Visibility"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Visibility
    license: CC-BY-SA-4.0
    note: "Checked: exponential loss of contrast with distance, 2 percent threshold and the Koschmieder equation with the constant 3.912."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Fog is a cloud that touches the ground. It is made of the same tiny water droplets. The difference lies in how it forms. Most clouds need air to rise and cool by expansion. Most fog forms where the air is: the air loses heat to a cold surface, or takes up extra vapour, until it saturates. So fog is ruled by local things, such as a clear night, a cold sea or a valley floor.

By international definition it is **fog** when droplets reduce the horizontal visibility below $1\unit{km}$. With the same droplets but better visibility it is **mist**.

## How much water makes a fog?

Visibility is the distance at which a black object fades into a bright background. Light scattered into the line of sight makes the contrast fall exponentially, as in the [Beer–Lambert law](../../analytical-chemistry/spectroscopic-analysis/beer-lambert-law.md): $C = e^{-bx}$, where $b$ is the extinction coefficient in $\mathrm{m^{-1}}$. If the eye needs a contrast of $0.02$, the visibility is

$$
V = \frac{\ln 50}{b} = \frac{3.912}{b}
$$

(the *Koschmieder equation*). Droplets much larger than the wavelength of light remove from the beam about twice the light that hits their cross-section, so $N$ droplets of radius $r$ per unit volume give $b = 2\pi r^2N$. They hold a liquid water content $w = \frac43\pi r^3\rho_wN$. Eliminating $N$,

$$
b = \frac{3w}{2\rho_wr},\qquad V = \frac{2.6\,\rho_w\,r}{w}.
$$

**Example.** Take $r = 10\unit{\mu m}$ and $w = 0.1\unit{g/m^3}$, that is about $24$ droplets per cubic centimetre. Then $b = 0.015\unit{m^{-1}}$ and $V = 260\unit{m}$. The limit of $1\unit{km}$ is passed with only $0.026\unit{g/m^3}$. If the same $0.1\unit{g/m^3}$ is divided into drops of $5\unit{\mu m}$, the visibility halves to $130\unit{m}$. Air with many [condensation nuclei](../../geophysics/atmosphere-and-ocean/cloud-physics.md), such as polluted air, therefore tends to make thicker fog from the same water.

## Two roads to saturation

![Saturation vapour pressure against temperature (solid curve). Air at A, at 10 °C with relative humidity 80 percent, saturates when it is cooled at constant vapour pressure to its dew point. Cold air B and saturated air C at the surface of warmer water are both free of fog, but many of their mixtures (dashed) lie above the curve and must condense](../../../figures/meteorology/clouds-and-precipitation/fog-paths-to-saturation.svg)

**Cooling.** Air at $10\unit{^\circ C}$ with relative humidity $80\%$ has vapour pressure $9.8\unit{hPa}$ and dew point $6.7\unit{^\circ C}$. Cool it by $3.3\unit{K}$ and it saturates; cool it further and droplets appear. Radiation, advection and upslope fog take this road.

**Mixing and moistening.** The saturation curve bends upwards. A straight line that joins two points on or just below it can therefore pass above it. When two such air samples mix, temperature and vapour pressure both average out along the line, and the mixture may hold more vapour than saturation allows. Steam fog takes this road, and so does your breath on a cold day.

## The main types

**Radiation fog** forms on clear, calm nights, mostly in autumn and winter. The ground loses infrared radiation to the sky and cools, as described in the [surface energy balance](../atmosphere/surface-energy-balance.md). It chills the air above it, and a [stable layer](../atmosphere/atmospheric-boundary-layer.md) with an inversion develops. Wind is critical. In a dead calm the cooling stays in a very thin layer, and the vapour goes mainly into dew. A slight breeze spreads the cooling through tens of metres. A stronger wind mixes in warmer, drier air from above and prevents fog. Cold air drains into valleys, so *valley fog* is thicker and lasts longer.

**Advection fog** forms when mild, moist air moves over a colder surface: snow, or a cold sea. The condition is that the dew point of the air is higher than the surface temperature. It can occur by day and in wind. It accounts for most sea fog, for example over cold upwelling water off California. The Grand Banks of Newfoundland, where the cold Labrador Current meets the Gulf Stream, have some 200 or more foggy days a year.

**Upslope fog** is the exception to the rule above: wind pushes air up a slope and it cools by expansion. The air of the example would saturate after climbing about $125\unit{m/K}\times3.3\unit{K} \approx 410\unit{m}$, by the rule for the [cloud base](cloud-formation-mechanisms.md).

**Steam fog** (sea smoke) rises from water much warmer than the air. Take air at $-10\unit{^\circ C}$ with relative humidity $80\%$ over a lake at $10\unit{^\circ C}$. A mixture with $30\%$ of air from the water surface is at $-4\unit{^\circ C}$ with vapour pressure $5.3\unit{hPa}$, while saturation is $4.55\unit{hPa}$: the relative humidity would be $116\%$, so it condenses. Heating from below also makes this air unstable, which is why the fog rises in wisps.

**Frontal fog** appears near [fronts](../weather-systems/fronts.md), above all in the cold air ahead of a warm front. Rain that falls from the warmer air above evaporates into the cold layer and raises its dew point until it saturates.

**Freezing fog** consists of supercooled droplets, which freeze on contact and coat objects with *rime*. True **ice fog**, made of ice crystals, generally needs about $-35\unit{^\circ C}$ or below.

## A budget for a foggy night

How long does radiation fog take to form, and to clear? Suppose that a layer $100\unit{m}$ deep, well mixed, supplies a net loss of $60\unit{W/m^2}$ at the ground, a plausible value for a clear night. Neglect heat from the soil and vapour lost as dew.

*Before saturation* the air needs $\rho c_p = 1.25\times1004 = 1260\unit{J/m^3}$ per kelvin. The layer cools at $60/(100\times1260) = 4.8\times10^{-4}\unit{K/s}$, or $1.7\unit{K/h}$. From $10$ to $6.7\unit{^\circ C}$ takes about $1.9$ hours.

*After saturation* each kelvin of cooling also condenses $0.48\unit{g/m^3}$ and releases $1200\unit{J/m^3}$ of [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md). The cooling slows by half, to $0.9\unit{K/h}$, and yields $0.42\unit{g/m^3}$ of water per hour. The visibility would fall below $1\unit{km}$ within a few minutes, which is why fog seems to appear suddenly. In reality much of the water settles or is deposited on the ground, so fog usually contains far less than this budget allows.

*Clearing* needs the reverse. To evaporate $0.3\unit{g/m^3}$ in $100\unit{m}$ of saturated air the layer must warm by $0.3/0.48 = 0.6\unit{K}$, which takes $1.5\times10^5\unit{J/m^2}$. If the ground and fog absorb a net $50\unit{W/m^2}$ of sunshine, that is $51$ minutes. In a fog $300\unit{m}$ deep it is two and a half hours, and much of the sunlight is reflected from the top, so a winter valley fog can last all day. Wind that mixes in dry air, or a cloud layer that arrives and stops the loss of infrared radiation, may clear it sooner. Advection fog, in contrast, ends when the wind or the surface temperature changes.

## Dew and frost

When a surface falls below the dew point, vapour condenses directly on it as **dew**. Grass and car roofs do so before the air does, because they radiate well. The energy budget limits the amount. If all of the $60\unit{W/m^2}$ went into condensation, the deposit would be $60/(2.5\times10^6)\unit{kg/(m^2\,s)}$, or $0.09\unit{mm/h}$, less than $1\unit{mm}$ in a ten-hour night. Real deposits are smaller, since part of the loss is supplied by the air and the soil.

If the surface is below $0\unit{^\circ C}$, vapour can turn directly into ice crystals, **hoar frost**. The relevant threshold is then the *frost point*, at which the air is saturated with respect to ice. It is slightly higher than the dew point, because the saturation pressure over ice is lower: $4.0$ against $4.2\unit{hPa}$ at $-5\unit{^\circ C}$. Dew that forms first and freezes later gives clear beads instead.

## How it is observed

Airports measure visibility with instruments that send a light beam over a known distance, or that record the light scattered by a small volume, and convert $b$ into $V$. [Satellites](../observation-and-forecasting/weather-satellites.md) show fog as a smooth sheet that follows valleys and coastlines and dissolves from its edges inwards, but from above they cannot easily tell it from low stratus.

## Common mistakes and limits

- **"Fog is vapour."** Vapour is invisible. Fog is liquid, or ice.
- **"Fog lifts."** Often the lowest part evaporates first as the ground warms, and what remains is stratus.
- **"At $100\%$ humidity there must be fog."** The vapour may go into dew, and droplets also need nuclei. On salt particles, on the other hand, haze droplets grow below $100\%$.
- **"Freezing fog is made of ice."** Its droplets are liquid until they touch something.
- **Limits of the budget.** It assumes a layer of fixed depth and one droplet size. Forecasting the hour of formation remains difficult because it depends on small differences in wind, soil moisture and dew.

## Connections

Fog brings together [humidity variables](../atmosphere/atmospheric-humidity-variables.md), the nocturnal [boundary layer](../atmosphere/atmospheric-boundary-layer.md) and the radiation budget. It is a hazard for aircraft and road traffic, and a water source: in California, redwoods get about 30 to 40 per cent of their moisture from fog that drips from their leaves. The same layer higher up is stratus in the [cloud classification](cloud-classification.md).
