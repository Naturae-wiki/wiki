---
id: mechanics/mechanical-waves/doppler-effect
title: "Doppler effect"
summary: "Frequency shift for moving sources and observers, and the Mach cone."
prerequisites: [mechanics/mechanical-waves/harmonic-waves]
tags: [waves, sound, doppler]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The Doppler Effect\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 14.3 \"Doppler Effect and Sonic Booms\"."
aliases: [effetto Doppler]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When a source of waves and an observer move relative to the medium, the observed frequency differs from the emitted one. The pitch of an ambulance siren drops as it passes: this is the **Doppler effect**.

## Moving source

A source emitting frequency $f$ moves towards the observer at speed $v_s$ through a medium where waves travel at $v$. During one period $T = 1/f$ the source advances $v_sT$, so successive crests ahead of it are closer together:

$$
\lambda' = (v - v_s)\,T
$$

The observer at rest receives them at speed $v$, hence

$$
f' = \frac{v}{v - v_s}\,f
$$

Behind the source, $v_s \to -v_s$ and the frequency is lower.

![Wavefronts from a moving source: crowded ahead (higher frequency), spread out behind (lower frequency).](../../../figures/mechanics/mechanical-waves/doppler-wavefronts.svg)

## Moving observer

An observer moving towards a source at rest with speed $v_o$ meets crests at the rate $(v + v_o)/\lambda$:

$$
f' = \frac{v + v_o}{v}\,f
$$

## General formula

Taking speeds positive when source and observer approach each other:

$$
f' = \frac{v + v_o}{v - v_s}\,f
$$

The two cases are not symmetric: what matters is motion relative to the medium. For $v_s, v_o \ll v$ both give $f'/f \approx 1 + v_\text{rel}/v$.

**Example.** A siren at $700\unit{Hz}$ on a car at $25\unit{m/s}$ ($v = 343\unit{m/s}$): approaching, $f' = 700\cdot343/318 \approx 755\unit{Hz}$; receding, $700\cdot343/368 \approx 652\unit{Hz}$. The drop is more than a whole tone (about $16\,\%$).

## Shock waves and the Mach cone

If $v_s > v$ the source outruns its own waves. The wavefronts pile up on a cone with half-angle

$$
\sin\theta = \frac{v}{v_s} = \frac{1}{\mathrm{Ma}}
$$

where $\mathrm{Ma} = v_s/v$ is the Mach number. The cone carries a sudden pressure jump heard on the ground as a sonic boom. The wake of a boat and the Cherenkov light emitted by fast charged particles in water are analogous.

## Applications

Doppler radar measures the speed of cars and storms; Doppler ultrasound measures blood flow; astronomers measure the motion of stars and galaxies from the shift of spectral lines. For light, there is no medium and the formula is replaced by the relativistic Doppler effect, which depends only on the relative velocity.
