---
id: thermodynamics/temperature-and-heat/thermal-radiation
title: "Thermal radiation"
summary: "Emission and absorption of radiation by bodies, the Stefan-Boltzmann law and emissivity."
prerequisites: [thermodynamics/temperature-and-heat/heat-transfer]
tags: [thermodynamics, heat-transfer, radiation]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": radiation and the Stefan–Boltzmann law."
aliases: [irraggiamento termico, radiazione termica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Every body emits electromagnetic radiation because of the thermal motion of its charges. This **thermal radiation** carries energy even through vacuum: it is how the Sun heats the Earth and how the Earth cools to space.

## Stefan–Boltzmann law

A **black body**, which absorbs all radiation falling on it, emits a power per unit area

$$
\frac{P}{A} = \sigma T^4, \qquad \sigma = 5.670\times10^{-8}\unit{W/(m^2K^4)}
$$

A real surface emits less, by a factor called the **emissivity** $0 \le e \le 1$: $P = e\sigma AT^4$. By Kirchhoff's law, a surface's emissivity equals its absorptivity at each wavelength: good absorbers are good emitters.

## Net exchange

A body at $T$ in surroundings at $T_\text{env}$ also absorbs radiation from them, so the net loss is

$$
P_\text{net} = e\sigma A\left(T^4 - T_\text{env}^4\right)
$$

For small differences, $T^4 - T_\text{env}^4 \approx 4T^3\Delta T$: radiation then behaves like convection with an effective coefficient $h_\text{rad} = 4e\sigma T^3 \approx 6\unit{W/(m^2K)}$ at room temperature.

**Example.** A person with skin at $33^\circ\mathrm{C}$ ($306\unit{K}$), emissivity $0.97$ and exposed area $1.5\unit{m^2}$, in a room at $20^\circ\mathrm{C}$ ($293\unit{K}$), radiates a net $0.97\cdot5.67\times10^{-8}\cdot1.5\cdot(306^4 - 293^4) \approx 115\unit{W}$, comparable to the body's resting metabolic power.

## Spectrum: Wien's law

The radiation is spread over a range of wavelengths, peaking at

$$
\lambda_\text{max} = \frac{b}{T}, \qquad b = 2.898\times10^{-3}\unit{m\,K}
$$

The Sun's surface ($5800\unit{K}$) peaks in the visible, at about $500\unit{nm}$; the human body ($310\unit{K}$) in the infrared, at about $9.4\unit{\mu m}$, which is what thermal cameras see. Heated metal glows red, then yellow, then white as its temperature rises.

![Black-body spectra at several temperatures: the total area grows as $T^4$ and the peak shifts to shorter wavelengths as $T$ increases.](../../../figures/thermodynamics/temperature-and-heat/blackbody-spectra.svg)

## Origin of the laws

Explaining the shape of the black-body spectrum required Planck's hypothesis (1900) that radiation energy is exchanged in quanta $hf$: the starting point of quantum physics. The Stefan–Boltzmann and Wien laws follow from Planck's formula.

## Applications

Greenhouse effect (glass and atmospheric gases transmit visible light but absorb the infrared emitted by the ground), radiative cooling of the night sky, the energy balance of planets, emergency "space blankets" (low emissivity), and pyrometers that measure temperature from emitted radiation.
