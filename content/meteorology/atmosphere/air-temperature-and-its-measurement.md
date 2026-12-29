---
id: meteorology/atmosphere/air-temperature-and-its-measurement
title: Air temperature and its measurement
summary: What meteorologists mean by air temperature, the thermometers they use, why sensors sit in ventilated radiation screens, how daily maximum and minimum are recorded, and the errors caused by sunshine, weak wind, slow response and poor siting.
prerequisites: [thermodynamics/temperature-and-heat/thermometry]
tags: [meteorology, instruments, temperature, observations]
aliases: [temperatura dell'aria, capannina meteorologica]
references:
  - title: "Physics, section 11.1: Temperature and Thermal Energy"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54287/index.cnxml
    license: CC-BY-4.0
    note: Checked that temperature is defined operationally by a thermometer and how a liquid-in-glass thermometer works by thermal expansion.
  - title: "Physics, section 11.2: Heat, Specific Heat, and Heat Transfer"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54290/index.cnxml
    license: CC-BY-4.0
    note: Checked the three heat transfer routes (conduction, convection, radiation) and their simultaneous action, used in the sensor energy balance.
  - title: "Stevenson screen"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stevenson_screen
    license: CC-BY-SA-4.0
    note: "Checked: purpose, white paint, louvres, 1864 design and 1884 double roof and floor, thermometer height of 1.25 to 2 m, distance from obstacles."
  - title: "Atmospheric temperature"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atmospheric_temperature
    license: CC-BY-SA-4.0
    note: "Checked: ventilated white shelter, height of 1.25 to 2 m, and the error of up to 1 °C of the mean of maximum and minimum."
  - title: "Mercury-in-glass thermometer"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mercury-in-glass_thermometer
    license: CC-BY-SA-4.0
    note: "Checked: the constriction that breaks the mercury column in a maximum thermometer and the reset by swinging."
  - title: "Alcohol thermometer"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Alcohol_thermometer
    license: CC-BY-SA-4.0
    note: "Checked: alcohol is preferred to mercury for meteorological minimum temperatures."
  - title: "Automated airport weather station"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Automated_airport_weather_station
    license: CC-BY-SA-4.0
    note: "Checked: automatic airport stations measure air temperature with a platinum wire resistance sensor."
  - title: "Diurnal temperature variation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Diurnal_temperature_variation
    license: CC-BY-SA-4.0
    note: "Checked: minimum near dawn, maximum in the afternoon, strong temperature change close to heated ground."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A thermometer only ever reports its own temperature. To make it report the temperature of the air, the sensor must exchange heat with the air much more effectively than with anything else: the sun, the sky, the ground, the box it sits in. Meteorological practice is mostly about arranging that. Air is a poor conductor with a small heat capacity per volume, so a sunlit sensor is easily driven several degrees above the air around it, and an exposed sensor on a clear night radiates to the cold sky and reads too low. The standard answer is to shade the sensor, ventilate it, place it away from obstacles at a fixed height over a natural surface, and record readings in a way that can be compared between stations and over decades.

## What is being measured

*Air temperature* in a weather report is the temperature of the free air near the ground, measured in the shade at a standard height, 1.25 to 2 m by international agreement, above level ground, usually short grass. It is not the temperature of the ground, which on a sunny afternoon can be far hotter, nor of the air a few centimetres above it. The definition matters because temperature changes steeply near the surface: by day the air is warmest in contact with the ground, and on calm clear nights the coldest air collects near it. Readings at different heights or over different surfaces are therefore not comparable, and much of the practice described below exists to remove these differences.

As in any [thermometry](../../thermodynamics/temperature-and-heat/thermometry.md), the instrument relies on a property that changes with temperature. Liquid-in-glass thermometers use the expansion of mercury or alcohol in a fine capillary. Electrical resistance thermometers, usually platinum, measure the rise in resistance with temperature and are the standard sensors of automatic stations. Thermistors, semiconductors whose resistance falls steeply with temperature, can be made small and fast and have been used on radiosondes. Thermocouples generate a voltage that depends on the temperature difference between two junctions. All can be calibrated to a small fraction of a degree in the laboratory; in the field the dominant errors come not from the sensor but from its exposure.

## The sensor's energy balance

Why does a thermometer in sunshine read high? Consider a sensor in steady state. It gains energy by absorbing radiation and loses it by convection to the air. For a long thin cylinder of diameter $d$ at right angles to direct sunlight of irradiance $S$, the power absorbed per unit length is $aSd$, where $a$ is the absorptivity of its surface and $d$ is its cross-section per unit length. Convection removes $h\,\pi d\,(T_s - T_a)$ per unit length, where $h$ is the heat transfer coefficient, $\pi d$ the surface per unit length, $T_s$ the sensor temperature and $T_a$ the air temperature. Setting gain equal to loss:

$$
\Delta T = T_s - T_a = \frac{a\, S}{\pi\, h}.
$$

Three remedies follow directly. Lower $S$ by shading the sensor. Lower $a$ by making it, or its shield, white or polished. Raise $h$ by moving air past it, since the heat transfer coefficient grows with wind speed. The formula also shows why weak winds are the worst case: on a still, sunny day $h$ is small and the error is largest. At night the same balance with a net *loss* of infrared radiation to a clear sky gives a negative error.

The diameter has cancelled here, but in reality $h$ itself grows as $d$ shrinks, because the thermal boundary layer around a thin wire is thinner. Fine wires therefore suffer smaller radiation errors, one reason why radiosonde sensors are made tiny.

![Left, a louvred radiation screen in cross-section: white louvres reflect sunlight and hide the thermometer from the hot ground and the cold sky while letting air flow through. Right, the energy balance of a bare sensor in sunshine, where absorbed sunlight is balanced by convection to the air, giving a temperature excess proportional to absorptivity and irradiance and inversely proportional to the heat transfer coefficient.](../../../figures/meteorology/atmosphere/radiation-screen.svg)

## Screens, ventilation and siting

A radiation screen is a white box with louvred sides, double roof and a floor that keep direct and reflected sunlight, sky radiation and infrared from the ground off the sensor while letting air pass. The classic wooden design is the Stevenson screen, described by the Scottish engineer Thomas Stevenson in 1864; the double roof and the slatted floor were added in 1884. Modern automatic stations often use stacks of white plastic plates. Some screens add a fan, an *aspirated* screen, to keep $h$ high in calm weather. A screen still has errors of its own: in strong sun with little wind the box itself warms, and it warms the air inside. When the outside temperature changes quickly, the air inside also follows with a delay.

Siting rules aim to make the air sampled representative. The screen stands over short grass or natural ground rather than concrete or asphalt, well away from walls, trees and buildings that radiate heat, shade the site or block the wind, and away from slopes or hollows where cold air drains. One national rule, from Canada, asks for a distance of at least twice the height of any obstacle: 20 m from a tree 10 m high. A thermometer on a sunny wall, over a car park or under a roof overhang is measuring a microclimate, not the air temperature of the area. Gradual change around a site matters too: a station that was rural a century ago and is now surrounded by buildings may show warming that partly reflects the town, not the climate.

## Maximum, minimum and the daily mean

Climate records rest on the highest and lowest temperature of each day. Liquid-in-glass maximum thermometers have a constriction in the capillary that lets mercury expand past it but not return, so the column stays at the highest value until it is reset by swinging the thermometer sharply; minimum thermometers use alcohol with a small glass index that is dragged down by the meniscus as the liquid contracts and left behind when it expands. Automatic stations simply record the extreme of frequent readings. The daily mean is often estimated as $(T_\text{max} + T_\text{min})/2$, which differs from the average of hourly readings when the daily curve is not symmetric, by up to about $1\unit{^\circ C}$ in either direction. Because the minimum usually occurs near dawn and the maximum in the afternoon, the time of day at which readings are taken and thermometers reset also affects the record and must stay consistent.

## Worked example: how large is the sunshine error?

Take an unshielded rod-shaped sensor with absorptivity $a = 0.3$ in direct sunshine of $S = 800\unit{W/m^2}$; these values are illustrative. In a light breeze, take a heat transfer coefficient $h = 20\unit{W/(m^2\,K)}$, in the range quoted for moving air on the [convection](../../thermodynamics/temperature-and-heat/convection.md) page, and in a stronger wind $h = 60\unit{W/(m^2\,K)}$.

```python
import math
a, S = 0.3, 800.0
for h in (20.0, 60.0):
    print(f"h = {h:.0f} W/(m2 K): error = {a*S/(math.pi*h):.1f} K")
rho_c, d = 2.0e6, 0.005     # J/(m3 K) and m, a small liquid-filled bulb (illustrative)
print(f"time constant at h = 20: {rho_c*d/(6*20):.0f} s")
```

```output
h = 20 W/(m2 K): error = 3.8 K
h = 60 W/(m2 K): error = 1.3 K
time constant at h = 20: 83 s
```

The bare sensor reads almost four degrees too warm in a light breeze, a large error compared with the fraction of a degree to which the sensor itself can be calibrated. Tripling the wind-driven heat transfer cuts it to about a degree, and shading removes most of the remainder. The last line uses the lumped time constant of a small sphere, $\tau = \rho c\, d/(6h)$, obtained by dividing its heat capacity $\rho c\,\pi d^3/6$ by its convective conductance $h\,\pi d^2$: a bulb of this size needs over a minute to follow a change in air temperature, so it smooths out rapid gusts of warm and cool air. The formula assumes that the bulb has nearly the same temperature throughout, which is reasonable for a small bulb in air. Faster electrical sensors follow the gusts, so their readings are averaged over a period of the order of a minute.

## Checks and limits

The error formula behaves correctly in its limits. With no radiation, $S = 0$, the sensor reads the air temperature exactly. As $h \to \infty$ the sensor is locked to the air. A perfectly reflecting sensor, $a = 0$, is immune to sunlight. Dimensionally $aS/(\pi h)$ is $(\mathrm{W/m^2})/(\mathrm{W\,m^{-2}\,K^{-1}}) = \mathrm{K}$. The model ignores scattered and reflected sunlight, conduction along the sensor's mounting and the infrared exchange with surroundings; the last two matter most for a sensor attached to a hot wall.

## Common misconceptions

"Temperature in the sun" is not a meaningful air temperature: it depends on the colour and shape of the thermometer, which the formula above makes explicit. A screen is not a cooler: by day it removes most of a warm bias, and on clear nights most of a cold one. The coldest time of day is not midnight but usually around sunrise, after a whole night of radiative cooling. And a record high at a single station is a statement about the air there, measured to a standard, not about the hottest surface in the region.

## Connections

The air temperature recorded in the screen is the outcome of the [surface energy balance](surface-energy-balance.md), whose sensible heat flux warms the lowest air by day; it is also the starting point for the [humidity variables](atmospheric-humidity-variables.md), since saturation depends on temperature. The way temperature changes with height above the screen leads to [the atmospheric boundary layer](atmospheric-boundary-layer.md) and the [vertical structure of the atmosphere](vertical-structure-of-the-atmosphere.md). How stations report it is described in [surface weather observations](../observation-and-forecasting/surface-weather-observations.md).
