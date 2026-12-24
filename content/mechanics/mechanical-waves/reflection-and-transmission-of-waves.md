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
Send a pulse along a rope tied to a wall and it comes back upside down. Leave the far end free and it comes back upright. Tie the rope to a thicker one and the pulse splits: part returns, part goes on. The rule behind all three cases is the same. A travelling wave needs a definite ratio between the force it exerts and the speed at which it moves the string. Where the medium changes, the ratio changes, and the incoming wave alone can no longer satisfy both sides. A reflected wave makes up the difference. This page derives how much is reflected and how much transmitted, in amplitude and in power.

## Impedance

Take a string of tension $T$, in newtons, and mass per unit length $\mu$, in $\mathrm{kg/m}$, with transverse displacement $y(x, t)$. At any point, the string on the left pulls the string on the right with the transverse force $F = -T\,\partial y/\partial x$.

A wave travelling to the right has the form $y = f(t - x/v)$, with $v = \sqrt{T/\mu}$ ([waves on a string](waves-on-a-string.md)). Then $\partial y/\partial x = -\frac1v\,\partial y/\partial t$, so

$$
F = \frac Tv\,\frac{\partial y}{\partial t} = Z\,\frac{\partial y}{\partial t}, \qquad Z = \frac Tv = \sqrt{\mu T} .
$$

The constant $Z$, in $\mathrm{kg/s}$, is the **impedance** of the string: the force needed per unit of transverse velocity. A heavy, tight string has a high impedance and is hard to shake. For a wave travelling to the left, $y = g(t + x/v)$, the sign changes: $F = -Z\,\partial y/\partial t$.

## Fixed and free ends

Let the string end at $x = 0$, with the incident wave $f(t - x/v)$ coming from the left and a reflected wave $g(t + x/v)$ going back.

**Fixed end.** The end cannot move: $f(t) + g(t) = 0$ at all times, so $g = -f$. The reflected pulse is **inverted**. The wall supplies the force that does this: while the pulse arrives, the string pulls the wall up, and the wall pulls the string down.

**Free end.** Suppose the string ends in a massless ring sliding without friction on a rod. No transverse force can act on the ring, so the slope there is zero. The slope is $\frac1v[-f'(t) + g'(t)]$, hence $g' = f'$ and $g = f$. The reflected pulse is **upright**. While the two overlap, the end rises to twice the height of the pulse.

![Reflection of a pulse at a fixed end (inverted) and at a free end (upright).](../../../figures/mechanics/mechanical-waves/reflection-ends.svg)

## A junction between two strings

Now join two strings at $x = 0$, with impedances $Z_1 = \sqrt{\mu_1T}$ on the left and $Z_2 = \sqrt{\mu_2T}$ on the right. The tension must be the same on both sides, or the junction would accelerate along the string. An incident wave $A_i\,f(t - x/v_1)$ produces a reflected wave $A_r\,f(t + x/v_1)$ and a transmitted wave $A_t\,f(t - x/v_2)$. All three have the same dependence on time at the junction, so **the frequency does not change**.

Two conditions hold at $x = 0$.

- **The string does not break.** The displacement is the same on both sides: $A_i + A_r = A_t$.
- **The massless junction feels no net force**, or its acceleration would be infinite. The transverse force is the same on both sides. Using $F = \pm Z\,\partial y/\partial t$ for the two directions of travel, $Z_1(A_i - A_r) = Z_2A_t$.

Insert the first equation into the second: $Z_1A_i - Z_1A_r = Z_2A_i + Z_2A_r$. Collecting terms, $(Z_1 - Z_2)A_i = (Z_1 + Z_2)A_r$, so the **amplitude coefficients** for reflection and transmission are

$$
r = \frac{A_r}{A_i} = \frac{Z_1 - Z_2}{Z_1 + Z_2}, \qquad \tau = \frac{A_t}{A_i} = 1 + r = \frac{2Z_1}{Z_1 + Z_2} .
$$

![A pulse before and after it meets a junction. Going into a heavier string of twice the impedance, a third of the height is reflected upside down, and the transmitted pulse is lower, narrower and slower. Going into a lighter string of half the impedance, a third is reflected upright, and the transmitted pulse is taller, wider and faster.](../../../figures/mechanics/mechanical-waves/pulse-at-junction.svg)

**Limiting cases.**

- $Z_2 \to \infty$: $r = -1$ and $\tau = 0$, the fixed end.
- $Z_2 \to 0$: $r = +1$ and $\tau = 2$, the free end, whose height doubles as found above.
- $Z_2 = Z_1$: $r = 0$ and $\tau = 1$. Nothing is reflected.

The transmitted pulse lasts as long as the incident one but travels at a different speed, so its length is multiplied by $v_2/v_1$. The transmitted pulse is never inverted, because $\tau$ is always positive.

## Where the energy goes

The average power of a harmonic wave is $\frac12Z\omega^2A^2$ ([energy transport by waves](energy-transport-by-waves.md)). The frequency is the same for all three waves. Dividing by the incident power gives the fractions reflected and transmitted:

$$
R = r^2 = \left(\frac{Z_1 - Z_2}{Z_1 + Z_2}\right)^2, \qquad
\mathcal T = \frac{Z_2}{Z_1}\,\tau^2 = \frac{4Z_1Z_2}{(Z_1 + Z_2)^2} .
$$

Their sum is

$$
R + \mathcal T = \frac{Z_1^2 - 2Z_1Z_2 + Z_2^2 + 4Z_1Z_2}{(Z_1 + Z_2)^2} = 1 ,
$$

as it must be, since the junction neither stores nor absorbs energy. Exchanging $Z_1$ and $Z_2$ changes the sign of $r$ but leaves $R$ and $\mathcal T$ the same: a boundary reflects the same fraction of the power from either side.

## Worked example

A string with $\mu_1 = 5.0\times10^{-3}\unit{kg/m}$ is tied to one four times as heavy, $\mu_2 = 20\times10^{-3}\unit{kg/m}$, under a tension of $80\unit{N}$. A wave of $100\unit{Hz}$ and amplitude $2.0\unit{mm}$ arrives from the light side.

- Impedances: $Z_1 = \sqrt{0.0050\times80} = 0.632\unit{kg/s}$ and $Z_2 = 1.265\unit{kg/s} = 2Z_1$.
- Speeds: $126\unit{m/s}$ and $63\unit{m/s}$, so the wavelength shrinks from $1.26\unit{m}$ to $0.63\unit{m}$.
- Amplitudes: $r = -\frac13$ and $\tau = \frac23$, so the reflected wave has amplitude $0.67\unit{mm}$, inverted, and the transmitted one $1.33\unit{mm}$.
- Power: the incident wave brings $0.499\unit{W}$. The reflected wave takes $R = \frac19$ of it, $0.055\unit{W}$, and the transmitted wave $\frac89$, $0.444\unit{W}$. The sum is $0.499\unit{W}$.

## Matching impedances

Reflection wastes power and creates echoes, so engineers try to avoid it by making impedances equal, or by changing them gradually over a distance longer than a wavelength. The flared bell of a trumpet is such a gradual change between a narrow tube and the open air. For a single frequency, a layer a quarter of a wavelength thick with impedance $\sqrt{Z_1Z_2}$ also works, because the reflections from its two faces cancel; antireflection coatings on lenses use this idea.

For [sound](../../acoustics/acoustics/acoustic-impedance.md) the relevant impedance is density times wave speed. Water's is about $3600$ times that of air, which gives $\mathcal T \approx 0.0011$: only a thousandth of the power crosses the surface. This is why [ultrasound imaging](../../medical-physics/medical-physics/ultrasound-imaging.md) needs a gel to remove the air between probe and skin.

## Limits and common mistakes

- **A large transmitted amplitude does not mean extra energy.** With $\tau > 1$ the wave is taller, but it moves a lighter string.
- **Adding amplitude coefficients.** $R + \mathcal T = 1$ holds for powers; the amplitudes obey $1 + r = \tau$.
- **Asking which string has the faster waves instead of comparing impedances.** For strings under one tension the two questions are equivalent, but in general a boundary reflects nothing if the impedances match, even when the speeds differ.
- **Signs depend on the quantity described.** In sound, a pressure wave and a displacement wave have opposite reflection signs at the same boundary.
- **Model.** A knot with mass, friction, or waves arriving at an angle need additional terms.

## Connections

The page uses [superposition](superposition-of-waves.md), since incident and reflected waves overlap. When the wave is harmonic this overlap is a [standing wave](standing-waves.md). For light at an angle, see [reflection and refraction](../../optics/geometrical-optics/reflection-and-refraction.md).
