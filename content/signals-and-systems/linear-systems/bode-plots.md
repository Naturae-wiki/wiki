---
id: signals-and-systems/linear-systems/bode-plots
title: "Bode plots"
summary: "Gain in decibels and phase against the logarithm of frequency, drawn from the poles and zeros with straight-line asymptotes."
prerequisites: [signals-and-systems/linear-systems/poles-and-zeros]
tags: [bode-plot, frequency-response, decibel, poles-and-zeros]
aliases: [diagramma di Bode, diagrammi di Bode, tracciamento asintotico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bode plot"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bode_plot
    license: CC-BY-SA-4.0
    note: "Checked: gain slope falls at each pole and rises at each zero, -20 dB per decade above a pole; phase line of 45 degrees per decade from a tenth to ten times the corner."
---

Feed a sine wave into a stable linear system and, once the transient has died away, a sine wave of the same frequency comes out, larger or smaller and shifted in time. A **Bode plot** records both changes for every frequency: one graph for the gain, one for the phase shift. Its value lies in the choice of scales. On logarithmic axes the gain of a typical system is close to a chain of straight lines, bending at frequencies that can be read directly from the [poles and zeros](poles-and-zeros.md). A few strokes of a pencil then show what a filter, an amplifier or a control loop does over many decades of frequency.

## Definition

Let $H(s)$ be the [transfer function](transfer-functions.md) of a stable system, with $s$ the Laplace variable in $\mathrm{s^{-1}}$. The input $\cos\omega t$, with angular frequency $\omega$ in $\mathrm{rad/s}$, gives in the steady state the output $|H(\mathrm{j}\omega)|\cos(\omega t + \varphi)$, where $\varphi = \arg H(\mathrm{j}\omega)$ and $\mathrm{j}$ is the imaginary unit. The Bode plot is the pair of graphs

$$
G(\omega) = 20\log_{10}|H(\mathrm{j}\omega)| \quad\text{(in dB)}, \qquad \varphi(\omega) = \arg H(\mathrm{j}\omega) ,
$$

both against $\omega$ on a logarithmic axis. A **decade** is a factor of $10$ in frequency and occupies the same width anywhere on the axis. The decibel measures a ratio, so $H$ must be dimensionless, or be divided by a stated reference such as $1\unit{V/A}$. A gain of $20\unit{dB}$ is a factor of $10$ in amplitude, $0\unit{dB}$ is a factor of $1$, and negative values mean attenuation. A negative $\varphi$ means that the output lags the input.

## Why poles and zeros give straight lines

Suppose that all poles and zeros are real, nonzero and in the left half-plane. Take out the constants so that every factor equals $1$ at $s = 0$:

$$
H(s) = K\,\frac{(1 + s/z_1)(1 + s/z_2)\cdots}{(1 + s/p_1)(1 + s/p_2)\cdots} .
$$

Here $K = H(0)$ is the gain at zero frequency, and $z_i$ and $p_i$ are positive **corner frequencies** in $\mathrm{rad/s}$: the zeros lie at $s = -z_i$ and the poles at $s = -p_i$. The modulus of a product is the product of the moduli, and the logarithm turns this product into a sum. Arguments of a product also add. So for $K > 0$

$$
G = 20\log_{10}K + \sum_i 20\log_{10}\left|1 + \frac{\mathrm{j}\omega}{z_i}\right| - \sum_i 20\log_{10}\left|1 + \frac{\mathrm{j}\omega}{p_i}\right| ,
$$

$$
\varphi = \sum_i \arctan\frac{\omega}{z_i} - \sum_i\arctan\frac{\omega}{p_i} .
$$

It is enough to understand one factor, with corner $\omega_c$. Its gain is

$$
g(\omega) = 20\log_{10}\sqrt{1 + (\omega/\omega_c)^2} = 10\log_{10}\left[1 + (\omega/\omega_c)^2\right] .
$$

- **Far below the corner**, $\omega \ll \omega_c$, the bracket tends to $1$ and $g \to 0$: a horizontal line.
- **Far above the corner**, $\omega \gg \omega_c$, the $1$ is negligible and $g \to 20\log_{10}(\omega/\omega_c)$. Against $\log_{10}\omega$ this is a straight line that rises by $20\unit{dB}$ per decade.

The two lines meet where $20\log_{10}(\omega/\omega_c) = 0$, at $\omega = \omega_c$. There the exact value is $10\log_{10}2 = 3.01\unit{dB}$, the largest error of the sketch for one factor. A factor of $2$ in frequency away from the corner, on either side, the error is $10\log_{10}1.25 = 0.97\unit{dB}$. A decade away it is $0.04\unit{dB}$.

The phase of the factor is $\arctan(\omega/\omega_c)$: near $0^\circ$ far below the corner, exactly $45^\circ$ at the corner, and near $90^\circ$ far above. The usual approximation is a line from $0^\circ$ at $0.1\,\omega_c$ to $90^\circ$ at $10\,\omega_c$, a slope of $45^\circ$ per decade. Unlike the gain lines, the sloping part is a convenient fit and not an asymptote. Its largest error is $5.7^\circ$, at the two ends.

## Rules for the sketch

1. Write $H$ in the normalised form above and mark all corners on the frequency axis.
2. Start at low frequency with the level $20\log_{10}K$.
3. Moving to the right, add $+20\unit{dB}$ per decade to the slope at each zero and $-20\unit{dB}$ per decade at each pole.
4. For the phase, let each zero add $90^\circ$ and each pole subtract $90^\circ$, spread over the two decades centred on the corner.
5. Round the corners by $3\unit{dB}$: upwards at a zero, downwards at a pole. This is accurate when the other corners are far away.

A factor $1/s$, a pole at the origin, has no corner. Its gain $-20\log_{10}\omega$, with $\omega$ in $\mathrm{rad/s}$, is a line of slope $-20\unit{dB}$ per decade at all frequencies, and its phase is $-90^\circ$ throughout. The sketch then starts with a slope instead of a level.

A pair of complex poles, $1/\left[1 + 2\zeta s/\omega_n + (s/\omega_n)^2\right]$ with natural frequency $\omega_n$ and damping ratio $0 < \zeta < 1$, bends the gain by $-40\unit{dB}$ per decade at $\omega_n$ and turns the phase by $-180^\circ$ in total. At $\omega = \omega_n$ the denominator is $2\mathrm{j}\zeta$, so the exact gain relative to the corner is $-20\log_{10}(2\zeta)$. For $\zeta = 0.5$ this is $0\unit{dB}$, but for $\zeta = 0.1$ it is $+14\unit{dB}$. Straight lines miss the peak of a lightly damped system, and it has to be calculated separately.

## Worked example

Take an amplifier stage with

$$
H(s) = 100\,\frac{1 + s/10^3}{(1 + s/10)(1 + s/10^4)} ,
$$

where the corners are in $\mathrm{rad/s}$. The low-frequency level is $20\log_{10}100 = 40\unit{dB}$. At $10\unit{rad/s}$ the first pole starts a descent of $20\unit{dB}$ per decade. After two decades, at $10^3\unit{rad/s}$, the line has reached $0\unit{dB}$, and the zero makes it flat again. At $10^4\unit{rad/s}$ the second pole starts a new descent.

![Bode plot of the worked example: exact gain and phase (solid) and straight-line sketch (dashed). Crosses mark the corners of the poles at 10 and 10 000 rad/s, the circle the corner of the zero at 1000 rad/s.](../../../figures/signals-and-systems/linear-systems/bode-asymptotes-and-exact-curve.svg)

| $\omega$ (rad/s) | sketch (dB) | exact (dB) | phase sketch | phase exact |
|---|---|---|---|---|
| $10$ | $40$ | $36.99$ | $-45^\circ$ | $-44.5^\circ$ |
| $10^2$ | $20$ | $20.00$ | $-90^\circ$ | $-79.2^\circ$ |
| $10^3$ | $0$ | $2.97$ | $-45^\circ$ | $-50.1^\circ$ |
| $10^4$ | $0$ | $-2.97$ | $-45^\circ$ | $-50.7^\circ$ |
| $10^5$ | $-20$ | $-20.04$ | $-90^\circ$ | $-84.9^\circ$ |

To check one row by hand, at $\omega = 10^2\unit{rad/s}$ the modulus is

$$
|H| = 100\,\frac{\sqrt{1 + 0.1^2}}{\sqrt{1 + 10^2}\,\sqrt{1 + 0.01^2}} = 10.0 .
$$

An input sine wave with an rms value of $2.0\unit{mV}$ therefore leaves with $20\unit{mV}$, delayed by $79.2^\circ$ of its cycle. The phase sketch is $10.8^\circ$ off here, more than for a single factor, because the errors of the first pole and of the zero add.

The sketch says that the gain stays at $0\unit{dB}$ from $10^3$ to $10^4\unit{rad/s}$. The exact curve slopes gently through this range and crosses $0\unit{dB}$ near $3.16\times10^3\unit{rad/s}$. Where a line runs along a level of interest, the crossing must be computed exactly.

## Checks and common mistakes

- **Limits.** As $\omega \to 0$, $H \to 100$, which is the starting level. As $\omega \to \infty$, $H \to 100\cdot10\cdot10^4/(10^3\,\mathrm{j}\omega) = 10^4/(\mathrm{j}\omega)$. At $10^6\unit{rad/s}$ this gives $0.01$, or $-40\unit{dB}$, with phase $-90^\circ$, as in the figure.
- **Slope count.** The final slope is $-20\unit{dB}$ per decade times the number of poles minus the number of zeros, here $2 - 1 = 1$.
- **Wrong logarithm.** Use $20\log_{10}$ for ratios of voltages, currents or displacements, and $10\log_{10}$ for ratios of power.
- **Unnormalised factors.** Written as $s + 10$, a factor contributes a level of $20\unit{dB}$ at low frequency. Forgetting it shifts the whole gain curve.
- **Hertz and radians per second.** A pole at $-p$ has its corner at $\omega = p$, which is $f = p/2\pi$ in hertz.
- **Zeros in the right half-plane.** The factor $1 - s/z$ has the same gain as $1 + s/z$, but its phase falls by $90^\circ$ instead of rising. Gain alone does not determine phase unless the system is known to be minimum-phase. A pure delay is similar: it leaves the gain unchanged and adds a lag proportional to $\omega$.
- **Unstable systems.** For a pole in the right half-plane $H(\mathrm{j}\omega)$ can still be drawn, but it no longer describes a steady output, because the transient grows.

## Where it leads

Because decibels and phases add, the Bode plot of systems in cascade is the sum of their plots, provided that connecting one stage does not load the previous one. This makes the plot a design tool. The [frequency response of amplifiers](../../electrical-engineering/analog-electronics/amplifier-frequency-response.md) is described by its corners, and [electric filters](../../electromagnetism/circuits/electric-filters.md) are specified by their slopes. In feedback design, the plot of the open loop shows the [gain and phase margins](../../control-engineering/classical-control/gain-and-phase-margins.md), and [lead and lag compensators](../../control-engineering/classical-control/lead-and-lag-compensators.md) are pole and zero pairs placed to reshape it. The same data drawn as a curve in the complex plane form the diagram used by the [Nyquist criterion](../../control-engineering/classical-control/nyquist-stability-criterion.md).
