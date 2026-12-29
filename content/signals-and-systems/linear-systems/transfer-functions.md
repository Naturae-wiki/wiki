---
id: signals-and-systems/linear-systems/transfer-functions
title: "Transfer functions"
summary: "The ratio of output to input in the Laplace domain, how it follows from a differential equation, and what it gives at sinusoidal input."
prerequisites: [signals-and-systems/linear-systems/linear-time-invariant-systems, analysis/fourier-analysis-and-transforms/laplace-transform]
tags: [linear-systems, laplace-transform, frequency-response, filters]
aliases: [funzione di trasferimento, funzioni di trasferimento, risposta in frequenza]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Transfer function"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Transfer_function
    license: CC-BY-SA-4.0
    note: "Checked: definition as Laplace transform of output over that of input, and gain as the absolute value of the transfer function at the input frequency."
---

A circuit, a motor or a suspension turns one signal into another: a voltage into a voltage, a voltage into a speed, a road profile into a body motion. Its differential equation describes this completely, but it must be solved again for every new input. The **transfer function** separates the two ingredients. It is a single function that belongs to the system alone, and the output for any input follows by multiplication. It also answers directly the question asked most often in practice: if a sine wave goes in, how large is the sine wave that comes out, and how late?

## Definition

Take a [linear time-invariant system](linear-time-invariant-systems.md) with input $x(t)$ and output $y(t)$, at rest before $t = 0$. Let $X(s)$ and $Y(s)$ be their one-sided [Laplace transforms](../../analysis/fourier-analysis-and-transforms/laplace-transform.md), with $s = \sigma + \mathrm{j}\omega$ in $\mathrm{s^{-1}}$. The letter $\mathrm{j}$ is the imaginary unit, as is usual in engineering. The transfer function is

$$
H(s) = \frac{Y(s)}{X(s)} \qquad \text{(zero initial conditions)} .
$$

The ratio is the same for every input because of convolution. The output of such a system is $y = h * x$, where $h(t)$ is its impulse response, and the Laplace transform turns a convolution into a product: $Y(s) = H(s)X(s)$, with

$$
H(s) = \int_{0^-}^{\infty} h(t)\,e^{-st}\,\dd t .
$$

So the transfer function is the Laplace transform of the impulse response. This description assumes a causal system, for which $h(t) = 0$ when $t < 0$.

The unit of $H$ is the unit of the output divided by the unit of the input. It is a pure number for a voltage amplifier, and $\mathrm{rad/(s\,V)}$ for a motor whose input is a voltage and whose output is an angular speed.

## From the differential equation

Many systems obey a linear equation with constant coefficients,

$$
a_n\frac{\dd^n y}{\dd t^n} + \dots + a_1\frac{\dd y}{\dd t} + a_0\,y = b_m\frac{\dd^m x}{\dd t^m} + \dots + b_1\frac{\dd x}{\dd t} + b_0\,x .
$$

The transform of a derivative is $\mathcal L\{\dot y\} = sY(s) - y(0^-)$. The system is at rest and the input has not yet started, so the values of $y$, $x$ and their derivatives at $0^-$ are all zero. Each derivative then becomes one factor of $s$:

$$
\left(a_ns^n + \dots + a_1s + a_0\right)Y(s) = \left(b_ms^m + \dots + b_1s + b_0\right)X(s) .
$$

Dividing gives a ratio of two polynomials:

$$
H(s) = \frac{b_ms^m + \dots + b_1s + b_0}{a_ns^n + \dots + a_1s + a_0} .
$$

The coefficients can be read off the equation without solving it. The left side of the equation gives the denominator and the right side gives the numerator. The roots of the two polynomials are the [poles and zeros](poles-and-zeros.md) of the system.

If the initial conditions are not zero, the terms such as $y(0^-)$ stay in the transformed equation. They add a separate part to $Y(s)$, with the same denominator, which does not depend on the input. The transfer function describes only the part caused by the input.

## Sinusoidal input

Apply $x(t) = X_0\sin\omega t$ from $t = 0$, with amplitude $X_0$ and angular frequency $\omega$ in $\mathrm{rad/s}$. Its transform is $X_0\,\omega/(s^2 + \omega^2)$, so

$$
Y(s) = H(s)\,\frac{X_0\,\omega}{(s - \mathrm{j}\omega)(s + \mathrm{j}\omega)} .
$$

Suppose that $H$ is a ratio of polynomials and that all its poles have a negative real part. Expand $Y(s)$ in partial fractions. The poles of $H$ give terms that decay with time: they form the transient. The two remaining terms are $C/(s - \mathrm{j}\omega)$ and $C^*/(s + \mathrm{j}\omega)$. To find $C$, multiply $Y(s)$ by $s - \mathrm{j}\omega$ and set $s = \mathrm{j}\omega$:

$$
C = H(\mathrm{j}\omega)\,\frac{X_0\,\omega}{2\mathrm{j}\omega} = \frac{X_0}{2\mathrm{j}}\,H(\mathrm{j}\omega) .
$$

Write $H(\mathrm{j}\omega) = |H(\mathrm{j}\omega)|\,e^{\mathrm{j}\varphi}$. For real coefficients $H(-\mathrm{j}\omega)$ is the complex conjugate, so the two terms add up to

$$
y_\text{ss}(t) = X_0\,|H(\mathrm{j}\omega)|\,\frac{e^{\mathrm{j}(\omega t + \varphi)} - e^{-\mathrm{j}(\omega t + \varphi)}}{2\mathrm{j}} = X_0\,|H(\mathrm{j}\omega)|\,\sin(\omega t + \varphi) .
$$

This is the main result. In the steady state the output has the **same frequency** as the input. Its amplitude is multiplied by the **gain** $|H(\mathrm{j}\omega)|$, and its phase is shifted by $\varphi = \arg H(\mathrm{j}\omega)$. The function $H(\mathrm{j}\omega)$ is called the **frequency response**. For a stable system it is the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the impulse response. In circuits it is the same ratio that one computes with [phasors](../../electromagnetism/circuits/phasors.md).

## Worked example: an RC low-pass filter

A resistor $R = 10\unit{k\Omega}$ is in series with a capacitor $C = 100\unit{nF}$. The input $x$ is the voltage across both, and the output $y$ is the voltage across the capacitor, with nothing else connected to it. The current is $C\dot y$, so the [loop equation](../../electromagnetism/circuits/rc-and-rl-circuits.md) is $RC\,\dot y + y = x$. With $\tau = RC = 1.0\unit{ms}$,

$$
(\tau s + 1)\,Y = X \quad\Rightarrow\quad H(s) = \frac{1}{1 + \tau s}, \qquad
|H(\mathrm{j}\omega)| = \frac{1}{\sqrt{1 + \omega^2\tau^2}}, \quad \varphi = -\arctan\omega\tau .
$$

Apply a sine of peak amplitude $5.0\unit{V}$. (Peak values are used throughout this example.) At $\omega = 2000\unit{rad/s}$ we have $\omega\tau = 2$, so the gain is $1/\sqrt5 = 0.447$ and the phase is $-63.4^\circ$, which is $-1.107\unit{rad}$. The output has amplitude $2.24\unit{V}$ and its peaks come $1.107/2000 = 0.55\unit{ms}$ after those of the input.

| $\omega$ (rad/s) | gain | output amplitude | phase |
|---|---|---|---|
| $100$ | $0.995$ | $4.98\unit{V}$ | $-5.7^\circ$ |
| $1000$ | $0.707$ | $3.54\unit{V}$ | $-45.0^\circ$ |
| $2000$ | $0.447$ | $2.24\unit{V}$ | $-63.4^\circ$ |
| $10\,000$ | $0.0995$ | $0.498\unit{V}$ | $-84.3^\circ$ |

Slow signals pass almost unchanged and fast ones are reduced: this is a low-pass filter.

![A 5 V sine at 2000 rad/s (dashed) is applied at $t = 0$ to an RC low-pass filter with $\tau = 1$ ms, initially uncharged. The output (solid) starts from zero and merges with the steady sinusoid predicted by $H(\mathrm{j}\omega)$ (dotted), of amplitude 2.24 V and delayed by 0.55 ms.](../../../figures/signals-and-systems/linear-systems/rc-low-pass-sinusoidal-response.svg)

The figure also shows the transient. The steady sinusoid alone would start at $5.0 \times 0.447 \times \sin(-63.4^\circ) = -2.0\unit{V}$, but the capacitor starts uncharged. The transient $+2.0\,e^{-t/\tau}$ volts makes up the difference, and after $5\tau = 5\unit{ms}$ it has fallen to $0.7\%$ of its initial value.

## Checks, mistakes and limits

- **Dimensions.** $RC$ is a time and $s$ is an inverse time, so $\tau s$ is a pure number and can be added to $1$.
- **Constant input.** Setting $s = 0$ gives $H(0) = 1$. After a long time the capacitor is charged to the input voltage and no current flows, as expected. For a stable system $H(0)$ is the gain for constant signals.
- **Reading $H(s)$ as a gain in time.** The product rule holds for transforms. In general $y(t)$ is not $H$ times $x(t)$; in the time domain the operation is a convolution.
- **Using the frequency response on an unstable system.** The formula $H(\mathrm{j}\omega)$ can still be evaluated, but the "transient" grows and the steady state is never reached.
- **Multiplying stages that load each other.** Two blocks in cascade have transfer function $H_1H_2$ only if connecting the second does not change the output of the first. Two identical RC sections joined directly give $1/(1 + 3\tau s + \tau^2s^2)$, not $1/(1 + 2\tau s + \tau^2s^2)$, because the second draws current from the first.
- **Nonlinear or time-varying systems.** They have no transfer function in this sense. For small changes around an operating point, a nonlinear system can often be replaced by a linear approximation that has one.

## Where it leads

The [poles and zeros](poles-and-zeros.md) of $H(s)$ show stability and the shape of the transient without computing the output. [Bode plots](bode-plots.md) draw the gain and phase of $H(\mathrm{j}\omega)$ over many decades of frequency. In control engineering, each component becomes a block with its own transfer function, and [block diagrams](../../control-engineering/classical-control/block-diagrams.md) give the rules for combining them, including feedback. For sampled signals the [z-transform](../digital-signal-processing/z-transform.md) plays the role that the Laplace transform plays here.
