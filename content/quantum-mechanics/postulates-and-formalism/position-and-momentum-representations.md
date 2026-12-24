---
id: quantum-mechanics/postulates-and-formalism/position-and-momentum-representations
title: Position and momentum representations
summary: Descriptions of a state as a wave function in position or momentum space, related by Fourier transform.
prerequisites: [quantum-mechanics/postulates-and-formalism/commutators]
tags: [quantum-mechanics, wave-function, fourier, momentum-space]
aliases: [rappresentazione delle coordinate, rappresentazione degli impulsi]
references:
  - title: Position and momentum spaces
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Position_and_momentum_spaces
    license: CC-BY-SA-4.0
    note: Checked that the two representations are related by a Fourier transform and that position and momentum operators are unitarily equivalent through it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The state of a particle is a vector $|\psi\rangle$, and a vector can be described by its components in any basis we like. Two bases are used far more than the others. In the **position representation** the components form the wave function $\psi(x)$; in the **momentum representation** they form another function, $\varphi(p)$. The two functions look quite different, yet each contains everything there is to know about the state, and a Fourier transform converts one into the other.

## The idea in words

A piece of music can be recorded as air pressure against time or as its spectrum, the list of amplitudes and phases of the pure tones it contains. Neither is more real than the other, and each can be worked out from the other. The wave function $\psi(x)$ answers most directly the question "where might the particle be found?", since $|\psi(x)|^2$ is the probability per unit length. The function $\varphi(p)$ answers the question "what momentum might be measured?", since $|\varphi(p)|^2$ is the probability per unit momentum.

The link between them is de Broglie's relation. A state of definite momentum $p$ is a wave of wavelength $h/p$. Writing $\psi(x)$ as a sum of such waves and reading off how much of each is present gives $\varphi(p)$.

![One electron wave packet in two representations. Left: the real part of the wave function oscillates with wavelength 1.23 nm inside a dashed Gaussian envelope. Right: the momentum density is a single peak centred on the wavenumber 5.12 per nanometre, with spread 1 per nanometre](../../../figures/quantum-mechanics/postulates-and-formalism/wave-packet-two-representations.svg)

## Precise statement

Consider a spinless particle on a line. We write operators with a hat, $\hat x$ and $\hat p$, to tell them apart from the numbers $x$ and $p$ that label their eigenkets:
$$
\hat x|x\rangle = x|x\rangle,\qquad \hat p|p\rangle = p|p\rangle
$$
Both spectra are continuous, so the kets are normalized with the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md): $\langle x|x'\rangle = \delta(x-x')$ and $\langle p|p'\rangle = \delta(p-p')$. In the [Dirac notation](dirac-notation.md) the completeness relations are $\int|x\rangle\langle x|\,\dd x = \mathbb 1$ and $\int|p\rangle\langle p|\,\dd p = \mathbb 1$, with all integrals running from $-\infty$ to $\infty$. The two wave functions are the components
$$
\psi(x) = \langle x|\psi\rangle,\qquad \varphi(p) = \langle p|\psi\rangle
$$
They are related by
$$
\varphi(p) = \frac{1}{\sqrt{2\pi\hbar}}\int\psi(x)\,e^{-\mathrm ipx/\hbar}\,\dd x,\qquad \psi(x) = \frac{1}{\sqrt{2\pi\hbar}}\int\varphi(p)\,e^{\mathrm ipx/\hbar}\,\dd p
$$
and the operators act as follows.

| Operator | on $\psi(x)$ | on $\varphi(p)$ |
|---|---|---|
| $\hat x$ | multiplication by $x$ | $\mathrm i\hbar\,\dfrac{\dd}{\dd p}$ |
| $\hat p$ | $-\mathrm i\hbar\,\dfrac{\dd}{\dd x}$ | multiplication by $p$ |

In SI units $\psi$ is measured in $\mathrm{m^{-1/2}}$ and $\varphi$ in $(\mathrm{kg\,m/s})^{-1/2}$, so that the squared moduli are probability densities.

## Derivation from the commutator

The main input is the canonical [commutator](commutators.md) $[\hat x,\hat p] = \mathrm i\hbar$. We also use that $\hat x$ and $\hat p$ are self-adjoint and that, for a spinless particle, each position $x$ has only one independent eigenket.

**Step 1: momentum generates translations.** By repeated use of the product rule for commutators, $[\hat x,\hat p^n] = \mathrm i\hbar\,n\,\hat p^{\,n-1}$. Summing a power series gives $[\hat x,f(\hat p)] = \mathrm i\hbar f'(\hat p)$. Take $f(\hat p) = T(a) = e^{-\mathrm ia\hat p/\hbar}$, where $a$ is a length. Since $f' = -(\mathrm ia/\hbar)f$, we find $[\hat x,T(a)] = a\,T(a)$, and therefore
$$
\hat x\,T(a)|x\rangle = T(a)\,\hat x|x\rangle + a\,T(a)|x\rangle = (x+a)\,T(a)|x\rangle
$$
So $T(a)|x\rangle$ is an eigenket of $\hat x$ with eigenvalue $x+a$. We fix the phases of the kets by defining $|x\rangle = T(x)|0\rangle$, and then $T(a)|x\rangle = |x+a\rangle$ exactly.

**Step 2: momentum acts as a derivative.** The operator $T(a)$ is unitary, with $T(a)^\dagger = T(-a)$, so $\langle x|T(a) = \langle x-a|$. Hence $\langle x|T(a)|\psi\rangle = \psi(x-a)$. Expand both sides to first order in $a$. The left side is $\psi(x) - (\mathrm ia/\hbar)\langle x|\hat p|\psi\rangle$ and the right side is $\psi(x) - a\,\psi'(x)$. Comparing the terms in $a$,
$$
\langle x|\hat p|\psi\rangle = -\mathrm i\hbar\,\frac{\dd\psi}{\dd x}
$$

**Step 3: momentum eigenkets are plane waves.** Put $|\psi\rangle = |p\rangle$ and let $u_p(x) = \langle x|p\rangle$. The eigenvalue equation becomes $-\mathrm i\hbar\,u_p' = p\,u_p$, so $u_p(x) = C\,e^{\mathrm ipx/\hbar}$. The constant follows from the normalization:
$$
\langle p|p'\rangle = \int u_p^*u_{p'}\,\dd x = |C|^2\int e^{\mathrm i(p'-p)x/\hbar}\,\dd x = |C|^2\,2\pi\hbar\,\delta(p-p')
$$
which gives $C = 1/\sqrt{2\pi\hbar}$ if we choose it real and positive.

**Step 4: change of basis.** Insert the identity: $\varphi(p) = \langle p|\psi\rangle = \int\langle p|x\rangle\langle x|\psi\rangle\,\dd x$. Since $\langle p|x\rangle = \langle x|p\rangle^*$, this is the first integral stated above. Inserting $\int|p\rangle\langle p|\,\dd p$ into $\langle x|\psi\rangle$ gives the second one.

**Step 5: position in the momentum representation.** Differentiate the first integral with respect to $p$. Each derivative brings down a factor $-\mathrm ix/\hbar$, so $\mathrm i\hbar\,\varphi'(p)$ is the transform of $x\,\psi(x)$. In other words $\langle p|\hat x|\psi\rangle = \mathrm i\hbar\,\varphi'(p)$.

The total probability is the same in both descriptions, $\int|\psi|^2\dd x = \int|\varphi|^2\dd p = \langle\psi|\psi\rangle$. This is [Plancherel's theorem](../../analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md) for the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md).

## Worked example: an electron wave packet

Take a Gaussian packet of width $s$ that carries a mean momentum $p_0$:
$$
\psi(x) = (2\pi s^2)^{-1/4}\,e^{-x^2/4s^2}\,e^{\mathrm ip_0x/\hbar}
$$
Its density $|\psi|^2$ is a Gaussian of standard deviation $\Delta x = s$. With $q = p-p_0$, the standard integral $\int e^{-x^2/4s^2-\mathrm iqx/\hbar}\,\dd x = 2s\sqrt\pi\,e^{-s^2q^2/\hbar^2}$ gives
$$
\varphi(p) = (2\pi s_p^2)^{-1/4}\,e^{-(p-p_0)^2/4s_p^2},\qquad s_p = \frac{\hbar}{2s}
$$
This is another Gaussian, centred on $p_0$, with standard deviation $\Delta p = s_p$. The oscillating phase of $\psi$ has become the position of the peak of $\varphi$.

Now use the numbers of the figure: an electron with $p_0^2/2m = 1\unit{eV}$ and $s = 0.5\unit{nm}$.

- Mean momentum: $p_0 = \sqrt{2m\times1\unit{eV}} = 5.40\times10^{-25}\unit{kg\,m/s}$, that is $p_0/\hbar = 5.12\unit{nm^{-1}}$ and a wavelength $h/p_0 = 1.23\unit{nm}$.
- Spread: $\Delta p = 1.05\times10^{-25}\unit{kg\,m/s}$, that is $\Delta p/\hbar = 1\unit{nm^{-1}}$. This is about $20\%$ of $p_0$.
- Mean kinetic energy, computed in the momentum representation, where it is an ordinary average: $\langle\hat p^2\rangle/2m = (p_0^2+s_p^2)/2m = 1\unit{eV}+0.038\unit{eV} = 1.038\unit{eV}$.

In the position representation the last result would require differentiating $\psi$ twice and integrating. The opposite happens for a potential energy $V(\hat x)$, which multiplies $\psi(x)$ by a number but in general becomes an integral operator on $\varphi(p)$. A constant force $F$ is a useful exception: with $V = -Fx$ the term is $-\mathrm i\hbar F\,\dd/\dd p$, so the eigenvalue equation for the energy is of first order in the momentum representation and of second order in the position representation.

## Checks

**Dimensions.** In $\varphi(p)$ the integral has units $\mathrm{m^{-1/2}}\cdot\mathrm m = \mathrm{m^{1/2}}$. Dividing by $\sqrt\hbar$ leaves $(\mathrm{m/(J\,s)})^{1/2} = (\mathrm{kg\,m/s})^{-1/2}$, as required.

**Commutator.** Acting on any $\varphi$, $(\hat x\hat p-\hat p\hat x)\varphi = \mathrm i\hbar\,(p\varphi)' - \mathrm i\hbar\,p\varphi' = \mathrm i\hbar\,\varphi$. The table therefore satisfies the relation it was derived from in the momentum column too.

**Limiting cases.** When $s\to\infty$ the packet tends to a plane wave and $|\varphi|^2$ to a sharp spike at $p_0$. When $s\to0$ the particle is localized and all momenta become nearly equally likely. The product $\Delta x\,\Delta p = \hbar/2$ stays fixed for all Gaussian packets of this form.

## Common mistakes and limits

- **Judging momentum from $|\psi(x)|^2$ alone.** The position density of the example does not depend on $p_0$ at all. The momentum is in the phase of $\psi$, so two states with the same $|\psi|^2$ can have quite different $\varphi$.
- **Thinking that there are two states.** There is one ket and two lists of components. Nothing physical happens when we pass from $\psi$ to $\varphi$.
- **Mixing conventions.** Some texts use the wavenumber $k = p/\hbar$, or put the whole factor $1/2\pi$ in one of the integrals. With $k$ as the variable the normalized amplitude is $\sqrt\hbar\,\varphi(\hbar k)$.
- **Losing a sign.** The operator is $-\mathrm i\hbar\,\dd/\dd x$ for $\hat p$ but $+\mathrm i\hbar\,\dd/\dd p$ for $\hat x$. The signs differ because the exponents in the two integrals are opposite.
- **Treating plane waves as physical states.** The functions $\langle x|p\rangle$ and $\langle p|x\rangle$ are not square integrable. They are generalized eigenvectors of a [continuous spectrum](../../analysis/distributions-and-function-spaces/continuous-spectrum.md), used as building blocks for normalizable packets.
- **Forgetting the setting.** The derivation assumes a particle free to be anywhere on the line. On a finite interval the translations of Step 1 push the particle through the ends, and the momentum operator needs boundary conditions. In three dimensions the prefactor becomes $(2\pi\hbar)^{-3/2}$ and $px$ becomes $\vec p\cdot\vec r$. A particle with spin has one wave function for each spin component.

## Connections

This page turns the abstract operators of [observables and operators](observables-and-operators.md) into multiplication and differentiation. The next step is the *Schrodinger equation*, which in the position representation becomes a differential equation because $\hat p^2/2m$ becomes a second derivative. The trade-off between the two widths is the content of the *Uncertainty principle*. The translation operator $T(a)$ returns on the page *Translations*, where it links symmetry to the conservation of momentum, and the momentum representation is the natural language of scattering theory, where beams are prepared and detected with nearly definite momentum.
