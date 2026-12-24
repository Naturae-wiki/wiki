---
id: thermodynamics/temperature-and-heat/thermometry
title: "Thermometry"
summary: "Thermometers, thermometric properties and empirical temperature scales, with the constant-volume gas thermometer."
prerequisites: [thermodynamics/temperature-and-heat/zeroth-law]
tags: [thermodynamics, temperature, measurement]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.1 \"Temperature and Thermal Energy\": Celsius, Fahrenheit and Kelvin scales."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Temperature\" and \"Absolute zero and the Kelvin scale\"."
  - title: "International Temperature Scale of 1990"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/International_Temperature_Scale_of_1990"
    license: "CC-BY-SA-4.0"
    note: "Table of ITS-90 defining fixed points; interpolating instruments in each range."
  - title: "Resistance thermometer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Resistance_thermometer"
    license: "CC-BY-SA-4.0"
    note: "Industrial platinum sensors: 100 ohm at 0 °C, mean coefficient 0.00385 per °C."
aliases: [termometria, misura della temperatura, termometri]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Thermometry** is the measurement of temperature. The [zeroth law](zeroth-law.md) says that two bodies each in thermal equilibrium with a third are in equilibrium with each other, so temperature is a property that a small probe can share with the body it touches. A thermometer is such a probe: a small system with one easily read property that changes smoothly and reproducibly with temperature, such as the length of a mercury column, the pressure of a gas held at constant volume, the electrical resistance of a wire, the voltage of a thermocouple or the colour of the light a hot body emits. Thermometry is the art of turning that reading into a number that means the same thing for every thermometer, everywhere.

## Thermometric properties and empirical scales

An empirical scale is built in three steps. First choose a **thermometric property** $X$ of a chosen device (column length $L$, resistance $R$, pressure $p$). Second, *assume* a functional form, almost always linear:

$$
\theta(X) = a + bX
$$

Third, fix the two constants $a$ and $b$ by assigning numbers to two reproducible **fixed points**. The historical Celsius scale gave $0^\circ\mathrm{C}$ to melting ice and $100^\circ\mathrm{C}$ to boiling water at standard atmospheric pressure. With readings $X_0$ and $X_{100}$ at those points,

$$
\theta = 100^\circ\mathrm{C}\times\frac{X - X_0}{X_{100} - X_0}
$$

This works for any property, and that is the weakness: every choice gives its own scale. Two thermometers calibrated this way must agree at the fixed points, by construction, but in between they agree only if their two properties are exactly linear functions of each other, which in general they are not. A mercury thermometer and a platinum resistance typically disagree by a fraction of a degree halfway between the fixed points; an alcohol thermometer, whose liquid expands much less evenly, reads about six degrees below a mercury one there. No empirical scale is privileged, and the linearity assumption is an arbitrary convention. The way out is to find a property whose behaviour does not depend on the substance.

## The constant-volume gas thermometer

Gases at low density are that property. In a **constant-volume gas thermometer** a fixed amount of gas fills a bulb whose volume is held constant, and the pressure is measured. At low enough density every gas obeys the [ideal gas law](ideal-gas-law.md), $p = (n/V)RT$, so at fixed $n/V$ the pressure is proportional to $T$ whatever the gas. Since 1954 the scale has used a single fixed point, the triple point of water, with the value $273.16\unit{K}$. The gas temperature is

$$
T = 273.16\unit{K}\times\lim_{p_\text{tp}\to0}\frac{p}{p_\text{tp}}
$$

where $p_\text{tp}$ is the pressure the same filling shows at the triple point. The limit means: repeat the measurement with less and less gas in the bulb and extrapolate the ratio to zero filling. At finite density each gas gives a slightly different answer, because molecular attraction and size make it deviate from ideal behaviour; in the limit all gases agree. Extrapolating the straight line $p(\theta)$ down to zero pressure gives the same temperature for every gas and every filling: **absolute zero**, $-273.15^\circ\mathrm{C}$.

![Pressure against Celsius temperature for a gas at constant volume: three straight lines, for different fillings, are drawn solid over the measured range and dotted below it, and all meet zero pressure at minus 273.15 degrees Celsius.](../../../figures/thermodynamics/temperature-and-heat/gas-thermometer.svg)

The figure shows why absolute zero is a natural origin: lines of different slope (different amounts of gas) all point to the same temperature, so the zero of the scale is set by nature and not by a choice of substance.

## Why the extrapolation is needed: a worked example

Suppose a bulb of nitrogen reads $p_\text{tp} = 6.00\unit{kPa}$ at the triple point and $p = 8.20\unit{kPa}$ in a bath of unknown temperature. The ideal-gas reading is

$$
T = 273.16\unit{K}\times\frac{8.20}{6.00} = 373.3\unit{K}
$$

How big is the error from non-ideality? Write the gas law with a second [virial coefficient](../thermodynamic-phase-transitions/virial-equation-of-state.md), $p = \rho RT\,[1 + B(T)\rho]$, with molar density $\rho = n/V$, constant in this instrument. The ratio of two readings is then

$$
\frac{p}{p_\text{tp}} = \frac{T}{T_\text{tp}}\cdot\frac{1 + B(T)\rho}{1 + B(T_\text{tp})\rho}
$$

so the error is proportional to $\rho$ for small $\rho$. A rough van der Waals estimate for nitrogen, $B = b - a/(RT)$ with $a = 0.137\unit{Pa\,m^6/mol^2}$ and $b = 3.87\times10^{-5}\unit{m^3/mol}$, gives $B \approx -2.2\times10^{-5}\unit{m^3/mol}$ at the triple point and $-0.55\times10^{-5}\unit{m^3/mol}$ at the boiling point of water. A bath really at $373.15\unit{K}$ then reads about $0.27\unit{K}$ too high with a filling of $100\unit{kPa}$ at the triple point, $0.13\unit{K}$ with $50\unit{kPa}$ and $0.066\unit{K}$ with $25\unit{kPa}$. The error halves each time the filling halves, so a straight-line extrapolation of the readings to zero filling removes it. (The measured $B$ of nitrogen is less negative than this estimate at the triple point, about $-1.0\times10^{-5}\unit{m^3/mol}$, but it changes by nearly the same amount between the two temperatures, so the error is about the same size.)

**Check.** In the limit $\rho\to0$ the correction factor tends to one and the reading becomes exact; the ratio $p/p_\text{tp}$ is dimensionless, and $B\rho$ is dimensionless because $B$ is a volume per mole and $\rho$ moles per volume.

## The Kelvin and other scales

The SI unit of temperature is the **kelvin**. Since 2019 it is defined by fixing the Boltzmann constant at exactly $k_\text{B} = 1.380649\times10^{-23}\unit{J/K}$, which links temperature directly to energy (see [temperature and molecular kinetic energy](../kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy.md)). The triple point of water is now a measured value, still $273.16\unit{K}$ within experimental uncertainty. Celsius temperature is defined from it:

$$
\theta/^\circ\mathrm{C} = T/\mathrm{K} - 273.15
$$

so the triple point is $0.01^\circ\mathrm{C}$, and a temperature *difference* of $1\unit{K}$ equals one of $1^\circ\mathrm{C}$. The Fahrenheit scale, $\theta_\text{F} = \frac95\theta_\text{C} + 32$, is still used in the United States: body temperature $37^\circ\mathrm{C}$ is $98.6^\circ\mathrm{F}$, and the two scales meet at $-40$.

The gas scale coincides with the [thermodynamic temperature scale](../second-law/thermodynamic-temperature-scale.md), which the second law defines through the efficiency of reversible engines without reference to any substance. The gas thermometer is the bridge between that abstract definition and the laboratory.

## Practical thermometers and ITS-90

Gas thermometers are slow and delicate, so everyday and industrial measurements use secondary thermometers, calibrated against fixed points.

| Thermometer | Typical use | Principle |
|---|---|---|
| liquid in glass | around room temperature | [thermal expansion](thermal-expansion.md) of a liquid |
| platinum resistance | $13.8\unit{K}$ to $1235\unit{K}$ (standard instruments) | resistance of a metal rises with $T$ |
| thermocouple | to well above $1000^\circ\mathrm{C}$ | Seebeck voltage ([thermoelectric effects](../irreversible-thermodynamics/thermoelectric-effects.md)) |
| radiation pyrometer | above about $1235\unit{K}$ | [thermal radiation](thermal-radiation.md), Planck's law |
| helium vapour pressure or gas | a few kelvin | vapour pressure or ideal gas |

The **International Temperature Scale of 1990 (ITS-90)** is the recipe that national laboratories follow. It assigns values to defining fixed points, among them the triple points of hydrogen ($13.8033\unit{K}$), argon ($83.8058\unit{K}$), mercury ($234.3156\unit{K}$) and water ($273.16\unit{K}$), the melting point of gallium ($302.9146\unit{K}$) and the freezing points of tin ($505.078\unit{K}$), zinc ($692.677\unit{K}$) and silver ($1234.93\unit{K}$). Between $13.8033\unit{K}$ and the silver point a standard platinum resistance thermometer interpolates with prescribed functions; above the silver point a radiation thermometer extrapolates with Planck's law; below, helium vapour-pressure and gas thermometers are used.

**Example.** An industrial platinum sensor has $R_0 = 100\unit{\Omega}$ at $0^\circ\mathrm{C}$ and a mean coefficient $\alpha = 0.00385\unit{K^{-1}}$ between $0$ and $100^\circ\mathrm{C}$. Treating $R = R_0(1 + \alpha\theta)$ as linear, a reading of $119.4\unit{\Omega}$ gives $\theta = (119.4 - 100)/(100\times0.00385) \approx 50.4^\circ\mathrm{C}$. The true curve is slightly bent, which is why precise work uses a quadratic calibration rather than this two-point line.

## Common mistakes

- **Thinking a thermometer measures the body.** It measures *itself*. It reads the body's temperature only after reaching equilibrium with it, and only if its heat capacity is small enough not to change the body's temperature appreciably.
- **Mixing temperatures and differences.** $20^\circ\mathrm{C}$ is not "twice as hot" as $10^\circ\mathrm{C}$; ratios only make sense in kelvin. A *change* of $10\unit{K}$ is the same as a change of $10^\circ\mathrm{C}$.
- **Writing "degrees kelvin".** The unit is the kelvin, symbol K, with no degree sign.
- **Assuming all calibrated thermometers agree.** They agree at the fixed points; in between, only the thermodynamic scale, realized through ITS-90, is common.

Thermometry underlies every later page that uses $T$: [heat capacity](heat-capacity.md) and calorimetry need temperature changes, the ideal gas law needs absolute temperature, and the [third law](../thermodynamic-potentials/third-law.md) explains why absolute zero, the end point of the gas-thermometer extrapolation, can be approached but never reached.
