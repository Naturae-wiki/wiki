---
id: signals-and-systems/digital-signal-processing/short-time-fourier-transform
title: "Short-time Fourier transform"
summary: "Spectrograms that show how a spectrum changes in time, and the trade-off between time and frequency resolution."
prerequisites: [signals-and-systems/digital-signal-processing/spectral-leakage-and-windows]
tags: [stft, spectrogram, time-frequency-analysis, windows]
aliases: ["trasformata di Fourier a breve termine", "spettrogramma"]
references:
  - title: "Short-time Fourier transform"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Short-time_Fourier_transform
    license: CC-BY-SA-4.0
    note: "Checked: sliding window definition, spectrogram as squared magnitude, inversion by overlap-add, wide window for frequency and narrow for time resolution, Gaussian window optimal."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Fourier transform of a whole melody tells which notes were played, but not when. The timing is not lost, since the transform can be inverted, but it is hidden in the phases, where nobody can read it. A musical score is more useful: time runs to the right, pitch runs upwards, and each note has its place. The **short-time Fourier transform** (STFT) builds such a picture from a recorded signal. Cut out a short piece, compute its spectrum, move along a little, and repeat. The spectra placed side by side form a map of time and frequency. The length of the piece is a real choice: short pieces show *when*, long pieces show *which frequency*, and no choice shows both perfectly.

## Definition

Let $x[n]$ be a signal sampled at rate $f_s$, in $\mathrm{Hz}$, and let $w[n]$ be a [window](spectral-leakage-and-windows.md) of $N$ samples, zero outside $0 \le n \le N-1$. Move the window in steps of $H$ samples, the **hop**. The STFT is

$$
X[m, k] = \sum_{n=0}^{N-1} x[n + mH]\,w[n]\,e^{-\mathrm j2\pi kn/N} ,
$$

where $\mathrm j$ is the imaginary unit. For each **frame** $m$ this is the [discrete Fourier transform](discrete-fourier-transform.md) of one windowed piece, computed with the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md). Frame $m$ is centred at the time $t_m = (mH + N/2)/f_s$, and bin $k$ is the frequency $f_k = kf_s/N$. The values have the units of $x$.

The **spectrogram** is the picture of $|X[m,k]|^2$, usually as shades of grey or colour on a decibel scale. It drops the phase.

A steady tone gives a horizontal line, a click gives a vertical line, and a tone of rising pitch gives a sloping line.

## Getting the signal back

The STFT itself loses nothing if the frames overlap suitably. The inverse DFT of frame $m$ returns the windowed piece $x[n+mH]\,w[n]$. Put each piece back in its place and add. At sample $n$ the sum is

$$
\sum_m x[n]\,w[n - mH] = x[n]\sum_m w[n - mH] .
$$

So the signal returns exactly if the shifted windows add up to a constant, which can then be divided out. This is the **overlap-add** condition. The Hann window $w[n] = \tfrac12 - \tfrac12\cos(2\pi n/N)$ with $H = N/2$ satisfies it, because a shift by half a window changes the sign of the cosine:

$$
\left(\tfrac12 - \tfrac12\cos\tfrac{2\pi n}{N}\right) + \left(\tfrac12 + \tfrac12\cos\tfrac{2\pi n}{N}\right) = 1 .
$$

This allows processing in the time-frequency plane: change some values, such as those of a disturbing whistle, and transform back.

## The resolution trade-off

Let the window last $T = N/f_s$ seconds. In time, events inside the same window are not separated by its position. In frequency, each tone is replaced by a copy of the transform of the window, whose width is proportional to $1/T$. For the Hann window the squared window falls to half over a width $0.36\,T$, and its squared transform falls to half over a width $1.44/T$. Changing $T$ improves one and worsens the other by the same factor. The product stays at $0.52$.

Can a better window avoid this? Measure the widths by standard deviations. Treat $|w(t)|^2$ and $|W(f)|^2$, each normalised to unit area, as distributions with standard deviations $\sigma_t$ and $\sigma_f$. For every window of finite energy

$$
\sigma_t\,\sigma_f \ge \frac{1}{4\pi} \approx 0.0796 .
$$

This is the mathematics of the [uncertainty principle](../../quantum-mechanics/postulates-and-formalism/uncertainty-principle.md), applied to a signal. Equality holds for the Gaussian. Take $w(t) = e^{-t^2/4\sigma_t^2}$, so that $|w|^2 = e^{-t^2/2\sigma_t^2}$ has standard deviation $\sigma_t$. Its [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) is proportional to $e^{-4\pi^2\sigma_t^2f^2}$, and the square of that is

$$
|W(f)|^2 \propto e^{-8\pi^2\sigma_t^2f^2} = e^{-f^2/2\sigma_f^2}, \qquad \sigma_f = \frac{1}{4\pi\sigma_t} .
$$

The Hann window has $\sigma_t\sigma_f = 0.0817$, only $2.6\%$ above the limit. A cleverer window shape therefore gains very little. The useful choice is the length.

## Worked example: two tones and two clicks

A signal sampled at $8000\unit{Hz}$ contains tones of amplitude 1 at $1000$ and $1060\unit{Hz}$, and two one-sample clicks of height 25, $20\unit{ms}$ apart. Compare Hann windows of two lengths.

| | $N = 64$ | $N = 512$ |
|---|---|---|
| duration $T$ | $8\unit{ms}$ | $64\unit{ms}$ |
| bin spacing $f_s/N$ | $125\unit{Hz}$ | $15.6\unit{Hz}$ |
| half-power width in frequency | $180\unit{Hz}$ | $22.5\unit{Hz}$ |
| half-power width in time | $2.9\unit{ms}$ | $23\unit{ms}$ |
| tones $60\unit{Hz}$ apart | merged | separate |
| clicks $20\unit{ms}$ apart | separate | merged |

![Spectrograms of the same signal: tones at 1000 and 1060 Hz and two clicks 20 ms apart. With the 8 ms window the clicks are two sharp vertical lines, and the tones form one band that beats. With the 64 ms window the tones are two lines, and the clicks form one broad column crossed by fringes. Darker means stronger; 0 dB is a tone of amplitude 1.](../../../figures/signals-and-systems/digital-signal-processing/spectrograms-short-and-long-window.svg)

What was merged has not disappeared; it shows up in the other direction. In the left picture the two tones beat, and the band darkens and fades with period $1/60\unit{Hz} = 16.7\unit{ms}$. The short window follows the beats because it is shorter than one of them. In the right picture the two clicks interfere, and the column has fringes $1/20\unit{ms} = 50\unit{Hz}$ apart. Each picture describes the same signal in a different way.

**A moving frequency.** Let the frequency rise at $c$ hertz per second. Within a window it moves by about $cT$, while the window itself has a width of about $1/T$. A short window blurs through $1/T$, a long one through $cT$. The two are equal at

$$
T \approx \frac{1}{\sqrt c} .
$$

For $c = 2000\unit{Hz/s}$ this gives $T \approx 22\unit{ms}$ and a width of the order of $45\unit{Hz}$. Making the window longer than this makes the line *thicker*, although the bins get closer.

## Checks, mistakes and limits

- **Dimensions.** $c$ is in $\mathrm{Hz/s} = \mathrm{s^{-2}}$, so $1/\sqrt c$ is a time.
- **Limiting cases.** One window as long as the record gives the ordinary spectrum, with no time axis. A window of one sample gives $|x[n]|^2$ at every frequency, with no frequency information.
- **"A smaller hop improves the time resolution."** It draws more points on the same blurred picture. The window length sets the blur.
- **"Zero padding improves the frequency resolution."** It interpolates between bins, as the figure does. Two merged tones stay merged.
- **Comparing levels of tones and noise.** The reading of a tone depends on $\sum w[n]$ and that of noise on $\sum w^2[n]$. One scale factor cannot be right for both. For the same reason a click looks weaker with a longer window: here a click falls from $+3.9$ to $-14.2\unit{dB}$.
- **Reading noise as structure.** A single frame of [random noise](../linear-systems/random-signals-and-power-spectra.md) has a very irregular spectrum. Isolated dark spots need not mean anything.
- **Forgetting the phase.** Two signals that differ in sign have identical spectrograms.

The STFT uses the same window at all frequencies. If low frequencies change slowly and high ones quickly, a window that shortens as the frequency rises is a better match. That idea leads to [wavelets](../../functional-analysis/operators/wavelets.md). When a fixed set of frequencies carries data in successive frames, the same mathematics describes [orthogonal frequency-division multiplexing](../communications/orthogonal-frequency-division-multiplexing.md).
