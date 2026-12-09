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
aliases: [termometria]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Thermometry** is the measurement of temperature. Any property of a body that changes smoothly and reproducibly with temperature can be used: the length of a mercury column, the pressure of a gas at constant volume, the electrical resistance of a wire, the voltage of a thermocouple, the colour of thermal radiation.

## Empirical scales

An empirical scale is defined by choosing a **thermometric property** $X$, assuming a linear relation $\theta = a + bX$ and fixing two reference points. The **Celsius** scale historically used the freezing point ($0^\circ\mathrm{C}$) and boiling point ($100^\circ\mathrm{C}$) of water at atmospheric pressure. Different thermometers calibrated this way agree at the fixed points but in general disagree slightly in between, because their properties are not exactly linear in each other.

## The gas thermometer

Gases at low density behave in a nearly universal way. In a **constant-volume gas thermometer**, the pressure of a fixed amount of gas is measured. As the density decreases, all gases give the same scale:

$$
T = 273.16\unit{K}\times\lim_{p_\text{tp}\to0}\frac{p}{p_\text{tp}}
$$

where $p_\text{tp}$ is the pressure at the triple point of water. Extrapolating $p$ to zero gives the same temperature for every gas: **absolute zero**, $-273.15^\circ\mathrm{C}$.

![Pressure versus temperature for a gas at constant volume: lines for different gases and amounts all extrapolate to zero pressure at $-273.15^\circ\mathrm{C}$.](../../../figures/thermodynamics/temperature-and-heat/gas-thermometer.svg)

## The Kelvin scale

The SI unit of temperature is the **kelvin**. Since 2019 it is defined by fixing the Boltzmann constant at exactly $k_\text{B} = 1.380649\times10^{-23}\unit{J/K}$, linking temperature directly to energy. In practice:

$$
T/\mathrm{K} = \theta/^\circ\mathrm{C} + 273.15
$$

A temperature *difference* of $1\unit{K}$ equals $1^\circ\mathrm{C}$. The Fahrenheit scale, $\theta_\text{F} = \frac95\theta_\text{C} + 32$, is still used in the United States.

The gas-thermometer scale coincides with the [thermodynamic temperature scale](../second-law/thermodynamic-temperature-scale.md) defined by the second law, independent of any substance.

## Practical thermometers

| Thermometer | Range | Principle |
|---|---|---|
| liquid in glass | $-100$ to $600^\circ\mathrm{C}$ | thermal expansion |
| platinum resistance | $14\unit{K}$ to $1235\unit{K}$ | resistance of a metal |
| thermocouple | up to $2000^\circ\mathrm{C}$ | Seebeck voltage |
| pyrometer | high temperatures | thermal radiation |
| helium vapour pressure | $1$ to $5\unit{K}$ | vapour pressure |

The International Temperature Scale (ITS-90) specifies fixed points (triple points and melting points of pure substances) and interpolating instruments that reproduce the thermodynamic scale to high accuracy.
