---
id: meteorology/atmosphere/hypsometric-equation
title: "Hypsometric equation and geopotential height"
summary: "The thickness of a layer between two pressure levels, geopotential height and why upper-air charts use constant-pressure surfaces."
prerequisites: [meteorology/atmosphere/atmospheric-pressure-and-its-measurement, thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [hypsometric-equation, geopotential, thickness, upper-air-charts]
aliases: ["equazione ipsometrica", "altezza di geopotenziale", "spessore di uno strato atmosferico"]
references:
  - title: "Hypsometric equation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hypsometric_equation
    license: CC-BY-SA-4.0
    note: "Checked: the equation, its derivation, stepwise use with radiosondes, and the correction for the Eötvös effect."
  - title: "Geopotential height"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geopotential_height
    license: CC-BY-SA-4.0
    note: "Checked: definition with 9.80665 m/s2, dependence on latitude and height, the 500 hPa example of 5600 m, and use for the geostrophic wind."
  - title: "Virtual temperature"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Virtual_temperature
    license: CC-BY-SA-4.0
    note: "Checked: definition, the factor 0.608 and the reason moist air is less dense."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How far up must a balloon rise before the pressure falls from $1000$ to $500\unit{hPa}$? There is no single answer: over the Arctic in winter it is about five kilometres, over the tropics almost six. Warm air is less dense, so a given mass of it takes up more height. The **hypsometric equation** turns this into a rule: the thickness of the layer between two pressures is proportional to its mean temperature.

The picture to keep in mind is a stack of cushions, each holding the same mass of air per square metre, since equal pressure steps mean equal masses. Heating a cushion makes it thicker and lifts all those above it. The pressure surfaces therefore bulge upwards over warm air and sag over cold air, and the slope of those surfaces drives the wind aloft.

## Geopotential height

Lifting a kilogram of air by $\dd z$ takes the work $g\,\dd z$. The **geopotential** is the work done from mean sea level,

$$
\Phi(z) = \int_0^z g\,\dd z' ,
$$

in $\mathrm{J/kg}$. The **geopotential height** is this energy expressed as a length,

$$
Z = \frac{\Phi}{g_0},\qquad g_0 = 9.80665\unit{m/s^2}.
$$

So $g_0\,\dd Z = g\,\dd z$. Gravity weakens slowly with height, and is weaker at the equator than at the poles by about $0.5\,\%$ (see [gravimetry](../../geophysics/solid-earth/gravimetry.md)). Those variations are absorbed in $Z$, and the constant $g_0$ takes the place of $g$ in the equations.

How different is $Z$ from the true height $z$? If only the decrease with height is counted, $Z = rz/(r + z)$ with $r = 6357\unit{km}$, as in the [standard atmosphere](../../aerospace-engineering/aerodynamics/standard-atmosphere.md). Then $Z$ falls short of $z$ by $5\unit{m}$ at $5.5\unit{km}$, $16\unit{m}$ at $10\unit{km}$ and $141\unit{m}$ at $30\unit{km}$. In the troposphere it is safe to picture $Z$ as an ordinary height. The advantage is that moving along a surface of constant $Z$ costs no work against gravity, while moving along a surface of constant $z$ in general does.

## Deriving the equation

Three ingredients are needed.

1. **Hydrostatic balance.** The [pressure](atmospheric-pressure-and-its-measurement.md) falls by the weight of the air passed: $\dd p = -\rho g\,\dd z = -\rho g_0\,\dd Z$.
2. **The [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md)** for air, $p = \rho R_dT_v$, with $R_d = 287\unit{J/(kg\,K)}$ the constant of dry air.
3. **The virtual temperature** $T_v$. Water molecules are lighter than the average molecule of dry air, so moist air is less dense than dry air at the same $T$ and $p$. Instead of changing the gas constant we raise the temperature:

$$
T_v \approx T(1 + 0.608\,w),
$$

where $w$ is the mixing ratio, in kilograms of vapour per kilogram of dry air. It is introduced with the other [humidity variables](atmospheric-humidity-variables.md).

Dividing the first by the second, $\dd p/p = -g_0\,\dd Z/(R_dT_v)$, or

$$
\dd Z = -\frac{R_d}{g_0}\,T_v\,\dd(\ln p) .
$$

Integrate from the lower surface $p_1$ to the upper one $p_2 < p_1$, and define the layer mean $\bar T_v$ as the average of $T_v$ over $\ln p$:

$$
Z_2 - Z_1 = \frac{R_d\bar T_v}{g_0}\ln\frac{p_1}{p_2} .
$$

This is the **hypsometric equation**, and $Z_2 - Z_1$ is the **thickness**. No assumption about the shape of the temperature profile was made: it enters through its mean alone.

**Checks.** $R_dT/g_0$ has units $\mathrm{(J/kg)/(m/s^2) = m}$; it is the scale height, $7.3\unit{km}$ at $250\unit{K}$. If $p_2 = p_1$ the thickness is zero. For constant $T_v$, solving for $p_2$ returns the exponential law $p_2 = p_1e^{-g_0(Z_2 - Z_1)/(R_dT_v)}$.

## Worked example: the height of the 500 hPa surface

A sounding starts at sea level, where the pressure is $1000\unit{hPa}$. We add one layer at a time, as a [radiosonde](../observation-and-forecasting/radiosondes-and-upper-air-observations.md) system does with many thinner layers.

| Layer | $\bar T_v$ | thickness | height of the top |
|---|---|---|---|
| $1000$ to $850\unit{hPa}$ | $285\unit{K}$ | $1356\unit{m}$ | $1356\unit{m}$ |
| $850$ to $700\unit{hPa}$ | $276\unit{K}$ | $1568\unit{m}$ | $2924\unit{m}$ |
| $700$ to $500\unit{hPa}$ | $261\unit{K}$ | $2570\unit{m}$ | $5494\unit{m}$ |

For the first row, $(287/9.80665)\times285\times\ln(1000/850) = 1356\unit{m}$. The whole layer has $\bar T_v = 270.8\unit{K}$, below the plain average of the three values, $274\unit{K}$, because the cold upper layer is the thickest in $\ln p$ and counts most.

For the layer from $1000$ to $500\unit{hPa}$ the equation becomes $Z_{500} - Z_{1000} = 20.3\unit{m/K}\times\bar T_v$. **Each kelvin adds about twenty metres.** A thickness of $5400\unit{m}$ means a mean virtual temperature of $266\unit{K}$, and $5700\unit{m}$ means $281\unit{K}$. A map of thickness is a map of the mean temperature of the lower half of the atmosphere's mass.

**Moisture.** Air at $25\unit{^\circ C}$ with $w = 0.015$ has $T_v$ higher than $T$ by $2.7\unit{K}$. In the layer from $1000$ to $850\unit{hPa}$ this adds $13\unit{m}$. It matters in the humid tropics and is negligible in cold air.

**Errors.** A thermometer that reads $0.5\unit{K}$ too high all the way raises the computed $500\unit{hPa}$ height by $10\unit{m}$. As shown next, that is not a small matter.

![Left: pressure surfaces above a strip of ground with the same surface pressure everywhere, with heights to scale, over a column with a mean virtual temperature of 250 K and one of 275 K. The slope of the surfaces grows with height. Right: thickness against mean virtual temperature for two layers, from the hypsometric equation](../../../figures/meteorology/atmosphere/warm-and-cold-columns.svg)

## Why upper-air charts use pressure surfaces

A surface weather map shows pressure at one height, sea level. An upper-air chart does the reverse. It fixes a pressure, for instance $500\unit{hPa}$, and draws contours of the height $Z$ of that surface. High values of $Z$ mark ridges and low values mark troughs. The two views carry the same information, because where the pressure surface stands high the pressure at a fixed height is high too. There are good reasons for the second choice.

- **The density disappears.** At fixed height the [geostrophic wind](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md) is $\frac{1}{\rho f}|\nabla p|$, and $\rho$ changes with level. On a pressure surface its speed is

$$
V_g = \frac{g_0}{f}\,|\nabla_pZ| ,
$$

with $f$ the Coriolis parameter. The same spacing of contours means the same wind at every level, at a given latitude.

- **Balloons measure pressure or height, and temperature.** The hypsometric equation gives $Z$ on standard surfaces directly.
- **Differences of two charts mean temperature.** Subtracting the $1000\unit{hPa}$ heights from the $500\unit{hPa}$ heights gives the thickness.

**Example.** At latitude $45^\circ$, $f = 1.03\times10^{-4}\unit{s^{-1}}$. If $Z_{500}$ falls by $120\unit{m}$ over $500\unit{km}$ towards the pole, $V_g = 9.81\times\dfrac{120/(5\times10^5)}{1.03\times10^{-4}} = 23\unit{m/s}$. The surface is almost flat, one metre in about $4200$, and still drives a strong wind. A $10\unit{m}$ error between two stations that far apart corresponds to $1.9\unit{m/s}$, so sensors must be accurate to a fraction of a kelvin.

The figure also shows why the winds change with height. With the same pressure at the ground, the slope between a cold and a warm column increases upwards, and so does the wind. That is the [thermal wind](../winds/thermal-wind.md).

## Common mistakes and limits

- **Reading the contours as terrain or as pressure.** The labels on a $500\unit{hPa}$ chart are heights; the pressure is $500\unit{hPa}$ everywhere on it.
- **"A high 500 hPa surface means high surface pressure."** Not necessarily. $Z_{500}$ is the sum of the $1000\unit{hPa}$ height and the thickness, and over a hot desert a thick warm layer can stand on low surface pressure.
- **Celsius in the formula.** $\bar T_v$ is absolute.
- **Forgetting that heights can be negative.** If sea-level pressure is $990\unit{hPa}$, the $1000\unit{hPa}$ surface lies below sea level, at about $-85\unit{m}$ for $288\unit{K}$. It is a computed value: there is no air there.
- **Expecting it to hold inside strong storms.** The derivation needs hydrostatic balance, which fails in vigorous updraughts. For large-scale flow the corrections are small. Eastward wind lightens the air slightly through the Earth's rotation: $30\unit{m/s}$ at the equator changes the thickness by $0.05\,\%$, or $2.5\unit{m}$ in $5500\unit{m}$.

## Connections

The equation is also used to [reduce station pressure to sea level](atmospheric-pressure-and-its-measurement.md), where the layer is an imaginary column inside the mountain. The heights it gives are plotted on [weather maps](../observation-and-forecasting/weather-maps-and-analysis.md) and are the basic variable of forecast models that use pressure as the vertical coordinate. It explains why the [tropopause](vertical-structure-of-the-atmosphere.md) stands higher over a warm troposphere.
