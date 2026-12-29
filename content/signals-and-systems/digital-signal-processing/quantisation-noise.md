---
id: signals-and-systems/digital-signal-processing/quantisation-noise
title: "Quantisation noise"
summary: "The error of rounding samples to a finite number of levels, the 6 dB per bit rule, dither, oversampling and noise shaping."
prerequisites: [signals-and-systems/digital-signal-processing/aliasing-and-reconstruction, signals-and-systems/linear-systems/random-signals-and-power-spectra]
tags: [quantisation, analogue-to-digital-conversion, noise, oversampling, dither]
aliases: [rumore di quantizzazione, errore di quantizzazione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Quantization (signal processing)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantization_(signal_processing)
    license: CC-BY-SA-4.0
    note: "Checked: error power Δ²/12, rms 0.289Δ, 6.02B + 1.76 dB for a full-scale sine, limits of the additive noise model, overload, purpose of dither. Oversampling gains are not in it."
---

A computer stores each sample of a signal with a finite number of bits, so the sample must be moved to the nearest available level. The small displacement is an error. For a signal that crosses many levels, this error jumps about so irregularly that it sounds and looks like a faint added noise. That picture lets us predict its size with a one-line formula, and it also shows how to reduce it without buying more bits: spread the noise over a wide band of frequencies, or push it to frequencies that will be filtered out.

Sampling and quantising are different operations. [Sampling](aliasing-and-reconstruction.md) makes time discrete, and it loses nothing if the signal is band-limited and the rate is high enough. Quantising makes the values discrete, and in general it cannot be undone.

## The error and its power

A uniform quantiser with $B$ bits has $2^B$ levels. If it accepts values from $-A$ to $A$, the spacing of the levels, called the **step**, is

$$
\Delta = \frac{2A}{2^B} .
$$

$A$ and $\Delta$ have the units of the signal, for example volts. The quantiser replaces the sample $x[n]$ by the nearest level $y[n]$. The quantisation error is

$$
e[n] = y[n] - x[n], \qquad -\frac{\Delta}{2} \le e[n] \le \frac{\Delta}{2} ,
$$

as long as $x$ stays in the range. Beyond the range the output stops at the last level, and the error can grow without limit. This is called clipping or overload.

The error is fixed completely by the input, so it is not random. The **additive noise model** replaces it by a random variable with three properties: it is uniform between $-\Delta/2$ and $\Delta/2$, it is uncorrelated with the signal, and its values at different samples are uncorrelated. The model is good when the signal moves across many steps in an irregular way from one sample to the next. Its mean is zero and its power, or variance, is

$$
\sigma_e^2 = \int_{-\Delta/2}^{\Delta/2} e^2\,\frac{1}{\Delta}\,\dd e = \frac{1}{\Delta}\left[\frac{e^3}{3}\right]_{-\Delta/2}^{\Delta/2} = \frac{\Delta^2}{12} .
$$

The rms error is therefore $\Delta/\sqrt{12} = 0.289\,\Delta$.

## Six decibels per bit

Compare this power with that of a sine that fills the range. Its amplitude is $A$ and its mean power is $A^2/2$. From the definition of the step, $A = 2^B\Delta/2$, so the signal power is $2^{2B}\Delta^2/8$. The signal-to-noise ratio is

$$
\mathrm{SNR} = \frac{2^{2B}\Delta^2/8}{\Delta^2/12} = \frac{3}{2}\,2^{2B} .
$$

In decibels, using $10\log_{10}$ of the power ratio,

$$
\mathrm{SNR_{dB}} = 20B\log_{10}2 + 10\log_{10}\tfrac32 = 6.02\,B + 1.76 .
$$

**Each extra bit halves the step and gains about 6 dB.** The constant $1.76$ belongs to the full-scale sine. Another waveform has another constant, and a sine $20\unit{dB}$ below full scale has an SNR $20\unit{dB}$ lower, because the noise does not shrink with the signal.

## Dither: making the error behave

The noise model fails for small signals. A sine of amplitude $0.4\,\Delta$ centred on a level is always rounded to that level, so the output is constant and the signal has vanished. For slightly larger periodic signals, the error repeats with the signal and appears as harmonics instead of noise.

The remedy is **dither**: a small random signal $d$ added before rounding. Suppose $d$ is uniform between $-\Delta/2$ and $\Delta/2$, and let the input lie a fraction $\varphi$ of a step above level $k$, so $x = (k+\varphi)\Delta$ with $0\le\varphi<1$. The sum is rounded to $k+1$ if $d > (\tfrac12-\varphi)\Delta$. The favourable part of the interval has length $\varphi\Delta$ out of $\Delta$, so this happens with probability $\varphi$. Otherwise the sum is rounded to $k$. The mean output is

$$
E[y] = (1-\varphi)\,k\Delta + \varphi\,(k+1)\Delta = (k+\varphi)\Delta = x .
$$

On average the quantiser has become exactly linear, and details smaller than one step survive in the average of many samples. The variance of the output is $\varphi(1-\varphi)\Delta^2$, which still depends on the signal. Adding a second independent uniform dither of the same width removes this dependence. The sum of the two has a triangular distribution, and the total error power is then

$$
\sigma_e^2 = \frac{\Delta^2}{12} + 2\,\frac{\Delta^2}{12} = \frac{\Delta^2}{4}
$$

for every input away from the ends of the range. This is three times the original power, a loss of $4.77\unit{dB}$. The gain is a steady noise in place of distortion.

## Oversampling and noise shaping

Let the signal occupy frequencies up to $f_0$, and sample at $f_s = 2f_0R$, where $R\ge1$ is the **oversampling ratio**. The total error power is still $\Delta^2/12$, but in the model it is white: its two-sided [power spectral density](../linear-systems/random-signals-and-power-spectra.md) is $\Delta^2/(12f_s)$ from $-f_s/2$ to $f_s/2$. A digital low-pass filter keeps only $-f_0$ to $f_0$, and the noise that remains is

$$
P_0 = \frac{\Delta^2}{12f_s}\,2f_0 = \frac{\Delta^2}{12\,R} .
$$

Doubling the sampling rate gains $3\unit{dB}$, or half a bit.

**Noise shaping** does better. Store the last error and subtract it from the next input. The quantiser then receives $u[n] = x[n] - e[n-1]$ and gives

$$
y[n] = u[n] + e[n] = x[n] + e[n] - e[n-1] .
$$

The signal passes unchanged, while the error is replaced by its difference between neighbouring samples. At low frequencies neighbouring values nearly cancel. With $\Omega = 2\pi f/f_s$ and $\mathrm{j}$ the imaginary unit, the error is multiplied by $1 - e^{-\mathrm{j}\Omega}$, whose squared modulus is $4\sin^2(\Omega/2)$. The signal band is $|\Omega|\le\pi/R$. For large $R$ we may use $2\sin(\Omega/2)\approx\Omega$, so

$$
P_1 = \frac{\Delta^2}{12}\,\frac{1}{2\pi}\int_{-\pi/R}^{\pi/R}\Omega^2\,\dd\Omega = \frac{\Delta^2}{12}\,\frac{\pi^2}{3R^3} .
$$

Now each doubling of the rate gains $9\unit{dB}$, or one bit and a half. The noise has not been destroyed. Over the full band the mean of $4\sin^2(\Omega/2)$ is $2$, so the total noise power has doubled. It has been moved to high frequencies, where the digital filter removes it.

![Left: a sine of amplitude $3.4\Delta$ and its rounded samples, with the error drawn below on the same scale. It stays between plus and minus half a step. Right: improvement of the signal-to-noise ratio in the signal band against the oversampling ratio, about 3 dB per doubling without shaping and 9 dB per doubling with first-order shaping. At ratio 1 shaping makes the noise 3 dB worse.](../../../figures/signals-and-systems/digital-signal-processing/quantisation-error-and-noise-shaping.svg)

## Worked example: a 12-bit converter

A converter has $B=12$ and accepts $\pm1\unit{V}$. The signal is a full-scale sine inside a band $f_0 = 4\unit{kHz}$.

1. The step is $\Delta = 2/4096 = 0.488\unit{mV}$, and the rms error is $\Delta/\sqrt{12} = 0.141\unit{mV}$.
2. At $f_s = 8\unit{kHz}$ the SNR is $6.02\times12+1.76 = 74.0\unit{dB}$. Directly, the signal rms is $0.707\unit{V}$, and $20\log_{10}(0.707/0.000141) = 74.0\unit{dB}$.
3. With $R = 64$, so $f_s = 512\unit{kHz}$, the gain is $10\log_{10}64 = 18.1\unit{dB}$. The SNR in the band is $92.1\unit{dB}$, and the noise is $17.6\unit{\mu V}$ rms. This equals three extra bits.
4. With first-order shaping as well, the gain is $30\log_{10}64 - 10\log_{10}(\pi^2/3) = 54.2 - 5.2 = 49.0\unit{dB}$. The SNR would be $123.0\unit{dB}$, with $0.50\unit{\mu V}$ rms of quantisation noise.

**Checks.** $P_0$ and $P_1$ are in $\mathrm{V^2}$, because $R$ is a pure number. For $R=1$, $P_0$ returns to $\Delta^2/12$. The formula for $P_1$ must not be used there, because it assumes large $R$: the exact integral gives $2\Delta^2/12$, so shaping without oversampling makes things worse.

## Common mistakes and limits

- **Treating the last figure as a promise.** The formulas count quantisation alone. In a real circuit, thermal noise, clock jitter and unequal steps add their own errors, and one of them may dominate.
- **Forgetting the headroom.** To avoid clipping, signals with rare high peaks are kept well below full scale, and the SNR falls by the same number of decibels.
- **Oversampling a constant.** If the input is constant and there is neither dither nor other noise, every sample has the same error. Averaging a thousand of them changes nothing.
- **Relying on whiteness.** With few levels or slow inputs, the error of a noise shaper can itself be periodic and produce audible tones. Dither helps here too.

Noise shaping with a quantiser of one or a few bits at a very high rate is the principle of delta-sigma converters. Rounding inside a computation follows the same rules, and it matters most in [IIR filters](iir-filters.md), where the error is fed back.
