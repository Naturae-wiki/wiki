---
id: aerospace-engineering/aerodynamics/standard-atmosphere
title: Standard atmosphere
summary: The model of pressure, density and temperature against altitude that aircraft performance refers to.
prerequisites: [fluid-dynamics/fluid-statics/hydrostatic-pressure, thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [atmosphere, altitude, aerodynamics, aircraft-performance]
aliases: [atmosfera standard, aria tipo internazionale, atmosfera tipo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: International Standard Atmosphere
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/International_Standard_Atmosphere
    license: CC-BY-SA-4.0
    note: "Checked: sea-level values, gas constant, lapse rates, base temperatures and pressures at 11 km and 20 km, and the rule for non-standard days."
---

An aircraft tested on a cold morning takes off in a shorter distance than the same aircraft on a hot afternoon, because the cold air is denser. To compare the two tests, both must be reduced to the same air. The **standard atmosphere** is that common reference: an agreed table of temperature, pressure and density against altitude. It is not a forecast, and the real air on a given day almost always differs from it. The picture to keep in mind is a still column of dry air whose temperature profile is chosen by agreement. Once the temperature is fixed, physics leaves no more freedom: the weight of the air above sets the pressure, and the gas law sets the density.

## What is fixed by definition

This page uses the International Standard Atmosphere (ISA) up to $20\unit{km}$. Its assumptions are:

- the air is a dry ideal gas of constant composition, with specific gas constant $R = 287.053\unit{J/(kg\,K)}$;
- the air is at rest, so pressure obeys the hydrostatic law;
- at sea level $T_0 = 288.15\unit{K}$ ($15\,^\circ\mathrm{C}$) and $p_0 = 101\,325\unit{Pa}$;
- from sea level to $11\unit{km}$ (the troposphere) the temperature falls linearly, by $L = 6.5\unit{K/km} = 0.0065\unit{K/m}$, the **lapse rate**;
- from $11$ to $20\unit{km}$ (the lower stratosphere) the temperature is constant, $T_{11} = 216.65\unit{K}$.

More layers with their own lapse rates continue the model upwards. The boundary at $11\unit{km}$ is the **tropopause**.

The altitude $h$ in the model is the **geopotential altitude**. Gravity weakens slowly with height, and $h$ absorbs this change: it is defined by $g_0\,\dd h = g(z)\,\dd z$, where $z$ is the geometric height and $g_0 = 9.80665\unit{m/s^2}$ is constant. With $g = g_0\,r^2/(r+z)^2$ and an Earth radius $r = 6357\unit{km}$, integration gives $h = rz/(r+z)$. At $h = 11\,000\unit{m}$ the geometric height is $11\,019\unit{m}$, so the difference is small for aircraft.

## Deriving the pressure

Two laws are needed. A thin slab of air at rest is held up by the pressure difference across it, which is the [hydrostatic law](../../fluid-dynamics/fluid-statics/hydrostatic-pressure.md), and its density follows from the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md):

$$
\frac{\dd p}{\dd h} = -\rho g_0 , \qquad \rho = \frac{p}{RT} .
$$

Here $p$ is the pressure in $\mathrm{Pa}$, $\rho$ the density in $\mathrm{kg/m^3}$ and $T$ the absolute temperature in $\mathrm{K}$. Substitute the second into the first and separate the variables:

$$
\frac{\dd p}{p} = -\frac{g_0}{R}\,\frac{\dd h}{T(h)} .
$$

**Troposphere.** Here $T = T_0 - Lh$, so $\dd T = -L\,\dd h$, that is $\dd h = -\dd T/L$. The equation becomes

$$
\frac{\dd p}{p} = \frac{g_0}{RL}\,\frac{\dd T}{T} .
$$

Integrate from sea level, where $p = p_0$ and $T = T_0$. Both sides give logarithms, and taking the exponential

$$
\frac{p}{p_0} = \left(\frac{T}{T_0}\right)^{n}, \qquad n = \frac{g_0}{RL} = 5.256 .
$$

The density follows from $\rho/\rho_0 = (p/p_0)(T_0/T)$:

$$
\frac{\rho}{\rho_0} = \left(\frac{T}{T_0}\right)^{n-1}, \qquad \rho_0 = \frac{p_0}{RT_0} = 1.225\unit{kg/m^3} .
$$

**Lower stratosphere.** Now $T = T_{11}$ is constant, and integrating from $h_{11} = 11\,000\unit{m}$ gives

$$
p = p_{11}\,\exp\!\left[-\frac{g_0\,(h - h_{11})}{R\,T_{11}}\right] .
$$

The density falls by the same factor, because $T$ does not change. The length $RT_{11}/g_0 = 6342\unit{m}$ is the **scale height**: each such step divides pressure and density by $e$.

![The standard atmosphere up to 20 km. Left: temperature falls linearly to 216.65 K at 11 km and is then constant. Right: pressure (solid) and density (dashed) as fractions of their sea-level values. Density falls more slowly than pressure in the troposphere, because the air also gets colder.](../../../figures/aerospace-engineering/aerodynamics/isa-profiles.svg)

| $h$ | $T$ | $p$ | $\rho$ | $\rho/\rho_0$ | speed of sound |
|---|---|---|---|---|---|
| $0$ | $288.15\unit{K}$ | $101.3\unit{kPa}$ | $1.225\unit{kg/m^3}$ | $1.000$ | $340.3\unit{m/s}$ |
| $5\unit{km}$ | $255.65\unit{K}$ | $54.0\unit{kPa}$ | $0.736\unit{kg/m^3}$ | $0.601$ | $320.5\unit{m/s}$ |
| $11\unit{km}$ | $216.65\unit{K}$ | $22.6\unit{kPa}$ | $0.364\unit{kg/m^3}$ | $0.297$ | $295.1\unit{m/s}$ |
| $20\unit{km}$ | $216.65\unit{K}$ | $5.47\unit{kPa}$ | $0.088\unit{kg/m^3}$ | $0.072$ | $295.1\unit{m/s}$ |

The [speed of sound](../../fluid-dynamics/ideal-fluids/sound-waves.md) is $\sqrt{\gamma RT}$ with $\gamma = 1.4$. It depends on altitude only through the temperature, so it is constant in the lower stratosphere.

Read the table from top to bottom and compare the columns. At $11\unit{km}$ the absolute temperature has dropped by only a quarter, while the pressure is down to $22\,\%$ and the density to $30\,\%$ of the sea-level value. The large change comes from the weight of the air left below, not from the cooling. Cooling acts the other way on density: at a given pressure, colder air is denser, which is why the density fraction stays above the pressure fraction.

## Three altitudes from one table

The formulas can be read backwards, and this gives two more meanings to the word altitude. Each is a way of stating a measured property of the air as a height in the model.

- **Pressure altitude** is the altitude at which the standard atmosphere has the measured pressure.
- **Density altitude** is the altitude at which it has the measured density.
- **Geopotential altitude** is the actual position, corrected for the change of gravity.

In standard air all three agree. On any other day they differ. Pressure altitude is useful for keeping aircraft apart, because all altimeters with the same setting make the same conversion. Density altitude is useful for performance, because lift, drag and engine thrust depend on density.

## Worked example: a hot day at a high airfield

An airfield lies at $1500\unit{m}$. The pressure has its standard value, but the air is at $35\,^\circ\mathrm{C} = 308.15\unit{K}$. What density does the wing meet?

1. Standard temperature: $T = 288.15 - 0.0065\cdot1500 = 278.40\unit{K}$, which is $5.25\,^\circ\mathrm{C}$.
2. Pressure: $p = 101\,325\,(278.40/288.15)^{5.256} = 84\,556\unit{Pa}$.
3. Actual density: $\rho = 84\,556/(287.053\cdot308.15) = 0.956\unit{kg/m^3}$, against $1.058\unit{kg/m^3}$ on a standard day. The loss is about $10\,\%$.

For the density altitude, note that $\rho/\rho_0 = 0.780$ and solve the density formula for $h$:

$$
h_\rho = \frac{T_0}{L}\left[1 - \left(\frac{\rho}{\rho_0}\right)^{1/(n-1)}\right] = 44\,331\,\left[1 - 0.780^{0.235}\right] \approx 2510\unit{m} .
$$

The aircraft performs as if it were about $1000\unit{m}$ higher than the runway. At a given lift coefficient and weight, the speed needed for flight is proportional to $1/\sqrt{\rho}$. It is $13\,\%$ above the sea-level value here, against $8\,\%$ on a standard day at the same field.

## Checks, mistakes and connections

- **Dimensions.** $RL$ is in $\mathrm{J/(kg\,m)} = \mathrm{m/s^2}$, so $n = g_0/(RL)$ is a pure number, as an exponent must be.
- **Limit of no lapse rate.** Write $(1 - Lh/T_0)^{g_0/(RL)} = \exp[\tfrac{g_0}{RL}\ln(1 - Lh/T_0)]$. For $L \to 0$ the logarithm tends to $-Lh/T_0$ and the result is $e^{-g_0h/(RT_0)}$, the constant-temperature law.
- **Constant density is a poor model.** Air of density $\rho_0$ throughout would end at $RT_0/g_0 = 8.4\unit{km}$, lower than many airliners fly.
- **Half the pressure is not half the density.** In this model pressure halves at about $5.5\unit{km}$, density at about $6.7\unit{km}$.
- **Celsius in the formulas.** The ratio $T/T_0$ needs absolute temperatures.
- **Using the troposphere formula above $11\unit{km}$.** The exponential law must be used there, starting from $p_{11}$.
- **Reading an altimeter as a ruler.** A pressure altimeter measures $p$ and converts it to altitude with this model. If the whole column is $20\unit{K}$ colder than standard, with standard pressure at sea level, an indicated $3000\unit{m}$ is really about $2790\unit{m}$: cold air is denser, and pressure falls faster with height.

The model leaves out humidity, wind, weather and the change of tropopause height with latitude and season. Non-standard days are often described by a temperature offset, such as ISA $+20\unit{K}$, with the pressure kept at its standard value and the density recomputed, as in the example. Why real air cools with height is a question for [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md).

The density table is an input to [steady flight performance](../flight-mechanics/steady-level-flight.md), where it links lift to speed. The temperature sets the Mach number used in [transonic flight](transonic-flight.md), and the nearly exponential fall of density shapes the deceleration in [atmospheric re-entry](../spaceflight/atmospheric-reentry.md).
