---
id: signals-and-systems/digital-signal-processing/discrete-fourier-transform
title: "Discrete Fourier transform"
summary: "The spectrum of a finite sequence: frequency bins, circular convolution, zero padding, and its relation to the continuous transform."
prerequisites: [signals-and-systems/digital-signal-processing/aliasing-and-reconstruction, analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [dft, spectrum, circular-convolution, zero-padding]
aliases: [trasformata discreta di Fourier, DFT]
references:
  - title: "Discrete Fourier transform"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Discrete_Fourier_transform
    license: CC-BY-SA-4.0
    note: "Checked: sign and 1/N convention of the transform pair, and that circular convolution becomes an elementwise product."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A computer cannot calculate a Fourier integral over all time: it holds a finite list of $N$ numbers. The **discrete Fourier transform** (DFT) is the Fourier analysis made for such a list. It compares the list with $N$ rotating complex exponentials, the first making 0 turns over the record, the next 1 turn, then 2, up to $N-1$. The result says how much of each is present. Nothing is lost: $N$ numbers go in, $N$ numbers come out, and the list can be rebuilt exactly. The price is that the DFT treats the list as **one period of an endless repetition**. Most of its surprising properties follow from that sentence.

## Definition and inverse

For a sequence $x[0], \dots, x[N-1]$, real or complex, the DFT is

$$
X[k] = \sum_{n=0}^{N-1} x[n]\,e^{-\mathrm{j}2\pi kn/N}, \qquad k = 0, 1, \dots, N-1,
$$

where $\mathrm{j}$ is the imaginary unit. $X[k]$ has the same units as $x[n]$. The inverse is

$$
x[n] = \frac1N\sum_{k=0}^{N-1} X[k]\,e^{\mathrm{j}2\pi kn/N} .
$$

To prove it, insert the definition into the right-hand side, with summation index $l$ in place of $n$, and exchange the sums:

$$
\frac1N\sum_{k=0}^{N-1} X[k]\,e^{\mathrm{j}2\pi kn/N}
= \sum_{l=0}^{N-1} x[l]\left[\frac1N\sum_{k=0}^{N-1} e^{\mathrm{j}2\pi k(n-l)/N}\right] .
$$

The bracket is a geometric sum with ratio $r = e^{\mathrm{j}2\pi(n-l)/N}$. If $l = n$, then $r = 1$ and the bracket is 1. If $l \ne n$, then $r \ne 1$, because $|n - l| < N$, and the sum is $(1 - r^N)/(1 - r) = 0$, because $r^N = e^{\mathrm{j}2\pi(n-l)} = 1$. The term $l = n$ alone survives and gives $x[n]$. The exponentials are orthogonal, and that is why the inversion is exact.

The factor $1/N$ may be placed differently: some texts put it in the forward transform, or $1/\sqrt N$ in both. Check the convention before comparing amplitudes.

## Frequency bins and the continuous transform

Suppose the list holds samples $x[n] = x(nT)$ taken at the rate $f_s = 1/T$. The exponential number $k$ advances $k/N$ turns per sample, so its frequency is

$$
f_k = \frac{k}{N}\,f_s = \frac{k}{NT} .
$$

The spacing of these **bins** is $\Delta f = f_s/N = 1/(NT)$, the inverse of the record length: in $\mathrm{Hz}$ when $T$ is in seconds. A longer record gives finer bins; a faster sampling rate with the same record length gives a wider range, not finer bins.

By [aliasing](aliasing-and-reconstruction.md), the frequencies $f_k$ and $f_k - f_s$ are the same for sampled data. Bins above $N/2$ are therefore usually read as negative frequencies: $k = N-1$ means $-\Delta f$. For real $x[n]$, taking the complex conjugate of the definition gives $X[N-k] = X[k]^*$, so the upper half repeats the information of the lower half.

What does $X[k]$ say about the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) $X_c(f) = \int x(t)\,e^{-\mathrm{j}2\pi ft}\,\dd t$? If the signal is zero outside $0 \le t < NT$, replace the integral by a sum with step $T$:

$$
X_c(f_k) \approx T\sum_{n=0}^{N-1} x(nT)\,e^{-\mathrm{j}2\pi f_k nT} = T\,X[k] .
$$

The approximation is useful for $|f_k| < f_s/2$, after the upper bins are read as negative frequencies. Its error is exactly the aliasing: $T X[k]$ is the sum of $X_c(f_k - mf_s)$ over all integers $m$ (at a jump, the sample must be the mean of the two sides). A signal that continues outside the record is also cut by it, which spreads its spectral lines. That second effect has its own page, [spectral leakage and windows](spectral-leakage-and-windows.md).

## Circular convolution

For the continuous transform, [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) becomes a product. For the DFT the same is true, with one change. Let $Y[k] = X[k]H[k]$ and transform back:

$$
y[n] = \frac1N\sum_{k=0}^{N-1}\sum_{l=0}^{N-1} x[l]\,e^{-\mathrm{j}2\pi kl/N}\,H[k]\,e^{\mathrm{j}2\pi kn/N}
= \sum_{l=0}^{N-1} x[l]\left[\frac1N\sum_{k=0}^{N-1}H[k]\,e^{\mathrm{j}2\pi k(n-l)/N}\right] .
$$

The bracket is the inverse DFT of $H$ at index $n - l$. This index can be negative, but the exponential does not change when $n - l$ grows by $N$, so the bracket equals $h[(n-l) \bmod N]$:

$$
y[n] = \sum_{l=0}^{N-1} x[l]\,h[(n - l) \bmod N] .
$$

This is **circular convolution**: what runs off the end comes back at the beginning. A [linear time-invariant](../linear-systems/linear-time-invariant-systems.md) filter needs ordinary, linear convolution instead. If $x$ has $L$ values and $h$ has $M$, the linear result has $L + M - 1$ values. Append zeros to both until $N \ge L + M - 1$ and nothing wraps, so the two convolutions agree.

## A worked example

Take $x = (1, 2, 0, -1)$, so $N = 4$ and $e^{-\mathrm{j}2\pi/4} = -\mathrm{j}$. Then

$$
\begin{aligned}
X[0] &= 1 + 2 + 0 - 1 = 2, \\
X[1] &= 1 + 2(-\mathrm{j}) + 0 - (\mathrm{j}) = 1 - 3\mathrm{j}, \\
X[2] &= 1 - 2 + 0 + 1 = 0, \\
X[3] &= 1 + 2\mathrm{j} + 0 - (-\mathrm{j}) = 1 + 3\mathrm{j} .
\end{aligned}
$$

As expected for real data, $X[3] = X[1]^*$. If the samples were taken at $f_s = 8\unit{kHz}$, the bins would lie at $0$, $2$, $4$ and $-2\unit{kHz}$.

*Energy check.* [Parseval's theorem](../../analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md) for the DFT reads $\sum_n |x[n]|^2 = \frac1N\sum_k |X[k]|^2$. On the left, $1 + 4 + 0 + 1 = 6$. On the right, $(4 + 10 + 0 + 10)/4 = 6$.

*Filtering.* Convolve $x$ with $h = (1, 1)$, which adds each sample to the previous one. The linear result has $4 + 2 - 1 = 5$ values: $(1, 3, 2, -1, -1)$. Multiplying 4-point DFTs gives $(0, 3, 2, -1)$ instead: the fifth value, $-1$, has wrapped round and been added to the first. With both sequences padded to 8 points, the product of DFTs gives $(1, 3, 2, -1, -1, 0, 0, 0)$, the correct answer.

![Top: magnitude of the transform of the sequence 1, 2, 0, -1. Squares: its 4-point DFT. Open circles: the DFT after padding with zeros to 16 points, which takes more samples of the same solid curve. Bottom: convolution of the same sequence with 1, 1. The circular result (squares, dashed) differs from the linear one (circles, solid) at index 0, where the value at index 4 has wrapped round.](../../../figures/signals-and-systems/digital-signal-processing/dft-bins-and-circular-convolution.svg)

*Amplitudes.* Sample $2\cos(2\pi\cdot100\,t) + \cos(2\pi\cdot240\,t)$, with $t$ in seconds, at $f_s = 1000\unit{Hz}$ for $N = 50$ points. The bins are $20\unit{Hz}$ apart, so the tones fall exactly on $k = 5$ and $k = 12$. The DFT gives $|X[5]| = 50$ and $|X[12]| = 25$. A cosine of amplitude $A$ on a bin contributes $AN/2$ there and $AN/2$ at $N - k$, so $2|X[k]|/N$ returns the amplitudes 2 and 1. This rule does not hold for $k = 0$ or $k = N/2$, which have no separate partner.

## What zero padding does, and common mistakes

Appending zeros to a sequence does not change the function

$$
X(\nu) = \sum_{n=0}^{N-1} x[n]\,e^{-\mathrm{j}2\pi\nu n},
$$

the discrete-time Fourier transform, with $\nu$ in cycles per sample. The DFT samples it at $\nu = k/N$. More points $N$ mean denser samples of the *same* curve, as the figure shows.

- **"Zero padding improves the resolution."** It draws the curve more smoothly and helps to locate a peak. Two tones closer than about $1/(NT)$, with $NT$ the length of the *measured* record, still merge into one broad peak in general. Separating them this way needs a longer measurement.
- **Forgetting the wrap.** Filtering by multiplying DFTs without padding corrupts the edges of the output.
- **Reading bin $k$ as a frequency without $f_s$ and $N$.** The index has no units. The conversion is $f_k = kf_s/N$.
- **Confusing the DFT with the FFT.** The [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) is a family of algorithms that compute the DFT in a number of operations of order $N\log N$ instead of $N^2$. Apart from rounding, the result is the same.

*Limiting case.* For $N = 1$ the DFT is $X[0] = x[0]$: a single sample has only a mean value.

A single DFT describes the whole record and does not show directly when a frequency was present. Applying it to short, successive pieces gives the [short-time Fourier transform](short-time-fourier-transform.md). The property that circular convolution becomes a product is also what makes [orthogonal frequency-division multiplexing](../communications/orthogonal-frequency-division-multiplexing.md) work.
