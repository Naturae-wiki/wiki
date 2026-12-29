---
id: control-engineering/digital-and-nonlinear-control/digital-control
title: "Digital control"
summary: "Controllers that run on a computer: sampling, zero-order hold, discretisation, choice of the sampling period and stability in z."
prerequisites: [control-engineering/classical-control/pid-control, signals-and-systems/digital-signal-processing/z-transform]
tags: [control, digital-control, sampling, zero-order-hold, discretisation]
aliases: [controllo digitale, controllo a tempo discreto, sistemi a dati campionati]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Digital control"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Digital_control
    license: CC-BY-SA-4.0
    note: "Checked: A/D and D/A converters, Tustin method, a loop stable in analogue form can be unstable with a long sampling interval, finite precision. Zero-order hold is not covered there."
---

Imagine steering a car with your eyes shut, opening them for an instant once every second. At each glance you correct the wheel, then hold it still until the next one. At walking pace this works. On a motorway each correction comes too late and is held too long, and the car swings from side to side. A computer that controls a machine works in the same way: it reads the sensor at regular instants, calculates, and holds its output until the next instant. **Digital control** is the study of this loop. The process moves continuously, but the controller sees it, and acts on it, only at the samples.

## The sampled loop

Let $T$ be the **sampling period**, in $\mathrm{s}$, and $\omega_s = 2\pi/T$ the sampling frequency in $\mathrm{rad/s}$. At each instant $t = kT$, with $k = 0, 1, 2, \dots$, three things happen.

1. An analogue-to-digital converter reads the output, $y[k] = y(kT)$.
2. The program calculates the error $e[k] = r[k] - y[k]$, where $r$ is the reference, and from it the control $u[k]$.
3. A digital-to-analogue converter applies $u[k]$ and keeps it constant: $u(t) = u[k]$ for $kT \le t < (k+1)T$. This is the **zero-order hold** (ZOH).

The staircase $u(t)$ is on average late. The hold answers a unit pulse with a rectangle of length $T$, whose transform is $(1 - e^{-sT})/s$. Put $s = \mathrm{j}\omega$, with $\mathrm{j}$ the imaginary unit, and take out $e^{-\mathrm{j}\omega T/2}$:

$$
\frac{1 - e^{-\mathrm{j}\omega T}}{\mathrm{j}\omega}
= e^{-\mathrm{j}\omega T/2}\,\frac{e^{\mathrm{j}\omega T/2} - e^{-\mathrm{j}\omega T/2}}{\mathrm{j}\omega}
= T\,\frac{\sin(\omega T/2)}{\omega T/2}\;e^{-\mathrm{j}\omega T/2} .
$$

The sampler contributes a factor $1/T$ at low frequency, which cancels the $T$. For $\omega T \ll 1$ the fraction is close to $1$, and what remains is a delay of **half a sampling period**. In a feedback loop, delay means less [phase margin](../classical-control/gain-and-phase-margins.md): about $\omega_cT/2$ radians at the crossover frequency $\omega_c$.

## The plant seen from the computer

Because $u$ is constant between samples, a linear plant can be converted to a difference equation without approximation. Take a first-order plant with gain $K$ and time constant $\tau$ (in $\mathrm{s}$):

$$
\tau\dot y + y = K u .
$$

During one period $u = u[k]$. The solution starts at $y[k]$ and moves exponentially towards $Ku[k]$:

$$
y(kT + t') = Ku[k] + (y[k] - Ku[k])\,e^{-t'/\tau}, \qquad 0 \le t' \le T .
$$

At $t' = T$, with $a = e^{-T/\tau}$ and $b = K(1-a)$,

$$
y[k+1] = a\,y[k] + b\,u[k] .
$$

In the [z-transform](../../signals-and-systems/digital-signal-processing/z-transform.md) a step ahead is a multiplication by $z$, for zero initial conditions, so the pulse transfer function is $G(z) = b/(z-a)$. The plant pole $s = -1/\tau$ has become $z = e^{-T/\tau}$. This is general: a pole $s$ of the plant becomes $z = e^{sT}$. Since $|e^{sT}| = e^{\mathrm{Re}(s)\,T}$, the left half of the $s$ plane corresponds to the inside of the unit circle. **A sampled linear loop is stable when all its closed-loop poles satisfy $|z| < 1$.**

## Turning a continuous controller into a program

One common route is to design $C(s)$ first and then replace the integral or derivative by an operation on samples. Three replacements are usual.

| Method | $s$ is replaced by | Property |
|---|---|---|
| Forward Euler | $\dfrac{z-1}{T}$ | a stable pole can become unstable if $T$ is large |
| Backward Euler | $\dfrac{z-1}{Tz}$ | stable poles stay stable |
| Trapezoidal (Tustin) | $\dfrac{2}{T}\,\dfrac{z-1}{z+1}$ | stable half plane maps onto the unit disc |

Apply backward Euler to the PI law of [PID control](../classical-control/pid-control.md), with gain $K_p$ and integral time $T_i$. The integral becomes a sum of rectangles:

$$
u[k] = K_p\left(e[k] + \frac{T}{T_i}\sum_{n=0}^{k} e[n]\right) .
$$

Subtract the same expression written for $k-1$. All terms of the sum cancel except the last:

$$
u[k] = u[k-1] + q_0\,e[k] - K_p\,e[k-1], \qquad q_0 = K_p\left(1 + \frac{T}{T_i}\right) .
$$

This is the whole program: two stored numbers, two multiplications. Its transfer function is $C(z) = (q_0z - K_p)/(z-1)$, with the integrator as a pole at $z = 1$.

## Worked example: how slow may the computer be?

Let $K = 2$, $\tau = 0.5\unit{s}$, $K_p = 2$, $T_i = 0.4\unit{s}$, with dimensionless signals. The continuous loop has poles at $-2.76$ and $-7.24\unit{rad/s}$. Its crossover is at $\omega_c = 8.13\unit{rad/s}$ with a phase margin of $86.7^\circ$, so it is very well damped.

**$T = 0.05\unit{s}$.** Here $a = e^{-0.1} = 0.905$, $b = 0.190$ and $q_0 = 2.25$. For a unit reference step from rest:

- $k=0$: $e = 1$, $u = 2.25$, so $y[1] = 0.190\cdot2.25 = 0.428$.
- $k=1$: $e = 0.572$, $u = 2.25 + 2.25\cdot0.572 - 2 = 1.536$, so $y[2] = 0.905\cdot0.428 + 0.190\cdot1.536 = 0.680$.

The estimated loss of phase is $\omega_cT/2 = 0.203\unit{rad} = 11.6^\circ$. The exact sampled loop has a margin of $75.4^\circ$, which is $11.3^\circ$ less than the continuous one, close to the estimate.

**Closed-loop poles.** They solve $1 + C(z)G(z) = 0$:

$$
(z-1)(z-a) + b\,(q_0z - K_p) = 0 .
$$

For $T = 0.05\unit{s}$ the roots are $0.883$ and $0.594$, well inside the circle. For $T = 0.18\unit{s}$ they are $0.688$ and $-0.744$. A negative pole gives a term that changes sign at every sample, and the output swings between too high and too low, with a first peak of $1.75$.

**The limit.** Increasing $T$ moves the negative pole to $z = -1$. Putting $z = -1$ in the equation gives $2(1+a) = b\,(q_0 + K_p)$, that is

$$
2\left(1 + e^{-T/\tau}\right) = K K_p\left(1 - e^{-T/\tau}\right)\left(2 + \frac{T}{T_i}\right) .
$$

The solution is $T = 0.202\unit{s}$. Above it the loop is unstable: at $T = 0.21\unit{s}$ the pole is at $-1.09$.

![PI control of a first-order plant after a unit reference step at $t = 0$: continuous controller (dotted), sampled every 0.05 s (solid) and every 0.18 s (dashed). Top: the plant output; the dots mark the samples of the slower loop. Bottom: the controller output, held constant between samples. The fast loop stays close to the continuous design, the slow one overshoots to 1.75 and alternates around the reference.](../../../figures/control-engineering/digital-and-nonlinear-control/sampled-pi-loop.svg)

## Choosing the sampling period

A common rule of thumb takes $\omega_s$ between about $20$ and $40$ times $\omega_c$. The half-period delay then costs $\omega_cT/2 = \pi\omega_c/\omega_s$, between $9^\circ$ and $4.5^\circ$. In the example $T = 0.05\unit{s}$ gives $\omega_s/\omega_c = 15$, acceptable only because the margin was large, and $T = 0.18\unit{s}$ gives $4.3$.

Faster is not always better. The derivative term divides a small difference of readings by $T$, so converter steps and noise are amplified more as $T$ shrinks. The increment $K_p(T/T_i)e$ can also become smaller than the resolution of the numbers in use, and the integral then stops.

Sampling more than twice as fast as the highest frequency present, as the sampling theorem asks, is a condition for reconstructing a signal, not for controlling a process. It says nothing about the delay in the loop.

## Checks and common mistakes

- **Limit $T \to 0$.** Then $a \approx 1 - T/\tau$ and $b \approx KT/\tau$, and the difference equation becomes $(y[k+1]-y[k])/T = (Ku[k]-y[k])/\tau$, the original differential equation. In the limit $q_0 \to K_p$.
- **Dimensions.** $T/\tau$, $T/T_i$ and $z$ have no units.
- **Copying the continuous stability test.** This continuous loop is stable for every positive $K_p$, since both coefficients of its second-order characteristic polynomial are positive. The sampled loop is not.
- **Changing $T$ but not the coefficients.** $q_0$ contains $T$. If the program is moved to a faster timer without recalculating it, the integral action changes.
- **Ignoring the calculation time.** The model assumes that $u[k]$ is applied at the instant of reading. A full period of computing adds a delay $T$, for a total of about $1.5T$.
- **Ignoring aliasing.** Vibration or noise above $\omega_s/2$ appears as a false slow signal, which the controller then tries to correct. An analogue filter *before* the converter is needed; see [aliasing and reconstruction](../../signals-and-systems/digital-signal-processing/aliasing-and-reconstruction.md). Its lag must be counted in the margin.
- **Looking only at the samples.** The output between samples can oscillate while the samples look calm.

The exact conversion used here extends to several states through the matrix exponential of [state-space models](../state-space-control/state-space-models.md). Sampled models are also the starting point of [system identification](system-identification.md) and [model predictive control](../state-space-control/model-predictive-control.md).
