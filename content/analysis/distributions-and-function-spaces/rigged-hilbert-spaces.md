---
id: analysis/distributions-and-function-spaces/rigged-hilbert-spaces
title: Rigged Hilbert spaces
summary: A triple of spaces giving rigorous meaning to Dirac's generalized eigenvectors.
prerequisites: [analysis/distributions-and-function-spaces/continuous-spectrum, analysis/distributions-and-function-spaces/tempered-distributions]
tags: [rigged-hilbert-space, gelfand-triple, dirac-notation]
aliases: [spazi di Hilbert equipaggiati, terne di Gelfand]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Dirac's bra-ket calculus uses kets $|x\rangle$ and $|k\rangle$ that are not in the Hilbert space of states, because they are not normalizable, yet are used as if they were eigenvectors with delta-function orthogonality. A rigged Hilbert space (Gelfand triple) is the structure that makes these manipulations legitimate, by placing the Hilbert space between a smaller space of nice vectors and a larger space of functionals.

## The triple

A rigged Hilbert space is a chain of spaces

$$
\Phi\subset\mathcal H\subset\Phi' ,
$$

where $\mathcal H$ is a [Hilbert space](hilbert-spaces.md), $\Phi$ is a dense subspace carrying a stronger topology (more demanding notion of convergence) in which the inclusion into $\mathcal H$ is continuous, and $\Phi'$ is the space of continuous antilinear (or linear) functionals on $\Phi$. Each $\psi\in\mathcal H$ defines a functional $\phi\mapsto\langle\psi,\phi\rangle$, which embeds $\mathcal H$ in $\Phi'$. The standard example is

$$
\mathcal S(\mathbb R)\subset L^2(\mathbb R)\subset\mathcal S'(\mathbb R),
$$

with the Schwartz functions of fast decay at the left and [tempered distributions](tempered-distributions.md) at the right. Another choice for the quantum oscillator takes $\Phi$ as the span of the Hermite functions with rapidly decaying coefficients.

## Generalized eigenvectors

Let $A$ be a self-adjoint operator that maps $\Phi$ into itself continuously (for $\hat x$, $\hat p$ and the oscillator Hamiltonian, $\mathcal S$ works). The nuclear spectral theorem (Gelfand–Maurin) states that there is a complete family of generalized eigenvectors $|\lambda\rangle\in\Phi'$ with

$$
\langle\lambda|A\phi\rangle=\lambda\,\langle\lambda|\phi\rangle\quad\text{for all }\phi\in\Phi,\qquad \psi=\int|\lambda\rangle\langle\lambda|\psi\rangle\,\dd\mu(\lambda).
$$

For $\hat x$ the ket $|x_0\rangle$ is the delta functional, $\langle x_0|\phi\rangle=\phi(x_0)$, with $\hat x$ acting as $x_0$ on it. For $\hat p$ the ket $|k\rangle$ is the tempered distribution $\frac{1}{\sqrt{2\pi}}e^{\mathrm{i}kx}$, pairing with $\phi$ to give $\langle k|\phi\rangle=\frac{1}{\sqrt{2\pi}}\int e^{-\mathrm{i}kx}\phi(x)\,\dd x$. Both are elements of $\mathcal S'$ and not of $L^2$.

## Worked example

Take $\phi(x)=e^{-x^2/2}\in\mathcal S$. The momentum-space amplitude at $k=1$ is

$$
\langle k{=}1|\phi\rangle=\frac{1}{\sqrt{2\pi}}\int e^{-\mathrm{i}x}e^{-x^2/2}\dd x=e^{-1/2}\approx0.6065,
$$

using $\int e^{-\mathrm{i}kx}e^{-x^2/2}\dd x=\sqrt{2\pi}e^{-k^2/2}$. The position amplitude is $\langle x_0|\phi\rangle=\phi(x_0)$, giving $\phi(1)=e^{-1/2}$ as well. Both are finite numbers although neither bra is a normalizable state. The completeness relation $\int|k\rangle\langle k|\,\dd k=1$ reconstructs $\phi(x)=\int\frac{e^{\mathrm{i}kx}}{\sqrt{2\pi}}\langle k|\phi\rangle\dd k$, which at $x=0$ is $\int\frac{1}{\sqrt{2\pi}}e^{-k^2/2}\dd k=1=\phi(0)$.

## Use in physics

The rigged-space picture shows why physicists can treat $\hat x$ and $\hat p$ as having eigenvectors without contradiction: eigenvectors live in $\Phi'$ and amplitudes are well defined on $\Phi$, whereas probabilities need elements of $\mathcal H$. It also accommodates resonances (Gamow states) with complex energies, which are generalized eigenvectors that do not exist in $\mathcal H$ at all. In the limit where the spectrum is purely discrete, $\Phi'$ is not needed and the triple reduces to ordinary Hilbert-space theory.
