---
id: control-engineering/digital-and-nonlinear-control/describing-functions
title: "Describing functions and relay control"
summary: "Predicting limit cycles caused by relays, saturation and backlash by approximating a nonlinearity with its first harmonic."
prerequisites: [control-engineering/classical-control/nyquist-stability-criterion, mechanics/nonlinear-dynamics-and-chaos/limit-cycles]
tags: [control, nonlinear-control, limit-cycle, relay]
aliases: ["funzione descrittiva", "metodo del primo armonico", "controllo a relè"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Describing function"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Describing_function
    license: CC-BY-SA-4.0
    note: "Checked: quasi-linearisation with amplitude-dependent gain, low-pass assumption, use for limit cycles, possible failures. The page gives no relay or saturation formulas."
---

A thermostat with only two states, on and off, cannot hold a temperature still. It overshoots, switches, undershoots and switches again, in a steady rhythm. The loop has settled on a [limit cycle](../../mechanics/nonlinear-dynamics-and-chaos/limit-cycles.md), an oscillation whose size and period belong to the loop itself. Linear theory cannot predict it, because a relay has no fixed gain: a small input and a large input give the same output. The **describing function** repairs this with an approximation. Suppose the input of the relay is a sine wave, keep only the sine wave of the same frequency in its output, and call the ratio of the two the gain. This gain depends on the amplitude, and the amplitude at which the loop just sustains itself is the amplitude of the oscillation.

## Definition

Place a nonlinear element in front of a linear plant $G(s)$, in a loop with negative feedback and zero reference. Let the input of the element be $e = A\sin\omega t$, with amplitude $A > 0$ and angular frequency $\omega$ in $\mathrm{rad/s}$. Its output $u$ is periodic, so it has a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md). For an element that treats positive and negative inputs alike the mean is zero. The first harmonic is $b_1\sin\omega t + a_1\cos\omega t$, with

$$
b_1 = \frac1\pi\int_0^{2\pi}u\,\sin\phi\,\dd\phi, \qquad
a_1 = \frac1\pi\int_0^{2\pi}u\,\cos\phi\,\dd\phi, \qquad \phi = \omega t .
$$

The describing function is the complex ratio of this harmonic to the input,

$$
N(A) = \frac{b_1 + \mathrm{j}a_1}{A} ,
$$

where $\mathrm{j}$ is the imaginary unit. It has the units of $u/e$. For a linear gain $k$ it is $N = k$. For elements without memory $a_1 = 0$ and $N$ is real; an element with memory, such as backlash, also shifts the phase.

The approximation is good when the plant is a **low-pass filter**. The higher harmonics of $u$ are then weak by the time they come round to $e$, and the assumption that $e$ is a sine wave is consistent with itself.

## Three common elements

**Relay.** The output is $+M$ for $e > 0$ and $-M$ for $e < 0$. Both half-periods contribute the same amount:

$$
b_1 = \frac2\pi\int_0^\pi M\sin\phi\,\dd\phi = \frac{4M}{\pi}, \qquad N(A) = \frac{4M}{\pi A} .
$$

A small input sees a very large gain, a large input a small one.

**Saturation.** The output is $ke$ for $|e| \le \delta$ and stays at $\pm k\delta$ beyond. For $A \le \delta$, $N = k$. For $A > \delta$ the limit is reached at the phase $\alpha = \arcsin(\delta/A)$. By symmetry four times a quarter-period is enough:

$$
b_1 = \frac{4k}{\pi}\left[\int_0^\alpha A\sin^2\phi\,\dd\phi + \int_\alpha^{\pi/2}\delta\sin\phi\,\dd\phi\right]
= \frac{4k}{\pi}\left[\frac A2\left(\alpha - \sin\alpha\cos\alpha\right) + \delta\cos\alpha\right].
$$

Insert $\delta = A\sin\alpha$ and divide by $A$:

$$
N(A) = \frac{2k}{\pi}\left(\alpha + \sin\alpha\cos\alpha\right), \qquad \sin\alpha = \frac\delta A .
$$

The gain falls from $k$ towards zero as $A$ grows. At $A = 2\delta$ it is $0.61\,k$.

**Backlash.** In a pair of gears with total play $2\beta$, the driven wheel stands still while the driving one crosses the gap after each reversal. If the driven wheel stops as soon as it is not pushed, integrating its flat-topped waveform for $A > \beta$ gives

$$
N(A) = \frac12\left[1 + \frac2\pi\left(\arcsin x + x\sqrt{1-x^2}\right)\right] - \mathrm{j}\,\frac{4\beta}{\pi A}\left(1 - \frac\beta A\right), \qquad x = 1 - \frac{2\beta}{A} .
$$

The imaginary part is negative, so backlash adds *lag*. At $A = 4\beta$ the gain is $0.84$ and the lag $16.5^\circ$, which is taken directly from the phase margin of the loop.

## Condition for a limit cycle

Follow the first harmonic once round the loop. The element multiplies it by $N(A)$, the plant by $G(\mathrm{j}\omega)$, and the comparison point by $-1$. The wave sustains itself if it returns unchanged, $-N(A)\,G(\mathrm{j}\omega) = 1$, that is

$$
G(\mathrm{j}\omega) = -\frac{1}{N(A)} .
$$

This is the condition of the [Nyquist criterion](../classical-control/nyquist-stability-criterion.md) with the point $-1$ replaced by a whole curve, the locus of $-1/N(A)$. An intersection predicts a limit cycle: $\omega$ is read on the plant curve and $A$ on the locus.

**Is it stable?** Take a plant with no poles in the right half-plane, and let a disturbance increase $A$ a little. If the point $-1/N(A)$ moves out of the region encircled by $G(\mathrm{j}\omega)$, the loop behaves for that amplitude like a stable linear one. The oscillation shrinks back, and the cycle is stable. If the point moves into the encircled region, the oscillation grows and the cycle is unstable.

## Worked example: relay and saturation on a servo

Take the plant of the [gain and phase margins](../classical-control/gain-and-phase-margins.md) page, with $s$ in $\mathrm{rad/s}$:

$$
G(s) = \frac{4}{s(0.5s+1)(0.1s+1)} .
$$

Its phase is $-180^\circ$ at $\omega = \sqrt{20} = 4.47\unit{rad/s}$, where $G = -1/3$.

**Relay with $M = 1\unit{V}$.** The locus $-1/N(A) = -\pi A/4M$ is the negative real axis, travelled away from the origin as $A$ grows. It meets the plant curve at $-1/3$, so

$$
\frac{\pi A}{4M} = \frac13 \quad\Longrightarrow\quad A = \frac{4}{3\pi} = 0.424\unit{V}, \qquad T = \frac{2\pi}{4.47} = 1.40\unit{s} .
$$

Increasing $A$ moves the point to the left, out of the encircled region: the cycle is stable. A simulation of the loop gives an amplitude of $0.446\unit{V}$ and a period of $1.45\unit{s}$, so the predictions are low by about $5\%$ and $3\%$. The reason for the good agreement is visible in the filter. The third harmonic of a square wave is one third of the first, and this plant attenuates it so much more that at the output it is $2.6\%$ of the first.

![Left: the plant curve near the origin, with an arrow in the direction of rising frequency, and the relay locus $-1/N(A)$ on the negative real axis. They cross at $-1/3$. Right: simulation of the relay loop from an initial output of 1 V. The output (smooth curve) settles to a nearly sinusoidal limit cycle, slightly larger than the predicted amplitude of 0.424 V (dashed lines), while the relay switches between 1 and $-1$ V.](../../../figures/control-engineering/digital-and-nonlinear-control/relay-limit-cycle.svg)

**Saturation.** Replace the relay by an amplifier of gain $4.5$ that saturates at an input of $\pm\delta$. The total gain is $18\unit{s^{-1}}$, above the limit of $12\unit{s^{-1}}$ found with the gain margin, so the loop is unstable for small signals. Growth stops when the effective gain has dropped to the limit, $N/k = 12/18 = 0.667$. The formula gives $A = 1.81\,\delta$; a simulation gives $1.84\,\delta$ with a period of $1.42\unit{s}$. A linear model would predict oscillations growing without end. Saturation bounds them.

## Using and taming the relay

**Measuring a plant.** The relay loop oscillates close to the frequency where the plant has a phase of $-180^\circ$, and with an amplitude set by $M$. From the measured $A$, the largest proportional gain is estimated as $K_u = 4M/(\pi A)$. With the simulated $0.446\unit{V}$ this is $2.85$, against the exact value $3$. These are the ultimate gain and period that the tuning rules of [PID control](../classical-control/pid-control.md) ask for, obtained without bringing the loop to the edge of instability.

**Hysteresis.** Noise would make an ideal relay chatter around $e = 0$. A relay that switches to $+M$ only when $e$ rises above $h$, and to $-M$ only when it falls below $-h$, ignores noise smaller than the band. Its switching is late by $\arcsin(h/A)$, so for $A>h$

$$
-\frac{1}{N(A)} = -\frac{\pi}{4M}\left(\sqrt{A^2 - h^2} + \mathrm{j}h\right).
$$

This is a horizontal line below the real axis. With $h = 0.1\unit{V}$ it meets the plant curve at $3.62\unit{rad/s}$, with $A = 0.64\unit{V}$: a slower and larger oscillation. The simulation gives $0.66\unit{V}$ and $1.78\unit{s}$, against a predicted $1.73\unit{s}$. Fewer switchings are paid for with a larger ripple.

## Checks, mistakes and connections

- **Limits.** For $A \gg \delta$, saturation tends to $4k\delta/(\pi A)$, the relay formula with $M = k\delta$. For $\beta \to 0$, backlash gives $N = 1$.
- **Dimensions.** $N(A)$ and $1/G$ have the same units, here volts per volt.
- **It is not a proof.** The method can miss an existing cycle or predict one that does not exist, above all when the two curves are nearly tangent or the plant has a resonance at a harmonic. Confirm important results by simulation. Where a proof of stability is needed, use a [Lyapunov function](lyapunov-stability.md).
- **No superposition.** $N(A)$ is valid for one sine wave. With a second signal present, or a constant offset, it must be computed again.
- **Quoting a gain without the amplitude.** "The gain of the relay" has no meaning until $A$ is given.
- **Peak or rms.** $A$ and $M$ are peak values here.
