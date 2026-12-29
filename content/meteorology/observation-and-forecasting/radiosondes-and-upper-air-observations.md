---
id: meteorology/observation-and-forecasting/radiosondes-and-upper-air-observations
title: "Radiosondes and upper-air observations"
summary: "Balloon soundings, aircraft reports and wind profilers, and how they map the three-dimensional atmosphere."
prerequisites: [meteorology/observation-and-forecasting/surface-weather-observations, meteorology/clouds-and-precipitation/thermodynamic-diagrams]
tags: [meteorology, radiosonde, weather-balloon, upper-air, wind-profiler]
aliases: ["radiosondaggio", "pallone sonda", "osservazioni in quota"]
references:
  - title: "Radiosonde"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Radiosonde
    license: CC-BY-SA-4.0
    note: "Checked: measured variables, radio bands, flight time, mass, launch hour, 1,300 sites, drift, vertical resolution, Bureau 1929, Molchanov 1930, losses in Africa."
  - title: "Weather balloon"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Weather_balloon
    license: CC-BY-SA-4.0
    note: "Checked: latex, gases, ascent rate of 300 m/min, expansion by about 100 to 1, 76,600 US launches a year, sparse regions, radiation shields, marine debris."
  - title: "Hypsometric equation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hypsometric_equation
    license: CC-BY-SA-4.0
    note: "Checked: layer thickness from pressure and mean virtual temperature, and its use layer by layer in radiosonde work."
  - title: "Numerical weather prediction"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Numerical_weather_prediction
    license: CC-BY-SA-4.0
    note: "Checked: automatic aircraft reports through the AMDAR system and their relay by radio or satellite."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Weather happens in depth. A thunderstorm depends on the temperature ten kilometres up, a cyclone on the winds of the jet stream, and a thermometer in a garden knows nothing of either. So, all over the world and at the same hours, people let go of balloons. Under each hangs a small box that measures the air it passes through and radios the numbers down, until the balloon bursts. This is a **radiosonde**, and together with aircraft and upward-pointing radars it turns the flat map of [surface observations](surface-weather-observations.md) into a three-dimensional picture.

## The instrument and its flight

A modern radiosonde weighs about $250\unit{g}$. It carries sensors for temperature and relative humidity, usually a satellite navigation (GPS) receiver, sometimes a pressure sensor, and a transmitter in the bands near $403\unit{MHz}$ or $1680\unit{MHz}$. A latex balloon filled with hydrogen or helium lifts it. A sonde that is tracked to obtain the wind is also called a *rawinsonde*. A *dropsonde* is released from an aircraft and falls, for instance into a tropical cyclone.

The balloon rises when its buoyancy exceeds the total weight. The excess, the *free lift* $F$, is balanced by air drag at a steady speed $w$:

$$
F = \tfrac12\rho\,C_dA\,w^2 ,
$$

where $\rho$ is the air density, $A$ the cross-section and $C_d$ the drag coefficient. The usual target is $w = 5\unit{m/s}$, or $300\unit{m/min}$.

**Example: how much gas?** Let balloon, sonde, parachute and string together have a mass of $1.15\unit{kg}$, and take $C_d = 0.4$ as a round value. At sea level air has a density of $1.225$ and helium of $0.169\unit{kg/m^3}$, so each cubic metre lifts $1.056\unit{kg}$. Solving for the size that rises at $5\unit{m/s}$ gives a volume of $2.35\unit{m^3}$ and a diameter of $1.65\unit{m}$. It lifts $2.49\unit{kg}$: the load and $1.34\unit{kg}$ of free lift (times $g$, $13.1\unit{N}$).

**Why the speed changes so little.** As the balloon climbs it swells. If the gas stays at the temperature of the air, its volume varies as $1/\rho$, so $A \propto \rho^{-2/3}$. The buoyancy, $\rho$ times volume, stays constant, and $w \propto (\rho A)^{-1/2} \propto \rho^{-1/6}$. Where the air is ten times thinner the balloon rises only $1.5$ times faster, for constant $C_d$.

**Why it bursts.** Latex tolerates an expansion in volume of roughly 100 to 1, or $4.6$ to 1 in diameter. Our balloon would then be $7.7\unit{m}$ wide. By the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md), starting from $1013\unit{hPa}$ and $288\unit{K}$ and ending at about $230\unit{K}$, this happens at $1013\times(230/288)/100 = 8\unit{hPa}$, near $33\unit{km}$. At $5\unit{m/s}$ the climb takes $110$ minutes. Smaller or less elastic balloons burst lower. The remains and the sonde then fall, usually slowed by a small parachute.

![Left: height of a balloon rising at 5 m/s, launched one hour before the nominal observation time; circles show its diameter growing with height, to a common scale among themselves, with the pressure at each height. Right: sketch of the data collected in one day near one place: radiosondes twice a day up to the burst, a wind profiler all day in the lower atmosphere, aircraft along their routes and near airports](../../../figures/meteorology/observation-and-forecasting/radiosonde-ascent-and-daily-coverage.svg)

## From signals to a profile

**Height.** Each layer between two reported pressures has the thickness given by the [hypsometric equation](../atmosphere/hypsometric-equation.md),

$$
\Delta z = \frac{R_d\bar T_v}{g}\ln\frac{p_1}{p_2}, \qquad R_d = 287\unit{J/(kg\,K)},
$$

with $\bar T_v$ the mean virtual temperature of the layer. Adding layers from the ground up gives the height of every pressure level. For an illustrative sounding, neglecting moisture:

| Pressure (hPa) | Temperature (K) | Layer mean (K) | Thickness (m) | Height above 1000 hPa (m) |
|---|---|---|---|---|
| 1000 | 288 | | | 0 |
| 850 | 280 | 284.0 | 1350 | 1350 |
| 700 | 272 | 276.0 | 1568 | 2918 |
| 500 | 255 | 263.5 | 2594 | 5512 |

The $500\unit{hPa}$ surface lies near $5.5\unit{km}$, its usual height. An error of $1\unit{K}$ throughout would move it by $(R_d/g)\ln 2 = 20\unit{m}$. A sonde with GPS works the other way round: it knows the height, and pressure can be calculated.

**Wind.** The balloon has little inertia for its size, so it drifts almost exactly with the air. If it moves $240\unit{m}$ east and $180\unit{m}$ north in $10\unit{s}$, the wind blows at $\sqrt{240^2 + 180^2}/10 = 30\unit{m/s}$ towards the north-east. Meteorologists name winds by their origin: this one is south-westerly.

**Resolution.** Readings a few seconds apart give a value every $30\unit{m}$ or less, finer than satellites achieve. The result is plotted on a [thermodynamic diagram](../clouds-and-precipitation/thermodynamic-diagrams.md), from which stability, cloud layers and inversions are read.

## The network

About 1,300 sites launch routinely, most of them for the hours 00 and 12 UTC. Launches take place about an hour earlier, so that the nominal time falls in the middle of the ascent. Spread evenly over the Earth's $5.1\times10^8\unit{km^2}$, the sites would be some $630\unit{km}$ apart. In fact they crowd onto the northern continents. The oceans, Africa, South America and Antarctica are thinly covered, and the World Meteorological Organization reported that flights in Africa fell by almost half between 2015 and 2020.

## Aircraft and wind profilers

**Aircraft reports.** Many airliners send temperature and wind automatically through a system called AMDAR (Aircraft Meteorological Data Relay). At cruising level, about $10$ to $12\unit{km}$, they supply long lines of data along busy routes. Each take-off and landing also gives a vertical profile near an airport. Few aircraft measure humidity, and there are no data where nobody flies.

**Wind profilers** are radars pointing almost straight up. In clear air they receive a faint echo from turbulent irregularities of the refractive index, which drift with the wind. The Doppler shift gives the velocity along each beam, as in [weather radar](weather-radar.md). A beam tilted by $\theta$ from the vertical towards the east measures

$$
v_r = u\sin\theta + w\cos\theta ,
$$

where $u$ is the eastward wind and $w$ here the vertical air velocity. A vertical beam supplies $w$, and a third beam, tilted north, the other component. With $\theta = 15^\circ$, $v_r = 5.5\unit{m/s}$ and $w = 0.2\unit{m/s}$, $u = (5.5 - 0.2\cos15^\circ)/\sin15^\circ = 20.5\unit{m/s}$. The profiler works day and night above one place and catches a passing front or a low-level jet between two balloons, but it does not by itself measure humidity, and temperature only with an added sound source.

**Putting it together.** No system covers everything. Satellites see the whole globe with coarse vertical detail; balloons give sharp profiles at few places and help to check satellite retrievals. [Data assimilation](data-assimilation.md) combines them all with a model forecast.

## How it began

In the late nineteenth century recording instruments were lifted by kites, then by free balloons, and had to be found after landing. With hundreds of such flights from Trappes, near Paris, Léon Teisserenc de Bort found that the temperature stops falling at a certain height; he announced the discovery of the stratosphere in 1902. Robert Bureau, who coined the word "radiosonde", flew his first instrument on 7 January 1929. Pavel Molchanov, working independently, followed on 30 January 1930.

## Common mistakes and limits

- **"A sounding is a snapshot straight up."** It takes an hour or two, and the sonde drifts. With a mean wind of $30\unit{m/s}$, a flight of 90 minutes ends $160\unit{km}$ away.
- **Trusting every sensor equally.** Sunlight warms the temperature sensor, especially in thin air, so shields and corrections are used. Humidity sensors respond slowly in the cold.
- **"Satellites have made balloons useless."** Balloons remain a reference for calibration and for fine vertical detail.
- **Forgetting the cost.** The sonde is usually lost, and latex remains reach the sea. The United States alone releases about 76,600 balloons a year, or 210 a day.

## Connections

Soundings are the raw material of [stability analysis](../clouds-and-precipitation/atmospheric-stability-and-convection.md) and of the upper-level charts in [weather maps](weather-maps-and-analysis.md). They supply part of the initial state for [numerical weather prediction](numerical-weather-prediction.md).
