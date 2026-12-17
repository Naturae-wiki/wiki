---
id: analysis/fourier-analysis-and-transforms/sampling-theorem
title: Sampling theorem
summary: A band-limited signal is fully determined by samples taken above the Nyquist rate.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [sampling, nyquist, signal-processing]
aliases: [teorema del campionamento, teorema di Nyquist-Shannon]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The sampling theorem (Nyquist–Shannon) states that a continuous signal containing no frequencies above a limit $B$ can be reconstructed exactly from its values at equally spaced instants, provided they are close enough. It underlies digital recording, oscilloscopes and every numerical simulation that represents a continuous field on a grid.

## Statement

Let $f(t)$ be a function whose [Fourier transform](fourier-transform.md) $\hat f(\omega)$ vanishes for $|\omega|>\omega_B=2\pi B$, where $B$ is the bandwidth in hertz. If $f$ is sampled at intervals $\Delta t=1/f_s$ with sampling rate $f_s>2B$ (or $f_s=2B$ with some care about the end points), then

$$
f(t)=\sum_{n=-\infty}^{\infty} f(n\,\Delta t)\;\mathrm{sinc}\!\left(\frac{t-n\,\Delta t}{\Delta t}\right),\qquad \mathrm{sinc}(x)=\frac{\sin \pi x}{\pi x}.
$$

The critical rate $2B$ is the Nyquist rate. The quantity $f_s/2$ is the Nyquist frequency, the highest frequency that can be represented.

## Why it works

Multiplying $f(t)$ by a comb of delta functions at spacing $\Delta t$ samples it. By the [convolution](convolution.md) theorem the transform of the sampled signal is the original $\hat f$ convolved with a comb in frequency space, that is, $\hat f$ repeated at every multiple of $\omega_s=2\pi f_s$:

$$
\hat f_\text{sampled}(\omega)=\frac{1}{\Delta t}\sum_{m=-\infty}^{\infty}\hat f(\omega-m\omega_s).
$$

If $\omega_s>2\omega_B$ the copies do not overlap, so a rectangular filter of width $\omega_s$ isolates the central copy and restores $\hat f$. Applying that filter in the time domain means convolving the samples with the inverse transform of a rectangle, which is the $\mathrm{sinc}$ function above. If $\omega_s<2\omega_B$ the copies overlap and information is irretrievably mixed: this is aliasing.

## Worked example: aliasing

A tone of frequency $f_0=5\unit{kHz}$ has bandwidth $B=5\unit{kHz}$, so it needs $f_s>10\unit{kHz}$. Suppose it is sampled at $f_s=8\unit{kHz}$ instead. The sampled values are indistinguishable from those of a tone at the alias frequency

$$
f_\text{alias}=|f_0-m f_s|\quad\text{with }m\text{ chosen so that }f_\text{alias}\le f_s/2 ,
$$

which here is $|5-8|\unit{kHz}=3\unit{kHz}$. Check: $\cos(2\pi\cdot5000\cdot n/8000)=\cos(2\pi\cdot 5n/8)$ and $\cos(2\pi\cdot3n/8)$ agree for all integers $n$, since $5/8=1-3/8$ and cosine is even and $2\pi$-periodic. With $f_s=12\unit{kHz}>10\unit{kHz}$ no such ambiguity occurs.

## Limits and practice

A signal limited in time cannot also be strictly limited in frequency, so real signals are first passed through an anti-aliasing low-pass filter. Sampling is the dual of the Fourier series: a signal confined to $|t|<T/2$ is determined by the discrete frequency samples at spacing $1/T$. In physics, sampling governs the choice of time step when analysing oscillations (at least two points per period) and of the lattice spacing in a numerical field simulation (a lattice of spacing $a$ represents wavenumbers only up to $\pi/a$).
