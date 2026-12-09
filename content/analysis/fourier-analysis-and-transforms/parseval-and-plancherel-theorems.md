---
id: analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems
title: Parseval and Plancherel theorems
summary: The Fourier transform preserves the integral of the squared modulus, linking time and frequency descriptions.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [fourier, parseval, energy]
aliases: [teoremi di Parseval e di Plancherel, teorema di Parseval, teorema di Plancherel]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Parseval's and Plancherel's theorems say that the Fourier transform conserves "total weight": the integral of $|f|^2$ is the same whether computed from $f$ or from its transform. For a periodic function the statement involves a sum over [Fourier series](fourier-series.md) coefficients (Parseval); for a non-periodic one it involves the [Fourier transform](fourier-transform.md) (Plancherel). In physics it is the statement that energy, or probability, can be summed in either description.

## Parseval for series

Let $f$ have period $T$ and complex Fourier coefficients $c_n=\frac1T\int_0^Tf(t)e^{-\mathrm{i}n\omega_0t}\dd t$ with $\omega_0=2\pi/T$. Then

$$
\frac{1}{T}\int_0^T |f(t)|^2\,\dd t=\sum_{n=-\infty}^{\infty}|c_n|^2 .
$$

For the real form $f=\frac{a_0}{2}+\sum(a_n\cos n\omega_0t+b_n\sin n\omega_0t)$ this reads $\frac1T\int_0^Tf^2\dd t=\frac{a_0^2}{4}+\frac12\sum_{n\ge1}(a_n^2+b_n^2)$. The left side is the mean power of the signal; the right side adds the power carried by each harmonic, with no cross terms because harmonics are orthogonal. This is the infinite-dimensional version of the Pythagorean theorem in an orthonormal basis.

## Plancherel for transforms

If $f$ is square integrable and $\hat f(k)=\int f(x)e^{-\mathrm{i}kx}\dd x$, then

$$
\int_{-\infty}^{\infty}|f(x)|^2\,\dd x=\frac{1}{2\pi}\int_{-\infty}^{\infty}|\hat f(k)|^2\,\dd k ,
$$

and more generally $\int f^*g\,\dd x=\frac1{2\pi}\int\hat f^*\hat g\,\dd k$. Thus, up to the factor $2\pi$ (which disappears if the transform is defined with the symmetric factor $1/\sqrt{2\pi}$), the transform is a unitary map on $L^2$. Its proof for nice functions uses the [convolution](convolution.md) theorem; the extension to all of $L^2$ is by density. The $2\pi$ is convention-dependent, so always check the transform convention in use.

## Worked examples

**Square wave.** Take $f=\pm1$ with period $T$, so $\frac1T\int f^2\dd t=1$. Its Fourier coefficients are $b_n=\frac{4}{n\pi}$ for odd $n$. Then $\frac12\sum b_n^2=\frac{8}{\pi^2}\sum_{n\ \mathrm{odd}}\frac{1}{n^2}=\frac{8}{\pi^2}\cdot\frac{\pi^2}{8}=1$, as required. Parseval has thereby evaluated the sum $1+\frac19+\frac1{25}+\dots=\pi^2/8$.

**Gaussian.** For $f=e^{-x^2/2}$, $\int f^2\dd x=\int e^{-x^2}\dd x=\sqrt\pi\approx1.7725$. The transform is $\hat f=\sqrt{2\pi}\,e^{-k^2/2}$, so $\frac1{2\pi}\int|\hat f|^2\dd k=\int e^{-k^2}\dd k=\sqrt\pi$. Both sides agree.

## Use in physics

For a quantum wave function $\psi(x)$ with momentum-space function $\tilde\psi(k)$, Plancherel guarantees that normalization in position space implies normalization in momentum space, so $|\tilde\psi|^2$ can be a probability density. In signal analysis $|\hat f(\omega)|^2$ is the energy spectral density, and the total energy of a pulse (for example in a radiated electromagnetic wave) is the integral of this density over frequency. In the limit of a very narrow pulse in time the spectrum is broad, but the integral stays fixed. The same identity is the starting point for the [Hilbert-space](../distributions-and-function-spaces/hilbert-spaces.md) treatment of the transform.
