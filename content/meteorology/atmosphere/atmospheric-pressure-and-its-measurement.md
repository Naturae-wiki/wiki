---
id: meteorology/atmosphere/atmospheric-pressure-and-its-measurement
title: Atmospheric pressure and its measurement
summary: Air pressure as the weight of the air column overhead, how mercury and aneroid barometers measure it, the units meteorologists use, and how station pressure is reduced to sea level so that weather maps can be compared.
prerequisites: [fluid-dynamics/fluid-statics/hydrostatic-pressure]
tags: [meteorology, atmosphere, pressure, instruments]
aliases: [pressione atmosferica, barometro]
references:
  - title: "Chemistry 2e, section 9.1: Gas Pressure"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68750/index.cnxml
    license: CC-BY-4.0
    note: Checked the unit relations (atm, torr, bar, mbar, mmHg), the mercury barometer principle, the 760 mm column, the density ratio 13.6 and p = h rho g.
  - title: "Atmosphere of Earth"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atmosphere_of_Earth
    license: CC-BY-SA-4.0
    note: Checked the standard sea-level pressure of 101325 Pa, the exponential fall of pressure with height and the scale height idea, and the atmospheric mass.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

We live at the bottom of an ocean of air. Every square metre of ground carries the weight of the column of air above it, roughly ten tonnes of it at sea level, and that weight per unit area is the atmospheric pressure. Because air is a fluid, the pressure acts equally in all directions, so we do not feel crushed: the air inside our lungs and tissues pushes back just as hard. What meteorologists care about is not the large value itself but its small differences from place to place, usually a few percent, because those differences push the wind. Measuring pressure accurately, and making readings from stations at different heights comparable, is therefore one of the oldest tasks of meteorology.

## Pressure as the weight of the column

The [hydrostatic pressure](../../fluid-dynamics/fluid-statics/hydrostatic-pressure.md) relation for a fluid at rest, $\dd p/\dd z = -\rho g$, integrated from a height $z$ to the top of the atmosphere where $p = 0$, gives

$$
p(z) = \int_z^{\infty} \rho\, g \,\dd z' ,
$$

which is the weight of all the air above $z$ per unit area. The atmosphere is in hydrostatic balance to a very good approximation on scales larger than a few kilometres, so this statement holds for real weather, not only for still air. It explains why pressure always falls with height and why the mean sea-level pressure, about $101\,325\unit{Pa}$, is fixed mainly by the total mass of the atmosphere, about $5.1\times10^{18}\unit{kg}$, spread over Earth's surface.

Air is compressible, so unlike in a lake the density itself falls with height. Using the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) for dry air, $\rho = p/(R_d T)$ with $R_d = 287\unit{J/(kg\,K)}$, the hydrostatic equation becomes $\dd p/p = -g\,\dd z/(R_d T)$. For a layer of constant temperature this integrates to

$$
p(z) = p(0)\, e^{-z/H}, \qquad H = \frac{R_d T}{g},
$$

where $H$ is the scale height. At $T = 288\unit{K}$, $H = 287\times288/9.81 \approx 8.4\unit{km}$: pressure falls by a factor $e$ in about eight kilometres, and by roughly 1 % for each 80 m of ascent near the ground.

## Barometers

The mercury barometer turns the column idea into an instrument. A glass tube closed at the top is filled with mercury and inverted into a dish. The mercury falls until the pressure of the column at the level of the dish equals the air pressure on the open surface; above it is a near-vacuum. The height of the column is then a direct measure of pressure, $p = \rho_\text{Hg}\, g\, h$. Mercury is used because it is about 13.6 times denser than water: standard pressure supports about 760 mm of mercury but more than ten metres of water.

![Left, a mercury barometer: air pressure on the open dish balances a mercury column about 760 mm high below a near-vacuum. Right, the reduction of the pressure measured at a station 500 m above sea level to sea level, by adding the weight of an imagined column of air between the station and sea level.](../../../figures/meteorology/atmosphere/barometer-and-reduction.svg)

A precise mercury reading needs corrections. Mercury and the brass scale both expand with temperature, so readings are corrected to a standard temperature; and $g$ varies with latitude and height, so they are corrected to standard gravity. Because mercury is toxic, these instruments have largely been replaced. The *aneroid* barometer uses a sealed, partly evacuated metal capsule with corrugated faces; as the outside pressure rises the capsule is squeezed, and its tiny deflection is amplified by levers onto a dial or, in a barograph, onto a pen that draws a trace. Modern weather stations and radiosondes use electronic sensors on the same principle, measuring the deflection of a small diaphragm through a change in capacitance or in the strain of a silicon element. Aneroid instruments are compact and robust but drift, so they are calibrated against a reference.

## Units

The SI unit is the pascal, $1\unit{Pa} = 1\unit{N/m^2}$. Meteorology traditionally uses the millibar, $1\unit{mbar} = 100\unit{Pa}$, and its exact SI equivalent the hectopascal, $1\unit{hPa} = 100\unit{Pa}$, so the two names are interchangeable. The bar is exactly $10^5\unit{Pa}$. The standard atmosphere is $1\unit{atm} = 101\,325\unit{Pa} = 1013.25\unit{hPa} = 760\unit{torr}$, and one torr is very nearly one millimetre of mercury. Some countries still report pressure in inches of mercury, with standard pressure equal to $29.92\unit{inHg}$.

## Reducing station pressure to sea level

A station at 500 m routinely reads nearly 60 hPa less than one at sea level in the same weather, simply because it is higher. That difference is much larger than the few hectopascals that separate a high from a low, so raw station pressures cannot be drawn on one map. The fix is to compute what the pressure would be at sea level beneath the station: add the weight of an imaginary column of air reaching from the station down to sea level. Integrating $\dd p/p = -g\,\dd z/(R_d T)$ across that column with a mean temperature $\bar T$ gives

$$
p_\text{sl} = p_\text{st} \exp\!\left(\frac{g\, z_\text{st}}{R_d \bar T}\right).
$$

The temperature of a column that does not exist has to be assumed. A common choice takes the station temperature and adds half the change expected from the standard lapse rate of $6.5\unit{K/km}$ over the station height, so that $\bar T = T_\text{st} + 0.0065\,z_\text{st}/2$.

## Worked example

The values below are illustrative. A station at $z_\text{st} = 500\unit{m}$ measures $p_\text{st} = 955.0\unit{hPa}$ with an air temperature of $15^\circ\mathrm{C}$.

```python
import math
g, Rd = 9.81, 287.0
z, p_st, T_st = 500.0, 955.0, 288.15          # m, hPa, K
T_mean = T_st + 0.0065 * z / 2
p_sl = p_st * math.exp(g * z / (Rd * T_mean))
print(f"T_mean = {T_mean:.1f} K, p_sl = {p_sl:.1f} hPa")
print(f"mercury column for 1 atm: {101325/(13.6e3*9.81)*1000:.0f} mm")
```

```output
T_mean = 289.8 K, p_sl = 1013.0 hPa
mercury column for 1 atm: 759 mm
```

The station's own reading is 58 hPa below the reduced value, and the reduced value happens to be close to the standard 1013.25 hPa, so this station is under neither a high nor a low. The second line checks the barometer: with the rounded density $13.6\times10^3\unit{kg/m^3}$, one standard atmosphere supports a 759 mm column, matching the 760 mm figure to the rounding of the density.

## Checks and limits

The reduction formula behaves sensibly in its limits. For $z_\text{st} \to 0$ the exponential tends to 1 and $p_\text{sl} = p_\text{st}$. For a small height, $e^x \approx 1 + x$ gives $p_\text{sl} - p_\text{st} \approx p_\text{st}\, g z/(R_d \bar T) = \rho g z$, the weight of a thin slab of air of density $\rho$, which is just the hydrostatic relation again. The exponent is dimensionless, as it must be: $g z$ and $R_d T$ are both in $\mathrm{J/kg}$.

The weak point is the assumed temperature. For high stations a few degrees of error in $\bar T$ changes the reduced pressure by several hectopascals, and in very cold or very hot conditions the fictitious column can produce artificial highs and lows over plateaus. For that reason upper-air meteorology avoids the problem altogether and maps the height of constant-pressure surfaces instead, an approach developed on the page *Hypsometric equation and geopotential height*.

## Common misconceptions

A barometer measures pressure, not weather: "rain" and "fair" on old dials only reflect the rough tendency of low pressure to bring cloud. Pressure is not the force on a surface but force per unit area, and it acts on both faces of a sheet of paper, which is why the air does not crush it. Air pressure at the ground does not fall to zero inside a house or a closed car; it acts in all directions and enters through any gap. Finally, mean sea-level pressure on a map is a calculated quantity for most stations, not a reading.

## Connections

The column picture links pressure to the [composition of the atmosphere](composition-of-the-atmosphere.md), which fixes the gas constant and mean molar mass used above. Pressure is the vertical coordinate of much of meteorology: the humidity variables on [atmospheric humidity variables](atmospheric-humidity-variables.md) are defined with it, and the thickness of layers between pressure levels is the subject of the hypsometric equation.
