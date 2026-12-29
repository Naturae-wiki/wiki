---
id: signals-and-systems/digital-signal-processing/aliasing-and-reconstruction
title: "Aliasing and reconstruction"
summary: "What happens below the Nyquist rate, anti-aliasing filters, the zero-order hold, and how a signal is rebuilt from its samples in practice."
prerequisites: [signals-and-systems/linear-systems/continuous-and-discrete-signals, analysis/fourier-analysis-and-transforms/sampling-theorem]
tags: [sampling, aliasing, reconstruction, zero-order-hold]
aliases: [aliasing, ricostruzione del segnale, filtro anti-aliasing]
references:
  - title: "Zero-order hold"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Zero-order_hold
    license: CC-BY-SA-4.0
    note: "Checked: rectangular impulse response of the hold, and its loss of 3.9224 dB (gain 2/pi) at the Nyquist frequency."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Film a turning wheel with a camera and it may seem to turn slowly, or backwards. The camera sees the wheel only at separate instants, and a slow rotation fits those instants as well as the true fast one. Sampling an electrical signal has the same weakness: a fast oscillation can pass through exactly the same sample values as a slow one. The fast one then appears in the data under a false, lower frequency. This is **aliasing**, and once the samples are taken, nothing in them tells the two apart. **Reconstruction** is the opposite step, from samples back to a continuous signal, and it has a matching problem: many curves pass through the same points, and the electronics must choose the right one.

## Folding of frequencies

A [continuous signal](../linear-systems/continuous-and-discrete-signals.md) $x(t)$ is measured every $T$ seconds, giving $x[n] = x(nT)$. The sampling rate is $f_s = 1/T$, in $\mathrm{Hz}$. Take a tone $x(t) = \cos(2\pi f t + \varphi)$ and add any integer multiple $m f_s$ to its frequency. At the sampling instants

$$
\cos\!\big(2\pi (f + m f_s) nT + \varphi\big) = \cos(2\pi f nT + 2\pi m n + \varphi) = \cos(2\pi f nT + \varphi),
$$

because $f_s T = 1$ and $mn$ is an integer. The samples are identical. Since the cosine is even, a frequency $-f$ with phase $-\varphi$ also gives the same samples as $f$ with phase $\varphi$. So every real tone has an equivalent between $0$ and $f_s/2$, at the **apparent frequency**

$$
f_a = |f - m f_s|, \qquad m = \text{the integer nearest to } f/f_s .
$$

The limit $f_s/2$ is the **Nyquist frequency**. Frequencies just above it are folded back just below it, as if the frequency axis were a strip of paper creased there. When $f - m f_s$ is negative the sign of the phase is reversed too, which is the wheel turning backwards.

The [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) says when this ambiguity is harmless: if $x(t)$ contains no frequencies at or above $B$, a rate $f_s \ge 2B$ is enough to determine it. The value $2B$ is the **Nyquist rate**. It belongs to the signal, while the Nyquist frequency $f_s/2$ belongs to the sampler.

## The spectrum of a sampled signal

For a general signal, represent the samples by impulses of area $T x[n]$ at the instants $nT$:

$$
x_s(t) = x(t)\; T\sum_{n=-\infty}^{\infty}\delta(t - nT) .
$$

The impulse train has period $T$, so it has a Fourier series. Each coefficient is $\frac1T\int T\delta(t)\,e^{-\mathrm{j}2\pi m f_s t}\,\dd t = 1$, taken over one period around $t=0$, where $\mathrm{j}$ is the imaginary unit. Therefore

$$
x_s(t) = \sum_{m=-\infty}^{\infty} x(t)\,e^{\mathrm{j}2\pi m f_s t}
\quad\Longrightarrow\quad
X_s(f) = \sum_{m=-\infty}^{\infty} X(f - m f_s),
$$

since multiplying by $e^{\mathrm{j}2\pi m f_s t}$ shifts the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) $X(f)$ by $m f_s$. Spectra here are two-sided. Sampling repeats the spectrum around every multiple of $f_s$. If $X(f)$ is confined to $|f| < f_s/2$, the copies do not touch, and a low-pass filter recovers the original. If it is wider, the copies overlap and add. The sum cannot in general be separated again, so a filter placed after the sampler cannot undo aliasing.

## The anti-aliasing filter

The cure is an analogue low-pass filter *before* the sampler. Real filters do not cut off abruptly, so some room is needed between the highest wanted frequency $B$ and the frequencies that must be suppressed. The lowest frequency that folds into the wanted band $0 \le f \le B$ is $f_s - B$. The filter therefore has the interval from $B$ to $f_s - B$ to go from passing to blocking.

Take speech with $B = 3.4\unit{kHz}$, and ask that anything folding into the band be reduced by at least $60\unit{dB}$. A Butterworth filter of order $N$ with its $3\unit{dB}$ frequency at $B$ has gain $1/\sqrt{1 + (f/B)^{2N}}$, so we need $(f/B)^{2N} \ge 10^6 - 1$ at $f = f_s - B$:

- At $f_s = 8\unit{kHz}$, $f = 4.6\unit{kHz}$ and $N \ge 22.9$. An analogue filter of order 23 is impractical. Sharper filter families reach the goal with a lower order, at the price of ripple.
- At $f_s = 64\unit{kHz}$, $f = 60.6\unit{kHz}$ and $N \ge 2.4$. Order 3 is enough, and gives $75\unit{dB}$.

This is why many converters **oversample**: a simple analogue filter protects a fast sampler, a sharp digital filter then limits the band, and only after that are the surplus samples discarded.

## Rebuilding the signal

In theory the copies are removed by an ideal low-pass filter with gain 1 up to $f_s/2$ and 0 above. In time this is the interpolation

$$
x(t) = \sum_{n=-\infty}^{\infty} x[n]\,\operatorname{sinc}\!\left(\frac{t - nT}{T}\right), \qquad \operatorname{sinc} u = \frac{\sin \pi u}{\pi u} .
$$

Each value of $x(t)$ between samples depends on all samples, including future ones, so the formula can only be approximated in real time. A basic digital-to-analogue converter does something simpler: it holds each value until the next one arrives. This **zero-order hold** turns each impulse of area $T x[n]$ into a rectangle of height $x[n]$ lasting $T$. Its impulse response is thus $1/T$ for $0 \le t < T$ and zero elsewhere, with frequency response

$$
H(f) = \frac1T\int_0^T e^{-\mathrm{j}2\pi f t}\,\dd t
= \frac{1 - e^{-\mathrm{j}2\pi fT}}{\mathrm{j}2\pi fT}
= e^{-\mathrm{j}\pi fT}\,\operatorname{sinc}(fT) .
$$

The last step takes out the factor $e^{-\mathrm{j}\pi fT}$ and uses $e^{\mathrm{j}\theta} - e^{-\mathrm{j}\theta} = 2\mathrm{j}\sin\theta$. Three effects can be read from it:

1. **Delay.** The phase factor is a delay of $T/2$: the staircase lags half a sample behind.
2. **Droop.** High frequencies in the band are weakened. At $f_s/2$ the gain is $2/\pi = 0.637$, a loss of $3.9\unit{dB}$.
3. **Images.** The copies around $f_s$, $2f_s$ and so on are reduced but not removed. They are the sharp steps of the staircase.

A practical output stage therefore adds an analogue **reconstruction filter** to remove the images, and often a digital correction proportional to $1/\operatorname{sinc}(fT)$ inside the band to cancel the droop.

![Top: a 5 kHz cosine (dashed) and a 3 kHz cosine (solid) pass through the same samples taken at 8 kHz. Bottom: gain of the zero-order hold at 8 kHz (solid) against the ideal filter (dashed). Vertical lines with squares: relative amplitudes in the held output of a 1 kHz tone, with images at 7, 9, 15 and 17 kHz.](../../../figures/signals-and-systems/digital-signal-processing/aliasing-and-zero-order-hold.svg)

## A worked example

A $5\unit{kHz}$ cosine of amplitude 1 is sampled at $8\unit{kHz}$ with no filter. The nearest multiple of $f_s$ is $8\unit{kHz}$, so $f_a = |5 - 8| = 3\unit{kHz}$. Check with the second sample, at $T = 0.125\unit{ms}$: $\cos(2\pi\cdot 0.625) = -0.707$ and $\cos(2\pi \cdot 0.375) = -0.707$. A tone at $13\unit{kHz}$ would also appear at $3\unit{kHz}$.

Now play the samples through a zero-order hold at the same rate. The output contains $3\unit{kHz}$ with amplitude $\operatorname{sinc}(0.375) = 0.784$, a droop of $2.1\unit{dB}$, delayed by $T/2 = 62.5\unit{\mu s}$. It also contains an image at $5\unit{kHz}$ with amplitude $\operatorname{sinc}(0.625) = 0.471$. A reconstruction filter cutting at $4\unit{kHz}$ removes this image and leaves a clean tone at the wrong frequency. The original is lost, although the output looks perfect.

**Checks.** The product $fT$ has no dimension, as the argument of a sine must. For $f \ll f_s$, $\operatorname{sinc}(fT) \to 1$: a slow signal passes the hold almost unchanged. With oversampling at $64\unit{kHz}$ the droop at $3.4\unit{kHz}$ is only $0.04\unit{dB}$, against $2.8\unit{dB}$ at $8\unit{kHz}$.

## Common mistakes and limits

- **Filtering after sampling.** A digital filter that removes $3\unit{kHz}$ removes the alias and any true $3\unit{kHz}$ signal together.
- **Sampling at exactly twice the frequency of a tone.** Samples of $\sin(2\pi f t)$ at $f_s = 2f$, taken from $t = 0$, are all zero. For a pure tone the inequality must be strict.
- **Thinking only of the wanted signal.** Noise and interference above $f_s/2$ fold too, even if the signal itself is narrow in frequency.
- **Expecting zero aliasing.** A signal of finite duration is never strictly band-limited. In practice the folded part is made small compared with the other errors, such as [quantisation noise](quantisation-noise.md).
- **Treating aliasing as always harmful.** If a signal occupies a known narrow band at high frequency, a suitable lower rate can shift it down on purpose, without overlap. This is bandpass sampling.

The repeated spectrum found here is the starting point of the [discrete Fourier transform](discrete-fourier-transform.md), which computes it at a finite set of frequencies. Digital filters such as [FIR filters](fir-filters.md) do the sharp filtering that oversampling moves out of the analogue circuit.
