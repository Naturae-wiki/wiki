---
id: analysis/fourier-analysis-and-transforms/fourier-transform
title: Fourier transform
summary: Representation of a function as a continuous superposition of plane waves, the limit of Fourier series.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-series]
tags: [fourier, integral-transform, waves]
aliases: [trasformata di Fourier]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Fourier transform decomposes a non-periodic function into plane waves of every wavenumber. It is the limit $T\to\infty$ of a [Fourier series](fourier-series.md): the discrete set of harmonics becomes a continuum and the coefficients become a function $\hat f(k)$. It converts differentiation into multiplication, which is why it solves linear constant-coefficient equations, and it relates the spatial and momentum descriptions of a quantum wave function.

## Definition

For a function $f(x)$ of position $x$, the transform and its inverse are

$$
\hat f(k)=\int_{-\infty}^{\infty} f(x)\,e^{-\mathrm{i}kx}\,\dd x,\qquad f(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\hat f(k)\,e^{\mathrm{i}kx}\,\dd k,
$$

where $k$ is the wavenumber. Both integrals converge for absolutely integrable $f$ with suitable smoothness, and extend to square-integrable functions by a limiting procedure. Conventions differ between books (placement of $2\pi$, sign of the exponent); this page uses the one above. If $x$ is a time $t$ and $k$ an angular frequency $\omega$, the same formulas apply. Dimensionally $[\hat f]=[f][L]$.

## Basic properties

With $\hat f$ the transform of $f$ and $a$ a real constant:

- Linearity: the transform of $\alpha f+\beta g$ is $\alpha\hat f+\beta\hat g$.
- Shift: $f(x-a)\to e^{-\mathrm{i}ka}\hat f(k)$.
- Scaling: $f(ax)\to \frac{1}{|a|}\hat f(k/a)$ for $a\neq 0$.
- Derivative: $f'(x)\to \mathrm{i}k\,\hat f(k)$, and $x f(x)\to \mathrm{i}\,\hat f'(k)$.
- Convolution: products and [convolutions](convolution.md) exchange roles.

The scaling rule expresses a trade-off: a function narrow in $x$ has a broad transform. This is the mathematical root of the uncertainty relation $\Delta x\,\Delta k\ge \tfrac12$ for the standard deviations of $|f|^2$ and $|\hat f|^2$.

## Worked example: the Gaussian

Let $f(x)=e^{-x^2/(2\sigma^2)}$. Completing the square in the exponent gives

$$
\hat f(k)=\int e^{-x^2/(2\sigma^2)}e^{-\mathrm{i}kx}\dd x=\sigma\sqrt{2\pi}\;e^{-\sigma^2k^2/2},
$$

again a Gaussian, whose width in $k$ is $1/\sigma$. For $\sigma=2$ we get $\hat f(0)=2\sqrt{2\pi}\approx 5.013$, which equals $\int f\,\dd x$, the area under $f$. The rectangle $f=1$ for $|x|<a$ and $0$ otherwise gives $\hat f(k)=2\sin(ka)/k$; for $a=1$ and $k=\pi/2$ this is $2/(\pi/2)=4/\pi\approx 1.273$. As $k\to 0$ it tends to $2a$, again the area.

## Use in physics

A wave packet $\psi(x)=\frac{1}{2\pi}\int\hat\psi(k)e^{\mathrm{i}kx}\dd k$ is a superposition of plane waves, and since $p=\hbar k$ the function $\hat\psi$ is, up to a normalization factor, the momentum-space wave function. Under the derivative rule, a linear equation such as $\partial_t u=D\,\partial_x^2u$ becomes $\partial_t\hat u=-Dk^2\hat u$, solved by $\hat u(k,t)=\hat u(k,0)e^{-Dk^2t}$. The transforms of idealized functions such as a constant or a plane wave are not ordinary functions; they are treated with the [Dirac delta](../distributions-and-function-spaces/dirac-delta.md) and [tempered distributions](../distributions-and-function-spaces/tempered-distributions.md).
