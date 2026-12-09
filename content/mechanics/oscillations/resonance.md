---
id: mechanics/oscillations/resonance
title: Resonance
summary: The large amplitude response of an oscillator driven near its natural frequency.
prerequisites: [mechanics/oscillations/driven-oscillator]
tags: [oscillations, resonance, quality-factor]
aliases: [risonanza]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Light and Matter
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: "Resonance section: amplitude at resonance proportional to Q, and width of the resonance proportional to f0/Q, checked."
---

Resonance is the strong response of an oscillator when the driving frequency is close to its natural frequency. It is the reason a child on a swing is pushed once per cycle, and why radios can select one station.

## Amplitude response

For a mass $m$ with natural frequency $\omega_0 = \sqrt{k/m}$ and damping rate $\beta = b/2m$, driven by $F_0\cos\omega t$, the steady-state amplitude found in the [driven oscillator](driven-oscillator.md) is

$$
A(\omega) = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + 4\beta^2\omega^2}} .
$$

Setting $\dd A/\dd\omega = 0$ shows that for $\beta<\omega_0/\sqrt2$ the maximum occurs at the amplitude resonance frequency

$$
\omega_r = \sqrt{\omega_0^2 - 2\beta^2}, \qquad A_\text{max} = \frac{F_0/m}{2\beta\sqrt{\omega_0^2-\beta^2}} .
$$

For weak damping, $\beta\ll\omega_0$, the peak sits at $\omega_r\approx\omega_0$ and $A_\text{max}\approx F_0/(2m\beta\omega_0)$. The peak height shrinks as damping grows and disappears entirely for $\beta\ge\omega_0/\sqrt2$, where $A$ decreases monotonically from its static value $F_0/k$.

## Quality factor and bandwidth

With the quality factor $Q = \omega_0/(2\beta)$, the amplitude at $\omega_0$ relative to the static displacement $F_0/k$ is

$$
\frac{A(\omega_0)}{F_0/k} = \frac{\omega_0^2}{2\beta\omega_0} = Q .
$$

So $Q$ is the resonant amplification factor. The mean power absorbed from the drive is $\langle P\rangle = \tfrac12 b\omega^2A^2$, which peaks sharply near $\omega_0$. Its full width at half maximum (FWHM), for $Q\gg1$, is

$$
\Delta\omega \approx 2\beta = \frac{\omega_0}{Q}.
$$

A high $Q$ therefore means a tall, narrow resonance: the response is large only for drive frequencies within a fraction $1/Q$ of $\omega_0$. Limiting case: for $Q\to\infty$ (no damping) the amplitude at $\omega_0$ diverges, and the displacement grows linearly in time instead, $x\sim (F_0/2m\omega_0)\,t\sin\omega_0t$.

**Example.** Take $m = 0.5\unit{kg}$, $k = 200\unit{N/m}$, $b = 0.1\unit{kg/s}$, so $\omega_0 = 20\unit{rad/s}$, $\beta = 0.1\unit{s^{-1}}$ and $Q = 100$. A force of amplitude $F_0 = 0.1\unit{N}$ would produce $F_0/k = 0.5\unit{mm}$ if applied slowly, but at $\omega = \omega_0$ it produces $A = QF_0/k = 5\unit{cm}$. The resonance width is $\Delta\omega\approx 0.2\unit{rad/s}$, i.e. $1\%$ of $\omega_0$: a drive at $\omega = 21\unit{rad/s}$ (just $5\%$ off) gives $A = 0.2/\sqrt{(400-441)^2 + 4(0.01)(441)} = 0.2/\sqrt{1681+17.6} \approx 4.9\unit{mm}$, ten times smaller than at resonance. The peak shift is tiny: $\omega_r = \sqrt{400 - 0.02} \approx 19.9995\unit{rad/s}$.

## Role of resonance

Resonance appears in mechanical structures (bridges, buildings, engine mounts), where it must be avoided or damped, and in circuits (tuned $LC$ stages with $Q$ of hundreds), in lasers, in atomic and nuclear absorption lines, and in quantum systems driven by oscillating fields. In each case the mathematics is that of this page: a peak of height proportional to $Q$ and width proportional to $\omega_0/Q$. The time to build up the full amplitude is about $1/\beta = 2Q/\omega_0$, so sharper resonances also take longer to respond.
