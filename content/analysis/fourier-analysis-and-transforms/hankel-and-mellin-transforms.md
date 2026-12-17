---
id: analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms
title: Hankel and Mellin transforms
summary: Integral transforms adapted to radial symmetry and to scale invariance.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [hankel, mellin, integral-transform]
aliases: [trasformate di Hankel e di Mellin, trasformata di Hankel, trasformata di Mellin]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Two integral transforms are variations of the [Fourier transform](fourier-transform.md) tailored to special symmetry. The Hankel transform is the Fourier transform of a function with rotational symmetry in a plane, and the Mellin transform diagonalizes dilations $x\to ax$. They appear in diffraction, in cylindrical potential problems and in problems with power-law behaviour.

## Hankel transform

For a function $f(r)$ of the radial coordinate $r\ge0$, the Hankel transform of order $\nu$ is

$$
F_\nu(k)=\int_0^\infty f(r)\,J_\nu(kr)\,r\,\dd r,\qquad f(r)=\int_0^\infty F_\nu(k)\,J_\nu(kr)\,k\,\dd k,
$$

where $J_\nu$ is the [Bessel function](../../differential-equations/special-functions/bessel-functions.md) of the first kind. For $\nu=0$ this is, up to a factor $2\pi$, the two-dimensional Fourier transform of a circularly symmetric function: $\hat f(\vec k)=2\pi F_0(|\vec k|)$, because the angular integral of $e^{-\mathrm{i}\vec k\cdot\vec r}$ gives $2\pi J_0(kr)$. The transform replaces the radial part of the Laplacian: if $F_0$ is the transform of $f$, the transform of $\nabla^2 f=f''+f'/r$ is $-k^2F_0$.

## Mellin transform

For $f(x)$ defined on $x>0$ the Mellin transform is

$$
\tilde f(s)=\int_0^\infty x^{s-1}f(x)\,\dd x,\qquad f(x)=\frac{1}{2\pi\mathrm{i}}\int_{c-\mathrm{i}\infty}^{c+\mathrm{i}\infty}\tilde f(s)\,x^{-s}\,\dd s .
$$

It is a Fourier transform in disguise: substituting $x=e^{u}$ gives $\int f(e^u)e^{su}\dd u$. Its main rules are $\mathcal{M}\{f(ax)\}=a^{-s}\tilde f(s)$ for $a>0$, which converts a rescaling into multiplication, and $\mathcal{M}\{x f'(x)\}=-s\tilde f(s)$, so the scale-invariant operator $x\,\dd/\dd x$ becomes algebraic. The Mellin convolution $\int_0^\infty f(y)g(x/y)\,\dd y/y$ becomes a product $\tilde f\tilde g$.

## Worked examples

**Hankel transform of a Gaussian.** For $f(r)=e^{-r^2/2}$ and $\nu=0$, the transform is $F_0(k)=e^{-k^2/2}$. It is a self-reciprocal pair, mirroring the Fourier result that a Gaussian transforms into a Gaussian. Check at $k=0$: $F_0(0)=\int_0^\infty e^{-r^2/2}r\,\dd r=1$, which agrees.

For $f(r)=e^{-r}$ and $\nu=0$: $F_0(k)=(1+k^2)^{-3/2}$. At $k=1$ this is $2^{-3/2}\approx0.354$; at $k=0$ it is $1=\int_0^\infty e^{-r}r\,\dd r$.

**Mellin transform of an exponential.** For $f(x)=e^{-x}$,

$$
\tilde f(s)=\int_0^\infty x^{s-1}e^{-x}\dd x=\Gamma(s),
$$

the [gamma function](../../differential-equations/special-functions/gamma-and-beta-functions.md), defined for $\mathrm{Re}\,s>0$. Check: $\tilde f(3)=\int_0^\infty x^2e^{-x}\dd x=2=\Gamma(3)=2!$. The scaling rule gives $\mathcal M\{e^{-ax}\}=a^{-s}\Gamma(s)$: for $a=2$, $s=3$ the value is $2/8=0.25$, matching $\int_0^\infty x^2e^{-2x}\dd x=2/2^3$.

## Use in physics

The Hankel transform solves axisymmetric problems such as the potential of a charged disk, the diffraction pattern of a circular aperture and the heat equation in cylindrical coordinates. Mellin transforms are natural for functions that depend on a ratio of scales: they give asymptotic expansions of integrals, the distribution of products of random variables and renormalization-group scaling laws, where a power law $x^{-s}$ is an eigenfunction of dilation.
