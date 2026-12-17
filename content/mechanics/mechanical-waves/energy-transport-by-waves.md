---
id: mechanics/mechanical-waves/energy-transport-by-waves
title: "Energy transport by waves"
summary: "Energy density, power and intensity carried by a mechanical wave."
prerequisites: [mechanics/mechanical-waves/waves-on-a-string]
tags: [waves, energy, power, intensity]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 14.2 \"Sound Intensity and Sound Level\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Intensity of reflection\"."
aliases: [trasporto di energia nelle onde, "energia trasportata da un'onda"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Waves carry energy without carrying matter. The rate at which they deliver it is their power, and the power per unit area is their intensity.

## Energy on a string

For a [wave on a string](waves-on-a-string.md), each piece $\dd x$ has kinetic energy $\frac12\mu\,\dd x\,(\partial y/\partial t)^2$ and potential energy $\frac12 T\,\dd x\,(\partial y/\partial x)^2$ (the extra stretching of the string times the tension). For a travelling wave $f(x - vt)$, $\partial y/\partial t = -v\,\partial y/\partial x$, and with $v^2 = T/\mu$ the two energy densities are **equal** at every point.

For a harmonic wave $y = A\sin(kx - \omega t)$ the total energy per unit length, averaged over a cycle, is

$$
\langle u\rangle = \tfrac12\mu\omega^2A^2
$$

## Power

The energy flows along the string at the wave speed $v$. The average power transmitted is

$$
\langle P\rangle = \langle u\rangle\,v = \tfrac12\mu\omega^2A^2v = \tfrac12\sqrt{\mu T}\,\omega^2A^2
$$

It grows with the **square of the amplitude** and the **square of the frequency**. The quantity $Z = \sqrt{\mu T}$ is the **impedance** of the string; it decides how waves are [reflected and transmitted](reflection-and-transmission-of-waves.md) at a junction.

**Example.** A string with $\mu = 5.0\times10^{-3}\unit{kg/m}$ under $T = 80\unit{N}$ carries a $100\unit{Hz}$ wave of amplitude $2.0\unit{mm}$: $Z = 0.63\unit{kg/s}$, $\langle P\rangle = \frac12\cdot0.63\cdot(628)^2\cdot(0.002)^2 \approx 0.50\unit{W}$.

## Intensity in two and three dimensions

For waves spreading in space, the **intensity** $I$ is the average power per unit area perpendicular to the direction of travel, in $\mathrm{W/m^2}$. For sound, $I = \delta p_\text{max}^2/(2\rho v)$.

From a point source of power $P$ radiating equally in all directions, energy conservation gives

$$
I(r) = \frac{P}{4\pi r^2}
$$

the inverse-square law. Since $I \propto A^2$, the amplitude falls as $1/r$. For circular waves on a surface, $I \propto 1/r$ and $A \propto 1/\sqrt r$.

## Sound level

The ear responds to intensities from about $10^{-12}\unit{W/m^2}$ (threshold of hearing) to about $1\unit{W/m^2}$ (pain). The logarithmic **sound level** is

$$
\beta = 10\log_{10}\frac{I}{I_0}\ \mathrm{dB}, \qquad I_0 = 10^{-12}\unit{W/m^2}
$$

Doubling the intensity adds about $3\unit{dB}$; doubling the distance from a point source subtracts $6\unit{dB}$.
