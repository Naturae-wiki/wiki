---
id: analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems
title: Parseval and Plancherel theorems
summary: The Fourier transform preserves the integral of the squared modulus, linking time and frequency descriptions.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [fourier, parseval, energy]
aliases: [teoremi di Parseval e di Plancherel, teorema di Parseval, teorema di Plancherel]
references:
  - title: "Plancherel theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Plancherel_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement in words, inner-product form by polarization, extension from integrable functions to all of L2."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A sound can be described by its pressure at each instant or by the strength of each of its frequencies. The energy it carries cannot depend on which description you choose. **Parseval's theorem**, for periodic functions, and **Plancherel's theorem**, for functions on the whole line, make this exact: the integral of $|f|^2$ over time equals the sum, or integral, of the squared amplitudes over frequency. The picture to keep in mind is Pythagoras. The squared length of a vector is the sum of the squares of its components along any set of perpendicular axes. Here the vector is a function, the axes are oscillations of different frequency, and going from one description to the other is a rotation that leaves lengths alone.

## Parseval's theorem for Fourier series

Let $f(t)$ have period $T$ and [Fourier series](fourier-series.md) $f(t)=\sum_n c_n e^{\mathrm{i}n\omega_0t}$, with $\omega_0=2\pi/T$ and coefficients $c_n=\frac1T\int_0^Tf(t)\,e^{-\mathrm{i}n\omega_0t}\,\dd t$ that have the same units as $f$. Then

$$
\frac{1}{T}\int_0^T |f(t)|^2\,\dd t=\sum_{n=-\infty}^{\infty}|c_n|^2 .
$$

To see why, insert the series twice, once complex-conjugated:

$$
\frac1T\int_0^T|f|^2\,\dd t=\sum_{m}\sum_{n}c_m^*\,c_n\;\frac1T\int_0^Te^{\mathrm{i}(n-m)\omega_0t}\,\dd t .
$$

For $n=m$ the last integral is $1$. For $n\neq m$ the exponential completes a whole number of turns in one period and averages to zero. Only the terms with $n=m$ survive, which proves the statement whenever the sums and the integral may be exchanged; a limiting argument extends it to every function with finite $\int_0^T|f|^2\dd t$.

For a real signal written as $f=\frac{a_0}{2}+\sum_{n\ge1}(a_n\cos n\omega_0t+b_n\sin n\omega_0t)$, the same result reads

$$
\frac1T\int_0^Tf^2\,\dd t=\frac{a_0^2}{4}+\frac12\sum_{n\ge1}\left(a_n^2+b_n^2\right),
$$

where the factor $\frac12$ is the average of $\cos^2$ or $\sin^2$. The left side is the mean power, up to a constant such as a resistance; the right side adds the powers of the separate harmonics, with no cross terms.

## Plancherel's theorem for the Fourier transform

Now let $f(x)$ be defined on the whole line and square integrable, with transform $\hat f(k)=\int f(x)\,e^{-\mathrm{i}kx}\,\dd x$. Then

$$
\int_{-\infty}^{\infty}|f(x)|^2\,\dd x=\frac{1}{2\pi}\int_{-\infty}^{\infty}|\hat f(k)|^2\,\dd k .
$$

**Proof for well-behaved functions.** Consider the overlap of $f$ with a shifted copy of itself, the autocorrelation

$$
h(x)=\int_{-\infty}^\infty f^*(y)\,f(y+x)\,\dd y ,\qquad h(0)=\int_{-\infty}^{\infty}|f(y)|^2\,\dd y .
$$

Its transform follows from the substitution $u=y+x$, exactly as in the [convolution](convolution.md) theorem:

$$
\hat h(k)=\int f^*(y)\,e^{\mathrm{i}ky}\,\dd y\int f(u)\,e^{-\mathrm{i}ku}\,\dd u=\hat f^*(k)\,\hat f(k)=|\hat f(k)|^2 .
$$

The inverse transform at $x=0$ gives $h(0)=\frac1{2\pi}\int\hat h(k)\,\dd k$, which is the theorem. Using two different functions in the same steps gives the more general form

$$
\int_{-\infty}^\infty f^*(x)\,g(x)\,\dd x=\frac{1}{2\pi}\int_{-\infty}^\infty\hat f^*(k)\,\hat g(k)\,\dd k .
$$

So the transform preserves not only lengths but also inner products, and hence angles. A function that is square integrable but not absolutely integrable has no transform as an ordinary integral. It is approximated by functions that do, and the theorem itself guarantees that their transforms converge. This is how the Fourier transform is defined on all of [$L^2$](../distributions-and-function-spaces/l2-spaces.md).

**Dimensions.** If $x$ is a length, $\hat f$ has the units of $f$ times metres and $\dd k$ those of inverse metres, so both sides have the units of $|f|^2$ times metres.

## Worked example: harmonics of a square wave

A square wave jumps between $+1\unit{V}$ and $-1\unit{V}$, so $f^2=1\unit{V^2}$ at all times and its mean square is $1\unit{V^2}$. Its Fourier coefficients are $b_n=\frac{4}{n\pi}\unit{V}$ for odd $n$ and zero for even $n$. Each odd harmonic contributes $\frac12b_n^2=\frac{8}{\pi^2n^2}\unit{V^2}$:

| Harmonic $n$ | Share of the power | Running total |
|---|---|---|
| 1 | 81.06% | 81.06% |
| 3 | 9.01% | 90.06% |
| 5 | 3.24% | 93.31% |
| 7 | 1.65% | 94.96% |
| 9 | 1.00% | 95.96% |

The fundamental alone carries four fifths of the power, but the approach to 100% is slow, because the sharp jumps need high harmonics. Since the total must be exactly $1$, Parseval's theorem also evaluates an infinite sum: $1+\frac19+\frac1{25}+\dots=\frac{\pi^2}{8}$.

## Worked example: spectrum of a decaying pulse

Take a voltage $f(t)=Ae^{-t/\tau}$ for $t>0$ and zero before, with $A=2\unit{V}$ and $\tau=1\unit{ms}$. In time,

$$
\int_0^\infty A^2e^{-2t/\tau}\,\dd t=\frac{A^2\tau}{2}=2\times10^{-3}\unit{V^2\,s}.
$$

Across a $50\unit{\Omega}$ resistor this is an energy of $40\unit{\mu J}$. In frequency, $\hat f(\omega)=\int_0^\infty Ae^{-t/\tau}e^{-\mathrm{i}\omega t}\,\dd t=\frac{A\tau}{1+\mathrm{i}\omega\tau}$, so

$$
\frac{1}{2\pi}\int_{-\infty}^{\infty}\frac{A^2\tau^2}{1+\omega^2\tau^2}\,\dd\omega=\frac{A^2\tau^2}{2\pi}\cdot\frac{\pi}{\tau}=\frac{A^2\tau}{2},
$$

the same number. The theorem also says *where* the energy sits. The fraction within the band $|\omega|<\Omega$ is $\frac2\pi\arctan(\Omega\tau)$. It is one half for $\Omega=1/\tau$, a frequency of $159\unit{Hz}$, as the figure shows. To pass 90% of the energy an amplifier needs $\Omega\tau=\tan(0.45\pi)=6.31$, a bandwidth of about $1.0\unit{kHz}$.

![Left: the squared modulus of a pulse that switches on at time zero and decays; the area under it is $\tau/2$. Right: its energy per unit angular frequency, a symmetric peak around zero frequency with the same total area $\tau/2$; the shaded central band, where $|\omega|\tau$ is below 1, contains half of the energy. Equal areas are drawn equal in the two panels.](../../../figures/analysis/fourier-analysis-and-transforms/plancherel-energy-of-a-pulse.svg)

## Consequences in physics

**Energy spectra.** For a signal in time, $|\hat f(\omega)|^2/2\pi$ is the energy per unit angular frequency, the *energy spectral density*. If a pulse is made shorter at fixed energy, its spectrum spreads and becomes lower, but the area stays the same.

**Quantum mechanics.** Let $\psi(x)$ be a normalized wave function and define $\tilde\psi(k)=\hat\psi(k)/\sqrt{2\pi}$. Plancherel's theorem gives $\int|\tilde\psi|^2\dd k=\int|\psi|^2\dd x=1$. That is why $|\tilde\psi(k)|^2$ can be a probability density for the wavenumber: the total probability is one in either description.

**Numerical checks.** For $N$ samples $x_n$ with discrete transform $X_m=\sum_nx_ne^{-2\pi\mathrm{i}mn/N}$, the theorem becomes $\sum_n|x_n|^2=\frac1N\sum_m|X_m|^2$. Comparing the two sums is a quick test that a program normalizes its [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) correctly.

## Common mistakes

- **Losing the $2\pi$.** It depends on the convention. With the symmetric factor $1/\sqrt{2\pi}$ in both transforms, or with ordinary frequency $\nu=\omega/2\pi$ as the variable, no factor appears.
- **Counting only positive frequencies.** The integral covers both signs. For a real signal the two halves are equal, so a one-sided spectrum must be doubled.
- **Reading phases from an energy spectrum.** Squaring the modulus discards the phase of $\hat f$. Pulses of quite different shape can share one energy spectrum, so the theorem fixes the total but not the signal.
- **Expecting $\int|f|=\int|\hat f|$.** Only the square is conserved.
- **Adding powers at equal frequency.** Harmonics of *different* frequency add their powers. Two waves of the *same* frequency interfere, and their amplitudes must be added first.
- **Applying Plancherel to endless signals.** A pure sine wave has infinite total energy, so it is not square integrable. Use the mean power and Parseval's form instead.

## Connections

The theorems build on the [Fourier series](fourier-series.md) and the [Fourier transform](fourier-transform.md). In the language of [Hilbert spaces](../distributions-and-function-spaces/hilbert-spaces.md) they say that the transform, suitably normalized, is a unitary operator, the infinite-dimensional relative of the [unitary matrices](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md) of linear algebra. The change between position and momentum in [Dirac notation](../../quantum-mechanics/postulates-and-formalism/dirac-notation.md) is the same statement written for quantum states.
