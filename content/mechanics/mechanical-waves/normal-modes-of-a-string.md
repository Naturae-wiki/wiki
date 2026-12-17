---
id: mechanics/mechanical-waves/normal-modes-of-a-string
title: "Normal modes of a string"
summary: "Harmonics of a string fixed at both ends and the general solution as a Fourier series."
prerequisites: [mechanics/mechanical-waves/standing-waves, analysis/fourier-analysis-and-transforms/fourier-series]
tags: [waves, standing-waves, normal-modes, fourier]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 6, sections \"Standing waves\" and \"Standing-wave patterns of air columns\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 14.4 \"Sound Interference and Resonance\"."
aliases: [modi normali di una corda, modi normali di vibrazione di una corda]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A string fixed at both ends can vibrate only in a discrete set of standing-wave patterns, its **normal modes**. Their frequencies are integer multiples of a fundamental: this is why strings produce musical notes.

## Allowed wavelengths

For a string of length $L$ fixed at $x = 0$ and $x = L$, a [standing wave](standing-waves.md) $\sin(kx)\cos(\omega t)$ already has a node at $x = 0$. A node at $x = L$ requires $\sin kL = 0$:

$$
k_n = \frac{n\pi}{L}, \qquad \lambda_n = \frac{2L}{n}, \qquad n = 1, 2, 3, \dots
$$

A whole number of half wavelengths must fit in the string.

## Frequencies

With $v = \sqrt{T/\mu}$ ([waves on a string](waves-on-a-string.md)),

$$
f_n = \frac{nv}{2L} = \frac{n}{2L}\sqrt{\frac{T}{\mu}} = n f_1
$$

The $n = 1$ mode is the **fundamental**; the others are its **harmonics** (overtones). Mode $n$ has $n - 1$ nodes between the ends.

![The first four normal modes of a string fixed at both ends, with frequencies $f_1$, $2f_1$, $3f_1$, $4f_1$.](../../../figures/mechanics/mechanical-waves/string-modes.svg)

Musicians change the pitch by changing $L$ (pressing a string on a fret), $T$ (tuning pegs) or $\mu$ (thicker strings for low notes).

## General motion: Fourier series

Since the wave equation is linear, any motion of the string is a superposition of normal modes:

$$
y(x, t) = \sum_{n=1}^{\infty}\sin\frac{n\pi x}{L}\left(a_n\cos\omega_nt + b_n\sin\omega_nt\right), \qquad \omega_n = \frac{n\pi v}{L}
$$

The coefficients follow from the initial shape and velocity by [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md). A string plucked at its midpoint contains only odd harmonics, with amplitudes falling as $1/n^2$; plucked near an end it is richer in high harmonics, which is why a guitar sounds brighter when played near the bridge. The mix of harmonics is the **timbre**.

## Air columns

The same reasoning applies to sound in pipes. A pipe open at both ends has pressure nodes at both ends: $f_n = nv/(2L)$, all harmonics. A pipe closed at one end has a node at the open end and an antinode of pressure at the closed end: $\lambda_n = 4L/n$ with $n$ **odd**, so only odd harmonics. A clarinet behaves approximately like a closed pipe, a flute like an open one.

## Connection with coupled oscillators

A string is the continuum limit of a chain of masses connected by springs. Its normal modes are the limit of the [normal modes](../oscillations/normal-modes.md) of the chain: a chain of $N$ masses has $N$ modes, the string infinitely many.
