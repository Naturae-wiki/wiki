---
id: mechanics/mechanical-waves/wave-motion
title: "Wave motion"
summary: "Waves as travelling disturbances, f(x - vt), with transverse and longitudinal waves."
prerequisites: [mechanics/oscillations/harmonic-oscillator]
tags: [waves]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Wave Motion\": superposition, the medium is not transported."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 13.1 \"Types of Waves\": transverse and longitudinal waves."
aliases: [moto ondulatorio, onde]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **wave** is a disturbance that travels through a medium, carrying energy and momentum from one place to another while the medium itself only moves back and forth around its rest position.

## Travelling disturbances

Let $y(x, t)$ describe the disturbance at position $x$ and time $t$: the sideways displacement of a string, the excess pressure in a gas. A shape $f$ that moves without changing at speed $v$ in the $+x$ direction is

$$
y(x, t) = f(x - vt)
$$

since the value of $y$ at $x$ and $t$ equals the value at $x - v\,\Delta t$ a time $\Delta t$ earlier. A wave moving in the $-x$ direction is $g(x + vt)$.

![A pulse $f(x - vt)$ keeps its shape and moves to the right by $v\,\Delta t$ in a time $\Delta t$.](../../../figures/mechanics/mechanical-waves/travelling-pulse.svg)

## The medium is not transported

Each piece of the medium oscillates locally. A cork on a pond bobs up and down as ripples pass; it is not carried along. What travels is the pattern, and with it energy.

## Transverse and longitudinal waves

- **Transverse**: the medium moves perpendicular to the direction of propagation. Waves on a string, the S waves of earthquakes, electromagnetic waves (where fields, not matter, oscillate).
- **Longitudinal**: the medium moves along the direction of propagation, in compressions and rarefactions. Sound in air, the P waves of earthquakes.
- Some waves are mixed: on the surface of water each particle moves in a roughly circular path.

## Wave speed

The speed depends on the medium, not on the source. For mechanical waves it is set by the competition between a restoring "stiffness" and the "inertia" of the medium:

$$
v \sim \sqrt{\frac{\text{elastic property}}{\text{inertial property}}}
$$

for example $\sqrt{T/\mu}$ for a [string](waves-on-a-string.md), $\sqrt{B/\rho}$ for [sound in a fluid](longitudinal-waves-in-solids-and-fluids.md).

## The wave equation

Both $f(x - vt)$ and $g(x + vt)$, and any sum of them, satisfy the one-dimensional [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md)

$$
\frac{\partial^2 y}{\partial t^2} = v^2\frac{\partial^2 y}{\partial x^2}
$$

Conversely, d'Alembert showed that every solution has this form. Because the equation is linear, waves obey the [superposition principle](superposition-of-waves.md).

## Classes of waves

Waves in mechanics (strings, sound, water, seismic waves) are the first examples. The same mathematics describes electromagnetic waves, and, with complex amplitudes, the wave functions of quantum mechanics.
