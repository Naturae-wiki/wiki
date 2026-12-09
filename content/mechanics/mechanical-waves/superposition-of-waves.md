---
id: mechanics/mechanical-waves/superposition-of-waves
title: "Superposition of waves"
summary: "The superposition principle for linear waves and constructive and destructive interference."
prerequisites: [mechanics/mechanical-waves/harmonic-waves]
tags: [waves, superposition, interference]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Wave Motion\": the superposition principle."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 13.3 \"Wave Interaction: Superposition and Interference\"."
aliases: [sovrapposizione delle onde, principio di sovrapposizione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When two waves meet in a linear medium, the resulting displacement is the **sum** of the displacements each would produce alone. After passing through each other, each wave continues unchanged. This is the **superposition principle**.

## Why

The [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) is linear: if $y_1$ and $y_2$ are solutions, so is $y_1 + y_2$. Linearity holds for small amplitudes; very intense waves (shock waves, high-power lasers in matter) can be nonlinear.

![Two pulses on a string pass through each other: while they overlap the displacement is the sum; afterwards each continues unchanged.](../../../figures/mechanics/mechanical-waves/pulses-superposition.svg)

## Interference of two harmonic waves

Two waves of the same frequency and amplitude travelling the same way, with a phase difference $\delta$:

$$
A\sin(kx - \omega t) + A\sin(kx - \omega t + \delta) = 2A\cos\frac\delta2\,\sin\left(kx - \omega t + \frac\delta2\right)
$$

The result is a wave of amplitude $2A|\cos(\delta/2)|$:

- **constructive interference**, $\delta = 0, 2\pi, 4\pi, \dots$: amplitude $2A$, intensity four times that of one wave;
- **destructive interference**, $\delta = \pi, 3\pi, \dots$: the waves cancel.

The energy is not destroyed: it is redistributed in space, more where interference is constructive and less where it is destructive.

## Path difference

For two sources emitting in phase, a point at distances $r_1$ and $r_2$ receives waves with phase difference $\delta = k(r_2 - r_1) = 2\pi\,\Delta r/\lambda$. Interference is constructive where $\Delta r = m\lambda$ and destructive where $\Delta r = (m + \frac12)\lambda$, $m$ integer. The resulting pattern of loud and quiet regions around two loudspeakers, or of bright and dark fringes in Young's experiment with light, is the signature of waves.

## Other consequences

- Waves travelling in opposite directions form [standing waves](standing-waves.md).
- Waves of slightly different frequencies give beats ([superposition of harmonic motions](../oscillations/superposition-of-harmonic-motions.md)).
- Superposing many frequencies builds wave packets ([phase and group velocity](phase-and-group-velocity.md)).
- Noise-cancelling headphones produce a wave in antiphase with the incoming noise.
