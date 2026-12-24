---
id: analysis/distributions-and-function-spaces/continuous-spectrum
title: Continuous spectrum
summary: Part of an operator's spectrum without normalizable eigenvectors, as for position and momentum.
prerequisites: [analysis/distributions-and-function-spaces/bounded-and-unbounded-operators, analysis/distributions-and-function-spaces/dirac-delta]
tags: [spectrum, spectral-theorem, quantum-mechanics]
aliases: [spettro continuo]
references:
  - title: "Spectrum (functional analysis)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spectrum_(functional_analysis)"
    license: "CC-BY-SA-4.0"
    note: "Definition of the spectrum, point and continuous parts, approximate eigenvectors, hydrogen as an example of a mixed spectrum."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The light from a hydrogen lamp shows sharp lines, because a bound electron can have only certain energies. Give the electron enough energy to escape and the lines end: beyond the threshold every energy is allowed. A Hermitian matrix can describe only the first situation, since it has a finite list of eigenvalues. Operators on an infinite-dimensional space can do both. The set of their possible values is called the **spectrum**, and the part that fills whole intervals, without normalizable eigenvectors, is the **continuous spectrum**. Position, momentum and the energy of a free particle all have one. The question "what is the probability of exactly this value?" then has the answer zero, and must be replaced by the probability of a *range* of values.

## The spectrum of an operator

For a matrix, $\lambda$ is an eigenvalue when $A-\lambda$ cannot be inverted. This is the idea that generalizes. Let $A$ be a self-adjoint operator on a [Hilbert space](hilbert-spaces.md) $\mathcal H$ (see [bounded and unbounded operators](bounded-and-unbounded-operators.md)). The spectrum $\sigma(A)$ is the set of numbers $\lambda$ for which $A-\lambda$ has no bounded inverse defined on all of $\mathcal H$. It has the units of $A$.

**It is real.** For $\lambda=\mu+\mathrm{i}\nu$, expanding the square gives $\|(A-\lambda)\psi\|^2=\|(A-\mu)\psi\|^2+\nu^2\|\psi\|^2$, since the cross terms cancel. So $\|(A-\lambda)\psi\|\ge|\nu|\,\|\psi\|$. If $\nu\neq0$, no vector is sent to zero, and self-adjointness guarantees that every vector of $\mathcal H$ is reached. The inverse therefore exists everywhere, with norm at most $1/|\nu|$.

**Two ways to fail.**

- $A\psi=\lambda\psi$ has a solution $\psi\neq0$ in $\mathcal H$. These eigenvalues form the *point spectrum*.
- There is no such solution, but the inverse is unbounded. These $\lambda$ form the *continuous spectrum*.

Both cases are captured by **Weyl's criterion**: $\lambda$ is in the spectrum if and only if there are unit vectors $\psi_j$ with $\|(A-\lambda)\psi_j\|\to0$. For an eigenvalue one can take the eigenvector itself. In the continuous spectrum the $\psi_j$ are only *approximate eigenvectors*: they satisfy the equation better and better, but do not converge to a state.

## Position and momentum

**Position.** The equation $x\,\psi(x)=x_0\,\psi(x)$ forces $\psi$ to vanish wherever $x\ne x_0$. Such a function is zero as an element of $L^2$, so $\hat x$ has no eigenvectors. But take a normalized packet $\psi_\epsilon\propto e^{-(x-x_0)^2/(2\epsilon^2)}$. Its density $|\psi_\epsilon|^2$ is a Gaussian of variance $\epsilon^2/2$, so

$$
\|(\hat x-x_0)\,\psi_\epsilon\|=\frac{\epsilon}{\sqrt2}\;\longrightarrow\;0\quad\text{as }\epsilon\to0 .
$$

This works for every real $x_0$, so $\sigma(\hat x)=\mathbb R$, entirely continuous.

**Momentum.** For $\hat p=-\mathrm{i}\hbar\,\dd/\dd x$ the equation $\hat p\psi=\hbar k\psi$ has the solution $e^{\mathrm{i}kx}$, whose squared modulus is $1$ everywhere. It is not square integrable. Multiply it by a wide Gaussian $e^{-x^2/(2s^2)}$ and normalize. The derivative of the envelope is what remains, and

$$
\|(\hat p-\hbar k)\,\psi_s\|=\frac{\hbar}{\sqrt2\,s}\;\longrightarrow\;0\quad\text{as }s\to\infty .
$$

For $s=1\unit{\mu m}$ this is $7.5\times10^{-29}\unit{kg\,m/s}$. An electron with $k=10^{10}\unit{m^{-1}}$ has $\hbar k=1.05\times10^{-24}\unit{kg\,m/s}$, so a packet a micrometre wide is a momentum eigenstate to less than one part in ten thousand. The plane wave is the ideal limit, never reached.

**Energy.** For a free particle of mass $m$, $E=\hbar^2k^2/2m$ takes every value from $0$ up. Hydrogen, with its nucleus held fixed, has both kinds: eigenvalues $E_n=-13.6\unit{eV}/n^2$ and a continuous part $E\ge0$ for the ionized atom. A harmonic oscillator, which no finite energy can escape, has only eigenvalues. The left panel of the figure compares the three.

![Left: energy spectra of a harmonic oscillator (eigenvalues only), of hydrogen (eigenvalues below zero, a continuous band above) and of a free particle (a continuous band only). Right: probability density of the wavenumber for a Gaussian state of width a; only an area is a probability, and the shaded range $|ka|<1$ has probability 0.843.](../../../figures/analysis/distributions-and-function-spaces/spectra-and-momentum-density.svg)

## Generalized eigenfunctions

Plane waves are still useful as building blocks. Set $\phi_k(x)=e^{\mathrm{i}kx}/\sqrt{2\pi}$. The integral formula for the [Dirac delta](dirac-delta.md) gives

$$
\int_{-\infty}^\infty\phi_k^*(x)\,\phi_{k'}(x)\,\dd x=\delta(k-k'),\qquad\int_{-\infty}^\infty\phi_k(x)\,\phi_k^*(x')\,\dd k=\delta(x-x') .
$$

The first replaces $\langle e_m,e_n\rangle=\delta_{mn}$, the second replaces the completeness of a basis. Any state can be written

$$
\psi(x)=\int_{-\infty}^\infty\tilde\psi(k)\,\phi_k(x)\,\dd k,\qquad\tilde\psi(k)=\int_{-\infty}^\infty\phi_k^*(x)\,\psi(x)\,\dd x ,
$$

which is the [Fourier transform](../fourier-analysis-and-transforms/fourier-transform.md) with symmetric factors. A superposition of functions outside the space gives a function inside it.

**Where the integral comes from.** On a ring of length $L$ the wavenumbers are discrete, $k_n=2\pi n/L$, with normalized eigenfunctions $e^{\mathrm{i}k_nx}/\sqrt L$. Their spacing $\Delta k=2\pi/L$ shrinks as $L$ grows, and a sum becomes an integral, $\sum_n\to\frac L{2\pi}\int\dd k$. For $L=1\unit{mm}$ the spacing is $6.3\times10^3\unit{m^{-1}}$, less than a millionth of $10^{10}\unit{m^{-1}}$. A large box is, for practical purposes, a continuum.

## Probabilities

If all of the spectrum consists of eigenvalues, $A=\sum_n\lambda_nP_n$ with projectors $P_n$. The **spectral theorem** extends this to every self-adjoint operator: to each range $\Delta$ of values belongs a projector $E(\Delta)$, and

$$
A=\int_{\sigma(A)}\lambda\,\dd E(\lambda),\qquad\mathrm{Prob}(\Delta)=\langle\psi,E(\Delta)\,\psi\rangle .
$$

For position, $E(\Delta)$ simply cuts $\psi$ off outside $\Delta$, so the probability is $\int_\Delta|\psi|^2\dd x$. For the wavenumber it is $\int_\Delta|\tilde\psi(k)|^2\,\dd k$. The function $|\tilde\psi|^2$ is a probability *density*, with units $\mathrm{m}$ so that its product with $\dd k$ is a pure number. A single value in the continuous spectrum has probability zero.

## Worked example

An electron is in the state $\psi(x)=(\pi a^2)^{-1/4}e^{-x^2/(2a^2)}$ with $a=0.10\unit{nm}$. The Gaussian integral gives

$$
\tilde\psi(k)=\left(\frac{a^2}{\pi}\right)^{1/4}e^{-a^2k^2/2},\qquad|\tilde\psi(k)|^2=\frac{a}{\sqrt\pi}\,e^{-a^2k^2} .
$$

The probability that $|k|<1/a=10^{10}\unit{m^{-1}}$ is, with $u=ka$,

$$
\frac1{\sqrt\pi}\int_{-1}^{1}e^{-u^2}\,\dd u=\mathrm{erf}(1)=0.843 .
$$

This is the shaded area in the figure. In terms of energy, it is the probability that a measurement gives less than $E_a=\hbar^2/(2ma^2)=3.81\unit{eV}$. The mean energy is half of that, $1.90\unit{eV}$, because the mean of $u^2$ is $\frac12$.

**Checks.** Letting the range grow to the whole line, $\mathrm{erf}(\infty)=1$: the total probability is one. For a narrow range $|u|<0.05$ the exact result $0.0564$ agrees with density times width, $0.564\times0.1$. As the range shrinks to a point, so does the probability.

## Common mistakes

- **Treating $e^{\mathrm{i}kx}$ as a state.** It is a building block. Computing its norm or its mean position gives infinity or nonsense.
- **Reading $|\tilde\psi(k)|^2$ as a probability.** It is a density, and may exceed one in suitable units.
- **Counting each energy once.** In one dimension every free energy $E>0$ belongs to two plane waves, $k$ and $-k$. Both must be included when changing variable from $k$ to $E$.
- **Assuming the two kinds never touch.** The eigenvalues of hydrogen crowd together towards $E=0$. The limit point itself belongs to the spectrum, which always contains its limits, but it is not an eigenvalue. In special potentials an eigenvalue can even lie inside a continuous band.

## Connections

This page carries the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) of finite matrices over to infinite dimension. The formal use of $\phi_k$ and $\delta(x-x_0)$ as eigenvectors is made exact by [tempered distributions](tempered-distributions.md) and [rigged Hilbert spaces](rigged-hilbert-spaces.md), and is written $|k\rangle$ and $|x\rangle$ in [Dirac notation](../../quantum-mechanics/postulates-and-formalism/dirac-notation.md). Scattering theory is built on continuous energies.
