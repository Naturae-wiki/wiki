---
id: analysis/distributions-and-function-spaces/l2-spaces
title: L2 spaces
summary: Spaces of square-integrable functions, the natural setting for wave functions and Fourier theory.
prerequisites: [algebra/linear-algebra/inner-product, analysis/fourier-analysis-and-transforms/fourier-series]
tags: [l2, square-integrable, wave-functions]
aliases: [spazi L2]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The space $L^2$ is the set of functions whose squared modulus has a finite integral. It is a vector space with an [inner product](../../algebra/linear-algebra/inner-product.md), it is complete, and it is exactly the space in which a quantum wave function lives, since $\int|\psi|^2\dd x=1$ is the normalization of a probability.

## Definition

For an interval or region $\Omega$, $L^2(\Omega)$ is the set of (measurable, complex-valued) functions $f$ with

$$
\|f\|^2=\int_\Omega|f(x)|^2\,\dd x<\infty,\qquad \langle f,g\rangle=\int_\Omega f^*(x)\,g(x)\,\dd x .
$$

The inner product satisfies $\|f\|^2=\langle f,f\rangle$ and the Cauchy–Schwarz inequality $|\langle f,g\rangle|\le\|f\|\,\|g\|$. Two functions that differ only on a set of zero measure are identified, so the elements of $L^2$ are equivalence classes; consequently "$f=0$" means "$f=0$ almost everywhere" and a value at one point is not meaningful. Dimension check: if $[f]=[L]^{-1/2}$ in one dimension then $\|f\|$ is dimensionless, as for a wave function.

## Which functions belong

On $(0,1)$, the function $x^{-1/2}$ has $\int_0^1x^{-1}\dd x=\infty$, so it is not in $L^2$, although $\int_0^1x^{-1/2}\dd x=2$ is finite. On $(1,\infty)$ the situation is reversed for $1/x$: it is square integrable ($\int_1^\infty x^{-2}\dd x=1$) but not integrable. A plane wave $e^{\mathrm{i}kx}$ has $|f|^2=1$ and is not in $L^2(\mathbb R)$, which is why [continuous spectra](continuous-spectrum.md) require generalized eigenfunctions. A Gaussian is in $L^2(\mathbb R)$.

## Completeness and orthonormal bases

Every Cauchy sequence in $L^2$ converges to an element of $L^2$ (Riesz–Fischer theorem). On $[-\pi,\pi]$ the functions $e_n(x)=e^{\mathrm{i}nx}/\sqrt{2\pi}$, $n\in\mathbb Z$, are orthonormal, and they form a basis: every $f\in L^2$ can be written $f=\sum_n\langle e_n,f\rangle e_n$ with convergence in norm. This is the [Fourier series](../fourier-analysis-and-transforms/fourier-series.md), and Parseval's identity $\|f\|^2=\sum_n|\langle e_n,f\rangle|^2$ holds. Hermite functions or other orthogonal polynomials with weights supply bases of $L^2(\mathbb R)$.

## Worked example

Let $f(x)=x$ on $(-\pi,\pi)$. Its norm is

$$
\|f\|^2=\int_{-\pi}^{\pi}x^2\,\dd x=\frac{2\pi^3}{3}\approx 20.67 .
$$

Its sine expansion is $x=\sum_{n\ge1}\frac{2(-1)^{n+1}}{n}\sin nx$, and since $\int_{-\pi}^{\pi}\sin^2nx\,\dd x=\pi$, Parseval gives

$$
\|f\|^2=\pi\sum_{n\ge1}\frac{4}{n^2}=4\pi\cdot\frac{\pi^2}{6}=\frac{2\pi^3}{3},
$$

in agreement. The sum of the first three terms gives $4\pi(1+\tfrac14+\tfrac19)=17.1$, already $83\%$ of the total.

## Use in physics

Besides wave functions, $L^2$ is the space of finite-energy signals and of fields on a domain with finite energy. The Fourier transform is a unitary map of $L^2(\mathbb R)$ onto itself (Plancherel). Square integrability is what makes the probabilistic interpretation of quantum mechanics consistent, and $L^2$ is the prime example of a [Hilbert space](hilbert-spaces.md).
