---
id: differential-equations/special-functions/hermite-polynomials
title: Hermite polynomials
summary: Orthogonal polynomials with Gaussian weight, the eigenfunctions of the quantum harmonic oscillator.
prerequisites: [differential-equations/special-functions/orthogonal-polynomials]
tags: [hermite, harmonic-oscillator, gaussian]
aliases: [polinomi di Hermite]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Hermite polynomials $H_n(x)$ are the [orthogonal polynomials](orthogonal-polynomials.md) on the whole real line with the Gaussian weight $e^{-x^2}$. Multiplied by a Gaussian they form the stationary states of the quantum harmonic oscillator, and as a basis for $L^2(\mathbb R)$ they diagonalize the Fourier transform.

## Definition

The physicists' Hermite polynomials are given by the Rodrigues formula

$$
H_n(x)=(-1)^ne^{x^2}\frac{\dd^n}{\dd x^n}e^{-x^2},
$$

with generating function $e^{2xt-t^2}=\sum_nH_n(x)\,t^n/n!$. They solve Hermite's equation $y''-2xy'+2ny=0$ and satisfy the recurrence $H_{n+1}=2xH_n-2nH_{n-1}$ and $H_n'=2nH_{n-1}$. The first few:

$$
H_0=1,\quad H_1=2x,\quad H_2=4x^2-2,\quad H_3=8x^3-12x,\quad H_4=16x^4-48x^2+12 .
$$

$H_n$ has degree $n$, parity $(-1)^n$ and $n$ real zeros. (The probabilists' version $He_n$ uses the weight $e^{-x^2/2}$; take care which one a book uses.)

## Orthogonality

$$
\int_{-\infty}^{\infty}H_m(x)H_n(x)\,e^{-x^2}\,\dd x=\sqrt\pi\,2^nn!\,\delta_{mn}.
$$

Check for $n=2$: $\int(4x^2-2)^2e^{-x^2}\dd x=16\cdot\frac{3\sqrt\pi}4-16\cdot\frac{\sqrt\pi}{2}+4\sqrt\pi=(12-8+4)\sqrt\pi=8\sqrt\pi$, and the formula gives $\sqrt\pi\cdot4\cdot2=8\sqrt\pi$. Check $H_4$ from the recurrence: $H_4=2xH_3-6H_2=16x^4-24x^2-24x^2+12=16x^4-48x^2+12$.

## The harmonic oscillator

The Schrödinger equation for a particle of mass $m$ in $V=\tfrac12m\omega^2x^2$, with the length $\ell=\sqrt{\hbar/(m\omega)}$ and $\xi=x/\ell$, becomes $\psi''+(2\varepsilon-\xi^2)\psi=0$ with $E=\varepsilon\hbar\omega$. Normalizable solutions exist only when $\varepsilon=n+\tfrac12$, and are

$$
\psi_n(x)=\frac{1}{\sqrt{2^nn!\sqrt\pi\,\ell}}\,H_n\!\left(\frac x\ell\right)e^{-x^2/(2\ell^2)},\qquad E_n=\hbar\omega\left(n+\tfrac12\right).
$$

The weight $e^{-x^2}$ comes from the square of the Gaussian factor, so orthogonality of the $H_n$ is orthogonality of the states. The $\psi_n$ are an orthonormal basis of $L^2(\mathbb R)$. They are also eigenfunctions of the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md), with eigenvalues $(-\mathrm{i})^n\sqrt{2\pi}$ in the convention $\hat f=\int fe^{-\mathrm{i}kx}\dd x$, which is why position and momentum representations of the oscillator look alike.

## Worked example

A diatomic molecule vibrating with $\omega=1.0\times10^{14}\unit{rad/s}$ has $\hbar\omega=1.0546\times10^{-34}\times10^{14}=1.0546\times10^{-20}\unit{J}\approx0.0658\unit{eV}$. The zero-point energy is half of this, $E_0\approx0.0329\unit{eV}$, and the level spacing is uniform. For $n=2$ the wave function has $H_2(\xi)=4\xi^2-2$, vanishing at $\xi=\pm1/\sqrt2$, that is at $x=\pm0.707\,\ell$: two nodes, as expected for the $n$th state. In the large-$n$ limit the probability density approaches the classical one, $\propto1/\sqrt{A^2-x^2}$, between the turning points $A=\ell\sqrt{2n+1}$.
