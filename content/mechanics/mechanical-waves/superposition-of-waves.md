---
id: mechanics/mechanical-waves/superposition-of-waves
title: "Superposition of waves"
summary: "The superposition principle for linear waves and constructive and destructive interference."
prerequisites: [mechanics/mechanical-waves/harmonic-waves]
tags: [waves, superposition, interference]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Wave Motion\": the superposition principle."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 13.3 \"Wave Interaction: Superposition and Interference\"."
aliases: [sovrapposizione delle onde, principio di sovrapposizione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two people can talk across a room at the same time, and each voice reaches its listener undamaged by the other. Two ripples on a pond cross and go on as if nothing had happened. While they overlap, however, the water does something new: its height at each point is the **sum** of the heights the two ripples would produce alone. This is the **superposition principle**. It sounds almost too simple to be useful, but it explains how two sounds can produce silence, why instruments have definite notes, and how complicated waves can be taken apart into simple ones.

## The principle and why it holds

**Superposition principle.** If $y_1(x, t)$ and $y_2(x, t)$ are two waves that can each travel alone in a linear medium, then when both are present the disturbance is

$$
y(x, t) = y_1(x, t) + y_2(x, t).
$$

It holds because the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) is linear: the unknown appears only to the first power. Let both waves satisfy it with the same speed $v$. The derivative of a sum is the sum of the derivatives, so

$$
\frac{\partial^2(y_1 + y_2)}{\partial t^2} = \frac{\partial^2y_1}{\partial t^2} + \frac{\partial^2y_2}{\partial t^2} = v^2\frac{\partial^2y_1}{\partial x^2} + v^2\frac{\partial^2y_2}{\partial x^2} = v^2\frac{\partial^2(y_1 + y_2)}{\partial x^2}.
$$

The sum is again a solution. If the medium had a restoring force with a term in $y^2$, the sum would bring in $(y_1 + y_2)^2 = y_1^2 + y_2^2 + 2y_1y_2$. The cross term $2y_1y_2$ means that each wave would feel the other, and the principle would fail.

![Two pulses on a string pass through each other: while they overlap the displacement is the sum; afterwards each continues unchanged.](../../../figures/mechanics/mechanical-waves/pulses-superposition.svg)

What if the second pulse is the first one turned upside down? At one instant the two cancel and the string is perfectly straight. Yet the pulses reappear. The energy has not vanished: displacements cancel at that moment, but velocities do not. The front of the upright pulse and the back of the inverted one move the string the same way, so all the energy is kinetic, and the moving string rebuilds the two pulses.

## Interference of two harmonic waves

Take two [harmonic waves](harmonic-waves.md) of the same amplitude $A$, wavenumber $k$ and angular frequency $\omega$, travelling the same way, with a constant **phase difference** $\delta$ in radians. Use the identity $\sin a + \sin b = 2\sin\frac{a + b}2\cos\frac{a - b}2$ with $a = kx - \omega t + \delta$ and $b = kx - \omega t$:

$$
A\sin(kx - \omega t) + A\sin(kx - \omega t + \delta) = 2A\cos\frac\delta2\,\sin\left(kx - \omega t + \frac\delta2\right).
$$

The sum is a harmonic wave with the same wavelength, frequency and speed. Its amplitude is $2A\,|\cos(\delta/2)|$.

![Two equal waves (solid and dashed, top) and their sum (bottom) for three phase differences. For $\delta = 0$ the sum has amplitude $2A$; for $\delta = 2\pi/3$ it has amplitude $A$, the same as each wave alone; for $\delta = \pi$ the waves cancel.](../../../figures/mechanics/mechanical-waves/interference-phase-difference.svg)

- **Constructive interference**, $\delta = 0, \pm2\pi, \pm4\pi, \dots$: the amplitude is $2A$.
- **Destructive interference**, $\delta = \pm\pi, \pm3\pi, \dots$: the waves cancel.
- **In between**, the amplitude takes every value from $0$ to $2A$.

The intensity of a wave, the power it carries per unit area, is proportional to the square of the amplitude ([energy transport by waves](energy-transport-by-waves.md)). If each wave alone has intensity $I_1$, the sum has

$$
I = 4I_1\cos^2\frac\delta2 = 2I_1(1 + \cos\delta).
$$

It ranges from $0$ to $4I_1$, not $2I_1$. Averaged over all values of $\delta$ the cosine gives zero, leaving $2I_1$, the sum of the two intensities. Interference moves energy from some places to others and does not create or destroy it.

## Path difference

A phase difference often comes from geometry. Two sources that oscillate in step are at distances $r_1$ and $r_2$ from a point. The phase of each wave falls by $2\pi$ for each wavelength travelled, so there

$$
|\delta| = k\,|r_2 - r_1| = \frac{2\pi\,\Delta r}{\lambda}, \qquad \Delta r = |r_2 - r_1| .
$$

With $m = 0, 1, 2, \dots$, interference is constructive where $\Delta r = m\lambda$ and destructive where $\Delta r = (m + \frac12)\lambda$.

**Check.** At equal distances $\Delta r = 0$, and the waves always reinforce, whatever the wavelength. By the triangle inequality $\Delta r$ is never larger than the distance between the sources. If they are less than one wavelength apart, $\Delta r = \lambda$ is therefore impossible, and the only maximum is the one with $m = 0$.

## Worked example: two loudspeakers

Two loudspeakers $2.00\unit{m}$ apart emit the same tone in phase. You stand $r_1 = 4.00\unit{m}$ straight in front of one of them. The speed of sound is $343\unit{m/s}$.

**Path difference.** The other speaker is at $r_2 = \sqrt{4.00^2 + 2.00^2} = 4.472\unit{m}$, so $\Delta r = 0.472\unit{m}$.

**Which tones are quiet?** The condition $\Delta r = (m + \frac12)\lambda$, with $\lambda = v/f$, gives $f = (m + \frac12)\,v/\Delta r$. The first two values are $363\unit{Hz}$ and $1090\unit{Hz}$.

**Which is loud?** $\Delta r = \lambda$ at $f = 343/0.472 = 726\unit{Hz}$.

**What about $850\unit{Hz}$?** Here $\lambda = 0.4035\unit{m}$ and $\Delta r/\lambda = 1.170$, so $\delta = 7.35\unit{rad}$ and the amplitude is $2A\,|\cos3.68| = 1.72A$, treating the two waves as equally strong.

**How quiet is quiet?** The amplitude of sound from a small source falls as $1/r$, so the two waves are not quite equal. Compared with a loud spot, the amplitude left over is

$$
\frac{1/r_1 - 1/r_2}{1/r_1 + 1/r_2} = \frac{r_2 - r_1}{r_2 + r_1} = 0.056,
$$

which is $0.3\,\%$ in intensity. In a real room, echoes from the walls fill in the silence much more than this. Noise-cancelling headphones rely on the same effect on purpose: they emit a copy of the incoming noise with $\delta = \pi$, matched in amplitude at the ear.

## When interference is not seen

Two lamps lighting a wall do not make fringes. The waves still add at every instant, but $\delta$ jumps at random very many times during the time the eye needs to respond, so $\cos\delta$ averages to zero and the intensities simply add. Such sources are **incoherent**. Steady interference needs **coherent** waves: the same frequency and a phase difference that stays constant. Splitting one wave into two, as in Young's double-slit experiment with light, is the usual way to obtain them.

## Common mistakes and limits

- **Adding intensities or energies.** Displacements add, with their signs. Squares are taken afterwards. Intensities add only for incoherent waves.
- **Thinking waves bounce off or damage each other.** In a linear medium each passes through unchanged; interference exists only where they overlap.
- **Forgetting the initial phases.** The path rule assumes sources in step. If they are in antiphase, loud and quiet places are exchanged.
- **Using the principle for strong waves.** It rests on a linear equation, valid for small disturbances. Breaking water waves do not obey it, nor do shock waves and the other cases of [nonlinear acoustics](../../acoustics/acoustics/nonlinear-acoustics.md).

## Connections

The principle builds on [harmonic waves](harmonic-waves.md) and mirrors the [superposition of harmonic motions](../oscillations/superposition-of-harmonic-motions.md) at a single point, where two slightly different frequencies give beats. Waves in opposite directions form [standing waves](standing-waves.md). Many nearby frequencies form a packet, described in [phase and group velocity](phase-and-group-velocity.md). In optics, the [Huygens–Fresnel principle](../../optics/wave-optics/huygens-fresnel-principle.md) explains diffraction as the superposition of many small waves.
