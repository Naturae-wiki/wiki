---
id: analysis/distributions-and-function-spaces/bounded-and-unbounded-operators
title: Bounded and unbounded operators
summary: Operators with or without a finite norm, and the domain issues of position and momentum.
prerequisites: [analysis/distributions-and-function-spaces/hilbert-spaces]
tags: [operators, unbounded-operators, self-adjoint]
aliases: [operatori limitati e non limitati]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

On a finite-dimensional space every linear operator is a matrix and acts on every vector. In an infinite-dimensional [Hilbert space](hilbert-spaces.md) this is false: some operators, including the position and momentum of quantum mechanics, cannot act on every state and can make a state's norm arbitrarily large.

## Bounded operators

A linear operator $A$ on a Hilbert space $\mathcal H$ is bounded if there is a constant $M$ with $\|A\psi\|\le M\|\psi\|$ for all $\psi$. The smallest such $M$ is the operator norm,

$$
\|A\|=\sup_{\psi\neq0}\frac{\|A\psi\|}{\|\psi\|}.
$$

Bounded operators are defined on all of $\mathcal H$, are continuous, and form an algebra. Examples are projectors ($\|P\|=1$), unitary operators ($\|U\|=1$) and multiplication by a bounded function. For a bounded operator, "self-adjoint" ($A=A^\dagger$) and "symmetric" ($\langle\phi,A\psi\rangle=\langle A\phi,\psi\rangle$) coincide.

## Unbounded operators and domains

An operator is unbounded if the supremum is infinite. Then it can only be defined on a dense subspace $D(A)\subset\mathcal H$, its domain. Take the differentiation operator $A=\dd/\dd x$ on $L^2(0,\pi)$, and the functions $f_n=\sin nx$: $\|f_n'\|/\|f_n\|=n$, which is not bounded as $n\to\infty$; for $n=100$ the ratio is $100$. Similarly the position operator $(\hat x\psi)(x)=x\psi(x)$ on $L^2(\mathbb R)$ has the domain $D(\hat x)=\{\psi:\int x^2|\psi|^2\dd x<\infty\}$. The function $\psi(x)=(1+x^2)^{-1/2}$ is in $L^2$ (its norm squared is $\int(1+x^2)^{-1}\dd x=\pi$) but $\hat x\psi$ is not, as $\int x^2/(1+x^2)\dd x$ diverges; so $\psi\notin D(\hat x)$.

## Symmetric versus self-adjoint

The adjoint $A^\dagger$ has the domain of all $\phi$ for which $\psi\mapsto\langle\phi,A\psi\rangle$ is continuous. An operator is symmetric if $A\subset A^\dagger$, and self-adjoint if $A=A^\dagger$ including domains. Only self-adjoint operators have a real spectrum and a spectral decomposition (see [continuous spectrum](continuous-spectrum.md)), and thus can represent observables. The Hellinger–Toeplitz theorem says that a symmetric operator defined on all of $\mathcal H$ must be bounded, so unbounded observables necessarily have restricted domains. Momentum $\hat p=-\mathrm{i}\hbar\,\dd/\dd x$ on $L^2(\mathbb R)$ is self-adjoint on the functions with square-integrable derivative; on a half-line $(0,\infty)$ it is only symmetric and has no self-adjoint extension, which is why a "momentum operator" does not exist for a particle confined to a half-line.

## Use in physics

The canonical commutation relation $[\hat x,\hat p]=\mathrm{i}\hbar$ cannot hold for bounded operators. If both were bounded and self-adjoint, then $[\hat x,\hat p^{\,n}]=\mathrm{i}\hbar\, n\,\hat p^{\,n-1}$ would give $n\hbar\|\hat p\|^{n-1}\le2\|\hat x\|\|\hat p\|^{n}$, hence $n\hbar\le2\|\hat x\|\|\hat p\|$ for every integer $n$, which is impossible. So at least one of the two is unbounded; in fact both are. The harmonic-oscillator Hamiltonian is also unbounded above, with eigenvalues $\hbar\omega(n+\tfrac12)$ growing without limit, whereas the projector onto the ground state is bounded. In the limit of a finite-dimensional space all these subtleties disappear.
