---
id: analysis/distributions-and-function-spaces/continuous-spectrum
title: Continuous spectrum
summary: Part of an operator's spectrum without normalizable eigenvectors, as for position and momentum.
prerequisites: [analysis/distributions-and-function-spaces/bounded-and-unbounded-operators, analysis/distributions-and-function-spaces/dirac-delta]
tags: [spectrum, spectral-theorem, quantum-mechanics]
aliases: [spettro continuo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

For a Hermitian matrix the possible measurement outcomes are its eigenvalues. For a self-adjoint operator on an infinite-dimensional space the right notion is the spectrum, which can contain whole intervals of values that have no normalizable eigenvector. This is the situation for position, momentum and the energy of a free or ionized particle.

## Spectrum of an operator

For a self-adjoint operator $A$ on a [Hilbert space](hilbert-spaces.md), the spectrum $\sigma(A)$ is the set of complex numbers $\lambda$ for which $A-\lambda$ has no bounded inverse. It is real. It splits into the point spectrum, where $A\psi=\lambda\psi$ has a solution $\psi\in\mathcal H$ (an ordinary eigenvalue), and the continuous spectrum, where $A-\lambda$ is injective with dense range but its inverse is unbounded. In the latter case there are no eigenvectors in $\mathcal H$, but there are approximate eigenvectors: normalized $\psi_\epsilon$ with $\|(A-\lambda)\psi_\epsilon\|\to0$ (Weyl's criterion).

## Examples: position and momentum

The position operator $\hat x$ on $L^2(\mathbb R)$ has spectrum $\sigma(\hat x)=\mathbb R$, purely continuous. The equation $x\psi(x)=x_0\psi(x)$ would force $\psi$ to vanish except at $x_0$, which is the zero element of $L^2$, so no eigenvector exists. A normalized Gaussian $\psi_\epsilon\propto e^{-(x-x_0)^2/(2\epsilon^2)}$ is an approximate eigenvector, with

$$
\|(\hat x-x_0)\psi_\epsilon\|=\frac{\epsilon}{\sqrt2}\to0\quad(\epsilon\to0).
$$

For $\epsilon=0.01$ in the same length unit this is $0.0071$. The momentum operator $\hat p=-\mathrm{i}\hbar\,\dd/\dd x$ has the formal eigenfunctions $e^{\mathrm{i}kx}$ ($\hbar k$ real) with $|e^{\mathrm{i}kx}|=1$, not square integrable, and likewise has the spectrum $\mathbb R$. Energy of a free particle, $E=\hbar^2k^2/2m$, has continuous spectrum $[0,\infty)$. The hydrogen atom's Hamiltonian has a discrete part $E_n=-13.6\,\mathrm{eV}/n^2$ plus a continuous part $E>0$ for the ionized states.

## Generalized eigenvectors and the spectral theorem

Generalized eigenfunctions are normalized to a delta function instead of to $1$. For momentum, with $\phi_k(x)=e^{\mathrm{i}kx}/\sqrt{2\pi}$,

$$
\int\phi_k^*(x)\,\phi_{k'}(x)\,\dd x=\delta(k-k'),\qquad \int\phi_k(x)\,\phi_k^*(x')\,\dd k=\delta(x-x'),
$$

which are an orthogonality and a completeness relation, valid by the properties of the [Dirac delta](dirac-delta.md). The spectral theorem makes this precise: every self-adjoint $A$ has a projection-valued measure $E(\lambda)$ with $A=\int\lambda\,\dd E(\lambda)$, and the probability that a measurement lies in a set $\Delta\subset\sigma(A)$ is $\langle\psi,E(\Delta)\psi\rangle$. For a continuous part there is a probability density, not a probability of a single value.

## Worked example

A free particle with wave function $\psi(x)=\pi^{-1/4}e^{-x^2/2}$ (in units with $\hbar=1$) has momentum amplitude $\langle\phi_k,\psi\rangle=\pi^{-1/4}e^{-k^2/2}$ and density $|\langle\phi_k,\psi\rangle|^2=\pi^{-1/2}e^{-k^2}$. The probability of finding $k$ between $-1$ and $1$ is $\mathrm{erf}(1)\approx0.843$: one never asks the probability of exactly $k=0$. Total probability is $\int\pi^{-1/2}e^{-k^2}\dd k=1$, as demanded by Plancherel. The mathematically complete framework for such calculations is the [rigged Hilbert space](rigged-hilbert-spaces.md).
