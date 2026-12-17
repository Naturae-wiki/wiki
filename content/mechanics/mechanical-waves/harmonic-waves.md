---
id: mechanics/mechanical-waves/harmonic-waves
title: "Harmonic waves"
summary: "Sinusoidal waves: amplitude, wavelength, wavenumber, frequency and phase velocity."
prerequisites: [mechanics/mechanical-waves/wave-motion]
tags: [waves, periodic-waves]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 13.2 \"Wave Properties: Speed, Amplitude, Frequency, and Period\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Periodic Waves\"."
aliases: [onde armoniche]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **harmonic wave** has the shape of a sine curve. It is the simplest periodic wave and, by Fourier analysis, the building block of all others.

## Description

$$
y(x, t) = A\sin(kx - \omega t + \varphi)
$$

| Quantity | Symbol | Meaning |
|---|---|---|
| amplitude | $A$ | maximum displacement |
| wavenumber | $k$ | radians of phase per unit length, $\mathrm{rad/m}$ |
| wavelength | $\lambda = 2\pi/k$ | distance between successive crests |
| angular frequency | $\omega$ | radians per second |
| period | $T = 2\pi/\omega$ | time for one oscillation at a fixed point |
| frequency | $f = 1/T$ | oscillations per second, in hertz |
| phase | $kx - \omega t + \varphi$ | position in the cycle |

## Two pictures

- **Snapshot** at fixed $t$: a sine curve in $x$ with period $\lambda$.
- **Time history** at fixed $x$: each point performs [simple harmonic motion](../oscillations/harmonic-oscillator.md) with period $T$.

![A harmonic wave as a snapshot in space (period $\lambda$) and as the motion of one point in time (period $T$).](../../../figures/mechanics/mechanical-waves/harmonic-wave.svg)

## Phase velocity

A crest is a point of constant phase, $kx - \omega t = \text{const}$, which moves at

$$
v = \frac{\omega}{k} = \lambda f
$$

In one period the wave advances by one wavelength. For a given medium $v$ is fixed, so higher frequencies have shorter wavelengths.

**Example.** Sound at $440\unit{Hz}$ in air ($v = 343\unit{m/s}$) has $\lambda = 343/440 \approx 0.78\unit{m}$. The same note in water ($v \approx 1480\unit{m/s}$) has $\lambda \approx 3.4\unit{m}$: the frequency is set by the source and does not change when the wave enters another medium; the wavelength does.

## Velocity of the medium

Do not confuse the wave speed with the speed of the medium. For a transverse wave on a string, a point moves with

$$
\frac{\partial y}{\partial t} = -A\omega\cos(kx - \omega t + \varphi)
$$

whose maximum $A\omega$ depends on the amplitude, while $v = \omega/k$ does not.

## Complex notation

It is often convenient to write $y = \mathrm{Re}\left[\tilde A\,e^{i(kx - \omega t)}\right]$ with a complex amplitude $\tilde A = Ae^{i\varphi}$. In three dimensions a plane harmonic wave travelling along the wave vector $\vec k$ is $A\cos(\vec k\cdot\vec r - \omega t)$.
