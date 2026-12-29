---
id: signals-and-systems/digital-signal-processing/iir-filters
title: "IIR filters"
summary: "Recursive digital filters, their design from analogue prototypes with the bilinear transform, and their sensitivity to rounding."
prerequisites: [signals-and-systems/digital-signal-processing/z-transform, signals-and-systems/linear-systems/poles-and-zeros, signals-and-systems/linear-systems/bode-plots]
tags: [digital-filters, bilinear-transform, stability, butterworth]
aliases: [filtri IIR, filtri numerici ricorsivi, filtri a risposta impulsiva infinita]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bilinear transform"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bilinear_transform
    license: CC-BY-SA-4.0
    note: "Checked: substitution for s, stability preserved, warping formula, pre-warping, no aliasing; the biquad formulas agree with the example's coefficients."
  - title: "Infinite impulse response"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Infinite_impulse_response
    license: CC-BY-SA-4.0
    note: "Checked: difference equation (feedback sign opposite to ours), poles inside the unit circle, lower order than FIR, nonlinear phase, limit cycles from quantisation."
---

A digital filter can reuse its own past outputs. With this feedback, a few stored numbers are enough to remember the input for a long time, and a sharp frequency response needs only a few multiplications per sample. The price is that feedback can become unstable, and that small errors in the coefficients or in the arithmetic also go round the loop. Such filters are called **IIR**, for infinite impulse response, because a single input pulse normally produces an output that decays for ever without becoming exactly zero.

Analogue filters are also systems with feedback and poles, and good designs for them are known in closed form. The usual way to design an IIR filter is therefore to start from an analogue filter and translate it into a difference equation. This page explains the translation, and then the damage that rounding can do.

## The recursive filter

Let $x[n]$ be the input samples and $y[n]$ the output samples, taken every $T$ seconds at the rate $f_s = 1/T$. The filter computes

$$
y[n] = \sum_{k=0}^{M} b_k\,x[n-k] - \sum_{k=1}^{N} a_k\,y[n-k] ,
$$

where $a_k$ and $b_k$ are constant real coefficients. They are dimensionless when $x$ and $y$ have the same units. The [z-transform](z-transform.md) gives the transfer function

$$
H(z) = \frac{B(z)}{A(z)} = \frac{b_0 + b_1z^{-1} + \dots + b_Mz^{-M}}{1 + a_1z^{-1} + \dots + a_Nz^{-N}} .
$$

The roots of $A$ that are not cancelled by $B$ are the [poles](../linear-systems/poles-and-zeros.md). A causal filter is stable if and only if all its poles lie inside the unit circle $|z|=1$. The frequency response is $H(e^{\mathrm{j}\Omega})$, where $\mathrm{j}$ is the imaginary unit and $\Omega = 2\pi f/f_s$ is the frequency in radians per sample. A pole close to the circle, at angle $\Omega_0$, makes the gain large near $\Omega_0$. This is how a low-order recursion obtains a sharp response.

## From an analogue prototype: the bilinear transform

An analogue filter $H_a(s)$, with $s$ the Laplace variable in $\mathrm{s^{-1}}$, can be built from integrators, each with transfer function $1/s$. Replace every integrator by a numerical one. Let $v$ be the input of the integrator and $w$ its output. The trapezoidal rule adds the area of one trapezium per step:

$$
w[n] = w[n-1] + \frac{T}{2}\left(v[n] + v[n-1]\right) .
$$

Its z-transform is $W(1 - z^{-1}) = \frac{T}{2}(1+z^{-1})V$. So $1/s$ becomes $W/V$, which means

$$
s \;\to\; \frac{2}{T}\,\frac{1-z^{-1}}{1+z^{-1}}, \qquad H(z) = H_a\!\left(\frac{2}{T}\,\frac{1-z^{-1}}{1+z^{-1}}\right) .
$$

This substitution is the **bilinear transform**. Solving it for $z$ gives $z = (1 + sT/2)/(1 - sT/2)$. With $s = \sigma + \mathrm{j}\omega$,

$$
|z|^2 = \frac{(1+\sigma T/2)^2 + (\omega T/2)^2}{(1-\sigma T/2)^2 + (\omega T/2)^2} .
$$

If $\sigma<0$ the numerator is smaller than the denominator, so $|z|<1$. **A stable analogue filter always becomes a stable digital filter**, as long as the arithmetic is exact.

If $\sigma = 0$ then $|z|=1$: the whole imaginary axis goes onto the unit circle. To see where each frequency lands, put $z = e^{\mathrm{j}\Omega}$ and take out a factor $e^{-\mathrm{j}\Omega/2}$ above and below:

$$
s = \frac{2}{T}\,\frac{e^{\mathrm{j}\Omega/2} - e^{-\mathrm{j}\Omega/2}}{e^{\mathrm{j}\Omega/2} + e^{-\mathrm{j}\Omega/2}} = \mathrm{j}\,\frac{2}{T}\tan\frac{\Omega}{2} .
$$

So the digital filter at frequency $f$ does exactly what the analogue filter does at the angular frequency

$$
\omega_a = \frac{2}{T}\tan(\pi f T) .
$$

This is **frequency warping**. For $fT \ll 1$ it reduces to $\omega_a \approx 2\pi f$, and the two filters agree. As $f$ approaches $f_s/2$, $\omega_a$ tends to infinity: the infinite analogue axis is squeezed into a finite band. The mapping is one-to-one, so the response is not aliased. The cure for warping is **pre-warping**: design the analogue filter with its critical frequency already moved to $\omega_a$, so that it returns to the right place.

## Worked example: a second-order low-pass

We want a Butterworth low-pass filter with a $-3\unit{dB}$ frequency $f_c = 1000\unit{Hz}$ at $f_s = 8000\unit{Hz}$. The second-order Butterworth prototype with cut-off $\omega_c$ is

$$
H_a(s) = \frac{1}{(s/\omega_c)^2 + \sqrt2\,(s/\omega_c) + 1}, \qquad |H_a(\mathrm{j}\omega)|^2 = \frac{1}{1 + (\omega/\omega_c)^4} .
$$

Pre-warping sets $\omega_c = (2/T)\,K$ with $K = \tan(\pi f_c/f_s) = \tan(\pi/8) = 0.4142$. The factor $2/T$ cancels, and $s/\omega_c$ becomes $(1-z^{-1})/[K(1+z^{-1})]$. Multiply above and below by $K^2(1+z^{-1})^2$:

$$
H(z) = \frac{K^2(1+z^{-1})^2}{(1-z^{-1})^2 + \sqrt2K(1-z^{-2}) + K^2(1+z^{-1})^2} .
$$

Collecting powers of $z^{-1}$ and dividing by $D = 1 + \sqrt2K + K^2 = 1.7574$,

$$
b_0 = b_2 = \frac{K^2}{D} = 0.09763, \quad b_1 = 2b_0 = 0.19526, \quad a_1 = \frac{2(K^2-1)}{D} = -0.94281, \quad a_2 = \frac{1-\sqrt2K+K^2}{D} = 0.33333 .
$$

The program is one line, with five multiplications per sample:

$$
y[n] = 0.09763\,x[n] + 0.19526\,x[n-1] + 0.09763\,x[n-2] + 0.94281\,y[n-1] - 0.33333\,y[n-2] .
$$

**Checks.** At zero frequency $z=1$, and the gain is $4b_0/(1+a_1+a_2) = 0.39052/0.39052 = 1$, as for the prototype. At $f_s/2$, $z=-1$ and the numerator is zero. The poles are $0.4714 \pm 0.3333\,\mathrm{j}$, with modulus $0.577$, so the filter is stable. Without pre-warping, the $-3\unit{dB}$ point would fall at $953\unit{Hz}$.

At $3\unit{kHz}$ the digital filter gives $-30.6\unit{dB}$, while an analogue Butterworth filter with the same cut-off gives $-19.1\unit{dB}$. Warping has moved the analogue zero at infinite frequency to $4\unit{kHz}$, so on a [Bode plot](../linear-systems/bode-plots.md) the digital curve bends down more steeply near the end of the band.

![Left: gain of the second-order Butterworth low-pass with cut-off 1 kHz, analogue (dashed) and digital at 8 kHz (solid). They agree at 1 kHz and separate towards 4 kHz. Right: poles of a fourth-order filter with cut-off 100 Hz, near $z=1$. Crosses are exact poles, circles come from rounded second-order sections, squares from a rounded fourth-order polynomial. Two squares lie outside the unit circle.](../../../figures/signals-and-systems/digital-signal-processing/bilinear-warping-and-rounded-poles.svg)

## Sensitivity to rounding

**Rounded coefficients.** Now design a fourth-order Butterworth filter with $f_c = 100\unit{Hz}$ at the same $f_s$. Its poles have moduli $0.930$ and $0.970$, and all four lie close to $z=1$. Because $A$ factorises over the poles $p_k$,

$$
A(1) = 1 + a_1 + a_2 + a_3 + a_4 = \prod_{k=1}^{4}(1-p_k) = 3.4\times10^{-5} .
$$

Each factor is a small distance, so the product is tiny, although the coefficients themselves are as large as $5.4$. Store them with 12 fractional bits, that is, as multiples of $2^{-12} = 2.4\times10^{-4}$. The sum $A(1)$ must then be a multiple of $2.4\times10^{-4}$ too, and the exact value is seven times smaller than this step. The rounded polynomial has poles far from the right places: one pair has modulus $1.029$, so the filter is unstable.

The standard remedy is to write $H(z)$ as a product of **second-order sections**, each with one pair of poles. For each section $A(1)$ is about $6\times10^{-3}$, much larger than the rounding step. With the same 12 bits, the poles stay at moduli $0.930$ and $0.970$.

**Rounded results.** The products inside the loop are rounded as well. This usually acts like added [quantisation noise](quantisation-noise.md), which the poles then amplify. It can also cause **limit cycles**. Take $y[n] = 0.9\,y[n-1]$ rounded to the nearest integer, with halves rounded up. Starting from $10$, the output is $9, 8, 7, 6, 5, 5, 5, \dots$ It stays at $5$, since $4.5$ rounds to $5$, while the exact filter decays to zero.

## Common mistakes and limits

- **Sign of the feedback.** Here $A(z) = 1 + a_1z^{-1} + \dots$, so the program subtracts $a_k\,y[n-k]$. Some libraries and data sheets store the opposite sign.
- **Pre-warping corrects one frequency.** Other frequencies are still displaced. For a band-pass filter both band edges are pre-warped.
- **Expecting constant delay.** The phase of these causal filters is not linear, so different frequencies are delayed by different times. If the waveform must be preserved, a symmetric [FIR filter](fir-filters.md) is the simpler choice, usually with more coefficients.
- **Trusting stability on paper.** The proof above concerns exact coefficients. Check the poles again after rounding.
- **A filter with feedback terms can have a finite response** if the poles away from the origin are cancelled by zeros. Such cancellations are fragile, because rounding can spoil them.

The bilinear transform is used in the same way to turn a continuous controller into a program in [digital control](../../control-engineering/digital-and-nonlinear-control/digital-control.md).
