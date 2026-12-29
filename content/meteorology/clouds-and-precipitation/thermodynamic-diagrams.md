---
id: meteorology/clouds-and-precipitation/thermodynamic-diagrams
title: Thermodynamic diagrams
summary: Charts such as the skew-T log-p diagram and the tephigram on which a forecaster plots a sounding and reads off the condensation level, the path of a rising parcel and the energy available for convection.
prerequisites: [geophysics/atmosphere-and-ocean/atmospheric-thermodynamics]
tags: [meteorology, soundings, skew-t, tephigram, stability]
aliases: [diagrammi termodinamici, diagramma skew-T, tefigramma]
references:
  - title: "Skew-T log-P diagram"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Skew-T_log-P_diagram
    license: CC-BY-SA-4.0
    note: Checked the logarithmic pressure axis, isotherms at 45 degrees, use for radiosonde temperature and dew point with wind barbs, and Herlofson's 1947 change to the emagram.
  - title: "Thermodynamic diagrams"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Thermodynamic_diagrams
    license: CC-BY-SA-4.0
    note: "Checked: the five families of lines, the equivalence of area and energy, and that the Stüve diagram lacks it."
  - title: "Emagram"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Emagram
    license: CC-BY-SA-4.0
    note: "Checked: axes of temperature and pressure, vertical isotherms, and Heinrich Hertz's first version in 1884."
  - title: "Stüve diagram"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/St%C3%BCve_diagram
    license: CC-BY-SA-4.0
    note: "Checked: straight isobars, isotherms and dry adiabats, and the loss of the equal-area property."
  - title: "Lifting condensation level"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lifting_condensation_level
    license: CC-BY-SA-4.0
    note: "Checked: graphical construction with the dry adiabat and mixing-ratio line, and the rule of 125 m per kelvin."
  - title: "Tephigram"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tephigram
    license: CC-BY-SA-4.0
    note: Checked the temperature and entropy axes, the name from T-phi-gram, Napier Shaw in 1915, use in the UK, Canada and Ireland, the line geometry and the equal-area property.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

At many sites around the world, usually twice a day, a balloon carries a small instrument package up through the atmosphere and radios back pressure, temperature and humidity. The result is a column of numbers, a *sounding*. A forecaster wants to know what that column will do: where cloud will form if air is lifted, whether a lifted parcel will become buoyant, and how vigorous any convection could be. Answering with formulas every time would be slow. A thermodynamic diagram does the calculus once, in advance, by drawing the curves that air follows when it rises dry or saturated. The sounding is plotted on top, and stability questions become questions of which line lies to the right of which. The physics is that of [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md); the diagram is a way of using it quickly and without arithmetic errors.

## What is drawn on the chart

The thermodynamic diagrams used in meteorology normally carry the same five families of lines, whatever their axes. *Isobars* are lines of constant pressure, labelled in hectopascals. *Isotherms* are lines of constant temperature. *Dry adiabats* are curves of constant potential temperature $\theta = T(p_0/p)^{\kappa}$, with $\kappa = R_d/c_p \approx 0.286$ and $p_0 = 1000\unit{hPa}$: an unsaturated parcel moving up or down slides along one of them. *Saturated adiabats*, also called pseudo-adiabats, show the path of a saturated parcel that releases latent heat as it rises and drops its condensate. Finally, *saturation mixing-ratio lines* give, at each pressure and temperature, the mass of water vapour per kilogram of dry air that would saturate it.

A sounding is plotted as two curves: the measured temperature and the dew point at each pressure. Wind is usually added as barbs in a column at the side. The diagrams differ only in the coordinates chosen.

## The skew-T log-p diagram and the tephigram

On a **skew-T log-p diagram** the vertical coordinate is $-\ln p$, so height increases upwards almost linearly, since in a [hydrostatic](../../fluid-dynamics/fluid-statics/hydrostatic-pressure.md) atmosphere $\ln p$ falls in proportion to height divided by the scale height $R_dT/g$. The horizontal coordinate is $x = T + K\ln(p_0/p)$, temperature plus a term that grows with height. Isotherms are therefore straight lines tilted to the right, usually at $45^\circ$. Without the skew, a typical sounding, cooling by some $70\unit{K}$ through the troposphere in middle latitudes, would lean far to the left and crowd against the dry adiabats; tilting the isotherms makes the angle between the dry adiabats and the isotherms close to a right angle, so small differences in lapse rate are easy to see.

The skew-T was proposed by Nicolai Herlofson in 1947 as a modification of the older *emagram*, first devised by Heinrich Hertz in 1884, which plots $T$ against $-\ln p$ without skew. The **tephigram**, devised by Napier Shaw in 1915 and used mainly by the weather services of the United Kingdom, Canada and Ireland, takes temperature $T$ as one axis and entropy, $s = c_p\ln\theta$ plus a constant, as the other; its name is a contraction of "T-ϕ-gram", $\phi$ being the symbol then used for entropy. Isotherms and dry adiabats are then straight and perpendicular, and the chart is drawn rotated by $45^\circ$, isotherms leaning right and dry adiabats left, so that the isobars, which are slightly curved, run horizontally. A further alternative, the *Stüve diagram*, plots $T$ against $p^{\kappa}$; its dry adiabats are straight lines through the origin, since $T = \theta(p/p_0)^{\kappa}$, but, as the next section shows, its areas are not proportional to energy.

## Why areas mean energy

The useful property shared by the skew-T and the tephigram is that an area on the chart is proportional to an energy per unit mass. Consider a unit mass of air carried round a closed cycle. The net work it does is $\oint p\,\dd\alpha$, with $\alpha = 1/\rho$ the specific volume. Because $\oint \dd(p\alpha) = 0$ round a closed path, this equals $-\oint \alpha\,\dd p$. With the ideal gas law $\alpha = R_dT/p$,

$$
W = -\oint \frac{R_dT}{p}\,\dd p = -R_d\oint T\,\dd(\ln p).
$$

This is $R_d$ times the area enclosed in a plane with coordinates $T$ and $-\ln p$. The skew is a shear, $x = T + K\ln(p_0/p)$ at fixed $\ln p$, and a shear does not change areas, so the skew-T keeps the property. On the tephigram the same work is $\oint T\,\dd s$ by the first law, since the internal energy returns to its starting value: area in $(T, s)$ coordinates is also energy.

The most important application is the **convective available potential energy**. Between the level where a lifted parcel becomes warmer than its surroundings and the level where it stops being so, the buoyant acceleration is $g(T_\text{parcel} - T_\text{env})/T_\text{env}$, and the work done by buoyancy on the way up is

$$
\text{CAPE} = R_d\int_{p_\text{EL}}^{p_\text{LFC}} (T_\text{parcel} - T_\text{env})\,\dd\ln p ,
$$

exactly the area between the parcel path and the sounding on a skew-T, multiplied by $R_d$. Forecasters judge the risk of thunderstorms by the size and shape of that area; the treatment of CAPE and convective inhibition belongs to [atmospheric stability and convection](atmospheric-stability-and-convection.md).

## Worked example: finding the lifting condensation level

Surface air at $1000\unit{hPa}$ has temperature $25\unit{^\circ C}$ and dew point $15\unit{^\circ C}$. To find where it would form cloud if lifted, follow two lines up from the surface: the dry adiabat through $25\unit{^\circ C}$, which is $\theta = 298.15\unit{K}$, and the saturation mixing-ratio line through the dew point. The mixing ratio stays constant while the parcel is unsaturated, so the line through the dew point gives the dew point the parcel would have at each higher level. The saturation vapour pressure at $15\unit{^\circ C}$ is $1704\unit{Pa}$ (Bolton's formula), giving

$$
r = 0.622\,\frac{1704}{100\,000 - 1704} = 10.8\unit{g/kg}.
$$

Where the two lines cross, the parcel's temperature equals its dew point and it is saturated: this is the **lifting condensation level** (LCL). Solving numerically, as the figure script does, gives $p_\text{LCL} = 863\unit{hPa}$ and $T_\text{LCL} = 12.7\unit{^\circ C}$. The hypsometric relation with the mean layer temperature $\bar T = 292.0\unit{K}$ converts this into a height, $z = (R_d\bar T/g)\ln(1000/863) = (287\times292.0/9.81)\times0.147 = 1.26\unit{km}$. Above the LCL the parcel follows the saturated adiabat through $12.7\unit{^\circ C}$, which, as the chart shows, leans less to the left than the dry adiabats.

![Skew-T log-p diagram with skewed isotherms (thin, labelled in degrees Celsius), dry adiabats (dashed) and saturated adiabats (dotted); the example parcel rises from 25 degrees Celsius along a dry adiabat (solid) while its dew point follows a line of constant mixing ratio (dashed), the two meet at the lifting condensation level near 863 hPa, and above it the parcel follows a saturated adiabat.](../../../figures/meteorology/clouds-and-precipitation/skew-t-example.svg)

## Checks on the reading

A quick rule says the LCL lies about $125\unit{m}$ above the surface for each kelvin of difference between temperature and dew point. It follows from the two slopes: the parcel temperature falls at the dry rate, about $9.8\unit{K/km}$, while its dew point falls at only about $1.8\unit{K/km}$, so the gap closes at roughly $8\unit{K/km}$, one kelvin per $125\unit{m}$. For a spread of $10\unit{K}$ the rule gives $1.25\unit{km}$, matching the $1.26\unit{km}$ found on the chart. In the example the temperature falls $12.3\unit{K}$ over $1.26\unit{km}$ and the dew point $2.3\unit{K}$, slopes of $9.8$ and $1.8\unit{K/km}$, as the rule assumes. A second check is that $\theta$ at the LCL, $285.85\times(1000/863)^{0.286} = 298.1\unit{K}$, equals its surface value: the dry ascent conserved potential temperature, as it must. If temperature and dew point are equal at the surface, both lines start at the same point and the LCL is at the ground: the air there is already saturated, as it is in fog.

## Common mistakes

The dew-point curve of a sounding is not the path of a lifted parcel; the parcel's humidity follows a mixing-ratio line, not the measured dew points above it. The vertical axis is not exactly proportional to height: one unit of $\ln p$ corresponds to $R_dT/g$, which is $8.4\unit{km}$ in air at $288\unit{K}$ but only $6.4\unit{km}$ at $220\unit{K}$, so a ruler calibrated near the ground overestimates distances in the cold upper troposphere. Saturated adiabats on most charts are pseudo-adiabats that assume condensate falls out at once; a parcel that keeps its cloud water follows a slightly different path. And a large CAPE area does not guarantee storms: the parcel must first be lifted through any layer of inhibition near the ground, and the area says nothing about wind shear, which decides the type of storm.

## Connections

The curves on the chart are the dry and saturated lapse rates and the potential temperature of [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md), and the equal-area property is the first law in a cyclic form. The condensation level is where the droplet growth of [cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md) begins. Later pages use the diagram constantly: [atmospheric stability and convection](atmospheric-stability-and-convection.md) for CAPE and inhibition, [radiosondes and upper-air observations](../observation-and-forecasting/radiosondes-and-upper-air-observations.md) for the data plotted on it, and [fog](fog.md) and [thunderstorms](../weather-systems/thunderstorms.md) for the forecasts made from it.
