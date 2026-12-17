---
id: mechanics/oscillations/quality-factor
title: "Quality factor"
summary: "Q as energy stored over energy lost per radian, linked to the width of the resonance curve."
prerequisites: [mechanics/oscillations/resonance]
tags: [oscillations, damping, resonance]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Energy Lost From Vibrations\" and \"Statement 4: FWHM related to $Q$\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"The quality factor\"."
aliases: [fattore di qualità, fattore Q]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **quality factor** $Q$ measures how weakly an oscillator is damped. A high-$Q$ oscillator rings for many cycles and responds to driving only in a narrow band of frequencies.

## Definition

$$
Q = 2\pi\,\frac{\text{energy stored}}{\text{energy lost per cycle}}
$$

For the [damped oscillator](damped-oscillator.md) $m\ddot x + b\dot x + kx = 0$, with $\omega_0 = \sqrt{k/m}$ and $\gamma = b/m$, in the weak-damping limit,

$$
Q = \frac{\omega_0}{\gamma} = \frac{\sqrt{mk}}{b}
$$

## Meaning in the free motion

The energy decays as $E(t) = E_0e^{-\gamma t}$, so the time constant for energy is $\tau = 1/\gamma = Q/\omega_0$. In this time the oscillator completes $Q/(2\pi)$ cycles. Roughly:

- the amplitude falls by a factor $e$ after about $Q/\pi$ cycles;
- $Q = 1/2$ is critical damping: no oscillation at all.

## Meaning in the driven motion

Near [resonance](resonance.md), the steady-state energy of a driven oscillator as a function of the driving frequency is a peak of **full width at half maximum**

$$
\Delta\omega = \gamma = \frac{\omega_0}{Q}
$$

A high-$Q$ oscillator is sharply tuned. Its amplitude at resonance is $Q$ times the static displacement $F_0/k$ produced by the same force applied slowly.

![Resonance curves for $Q = 2, 5, 20$: higher quality factors give taller and narrower peaks, of width $\omega_0/Q$.](../../../figures/mechanics/oscillations/quality-factor.svg)

## Typical values

| Oscillator | $Q$ |
|---|---|
| car suspension with good shock absorbers | about 1 |
| guitar string | $10^3$ |
| tuning fork | $10^3$ – $10^4$ |
| quartz crystal in a watch | $10^4$ – $10^6$ |
| superconducting microwave cavity | up to $10^{11}$ |

**Example.** A tuning fork at $440\unit{Hz}$ that keeps sounding audibly for about $10\unit{s}$ (energy falling by, say, $e^{-5}$) has $\gamma \approx 0.5\unit{s^{-1}}$ and $Q = 2\pi\cdot440/0.5 \approx 5500$.

## Measuring Q

From the decay: count the cycles $N_e$ it takes for the amplitude to drop by a factor $e$; then $Q \approx \pi N_e$. From the response: measure the width of the resonance peak; then $Q = \omega_0/\Delta\omega$.
