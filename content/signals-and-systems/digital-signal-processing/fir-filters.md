---
id: signals-and-systems/digital-signal-processing/fir-filters
title: "FIR filters"
summary: "Digital filters with a finite impulse response: always stable, with exactly linear phase if symmetric, and designed by the window method."
prerequisites: [signals-and-systems/digital-signal-processing/z-transform, signals-and-systems/digital-signal-processing/spectral-leakage-and-windows]
tags: [digital-filters, fir, linear-phase, window-method]
aliases: [filtri FIR, filtri a risposta impulsiva finita]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Finite impulse response"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Finite_impulse_response
    license: CC-BY-SA-4.0
    note: "Checked: difference equation, output bound and stability, symmetric coefficients give phase -ΩM/2 and delay M/2, window method. The window table and the worked example are not in it."
---

A moving average smooths a list of measurements: each output is the mean of the last few inputs. Give the inputs different weights instead of equal ones, and the same machine can do much more. With suitable weights it passes slow variations and blocks fast ones, or the reverse, or selects a band. This is a **finite impulse response** (FIR) filter. It has no memory of its own outputs, so a disturbance at the input is forgotten completely after a fixed number of samples. Two useful properties follow: the filter cannot be unstable, and it can delay all frequencies by exactly the same time, which preserves the shape of a signal in the pass band. The price is length: a sharp filter needs many weights.

## Definition and stability

An FIR filter of **order** $M$ computes

$$
y[n] = \sum_{k=0}^{M} h[k]\,x[n-k] ,
$$

where $x$ is the input, $y$ the output, and $h[0], \dots, h[M]$ are the $M+1$ coefficients, or taps. If $x$ and $y$ have the same units, the coefficients are pure numbers. Feeding in a unit impulse gives the coefficients back one by one, so $h[n]$ is also the impulse response, and it is zero after $n = M$.

The [z-transform](z-transform.md) gives the transfer function

$$
H(z) = \sum_{k=0}^{M} h[k]\,z^{-k} = \frac{h[0]z^M + h[1]z^{M-1} + \dots + h[M]}{z^M} .
$$

Any poles are at $z = 0$, inside the unit circle. Stability can also be seen directly. If $|x[n]| \le B$ for every $n$, then

$$
|y[n]| \le \sum_{k=0}^{M} |h[k]|\,|x[n-k]| \le B\sum_{k=0}^{M}|h[k]| ,
$$

and a finite sum of finite numbers is finite. A bounded input always gives a bounded output, whatever the coefficients.

## Symmetry gives linear phase

Setting $z = e^{\mathrm{j}\Omega}$ gives the frequency response, with $\mathrm{j}$ the imaginary unit and $\Omega = 2\pi f/f_s$ the angular frequency in radians per sample ($f$ and the sampling rate $f_s$ in $\mathrm{Hz}$).

Suppose the real coefficients are symmetric, $h[M-k] = h[k]$, and $M$ is even. Take the factor $e^{-\mathrm{j}\Omega M/2}$ out of the sum:

$$
H(e^{\mathrm{j}\Omega}) = e^{-\mathrm{j}\Omega M/2}\sum_{k=0}^{M} h[k]\,e^{-\mathrm{j}\Omega(k - M/2)} .
$$

The terms $k = M/2 - m$ and $k = M/2 + m$ have equal coefficients and conjugate exponentials. Together they give $2h[M/2 - m]\cos(m\Omega)$, so

$$
H(e^{\mathrm{j}\Omega}) = e^{-\mathrm{j}\Omega M/2}A(\Omega), \qquad
A(\Omega) = h[M/2] + 2\sum_{m=1}^{M/2} h[M/2 - m]\cos(m\Omega) .
$$

$A(\Omega)$ is real. The phase is therefore $-\Omega M/2$, a straight line, apart from jumps of $\pi$ where $A$ changes sign. A phase $-\Omega D$ is a delay of $D$ samples, because $e^{\mathrm{j}\Omega(n-D)} = e^{\mathrm{j}\Omega n}e^{-\mathrm{j}\Omega D}$. **Where $A>0$, every frequency is delayed by the same $M/2$ samples**, and only the amplitudes change. Odd $M$ works in the same way, with a delay that is not a whole number of samples. Antisymmetric coefficients, $h[M-k] = -h[k]$, give a further constant phase of $\pi/2$.

*A small example.* For $h = \left(\tfrac14, \tfrac12, \tfrac14\right)$, $M = 2$ and $A = \tfrac12 + \tfrac12\cos\Omega = \cos^2(\Omega/2)$. The gain is 1 at $\Omega = 0$ and 0 at $\Omega = \pi$, the highest frequency: a gentle low-pass filter. The input $4, 4, 4$, preceded and followed by zeros, gives $1, 3, 4, 3, 1$. The pulse is smoothed but still symmetric, and its centre is one sample later, as $M/2 = 1$ predicts.

## The window method

An ideal low-pass filter has gain 1 for $|\Omega| < \Omega_c$ and 0 above. Give it the delay $M/2$ and find its impulse response with the inverse transform:

$$
h_\text{ideal}[n] = \frac{1}{2\pi}\int_{-\Omega_c}^{\Omega_c} e^{\mathrm{j}\Omega(n - M/2)}\,\dd\Omega
= \frac{\sin[\Omega_c(n - M/2)]}{\pi(n - M/2)} ,
$$

with the value $\Omega_c/\pi$ at $n = M/2$. This response never ends and starts before $n = 0$, so it cannot be computed in real time. The window method keeps the central $M+1$ values and multiplies them by a window $w[n]$ symmetric about $M/2$:

$$
h[n] = w[n]\,h_\text{ideal}[n], \qquad 0 \le n \le M .
$$

The product of two symmetric sequences is symmetric, so the phase stays linear. Usually all coefficients are then divided by their sum, to make the gain at zero frequency exactly 1.

What does the window do to the frequency response? As in [spectral leakage](spectral-leakage-and-windows.md), a product in time is a convolution in frequency. The sharp edge of the ideal filter is smeared by the transform of the window. Its main lobe turns the step into a slope, the **transition band**. Its side lobes become ripples on both sides. The main lobe narrows as $1/M$, but the side lobes keep nearly the same relative height, so:

- the **shape** of the window sets the attenuation in the stop band;
- the **length** sets the width of the transition band.

The approximate figures below were computed for low-pass filters with $M$ between 128 and 200. $\Delta f$ is the width between the last frequency where the gain is still within one ripple of 1 and the first where it is within one ripple of 0. The ripple is the largest stop-band gain.

| Window | Lowest stop-band attenuation (dB) | Transition width $\Delta f$ |
|---|---|---|
| Rectangular | 21 | $0.9\,f_s/M$ |
| Hann | 44 | $3.1\,f_s/M$ |
| Hamming | 54 | $3.3\,f_s/M$ |
| Blackman | 75 | $5.6\,f_s/M$ |

## Worked example: a low-pass filter at 8 kHz

A signal sampled at $f_s = 8000\unit{Hz}$ must pass unchanged, within $0.1\unit{dB}$, up to $800\unit{Hz}$, and be reduced by at least $50\unit{dB}$ from $1200\unit{Hz}$.

1. *Window.* $50\unit{dB}$ rules out the rectangular and Hann windows. The Hamming window is enough.
2. *Order.* The transition width is $400\unit{Hz}$, so $M = 3.3\cdot8000/400 = 66$.
3. *Cutoff.* Put it in the middle of the transition, $f_c = 1000\unit{Hz}$, so $\Omega_c = 2\pi\cdot1000/8000 = \pi/4$.
4. *Coefficients.* The centre is at $n = 33$, where $h_\text{ideal} = \Omega_c/\pi = 0.25$. Its neighbours have $\sin(\pi/4)/\pi = 0.2251$. After the Hamming window $w[n] = 0.54 - 0.46\cos(2\pi n/M)$ and the division by the sum, the values are 0.2502 and 0.2248.

Now verify, since the table is approximate. The computed gain stays within $0.03\unit{dB}$ of zero up to $800\unit{Hz}$, is $-6.0\unit{dB}$ at $1000\unit{Hz}$ and is at most $-51.6\unit{dB}$ from $1200\unit{Hz}$ on. The specification is met. With the rectangular window and the same length, the gain beyond $1200\unit{Hz}$ reaches $-25.4\unit{dB}$, which fails.

![Top: the 67 coefficients of the low-pass filter designed with the Hamming window, symmetric about index 33. Bottom: gain of the filter with the Hamming window (solid) and with the rectangular window (dashed), both of order 66. The rectangular window gives a steeper edge but much less attenuation. The thin line marks the requirement of at least 50 dB of attenuation from 1200 Hz.](../../../figures/signals-and-systems/digital-signal-processing/fir-window-method-low-pass.svg)

*The cost.* The delay is $33/8000 = 4.1\unit{ms}$. Each output needs 67 multiplications, or 34 if samples with equal coefficients are added first.

## Checks, limits and common mistakes

*Dimensions.* $f_s/M$ is a frequency, as a transition width must be. *Limiting case.* For $M = 0$ the filter is $y[n] = h[0]\,x[n]$: a plain gain, equal at all frequencies and without delay.

- **"A longer filter always blocks better."** With a fixed window, more taps make the edge steeper, but the worst ripple beside it barely changes. For deeper attenuation, change the window.
- **Expecting full gain at the cutoff.** The window method gives about half the amplitude, $-6\unit{dB}$, at $f_c$. It is not the $-3\unit{dB}$ point used for simple analogue filters.
- **"FIR means linear phase."** Symmetry or antisymmetry of the coefficients is needed. An arbitrary set of weights does not have it.
- **Ignoring the delay.** Inside a feedback loop, a delay of $M/2$ samples can make the closed loop unstable, although the filter itself is stable.
- **Treating the window method as optimal.** It is simple, but it gives nearly equal ripple in both bands even when a larger one would be acceptable in one of them. Optimisation methods can often meet the same specification with fewer taps.

[IIR filters](iir-filters.md) feed their output back. They often reach the same attenuation with far fewer coefficients, but they can become unstable, and a causal one of the usual recursive kind does not have exactly linear phase. The [matched filter](matched-filter.md) for a pulse of finite length is also an FIR filter, with coefficients chosen to detect that pulse in noise.
