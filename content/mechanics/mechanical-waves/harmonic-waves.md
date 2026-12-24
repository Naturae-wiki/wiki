---
id: mechanics/mechanical-waves/harmonic-waves
title: "Harmonic waves"
summary: "Sinusoidal waves: amplitude, wavelength, wavenumber, frequency and phase velocity."
prerequisites: [mechanics/mechanical-waves/wave-motion]
tags: [waves, periodic-waves]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 13.2 \"Wave Properties: Speed, Amplitude, Frequency, and Period\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Periodic Waves\"."
aliases: [onde armoniche]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hold the end of a long rope and move your hand up and down steadily. A train of equal crests and troughs runs away from you, and every point of the rope repeats the motion of your hand a little later. If the hand performs simple harmonic motion, the rope takes the shape of a sine curve. This is a **harmonic wave**. It is the simplest wave that repeats, and it is more than an example: any reasonable wave shape can be built by adding harmonic waves, so knowing how one behaves goes a long way towards knowing them all.

## From a travelling shape to a sine wave

A shape that moves to the right at speed $v$ has the form $f(x - vt)$, as shown in [wave motion](wave-motion.md). Choose for $f$ a sine of amplitude $A$ that repeats after a length $\lambda$. The sine repeats when its argument grows by $2\pi$, so $x$ must be multiplied by $2\pi/\lambda$:

$$
y(x, t) = A\sin\left[\frac{2\pi}{\lambda}(x - vt) + \varphi\right] = A\sin(kx - \omega t + \varphi),
$$

with

$$
k = \frac{2\pi}{\lambda}, \qquad \omega = \frac{2\pi v}{\lambda} = kv.
$$

| Quantity | Symbol | Meaning | SI unit |
|---|---|---|---|
| amplitude | $A$ | maximum displacement | that of $y$ |
| wavelength | $\lambda$ | distance between successive crests | $\mathrm{m}$ |
| wavenumber | $k = 2\pi/\lambda$ | phase per unit length | $\mathrm{rad/m}$ |
| period | $T = 2\pi/\omega$ | time for one oscillation at a fixed point | $\mathrm{s}$ |
| frequency | $f = 1/T$ | oscillations per second | $\mathrm{Hz}$ |
| angular frequency | $\omega = 2\pi f$ | phase per unit time | $\mathrm{rad/s}$ |
| initial phase | $\varphi$ | phase at $x = 0$, $t = 0$ | $\mathrm{rad}$ |

The whole argument $kx - \omega t + \varphi$ is the **phase**: it says where in its cycle the wave is. A wave travelling towards $-x$ has $kx + \omega t$ instead.

## Two pictures of the same wave

The function $y(x, t)$ depends on two variables, and fixing one of them gives two different graphs.

- **Snapshot**, $t$ fixed: a photograph of the wave. The curve in $x$ repeats after $\lambda$.
- **Time history**, $x$ fixed: the record of a single point. It performs [simple harmonic motion](../oscillations/harmonic-oscillator.md) that repeats after $T$.

![A harmonic wave as a snapshot in space (period $\lambda$) and as the motion of one point in time (period $T$).](../../../figures/mechanics/mechanical-waves/harmonic-wave.svg)

The two graphs look alike, so always read the label on the horizontal axis: the distance between crests is a length in the first and a time in the second.

All points oscillate with the same amplitude and frequency, but not in step. At the same instant, two points a distance $\Delta x$ apart differ in phase by $k\,\Delta x = 2\pi\,\Delta x/\lambda$. Points one wavelength apart move together; points half a wavelength apart move oppositely.

## Phase velocity

Follow one crest. It is a point of constant phase, so $kx - \omega t = \text{const}$. Differentiating with respect to time gives $k\,\dd x/\dd t - \omega = 0$, and the crest moves at the **phase velocity**

$$
v = \frac{\omega}{k} = \frac{2\pi f}{2\pi/\lambda} = \lambda f .
$$

The figure shows the same result without calculus: in one period the pattern advances by exactly one wavelength, so $v = \lambda/T$.

![A harmonic wave at five instants a quarter of a period apart. The crest marked by a circle moves right along the dashed line and covers one wavelength $\lambda$ in one period $T$. The square marks the medium at a fixed position: in the same time it goes down, back, up and back once.](../../../figures/mechanics/mechanical-waves/harmonic-wave-crest.svg)

**Check with the wave equation.** Two derivatives in time multiply the sine by $-\omega^2$ and two in space by $-k^2$. The [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) $\partial^2y/\partial t^2 = v^2\,\partial^2y/\partial x^2$ then requires $\omega^2 = v^2k^2$, in agreement with $v = \omega/k$.

**Check of units.** $[\omega/k] = (\mathrm{rad/s})/(\mathrm{rad/m}) = \mathrm{m/s}$.

## Velocity of the medium

A point of a string carrying a transverse wave has the velocity and acceleration

$$
\frac{\partial y}{\partial t} = -A\omega\cos(kx - \omega t + \varphi), \qquad
\frac{\partial^2 y}{\partial t^2} = -A\omega^2\sin(kx - \omega t + \varphi) = -\omega^2y .
$$

The largest speed of the medium is $A\omega$. It grows with the amplitude, while the phase velocity does not depend on it. Their ratio, $A\omega/(\omega/k) = Ak$, is the largest slope of the wave. On a string it must be much less than one for the simple theory to hold, so the medium always moves much more slowly than the wave.

## Worked example: reading a wave

A transverse wave on a string is given, in SI units, by $y = 0.0030\sin(8.0x - 400t)$.

- **Direction**: $x$ and $t$ have opposite signs, so it travels towards $+x$.
- **Wavelength and frequency**: $\lambda = 2\pi/8.0 = 0.785\unit{m}$; $f = 400/2\pi = 63.7\unit{Hz}$; $T = 15.7\unit{ms}$.
- **Phase velocity**: $v = 400/8.0 = 50\unit{m/s}$. Check: $\lambda f = 0.785\times63.7 = 50\unit{m/s}$.
- **Greatest speed of the string**: $A\omega = 0.0030\times400 = 1.2\unit{m/s}$.
- **Greatest acceleration**: $A\omega^2 = 480\unit{m/s^2}$, about $49$ times the acceleration of gravity, although the string moves by only $3\unit{mm}$.
- **Phase difference** between points $0.10\unit{m}$ apart: $8.0\times0.10 = 0.80\unit{rad} = 46^\circ$.

At $x = 0.50\unit{m}$ and $t = 0.012\unit{s}$ the phase is $4.0 - 4.8 = -0.8\unit{rad}$. So $y = 3.0\sin(-0.8) = -2.15\unit{mm}$, and the velocity is $-1.2\cos(-0.8) = -0.84\unit{m/s}$: the point is below the axis and still going down.

**Changing medium.** The source fixes the frequency and the medium fixes the speed; the wavelength follows from both. Sound of $440\unit{Hz}$ has $\lambda = 343/440 = 0.78\unit{m}$ in air and $\lambda = 1480/440 = 3.4\unit{m}$ in water. The frequency stays the same across the boundary, because the two sides move together there.

## Complex and three-dimensional forms

Sums of sines are easier with complex exponentials. Since $\sin\theta = \mathrm{Re}(-i\,e^{i\theta})$,

$$
y = \mathrm{Re}\left[\tilde A\,e^{i(kx - \omega t)}\right], \qquad \tilde A = -i\,A\,e^{i\varphi}.
$$

If the wave is written with a cosine instead, the factor $-i$ disappears and $\tilde A = Ae^{i\varphi}$. One complex number holds both the amplitude, $|\tilde A| = A$, and the initial phase.

In three dimensions a **plane harmonic wave** is $A\cos(\vec k\cdot\vec r - \omega t)$. The *wave vector* $\vec k$ points in the direction of travel and has magnitude $2\pi/\lambda$. The surfaces of constant phase are planes at right angles to $\vec k$.

## Common mistakes and limits

- **Using $\lambda f$ for the speed of the medium.** It is the speed of the crests; the medium moves at up to $A\omega$.
- **Confusing $f$ and $\omega$.** They differ by $2\pi$: a factor of about six in every answer.
- **Thinking that a higher frequency makes the wave faster.** In a given non-dispersive medium it only makes the wavelength shorter. In a *dispersive* medium $v$ does depend on frequency, and the [group velocity](phase-and-group-velocity.md) is needed too.
- **Forgetting that it is an idealization.** A true harmonic wave has no beginning and no end. Real wave trains are finite, and contain a range of frequencies: the shorter the train, the wider the range. A train of many wavelengths, such as a held note, is described very well by a single frequency.

## Connections

This page builds on [wave motion](wave-motion.md). Next, [waves on a string](waves-on-a-string.md) derives $v$ from Newton's laws, and [superposition of waves](superposition-of-waves.md) adds two harmonic waves. The claim that sines build every other shape is made precise by [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) and the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md).
