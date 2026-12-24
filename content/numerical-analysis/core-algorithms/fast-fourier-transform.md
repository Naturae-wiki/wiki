---
id: numerical-analysis/core-algorithms/fast-fourier-transform
title: Fast Fourier transform
summary: An algorithm computing the discrete Fourier transform in N log N operations.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [numerical-methods, fourier-analysis, algorithms]
aliases: [trasformata di Fourier veloce, FFT]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The discrete Fourier transform (DFT) converts $N$ equally spaced samples of a signal into $N$ frequency components. The fast Fourier transform (FFT) is a way of arranging the same computation that reduces the cost from $N^2$ to about $N\log N$ operations, which made spectral methods practical.

## The discrete Fourier transform

For samples $x_0, \dots, x_{N-1}$ the DFT is

$$
X_k = \sum_{n=0}^{N-1} x_n\,e^{-2\pi i\,nk/N}, \qquad k = 0, \dots, N-1
$$

and the inverse is $x_n = \tfrac1N\sum_k X_k\,e^{2\pi i\,nk/N}$. It is the sampled version of the continuous Fourier transform. If samples are taken at spacing $\Delta t$ the frequency of component $k$ is $f_k = k/(N\Delta t)$ for $k < N/2$, while components with $k > N/2$ represent the negative frequencies $(k-N)/(N\Delta t)$; the resolution is $1/(N\Delta t)$, and frequencies above the Nyquist frequency $1/(2\Delta t)$ appear folded back (aliasing). Computing the sum directly needs $N$ complex multiplications for each of the $N$ outputs, so $O(N^2)$.

## The Cooley-Tukey idea

Let $N$ be even and write $\omega = e^{-2\pi i/N}$. Splitting the sum into even and odd indices, $n = 2m$ and $n = 2m+1$,

$$
X_k = \underbrace{\sum_{m=0}^{N/2-1} x_{2m}\,\omega^{2mk}}_{E_k} + \omega^{k}\underbrace{\sum_{m=0}^{N/2-1} x_{2m+1}\,\omega^{2mk}}_{O_k}
$$

Here $E_k$ and $O_k$ are DFTs of length $N/2$, since $\omega^2 = e^{-2\pi i/(N/2)}$. They are periodic in $k$ with period $N/2$, and $\omega^{k+N/2} = -\omega^k$, so

$$
X_k = E_k + \omega^k O_k, \qquad X_{k+N/2} = E_k - \omega^k O_k, \qquad k = 0, \dots, \tfrac N2 - 1
$$

One DFT of length $N$ is thus replaced by two of length $N/2$ plus $N/2$ multiplications. Applying this recursively $\log_2 N$ times (for $N$ a power of two) gives a total cost proportional to $N\log_2 N$.

**Example ($N = 4$).** For $x = (1, 2, 3, 4)$, $\omega = -i$. Even part $(1, 3)$ has DFT $E = (4, -2)$; odd part $(2, 4)$ has $O = (6, -2)$. Then $X_0 = 4 + 6 = 10$, $X_2 = 4 - 6 = -2$, $X_1 = -2 + (-i)(-2) = -2 + 2i$, $X_3 = -2 - (-i)(-2) = -2 - 2i$. Direct summation agrees: $X_1 = 1 + 2(-i) + 3(-1) + 4(i) = -2 + 2i$.

## Speed

For $N = 2^{20} \approx 10^6$ samples the direct DFT takes $N^2 \approx 1.1\times 10^{12}$ operations, the FFT about $N\log_2 N = 2.1\times 10^7$, a saving by a factor of roughly $5\times 10^4$. Variants handle arbitrary $N$ (mixed radix, Bluestein), real input (about half the work) and several dimensions (apply along each axis). Rounding errors grow only as $O(\log N)$, making the FFT very accurate.

**Check.** Parseval's relation $\sum_n |x_n|^2 = \tfrac1N\sum_k |X_k|^2$: here $1 + 4 + 9 + 16 = 30$ and $\tfrac14(100 + 8 + 4 + 8) = 30$.

## Use in physics

The FFT computes spectra of signals, convolutions and correlation functions, and underlies pseudo-spectral solutions of the Schrödinger and fluid equations, where derivatives become multiplication by $ik$. Fast convolutions also accelerate computing long-range forces in simulations.
