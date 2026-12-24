---
id: quantum-mechanics/postulates-and-formalism/ehrenfest-theorem
title: Ehrenfest theorem
summary: Equations showing that expectation values of position and momentum follow classical-like laws of motion.
prerequisites: [quantum-mechanics/postulates-and-formalism/schrodinger-and-heisenberg-pictures]
tags: [quantum-mechanics, expectation-values, classical-limit, time-evolution]
aliases: [teorema di Ehrenfest]
references:
  - title: Ehrenfest theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ehrenfest_theorem
    license: CC-BY-SA-4.0
    note: Checked the difference between the mean force and the force at the mean position, the role of the squared spread and the exact harmonic case.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A thrown ball follows Newton's second law, yet it is made of particles that obey the Schrödinger equation. The two descriptions must agree somewhere. The Ehrenfest theorem is a first link between them. It says that the mean position and the mean momentum of a quantum particle change in time according to equations that look like Newton's. The resemblance is close but not complete, and the difference shows when a quantum particle can be treated as a classical one.

## The idea in words

A quantum particle has no single position, but it has a mean position: the average of the results of many measurements on identically prepared systems. Follow this average in time. Its rate of change is the mean momentum divided by the mass, as for a classical particle. The rate of change of the mean momentum is the mean force.

The words *mean force* need care. The wave function covers a region, and the force generally differs from point to point. The mean force is the average over the whole region, weighted with the probability density. A classical particle located at the mean position would feel only the force at that one point. The two agree if the force is uniform, if it varies linearly across the packet, or approximately if the packet is narrow. Otherwise the centre of the packet leaves the classical path.

## Precise statement

A particle of mass $m$ (kilograms) moves on a line with potential energy $V(x)$ (joules), so its Hamiltonian is $H = \hat p^2/2m+V(\hat x)$. For a normalized state $|\psi(t)\rangle$ write $\langle A\rangle = \langle\psi(t)|A|\psi(t)\rangle$. Then
$$
\frac{\dd\langle\hat x\rangle}{\dd t} = \frac{\langle\hat p\rangle}{m},\qquad \frac{\dd\langle\hat p\rangle}{\dd t} = -\langle V'(\hat x)\rangle
$$
where $V' = \dd V/\dd x$. Together they give $m\,\dd^2\langle\hat x\rangle/\dd t^2 = \langle F(\hat x)\rangle$, with the force $F = -V'$ in newtons. For a general observable $A$,
$$
\frac{\dd\langle A\rangle}{\dd t} = \frac{1}{\mathrm i\hbar}\,\langle[A,H]\rangle+\Big\langle\frac{\partial A}{\partial t}\Big\rangle
$$
The last term is present only if $A$ contains time explicitly. In three dimensions $V'$ becomes the gradient, and each component obeys its own equation.

These relations are exact for every state for which the mean values exist, however wide its wave function is.

## Derivation

**General formula.** In the [Heisenberg picture](schrodinger-and-heisenberg-pictures.md) the state is fixed and the operator obeys
$$
\frac{\dd A_\text{H}}{\dd t} = \frac{\mathrm i}{\hbar}[H_\text{H},A_\text{H}]+\Big(\frac{\partial A_\text{S}}{\partial t}\Big)_\text{H}
$$
Take the mean value of both sides in the fixed state. Since $\tfrac{\mathrm i}{\hbar}[H,A] = \tfrac{1}{\mathrm i\hbar}[A,H]$, and since mean values are the same in every picture, this is the general formula.

**Position.** The operator $\hat x$ commutes with $V(\hat x)$. For the kinetic term use $[A,BC] = [A,B]C+B[A,C]$ and $[\hat x,\hat p] = \mathrm i\hbar$:
$$
[\hat x,\hat p^2] = [\hat x,\hat p]\,\hat p+\hat p\,[\hat x,\hat p] = 2\mathrm i\hbar\,\hat p
$$
Hence $[\hat x,H] = \mathrm i\hbar\,\hat p/m$, and dividing by $\mathrm i\hbar$ gives the first equation.

**Momentum.** The operator $\hat p$ commutes with $\hat p^2$. For the potential term act on a wave function $\psi(x)$, with $\hat p = -\mathrm i\hbar\,\dd/\dd x$:
$$
[\hat p,V]\psi = -\mathrm i\hbar\,\big[(V\psi)'-V\psi'\big] = -\mathrm i\hbar\,V'\psi
$$
So $[\hat p,V(\hat x)] = -\mathrm i\hbar\,V'(\hat x)$, and dividing by $\mathrm i\hbar$ gives the second equation.

## When the mean follows the classical path

A classical particle at $\langle\hat x\rangle$ would feel the force $F(\langle\hat x\rangle)$, while the theorem contains $\langle F(\hat x)\rangle$. To compare them, expand $F$ about the mean position $\bar x = \langle\hat x\rangle$ and take the mean value:
$$
\langle F(\hat x)\rangle = F(\bar x)+F'(\bar x)\,\langle\hat x-\bar x\rangle+\tfrac12F''(\bar x)\,\langle(\hat x-\bar x)^2\rangle+\dots
$$
The second term vanishes because $\langle\hat x-\bar x\rangle = 0$. The third contains the squared spread $\Delta x^2 = \langle(\hat x-\bar x)^2\rangle$, so
$$
m\,\frac{\dd^2\bar x}{\dd t^2} = F(\bar x)+\tfrac12F''(\bar x)\,\Delta x^2+\dots
$$
Two cases follow.

- **Exact classical motion.** If $V$ is a polynomial of degree at most two, $F''$ and all higher derivatives are zero. Free particles, uniform fields and harmonic oscillators therefore have mean positions that move exactly as classical particles, for any state.
- **Approximate classical motion.** If $F$ varies over a characteristic length $\ell$, the correction has relative size of order $(\Delta x/\ell)^2$. It is small while the packet stays much narrower than $\ell$.

## Worked example: harmonic and anharmonic oscillation

An electron is bound by $V = \tfrac12Kx^2+\tfrac14\lambda x^4$. Choose $K = m\omega_0^2$ with $\hbar\omega_0 = 0.1\unit{eV}$, which gives $K = 0.1312\unit{eV/nm^2}$ and a small-oscillation period $T_0 = 41.4\unit{fs}$. The initial state is a real Gaussian packet centred at $x_0 = 2\unit{nm}$, with $\Delta x = \sqrt{\hbar/2m\omega_0} = 0.617\unit{nm}$, the spread of the oscillator's ground state.

**Harmonic case, $\lambda = 0$.** The mean position is $\langle\hat x\rangle = x_0\cos\omega_0t$, the classical motion.

**Anharmonic case.** Let $\lambda = 0.2K/x_0^2 = 6.56\times10^{-3}\unit{eV/nm^4}$. The force is $F = -Kx-\lambda x^3$. For a Gaussian packet $\langle\hat x^3\rangle = x_0^3+3x_0\Delta x^2$, so at the start
$$
F(\langle\hat x\rangle) = -(0.2625+0.0525) = -0.3150\unit{eV/nm},\qquad \langle F\rangle = F(\langle\hat x\rangle)-3\lambda x_0\Delta x^2 = -0.3300\unit{eV/nm}
$$
The mean force is $4.8\%$ stronger than the force at the centre, because the force grows faster than linearly: the outer side of the packet gains more pull than the inner side loses. The figure shows what follows, from a numerical solution of the Schrödinger equation.

![Mean position of the electron packet against time in units of the small-oscillation period. Left: in the harmonic potential the solid quantum mean and the dashed classical path coincide. Right: with the quartic term the quantum mean runs slightly ahead and its swings shrink, while the classical path keeps returning to 2 nm](../../../figures/quantum-mechanics/postulates-and-formalism/ehrenfest-mean-position.svg)

The classical particle returns to $2.00\unit{nm}$ in every cycle. The quantum mean reaches $1.94\unit{nm}$ on its first return and only $1.29\unit{nm}$ on its fourth. No energy has been lost. In an anharmonic potential different energies oscillate at different rates, so the packet spreads until parts of it are on opposite sides of the centre and their contributions to the mean cancel. By the fourth return $\Delta x$ has grown to about $1.0\unit{nm}$. The theorem holds throughout: in the simulation $m\,\dd^2\langle\hat x\rangle/\dd t^2$ equals $\langle F\rangle$ at every step, within numerical error.

## Checks

**Dimensions.** $\hbar$ has units of position times momentum, so $[\hat p,V]/\hbar$ is an energy divided by a length, a force.

**Hard walls.** An electron in the box of width $L=1\unit{nm}$ on the [Schrödinger equation](schrodinger-equation.md) page has $\langle x\rangle = \tfrac L2-\tfrac{16L}{9\pi^2}\cos\omega t$. The potential is flat inside, yet the mean accelerates. The theorem gives the mean force $m\,\dd^2\langle x\rangle/\dd t^2 = \tfrac{16mL\omega^2}{9\pi^2}\cos\omega t$, with amplitude $4.8\times10^{-10}\unit{N}$, or $3.0\unit{eV/nm}$. It is the push of the walls, and it points right at $t=0$, when the electron is near the left wall.

**Macroscopic limit.** Take a grain of $1\unit{\mu g}$ whose centre of mass is known within $1\unit{nm}$, in a force that varies over $1\unit{mm}$. The correction is of order $(10^{-6})^2 = 10^{-12}$. The free spread becomes appreciable only after $2m\Delta x^2/\hbar\approx1.9\times10^7\unit{s}$, about seven months. For such a body the classical path is an excellent description of the mean.

## Common mistakes and limits

- **Replacing $\langle V'(\hat x)\rangle$ by $V'(\langle\hat x\rangle)$.** This is the most frequent error. The theorem contains the first, and the two are equal in general only for potentials of degree at most two.
- **Concluding that mean values are always classical.** Consider a state divided equally between the two wells of a symmetric double well. Its mean position is at the central hump, where the particle is rarely found and where a classical particle would be in unstable equilibrium.
- **Taking the theorem as the whole classical limit.** It concerns averages only. A packet in a harmonic oscillator has a classical mean for any state, including states that are strongly quantum in other respects.
- **Expecting motion in stationary states.** In an energy eigenstate all mean values of fixed observables are constant. A bound stationary state therefore has $\langle\hat p\rangle = 0$ and zero mean force.
- **Forgetting measurements.** The equations hold for undisturbed evolution between measurements.

## Connections

The theorem is the mean value of the Heisenberg equation from the [previous page](schrodinger-and-heisenberg-pictures.md), and its inputs are the [commutators](commutators.md) of $\hat x$ and $\hat p$. Its classical counterpart is the equation $\dd A/\dd t = \{A,H\}$ written with [Poisson brackets](../../mechanics/hamiltonian-mechanics/poisson-brackets.md). If $A$ commutes with $H$ and has no explicit time dependence, the general formula says that $\langle A\rangle$ is conserved, which is how the pages on symmetries find conserved quantities. The behaviour of whole wave functions, not only of averages, in the limit of small $\hbar$ is described by the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md) and by the *Semiclassical limit of path integral*.
