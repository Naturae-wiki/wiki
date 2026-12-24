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
A wave can shake a boat, move an eardrum or bring down a building, far from where it started. No matter makes the journey, but energy does. Each piece of the medium does work on the next one, which does work on the next, like a line of people passing buckets. This page follows that energy: how much is stored in each metre of a vibrating string, how fast it is handed on, and how it thins out when a wave spreads in space. The two results to remember are that power grows with the *square* of the amplitude, and that far from a small source the intensity falls as $1/r^2$.

## Energy stored in a string

Consider a [string](waves-on-a-string.md) with tension $T$, in newtons, and mass per unit length $\mu$, in $\mathrm{kg/m}$, displaced sideways by $y(x, t)$ with small slopes.

**Kinetic energy.** A piece of length $\dd x$ has mass $\mu\,\dd x$ and velocity $\partial y/\partial t$. Its kinetic energy per unit length is

$$
u_K = \frac12\mu\left(\frac{\partial y}{\partial t}\right)^2 .
$$

**Potential energy.** A tilted piece is longer than its projection $\dd x$. Its length is $\sqrt{1 + (\partial y/\partial x)^2}\;\dd x \approx \left[1 + \frac12(\partial y/\partial x)^2\right]\dd x$. The extra length times the tension is the work done to stretch it, so per unit length

$$
u_P = \frac12T\left(\frac{\partial y}{\partial x}\right)^2 .
$$

**A travelling wave.** If $y = f(x - vt)$, then $\partial y/\partial t = -v\,\partial y/\partial x$. Since $v^2 = T/\mu$,

$$
u_K = \frac12\mu v^2\left(\frac{\partial y}{\partial x}\right)^2 = \frac12T\left(\frac{\partial y}{\partial x}\right)^2 = u_P .
$$

The two energies are equal at every point and at every instant. This is unlike a [single oscillator](../oscillations/energy-of-the-harmonic-oscillator.md), where one is large when the other is small.

## The power handed on

Cut the string in imagination at $x$. The left part pulls on the right part along the tangent, and the transverse component of this force is $-T\,\partial y/\partial x$: if the string slopes upwards, the left part pulls the right part down. The point of contact moves at $\partial y/\partial t$. Force times velocity is the power that crosses $x$ towards $+x$, in watts:

$$
P(x, t) = -T\,\frac{\partial y}{\partial x}\,\frac{\partial y}{\partial t} .
$$

**Energy is conserved.** Let $u = u_K + u_P$. Differentiating, and then using the wave equation $\mu\,\partial^2y/\partial t^2 = T\,\partial^2y/\partial x^2$ in the first term,

$$
\frac{\partial u}{\partial t} = \mu\frac{\partial y}{\partial t}\frac{\partial^2y}{\partial t^2} + T\frac{\partial y}{\partial x}\frac{\partial^2y}{\partial x\,\partial t}
= T\left[\frac{\partial y}{\partial t}\frac{\partial^2y}{\partial x^2} + \frac{\partial y}{\partial x}\frac{\partial^2y}{\partial x\,\partial t}\right] = -\frac{\partial P}{\partial x} .
$$

The energy in a short piece changes only by what flows in at one end minus what flows out at the other.

**For the travelling wave** $f(x - vt)$, inserting $\partial y/\partial t = -v\,\partial y/\partial x$ gives $P = vT(\partial y/\partial x)^2 = v\,u$. The energy moves along with the wave, at the wave speed. This makes sense: in a time $\dd t$ the stretch of wave that passes $x$ has length $v\,\dd t$, and it brings with it the energy $u\,v\,\dd t$. For a wave going the other way, $P = -v\,u$.

## Harmonic waves

For $y = A\sin(kx - \omega t)$, the velocity of the string is $-A\omega\cos(kx - \omega t)$. Since the two parts are equal, $u = 2u_K$ and

$$
u = \mu\omega^2A^2\cos^2(kx - \omega t).
$$

![A harmonic wave moving right (top) and its energy per unit length at the same instant (bottom). The energy is greatest where the string crosses its rest line, where it is both fastest and steepest, and zero at crests and troughs (dotted lines), where it is at rest and level. The kinetic part (dashed) equals the potential part.](../../../figures/mechanics/mechanical-waves/wave-energy-density.svg)

The energy travels in lumps, two per wavelength. The average of $\cos^2$ over a cycle is $\frac12$, so

$$
\langle u\rangle = \frac12\mu\omega^2A^2, \qquad \langle P\rangle = v\,\langle u\rangle = \frac12\mu v\,\omega^2A^2 = \frac12Z\,\omega^2A^2,
$$

where $Z = \mu v = \sqrt{\mu T}$, in $\mathrm{kg/s}$, is the **impedance** of the string. It is the same quantity that decides how waves are [reflected at a junction](reflection-and-transmission-of-waves.md).

**Check of units.** $(\mathrm{kg/s})(\mathrm{s^{-2}})(\mathrm{m^2}) = \mathrm{kg\,m^2/s^3} = \mathrm W$.

**Check of limits.** With no amplitude, or no motion ($\omega \to 0$), no power flows. Doubling the amplitude *or* the frequency multiplies the power by four.

## Worked example: driving a string

A motor shakes one end of a long string with $\mu = 5.0\times10^{-3}\unit{kg/m}$ and $T = 80\unit{N}$, at $100\unit{Hz}$ and with amplitude $2.0\unit{mm}$.

- Wave speed: $v = \sqrt{80/0.0050} = 126\unit{m/s}$; wavelength $1.26\unit{m}$.
- Impedance: $Z = \sqrt{0.0050\times80} = 0.632\unit{kg/s}$.
- Angular frequency: $\omega = 2\pi\times100 = 628\unit{rad/s}$.
- Average power: $\frac12\times0.632\times628^2\times0.0020^2 = 0.50\unit{W}$.
- Average energy per metre: $\frac12\times0.0050\times628^2\times0.0020^2 = 3.9\unit{mJ/m}$, or $5.0\unit{mJ}$ in each wavelength.

The motor must supply $0.50\unit{W}$ for as long as the wave keeps running away. If the wave is fully reflected and returns, the net flow stops, and a [standing wave](standing-waves.md) stores energy without transporting it.

## Intensity and spreading

In three dimensions the useful quantity is the **intensity** $I$: the average power per unit area perpendicular to the direction of travel, in $\mathrm{W/m^2}$. For sound in a fluid of density $\rho$, the string's $\mu$ is replaced by $\rho$, giving $I = \frac12\rho v\,\omega^2s_\text{max}^2$ for a displacement amplitude $s_\text{max}$. In terms of the pressure amplitude this is $I = \delta p_\text{max}^2/(2\rho v)$, since $\delta p_\text{max} = \rho v\,\omega s_\text{max}$.

A small source that radiates power $P$ equally in all directions sends it through every sphere centred on it. If nothing is absorbed, the same $P$ crosses the area $4\pi r^2$ at each distance $r$:

$$
I(r) = \frac{P}{4\pi r^2} .
$$

This is the **inverse-square law**. Since $I$ is proportional to the square of the amplitude, the amplitude falls as $1/r$. Circular waves on a surface spread over a circumference $2\pi r$, so their intensity falls as $1/r$ and their amplitude as $1/\sqrt r$. A plane wave, or a wave on a string, does not spread and keeps its amplitude.

## Sound level

The ear works over an enormous range, from about $10^{-12}\unit{W/m^2}$, the threshold of hearing, to about $1\unit{W/m^2}$, which is painful. A logarithmic scale, the **sound intensity level** in decibels, is more convenient:

$$
\beta = 10\log_{10}\frac{I}{I_0}\ \mathrm{dB}, \qquad I_0 = 10^{-12}\unit{W/m^2}.
$$

**Example.** A small loudspeaker radiates $0.10\unit{W}$ of sound in all directions. At $2.0\unit{m}$, $I = 0.10/(4\pi\times4.0) = 2.0\times10^{-3}\unit{W/m^2}$, so $\beta = 93\unit{dB}$. At $20\unit{m}$ the intensity is $100$ times smaller and $\beta = 73\unit{dB}$. Doubling the intensity adds $10\log_{10}2 = 3.0\unit{dB}$, and doubling the distance subtracts $6.0\unit{dB}$.

## Common mistakes and limits

- **"The energy is at the crests."** In a travelling wave on a string the crests carry none at that instant; the steep parts between them do.
- **Taking power to be proportional to amplitude.** It is proportional to amplitude squared.
- **Adding decibels.** Two independent sources of $70\unit{dB}$ give $73\unit{dB}$, not $140\unit{dB}$: intensities add, levels do not.
- **Applying the inverse-square law everywhere.** It needs a source that is small compared with $r$, no reflections and no absorption. Indoors, echoes keep the level higher.
- **Dispersive media.** There, energy generally travels at the [group velocity](phase-and-group-velocity.md), not at the speed of the crests.

## Connections

This page builds on [waves on a string](waves-on-a-string.md) and on the idea of [power](../work-and-energy/power.md) as force times velocity. The balance $\partial u/\partial t = -\partial P/\partial x$ is the simplest case of a local conservation law; its general form for fields is the [energy–momentum tensor](../classical-field-theory/energy-momentum-tensor.md). The product $\rho v$ is the [acoustic impedance](../../acoustics/acoustics/acoustic-impedance.md) that controls how much sound crosses a boundary.
