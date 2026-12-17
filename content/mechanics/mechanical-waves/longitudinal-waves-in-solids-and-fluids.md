---
id: mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids
title: "Longitudinal waves"
summary: "Compression waves in rods and fluids, with speeds sqrt(Y/rho) and sqrt(B/rho)."
prerequisites: [mechanics/mechanical-waves/harmonic-waves]
tags: [waves, sound, elasticity]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 14.1 \"Speed of Sound, Frequency, and Wavelength\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Sound waves\"."
aliases: [onde longitudinali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In a solid rod, a liquid or a gas, a compression travels as a **longitudinal wave**: the particles of the medium move back and forth along the direction of propagation. Sound is the most familiar example.

## Waves in a rod

Let $u(x, t)$ be the displacement along the rod of the material originally at $x$. The strain is $\partial u/\partial x$ and, by Hooke's law, the stress is $Y\,\partial u/\partial x$ with $Y$ the Young's modulus. The net force on a slice of length $\Delta x$ and cross-section $S$ is $S\,Y\,\frac{\partial^2u}{\partial x^2}\Delta x$; its mass is $\rho S\Delta x$. Newton's law gives

$$
\rho\,\frac{\partial^2 u}{\partial t^2} = Y\,\frac{\partial^2 u}{\partial x^2}, \qquad v = \sqrt{\frac{Y}{\rho}}
$$

## Waves in a fluid

A fluid resists compression but not shear, so it carries only longitudinal waves. The stiffness is the **bulk modulus** $B = -V\,\dd p/\dd V$, and

$$
v = \sqrt{\frac{B}{\rho}}
$$

## Speed of sound in a gas

Sound oscillations are fast, so there is no time for heat to flow between compressions and rarefactions: the process is [adiabatic](../../thermodynamics/first-law/adiabatic-process.md), with $B = \gamma p$. For an ideal gas $p/\rho = RT/M$, giving

$$
v = \sqrt{\frac{\gamma p}{\rho}} = \sqrt{\frac{\gamma RT}{M}}
$$

where $M$ is the molar mass. The speed depends on temperature but not on pressure. Newton originally used the isothermal modulus $B = p$ and obtained a value about $15\,\%$ too low; Laplace corrected it with the factor $\gamma$.

**Example.** Air, $\gamma = 1.40$, $M = 0.029\unit{kg/mol}$, $T = 293\unit{K}$: $v = \sqrt{1.40\cdot8.314\cdot293/0.029} \approx 343\unit{m/s}$. In helium ($\gamma = 5/3$, $M = 0.004\unit{kg/mol}$) sound is almost three times faster, which raises the resonant frequencies of the vocal tract and gives the familiar high-pitched voice.

## Typical values

| Medium | $v$ (m/s) |
|---|---|
| air, $20^\circ\mathrm{C}$ | $343$ |
| water | $1480$ |
| steel (rod) | about $5000$ |
| granite | about $6000$ |

## Pressure and displacement

In a harmonic sound wave the displacement $u = u_0\cos(kx - \omega t)$ goes with a pressure variation $\delta p = -B\,\partial u/\partial x = Bku_0\sin(kx - \omega t)$: pressure is a quarter-cycle out of phase with displacement, maximum where the displacement is zero.
