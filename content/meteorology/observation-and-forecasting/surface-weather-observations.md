---
id: meteorology/observation-and-forecasting/surface-weather-observations
title: "Surface weather observations"
summary: "Automatic weather stations, the synoptic observing network, standard times and the station model."
prerequisites: [meteorology/atmosphere/air-temperature-and-its-measurement, meteorology/atmosphere/atmospheric-pressure-and-its-measurement]
tags: [meteorology, observations, weather-station, metar, station-model]
aliases: ["osservazioni meteorologiche al suolo", "stazione meteorologica automatica", "modello di stazione"]
references:
  - title: "Surface weather observation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Surface_weather_observation
    license: CC-BY-SA-4.0
    note: "Checked: elements reported, 10 m wind height, 2 and 10 minute averages, reduction to sea level with an isothermal layer, 30-year climate period."
  - title: "Weather station"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Weather_station
    license: CC-BY-SA-4.0
    note: "Checked: instruments, screen, synoptic hours, moored and drifting buoys and the figure of 1250 drifting buoys."
  - title: "Automated airport weather station"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Automated_airport_weather_station
    license: CC-BY-SA-4.0
    note: "Checked: sensor principles, ceilometer averaging over 30 minutes, tipping bucket of 0.01 inch and 18.5 g under a 1 foot collector."
  - title: "METAR"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/METAR
    license: CC-BY-SA-4.0
    note: "Checked: the Burgas report of 4 February 2005 and its decoding, okta classes, introduction in 1968."
  - title: "Rain gauge"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Rain_gauge
    license: CC-BY-SA-4.0
    note: "Checked: errors of tipping-bucket gauges and advantages of weighing gauges."
  - title: "Station model"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Station_model
    license: CC-BY-SA-4.0
    note: "Checked: position of each element, barb values, pressure code, three-hour tendency and its daily cycle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

One thermometer tells you the weather in one garden. A thousand thermometers, read in the same way at the same moment, tell you where the cold air is and which way it is moving. That is the whole idea of the surface observing network. Its value lies less in any single instrument than in two agreements: everyone measures under the same conditions, and everyone measures at the same time. Without the first, a difference between two stations might only be a difference between two fences. Without the second, it might only be the difference between morning and noon.

## What a station measures

A **weather station** measures [air temperature](../atmosphere/air-temperature-and-its-measurement.md), humidity, [pressure](../atmosphere/atmospheric-pressure-and-its-measurement.md), wind and precipitation. Many also report visibility, cloud and present weather. An **automatic weather station** does this with electrical sensors, a logger and a data link.

| Element | Typical automatic sensor | Condition that makes it comparable |
|---|---|---|
| Temperature | platinum resistance thermometer | shaded from the Sun, ventilated |
| Humidity | capacitive element, or a mirror cooled to the dew point | same shelter as the thermometer |
| Pressure | two or three independent transducers | reduced to sea level |
| Wind | cups and vane, or ultrasonic pulses | $10\unit{m}$ above open ground |
| Precipitation | tipping bucket or weighing gauge | away from trees and buildings |
| Cloud base | laser ceilometer, from the echo delay | vertical beam only |
| Visibility | light scattered or lost along a short path | converted to a distance |

The conditions matter as much as the sensors. Wind is the clearest case, because friction slows the air near the ground. With the logarithmic profile of the [boundary layer](../atmosphere/atmospheric-boundary-layer.md) over short grass (roughness length about $0.03\unit{m}$), the ratio of the wind at $2\unit{m}$ to that at $10\unit{m}$ is $\ln(2/0.03)/\ln(10/0.03) = 0.72$. An anemometer on a garden post therefore reads more than a quarter too low, even if it is perfect.

Averaging must be agreed too. The mean wind is taken over $10$ minutes in most countries and over $2$ minutes in the United States, so the same gusty wind can be reported with slightly different speeds.

**Reduction to sea level.** Pressure falls by about $1\unit{hPa}$ for every $8\unit{m}$ of height near the ground. A map of raw station pressures would mostly be a map of the hills. Each value is therefore converted to what a barometer would read at sea level. If the missing layer is given the station temperature $T$, the [hypsometric equation](../atmosphere/hypsometric-equation.md) gives

$$
p_0 = p\,\exp\!\left(\frac{gz}{R_dT}\right),
$$

with $z$ the station height, $g = 9.81\unit{m/s^2}$ and $R_d = 287\unit{J/(kg\,K)}$. For $p = 985.0\unit{hPa}$, $z = 200\unit{m}$ and $T = 283\unit{K}$, $p_0 = 1009.1\unit{hPa}$. A temperature error of $1\unit{K}$ changes the result by less than $0.1\unit{hPa}$. For a mountain station the imaginary layer is thick, and the reduced value becomes unreliable.

## When: the synoptic hours

*Synoptic* means "seen together". Synoptic stations observe at the main hours $00$, $06$, $12$ and $18$, and at the intermediate hours $03$, $09$, $15$ and $21$, all in **Coordinated Universal Time (UTC)**, whatever the local clock says. The reports are coded, sent through national centres to the rest of the world, plotted on [weather maps](weather-maps-and-analysis.md) and fed into forecast models by [data assimilation](data-assimilation.md).

Airports report more often, usually every hour or half hour, in a code called **METAR**, introduced internationally in 1968. If conditions change sharply, a special report (SPECI) is sent at once. Here is the main part of a real report from Burgas, Bulgaria:

`METAR LBBG 041600Z 12012MPS 1400 +SN BKN022 OVC050 M04/M07 Q1020`

- `LBBG` is the airport, and `041600Z` is the 4th day of the month at 16:00 UTC.
- `12012MPS` is a wind from $120^\circ$, roughly east-southeast, at $12\unit{m/s}$.
- `1400` is a visibility of $1400\unit{m}$, and `+SN` is heavy snow.
- `BKN022 OVC050` is broken cloud ($5$ to $7$ eighths of the sky) at $2200$ feet and a full cover at $5000$ feet above the ground.
- `M04/M07` is a temperature of $-4\unit{^\circ C}$ and a dew point of $-7\unit{^\circ C}$; `M` stands for minus.
- `Q1020` is a sea-level pressure setting of $1020\unit{hPa}$ for altimeters.

**Where the gaps are.** Land stations are dense in rich, populated regions. At sea the network relies on ships, moored buoys and drifting buoys. The source used here counts about $1250$ drifting buoys, a number that changes from year to year. Spread evenly over $3.61\times10^8\unit{km^2}$ of ocean, each would watch $2.9\times10^5\unit{km^2}$, which is a mean spacing of about $540\unit{km}$. By the [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) a regular grid cannot resolve waves shorter than twice its spacing. Such a network sees a large depression, but it can miss a [polar front wave](../weather-systems/extratropical-cyclones.md) in its first hours. [Weather satellites](weather-satellites.md) fill much of this gap.

## The station model

To put a dozen numbers on a map in the space of a thumbnail, each report is drawn in a fixed pattern, the **station model**. The position of a number tells you what it is, so no labels are needed.

![Left: an invented report drawn as a station model, with its meaning in small print. Right: how wind barbs add up. The staff points to where the wind comes from, here the south, and the barbs lie on its low-pressure side, as in the northern hemisphere](../../../figures/meteorology/observation-and-forecasting/station-model-plot.svg)

- **Centre.** The circle is filled in proportion to the cloud cover, measured in **oktas**, or eighths of the sky.
- **Left.** Temperature above, dew point below, and the symbol for present weather between them.
- **Wind.** The staff points to the direction *from* which the wind blows. A half barb is $5$ knots, a full barb $10$ knots and a triangle $50$ knots. One knot is $0.514\unit{m/s}$, so the $25$ knots in the figure are $12.9\unit{m/s}$.
- **Upper right.** Sea-level pressure in tenths of a hectopascal, with the leading $9$ or $10$ left out. Read `043` as $1004.3\unit{hPa}$ and `997` as $999.7\unit{hPa}$: choose the value nearer to $1000$, and check it against the neighbours.
- **Right.** The change of pressure over the last three hours, also in tenths, with a line showing its shape.

The invented station in the figure is overcast, with light rain, moist air (relative humidity about $82\%$), a strong southerly wind and a pressure falling by $2.4\unit{hPa}$ in three hours. In the northern hemisphere this fits a place ahead of an approaching low. One report suggests it; the map around it decides.

## Worked example: how fine is a rain gauge?

In a tipping-bucket gauge, a funnel feeds one of two small buckets on a pivot. When it is full it tips, empties and sends one electrical pulse. A common type tips every $0.254\unit{mm}$ of rain (a hundredth of an inch) and has a collector $0.305\unit{m}$ across.

The collecting area is $\pi(0.1524\unit{m})^2 = 0.0730\unit{m^2}$. One millimetre of rain is one litre, or one kilogram, on each square metre. So one tip holds $0.0730\times0.254 = 0.0185\unit{kg}$, or $18.5\unit{g}$, which is the maker's figure.

At a steady $10\unit{mm/h}$ the time between tips is $0.254/10$ of an hour, or $91\unit{s}$. If you count the tips in each minute, you get either $0$ or $1$, that is $0$ or $15.2\unit{mm/h}$, and never the true rate. Over an hour you count $39$ or $40$ tips, and the resolution error is below $3\%$. The gauge is good for totals and poor for short bursts.

Other errors are systematic. Some water stays on the funnel, some is lost while the bucket tips in heavy rain, and snow may be blown past the opening. All three make the reading too low. Weighing gauges avoid the tipping loss and handle snow better, but they cost more. More on this is on the page about [measuring precipitation](../../hydrology/water-cycle/precipitation-measurement.md).

## Common mistakes and limits

- **Reading the wind the wrong way.** A "south wind" comes from the south, and the staff points south, not in the direction of travel.
- **Comparing local times.** Reports are in UTC. Noon in Japan and noon in Italy are not the same observation.
- **Mistaking the daily tide for weather.** Pressure has two natural maxima, near 10 and 22 local time, and two minima, near 4 and 16. A small fall in early afternoon can be only that.
- **Trusting automatic cloud reports too far.** A ceilometer sees only the cloud that passes overhead. Its cloud amount is a time average, typically over $30$ minutes, standing in for an average over the sky.
- **Taking one point for an area.** A shower may drench a gauge and miss the next village. [Weather radar](weather-radar.md) shows the pattern, and the gauge gives the amount.
- **Reading climate from a changing station.** Moving a screen or replacing a sensor can create a step that looks like a change of climate. Climate averages are usually taken over $30$ years, with notes on every change.

## Connections

Surface reports are the oldest layer of the observing system. [Radiosondes](radiosondes-and-upper-air-observations.md) add the third dimension, radar and satellites fill in the areas between stations, and [numerical weather prediction](numerical-weather-prediction.md) turns the whole set into a forecast. The first use, though, is still the simplest: plot the reports and draw the [map](weather-maps-and-analysis.md).
