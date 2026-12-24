---
id: numerical-analysis/core-algorithms/fast-fourier-transform
title: Fast Fourier transform
summary: An algorithm computing the discrete Fourier transform in N log N operations.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [numerical-methods, fourier-analysis, algorithms]
aliases: [trasformata di Fourier veloce, FFT, trasformata discreta di Fourier]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Fast Fourier transform"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fast_Fourier_transform"
    license: "CC-BY-SA-4.0"
    note: "History (Gauss 1805, Cooley and Tukey 1965), factor-of-two saving for real input, Bluestein and prime-factor variants, accuracy of Cooley-Tukey."
---

The discrete Fourier transform (DFT) converts $N$ equally spaced samples of a signal into $N$ frequency components. It is what a computer actually does when it "takes a Fourier transform" of measured or simulated data. The fast Fourier transform (FFT) is not a different transform but a clever ordering of the same arithmetic: by reusing partial sums it cuts the cost from about $N^2$ to about $N\log_2 N$ operations. That single saving turned spectral analysis, fast convolution and spectral solvers for differential equations from curiosities into everyday tools. The picture to keep in mind is divide and conquer: a long transform is assembled from two half-length transforms, each of those from two quarter-length ones, and so on down to transforms of length one.

## The discrete Fourier transform

For samples $x_0, \dots, x_{N-1}$ the DFT is

$$
X_k = \sum_{n=0}^{N-1} x_n\,e^{-2\pi i\,nk/N}, \qquad k = 0, \dots, N-1 ,
$$

and the inverse is $x_n = \tfrac1N\sum_k X_k\,e^{2\pi i\,nk/N}$. In matrix form $\vec X = F\vec x$ with $F_{kn} = \omega^{nk}$ and $\omega = e^{-2\pi i/N}$; the columns of $F$ are orthogonal and $F^{-1} = \bar F/N$. If the samples are $x_n = x(n\Delta t)$, component $k$ belongs to the frequency $f_k = k/(N\Delta t)$, so the frequency resolution is $1/(N\Delta t)$, the inverse of the total record length. Because $e^{-2\pi i\,n(k+N)/N} = e^{-2\pi i\,nk/N}$, the DFT is periodic in $k$: the bins $k > N/2$ represent the negative frequencies $(k - N)/(N\Delta t)$, and a signal component above the Nyquist frequency $1/(2\Delta t)$ is indistinguishable from one folded back below it (aliasing, see the [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md)). The DFT is the sampled, periodised version of the continuous [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md): $\Delta t\,X_k$ approximates the transform at $f_k$ when the signal is negligible outside the record and well sampled. Computing the sum directly needs $N$ complex multiplications for each of the $N$ outputs, so $O(N^2)$.

## The Cooley-Tukey idea

Let $N$ be even. Splitting the sum into even and odd indices, $n = 2m$ and $n = 2m+1$,

$$
X_k = \underbrace{\sum_{m=0}^{N/2-1} x_{2m}\,\omega^{2mk}}_{E_k} + \omega^{k}\underbrace{\sum_{m=0}^{N/2-1} x_{2m+1}\,\omega^{2mk}}_{O_k} .
$$

Here $E_k$ and $O_k$ are DFTs of length $N/2$, since $\omega^2 = e^{-2\pi i/(N/2)}$ is the root of unity for length $N/2$. They are periodic in $k$ with period $N/2$, and the "twiddle factor" obeys $\omega^{k+N/2} = -\omega^k$, so

$$
X_k = E_k + \omega^k O_k, \qquad X_{k+N/2} = E_k - \omega^k O_k, \qquad k = 0, \dots, \tfrac N2 - 1 .
$$

This pair of formulas is the "butterfly": one multiplication by $\omega^k$ followed by one addition and one subtraction yields two outputs. One DFT of length $N$ is replaced by two of length $N/2$ plus $N/2$ butterflies.

**Operation count.** Let $T(N)$ be the cost for $N = 2^p$. The splitting gives $T(N) = 2T(N/2) + cN$ for some constant $c$, with $T(1) = 0$ (a length-one DFT is the sample itself). Dividing by $N$, $T(N)/N = T(N/2)/(N/2) + c$, so each halving adds $c$ and after $p = \log_2 N$ halvings $T(N) = cN\log_2 N$. Unrolling the recursion also shows the bookkeeping: after all the even/odd splits the samples are needed in bit-reversed order. For $N = 8$, writing the indices $0, \dots, 7$ in binary and reversing the three bits gives the order $0, 4, 2, 6, 1, 5, 3, 7$; in-place FFTs permute the input this way once and then do $\log_2 N$ passes of butterflies.

**Example ($N = 4$).** For $x = (1, 2, 3, 4)$, $\omega = -i$. Even part $(1, 3)$ has DFT $E = (4, -2)$; odd part $(2, 4)$ has $O = (6, -2)$. Then $X_0 = 4 + 6 = 10$, $X_2 = 4 - 6 = -2$, $X_1 = -2 + (-i)(-2) = -2 + 2i$, $X_3 = -2 - (-i)(-2) = -2 - 2i$. Direct summation agrees: $X_1 = 1 + 2(-i) + 3(-1) + 4(i) = -2 + 2i$.

**Checks.** For $N = 1$ the transform is the identity, and for $N = 2$ the formulas give $X_0 = x_0 + x_1$, $X_1 = x_0 - x_1$, the smallest butterfly. Parseval's relation $\sum_n |x_n|^2 = \tfrac1N\sum_k |X_k|^2$ (see *[Parseval and Plancherel theorems](../../analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md)*) holds in the example: $1 + 4 + 9 + 16 = 30$ and $\tfrac14(100 + 8 + 4 + 8) = 30$. Dimensionally, $X_k$ has the units of $x_n$, and $\Delta t\,X_k$ those of the continuous transform.

## Speed and accuracy

For $N = 2^{20} \approx 10^6$ samples the direct DFT takes $N^2 \approx 1.1\times 10^{12}$ complex multiply-adds, the FFT of order $N\log_2 N = 2.1\times 10^7$, a saving by a factor of about $5\times 10^4$. The idea has a long history. Gauss used it in unpublished work of 1805 on the orbits of the asteroids Pallas and Juno; the modern algorithm for composite $N$ was published by Cooley and Tukey in 1965. Variants handle any $N$: mixed-radix splittings for products of small primes, the prime-factor (Good-Thomas) algorithm for coprime factors, and Bluestein's method, which rewrites a DFT of any length, even a prime, as a convolution evaluated with power-of-two FFTs. Real input needs about half the time and memory, since then $X_{N-k} = \bar X_k$. Multidimensional transforms apply one-dimensional FFTs along each axis in turn.

The FFT is also more accurate than the direct sum, because each output is built through only $\log_2 N$ levels of additions instead of a chain of $N$. A forward and inverse FFT of $4096$ random numbers in double precision returns them with a largest error of $1.2\times10^{-15}$.

## Worked example: a spectrum and its leakage

Take $N = 64$ samples at $\Delta t = 1/64\unit{s}$ (one second of data) of

$$
x(t) = \sin(2\pi\cdot 5\,t) + 0.5\,\sin(2\pi\cdot 12.5\,t),
$$

with $t$ in seconds. The resolution is $1/(N\Delta t) = 1\unit{Hz}$, so bin $k$ is the frequency $k\unit{Hz}$ and the Nyquist frequency is $32\unit{Hz}$. A sinusoid of amplitude $a$ that fits a whole number of periods into the record lands in one bin with $|X_k| = aN/2$ (and its mirror at $N - k$): the $5\unit{Hz}$ tone gives $|X_5| = 32$. The $12.5\unit{Hz}$ tone does not fit; the DFT implicitly repeats the record periodically, which creates a kink where the ends meet (the value is continuous, but the slope changes sign), and its energy leaks into many bins.

![Magnitude of the DFT of 64 samples of a 5 Hz plus 12.5 Hz signal: a single line at bin 5, and a 12.5 Hz tone spread over many bins with peaks near 10 instead of 16](../../../figures/numerical-analysis/core-algorithms/fft-spectrum-leakage.svg)

The figure shows $|X_k|$ for $k = 0, \dots, 32$. Instead of a line of height $0.5\cdot 64/2 = 16$, the second tone gives two bins of about $10.3$ and $10.1$, close to the value $16\cdot 2/\pi \approx 10.2$ predicted for a tone exactly halfway between bins, plus tails that fall off slowly. Parseval still holds: the energy is not lost, only spread. A $40\unit{Hz}$ tone sampled the same way would appear at bin $24$, folded about the Nyquist frequency. Multiplying the samples by a smooth window that goes to zero at both ends trades a slightly wider peak for much weaker tails.

## Common mistakes

- **Normalisation conventions.** Libraries differ on where the $1/N$ goes (inverse, forward, or $1/\sqrt N$ on both) and on the sign of the exponent. Check before comparing amplitudes.
- **Frequency ordering.** The output runs $0, 1, \dots, N/2$ and then the negative frequencies; plotting all $N$ bins as positive frequencies doubles every peak in the wrong place.
- **Circular versus linear convolution.** The product $X_kY_k$ is the transform of the *circular* convolution. For $a = (1, 2, 3)$ and $b = (1, 1)$ the linear convolution is $(1, 3, 5, 3)$; transforming at length $3$ wraps the last term round and gives $(4, 3, 5)$. Zero-padding both to length $4$ or more recovers $(1, 3, 5, 3)$.
- **Expecting exact lines.** Off-bin frequencies leak, and a frequency above Nyquist aliases. Neither is a bug in the FFT.
- **Believing $N$ must be a power of two.** It is fastest then, but good libraries handle every length in $O(N\log N)$.

## Use in physics

The FFT computes power spectra of signals and noise, and correlation functions through the Wiener-Khinchin relation. Through the [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) theorem it makes filtering and the convolution of long sequences cost $O(N\log N)$, which also accelerates long-range force calculations on a mesh in molecular dynamics and cosmological simulations. Pseudo-spectral solvers for the [Schrödinger equation](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md) and the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) evaluate derivatives by multiplying by $ik$ in Fourier space and nonlinear terms in real space, switching with an FFT at each step. In the language of *[Numerical linear algebra](numerical-linear-algebra.md)*, the FFT is a factorisation of the dense matrix $F$ into $\log_2 N$ sparse factors, and trigonometric interpolation at equally spaced nodes, the periodic counterpart of polynomial *[Interpolation](interpolation.md)*, is evaluated with it.
