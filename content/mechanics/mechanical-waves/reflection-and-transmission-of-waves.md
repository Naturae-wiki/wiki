---
id: mechanics/mechanical-waves/reflection-and-transmission-of-waves
title: "Reflection and transmission of waves"
summary: "Behaviour of waves at fixed and free ends and at a junction between strings."
prerequisites: [mechanics/mechanical-waves/waves-on-a-string, mechanics/mechanical-waves/superposition-of-waves]
tags: [waves, reflection, impedance]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Reflection and transmission\", \"Inverted and uninverted reflections\", \"Quantitative Treatment of Reflection\" and \"Intensity of reflection\"."
aliases: [riflessione e trasmissione delle onde]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When a wave reaches the end of a string, or a point where the medium changes, part of it is reflected and part transmitted. The amplitudes are fixed by the conditions that the medium stays continuous and that forces balance at the junction.

## Fixed and free ends

- **Fixed end** (string tied to a wall): the displacement must be zero there. The reflected pulse is **inverted**: an upward pulse returns downward.
- **Free end** (string ending on a massless ring sliding on a frictionless rod): the slope must be zero. The reflected pulse is **upright**.

![Reflection of a pulse at a fixed end (inverted) and at a free end (upright).](../../../figures/mechanics/mechanical-waves/reflection-ends.svg)

## Junction between two strings

Two strings with impedances $Z_1 = \sqrt{\mu_1T}$ and $Z_2 = \sqrt{\mu_2T}$ (same tension) are joined at $x = 0$. An incident wave $A_i\,f(t - x/v_1)$ produces a reflected wave $A_r\,f(t + x/v_1)$ and a transmitted wave $A_t\,f(t - x/v_2)$. The conditions at the junction are

- continuity of the string: $A_i + A_r = A_t$;
- balance of transverse forces on the massless junction point: $T\,\partial y/\partial x$ is the same on both sides.

Solving,

$$
r = \frac{A_r}{A_i} = \frac{Z_1 - Z_2}{Z_1 + Z_2}, \qquad t = \frac{A_t}{A_i} = \frac{2Z_1}{Z_1 + Z_2}
$$

- Into a heavier string ($Z_2 > Z_1$): $r < 0$, the reflection is inverted; $Z_2 \to \infty$ is the fixed end.
- Into a lighter string ($Z_2 < Z_1$): $r > 0$, upright reflection; $Z_2 \to 0$ is the free end.
- Equal impedances: no reflection.

## Energy

The fractions of power reflected and transmitted are

$$
R = r^2 = \left(\frac{Z_1 - Z_2}{Z_1 + Z_2}\right)^2, \qquad \mathcal T = \frac{Z_2}{Z_1}\,t^2 = \frac{4Z_1Z_2}{(Z_1 + Z_2)^2}, \qquad R + \mathcal T = 1
$$

**Example.** A wave passing from a string to one four times as heavy ($Z_2 = 2Z_1$): $r = -1/3$, $R = 1/9$: about $11\,\%$ of the power is reflected.

## Impedance matching

Reflection is avoided when impedances match. Ultrasound imaging uses a gel between the probe and the skin because the impedance mismatch with air would reflect almost all the energy. Antireflection coatings on lenses, the horn of a trumpet and the transformer in an audio amplifier all match impedances. The same formulas, with the appropriate impedances, describe sound at the boundary of two materials and light at the surface of glass.
