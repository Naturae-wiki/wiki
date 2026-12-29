---
id: signals-and-systems/digital-signal-processing/spectral-leakage-and-windows
title: "Spectral leakage and windows"
summary: "Why a finite record smears spectral lines, and how window functions trade main-lobe width against side lobes."
prerequisites: [signals-and-systems/digital-signal-processing/discrete-fourier-transform]
tags: [spectral-analysis, windows, leakage, dft]
aliases: [dispersione spettrale, finestratura, funzioni finestra]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Window function"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Window_function
    license: CC-BY-SA-4.0
    note: "Checked: Hann, Hamming and Blackman coefficients, Hann side lobes falling 18 dB per octave, leakage hidden when a tone is on a bin. Our side-lobe levels were computed, not taken from it."
---

A pure tone that lasts for ever has a spectrum with a single sharp line. Nobody can record for ever. A measurement starts, stops, and keeps a finite piece, and a finite piece of a tone is no longer a pure tone: it is a tone that was switched on and off. Its spectrum has a peak of finite width, surrounded by smaller ripples that reach across the whole frequency range. Energy that belongs to one frequency appears at others. This is **spectral leakage**. It can hide a weak tone behind a strong one, even when the two frequencies are far apart. The usual remedy is to fade the record in and out smoothly instead of cutting it. That lowers the distant ripples, and the price is a wider peak.

## Cutting is multiplying

Let $x[n]$ be a sampled signal and let $w[n]$ be a **window**: a sequence that is zero outside $0 \le n \le N-1$. The recorded piece is the product $w[n]\,x[n]$. A plain cut is the **rectangular window**, $w[n] = 1$ inside the record.

Take a complex tone $x[n] = A\,e^{\mathrm{j}2\pi\nu_0 n}$, where $\mathrm{j}$ is the imaginary unit and $\nu_0 = f_0/f_s$ is the frequency in cycles per sample ($f_0$ is the tone frequency and $f_s$ the sampling rate, both in $\mathrm{Hz}$). The transform of the piece is

$$
X_w(\nu) = \sum_{n=0}^{N-1} w[n]\,A\,e^{\mathrm{j}2\pi\nu_0 n}\,e^{-\mathrm{j}2\pi\nu n}
= A\,W(\nu - \nu_0), \qquad
W(\nu) = \sum_{n=0}^{N-1} w[n]\,e^{-\mathrm{j}2\pi\nu n} .
$$

The sharp line has been replaced by a copy of $W$, the transform of the window, centred on the tone. For a sum of tones, each is replaced by its own copy, and the copies add as complex numbers. This is the [convolution theorem](../../analysis/fourier-analysis-and-transforms/convolution.md): a product in time is a convolution in frequency.

The [discrete Fourier transform](discrete-fourier-transform.md) (DFT) reads this curve at $\nu = k/N$, the bins, spaced by $\Delta f = f_s/N$.

## The rectangular window

For $w[n] = 1$ the sum is geometric, with ratio $e^{-\mathrm{j}2\pi\nu}$:

$$
W_R(\nu) = \frac{1 - e^{-\mathrm{j}2\pi\nu N}}{1 - e^{-\mathrm{j}2\pi\nu}}
= e^{-\mathrm{j}\pi\nu(N-1)}\,\frac{\sin(\pi N\nu)}{\sin(\pi\nu)} .
$$

The second form follows by taking $e^{-\mathrm{j}\pi\nu N}$ out of the numerator and $e^{-\mathrm{j}\pi\nu}$ out of the denominator. Measure the offset from the tone in bins, $u = N\nu$. For $|u| \ll N$ the sine below is close to its argument, and

$$
|W_R| \approx N\left|\frac{\sin\pi u}{\pi u}\right| .
$$

There is a **main lobe** between the zeros at $u = -1$ and $u = 1$, and then **side lobes**. The highest side lobe is $13.3\unit{dB}$ below the peak, and the lobe heights fall as $1/u$, which is $6\unit{dB}$ for each doubling of the offset.

The zeros lie at whole numbers of bins. If the tone sits exactly on a bin, the DFT reads the other bins at the zeros and shows one clean line. If it sits between two bins, the DFT reads the side lobes near their tops. The side lobes are present in both cases; on a bin, the DFT happens not to show them. Another way to see it: the DFT treats the record as one period, and a tone that does not complete a whole number of cycles has a jump, or at least a kink, where the period repeats.

## The Hann window

A smoother choice is the **Hann window**, which rises from zero and returns to it:

$$
w[n] = \tfrac12 - \tfrac12\cos\frac{2\pi n}{N}
= \tfrac12 - \tfrac14 e^{\mathrm{j}2\pi n/N} - \tfrac14 e^{-\mathrm{j}2\pi n/N} .
$$

Each exponential shifts the rectangular transform by one bin, so three shifted copies add:

$$
W_H(\nu) = \tfrac12 W_R(\nu) - \tfrac14 W_R\!\left(\nu - \tfrac1N\right) - \tfrac14 W_R\!\left(\nu + \tfrac1N\right) .
$$

For large $N$ and $|u| \ll N$, $W_R \approx N e^{-\mathrm{j}\pi u}\sin(\pi u)/(\pi u)$. Replacing $u$ by $u \pm 1$ changes the sign of both the exponential and the sine, so their product is unchanged and only the denominator moves:

$$
W_H \approx \frac{N e^{-\mathrm{j}\pi u}\sin\pi u}{\pi}\left[\frac{1}{2u} - \frac{1}{4(u-1)} - \frac{1}{4(u+1)}\right]
= \frac N2\,e^{-\mathrm{j}\pi u}\,\frac{\sin\pi u}{\pi u\,(1 - u^2)} .
$$

The last step uses $\frac{1}{u-1} + \frac{1}{u+1} = \frac{2u}{u^2-1}$. The side lobes of the three copies nearly cancel, and what remains falls as $1/u^3$, or $18\unit{dB}$ per doubling. At $u = \pm1$ the zero of the sine is cancelled by the zero of $1-u^2$, so the first zeros are at $u = \pm2$: the main lobe is twice as wide.

The table compares common windows, all of length $N$ and written as $a_0 - a_1\cos(2\pi n/N) + a_2\cos(4\pi n/N)$. The gain is the mean value of $w$, equal to $a_0$.

| Window | $a_0,\ a_1,\ a_2$ | Main lobe, zero to zero (bins) | Highest side lobe (dB) |
|---|---|---|---|
| Rectangular | 1, 0, 0 | 2 | $-13.3$ |
| Hann | 0.5, 0.5, 0 | 4 | $-31.5$ |
| Hamming | 0.54, 0.46, 0 | 4 | $-42.7$ |
| Blackman | 0.42, 0.5, 0.08 | 6 | $-58.1$ |

The Hamming window has a lower first side lobe than the Hann window, but it does not reach zero at its ends, so its distant side lobes fall only as $1/u$.

## Worked example: a weak tone beside a strong one

Sample at $f_s = 1000\unit{Hz}$ and keep $N = 100$ points, a record of $0.1\unit{s}$. The bins are $10\unit{Hz}$ apart. The signal contains a cosine of amplitude 1 at $125\unit{Hz}$, halfway between bins 12 and 13, and a cosine of amplitude 0.01 ($-40\unit{dB}$) at $230\unit{Hz}$, on bin 23.

To read an amplitude, divide by the gain of the window: a cosine of amplitude $A$ on a bin gives $|X_w| = \tfrac12 A\sum_n w[n]$ there, so $A = 2|X_w|/\sum_n w[n]$.

*Rectangular.* At $230\unit{Hz}$ the strong tone is $u = 10.5$ bins away. Its side lobe there has height $1/(\pi\cdot10.5) = 0.030$. The computed value for the strong tone alone is 0.040, because the cosine also has a line at $-125\unit{Hz}$, whose side lobes add. The weak tone, of amplitude 0.010, is four times smaller than this leakage and is lost in it.

*Hann.* At the same offset the formula gives $1/[\pi\cdot10.5\,(10.5^2 - 1)] = 0.00028$, and so does the full calculation. The weak tone is now about 35 times larger than the leakage. The DFT reads 0.0100 at bin 23, as it should.

![Top: transforms of the rectangular (dashed) and Hann (solid) windows for 100 points, each divided by its peak. The Hann main lobe is twice as wide, and its side lobes are lower and fall faster. Bottom: DFT amplitudes of a tone of amplitude 1 at 125 Hz plus a tone of amplitude 0.01 at 230 Hz. With the rectangular window (squares, dashed) the weak tone is lost in the leakage; with the Hann window (circles, solid) it stands out at its level of -40 dB.](../../../figures/signals-and-systems/digital-signal-processing/window-kernels-and-leakage.svg)

The peak itself is also misread. The strong tone lies half a bin from the nearest bins, and the two bins read 0.63 and 0.65 with the rectangular window, and 0.85 with the Hann window, instead of 1. This is **scalloping loss**. The Hann window reduces it because its main lobe is flatter near the top.

## Checks, limits and common mistakes

*Dimensions.* $W$ is a sum of pure numbers, so $X_w$ has the units of $x$. The main-lobe width in hertz is a number of bins times $f_s/N$, the inverse of the record duration.

*Limiting case.* As $N$ grows, every lobe keeps its shape in bins, but a bin shrinks in hertz. The peak tends to a sharp line, as expected for an endless record.

- **"A window removes leakage."** It redistributes it: less far from the tone, more in the bins next to it. A tone exactly on a bin shows one line with the rectangular window and three with the Hann window.
- **Using a window to separate two close tones of equal strength.** The wider main lobe makes this harder. A longer record is the direct cure. Windows help when the levels are very different and the frequencies are not too close.
- **Forgetting the gain.** The Hann window halves the reading of a tone unless the result is divided by the sum of $w[n]$.
- **Zero padding against leakage.** Padding draws more points on the same curve $X_w(\nu)$. The side lobes stay.
- **Confusing leakage with aliasing.** [Aliasing](aliasing-and-reconstruction.md) comes from sampling too slowly, leakage from observing for a finite time. Each can occur without the other.

The choice also affects noise: a wider main lobe collects noise from more frequencies. This matters when estimating the power spectrum of [random signals](../linear-systems/random-signals-and-power-spectra.md).

Windows return in the [short-time Fourier transform](short-time-fourier-transform.md), where a window slides along the signal, and in the design of [FIR filters](fir-filters.md), where the same lobes set how well a filter blocks unwanted frequencies.
