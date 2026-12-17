---
id: mechanics/mechanical-waves/phase-and-group-velocity
title: "Phase and group velocity"
summary: "Wave packets in dispersive media and the velocity at which they travel."
prerequisites: [mechanics/mechanical-waves/superposition-of-waves]
tags: [waves, dispersion, wave-packets]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Dispersive Waves\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 13, section \"Dispersive waves\"."
aliases: [velocità di fase e velocità di gruppo, velocità di fase, velocità di gruppo]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In many media the wave speed depends on the frequency: the medium is **dispersive**. A pulse, made of many frequencies, then travels at a speed different from that of its individual crests, and changes shape as it goes.

## Dispersion relation

A medium is characterized by its **dispersion relation** $\omega(k)$. Non-dispersive media have $\omega = vk$; examples of dispersive ones:

- deep-water gravity waves: $\omega = \sqrt{gk}$;
- a string with bending stiffness: $\omega^2 = (T/\mu)k^2 + \alpha k^4$;
- quantum matter waves of a free particle: $\omega = \hbar k^2/(2m)$.

## Two velocities

- **Phase velocity**, the speed of crests of a single harmonic wave: $v_\text{p} = \omega/k$.
- **Group velocity**, the speed of the envelope of a wave packet, and of the energy it carries:

$$
v_\text{g} = \frac{\dd\omega}{\dd k}
$$

## Derivation with two waves

Superpose two waves with nearby $(k_1, \omega_1)$ and $(k_2, \omega_2)$:

$$
\cos(k_1x - \omega_1t) + \cos(k_2x - \omega_2t) = 2\cos\left(\frac{\Delta k}{2}x - \frac{\Delta\omega}{2}t\right)\cos(\bar kx - \bar\omega t)
$$

The carrier, with the mean wavenumber and frequency, moves at $\bar\omega/\bar k$; the envelope moves at $\Delta\omega/\Delta k \to \dd\omega/\dd k$.

![A wave packet in a dispersive medium: the crests move at the phase velocity, the envelope at the group velocity.](../../../figures/mechanics/mechanical-waves/group-velocity.svg)

## Example: ocean waves

For deep-water waves $v_\text{p} = \sqrt{g/k}$ and $v_\text{g} = \frac12\sqrt{g/k} = \frac12 v_\text{p}$. Individual crests run forward through a group of waves, appear at its back, grow, and die out at its front. Long-wavelength swell travels faster than short waves, which is why swell from a distant storm reaches the coast before the shorter, choppier waves.

## Spreading of pulses

Because each frequency travels at a different speed, a pulse in a dispersive medium spreads out. In optical fibres this dispersion limits the rate at which pulses can be sent; in quantum mechanics it makes the wave packet of a free particle spread with time.

## Limits

The group velocity is the speed of energy and information only where the packet keeps its shape, i.e. where absorption is weak. Near absorption lines in optics $\dd\omega/\dd k$ can exceed $c$ or even be negative, without violating relativity: the front of a signal never travels faster than $c$.
