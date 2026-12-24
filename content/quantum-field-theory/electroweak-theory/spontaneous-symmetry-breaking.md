---
id: quantum-field-theory/electroweak-theory/spontaneous-symmetry-breaking
title: Spontaneous symmetry breaking
summary: Situation where the vacuum does not share the symmetry of the Lagrangian.
prerequisites: [quantum-field-theory/functional-integral/effective-action]
tags: [quantum-field-theory, electroweak-theory, spontaneous-symmetry-breaking, vacuum, order-parameter]
aliases: [rottura spontanea di simmetria, rottura spontanea della simmetria]
references:
  - title: An Introduction to Spontaneous Symmetry Breaking
    author: A. J. Beekman, L. Rademaker, J. van Wezel
    url: https://arxiv.org/abs/1909.01820
    license: CC-BY-4.0
    note: "Chapter 2: definition, non-commuting limits, overlaps falling exponentially with size, tower of states with energies of order 1/V, ferromagnet as an exception."
  - title: Spontaneous Symmetry Breaking and the Higgs Mechanism
    author: G. Burdman
    url: https://arxiv.org/abs/2512.04741
    license: CC-BY-4.0
    note: "Section 2: conserved charge that does not annihilate the vacuum, circle of minima of the U(1) potential, one massive and one massless field (other normalization)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Balance a ball on top of a perfectly round hill standing in a round valley. The landscape looks the same from every direction, yet the ball ends at one particular point of the valley. The laws have a symmetry and the state of lowest energy does not. This is **spontaneous symmetry breaking**. The symmetry is not lost: it reappears as the fact that all points of the valley are equally good, and that a rotation carries one into another. In quantum field theory the role of the resting ball is played by the vacuum, on which all particles are built. The choice of vacuum therefore changes the masses and the interactions that are observed.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used.

## Precise statement

Let a symmetry act on states through a unitary operator $U$ that commutes with the Hamiltonian $H$, and let $|\Omega\rangle$ be the vacuum. There are two possibilities.

- $U|\Omega\rangle = |\Omega\rangle$ up to a phase. The symmetry is unbroken, and particles related by it have equal masses.
- $U|\Omega\rangle$ is a different state. Because $HU|\Omega\rangle = UH|\Omega\rangle = E_0U|\Omega\rangle$, it has the same energy $E_0$. The symmetry is spontaneously broken, and there are several vacua.

The second case is recognized by an **order parameter**: a field $\phi$ that changes under the symmetry and has a nonzero mean value $\langle\Omega|\phi|\Omega\rangle$. Suppose for example that $U^\dagger\phi U = -\phi$. In an invariant vacuum $\langle\phi\rangle = \langle U^\dagger\phi U\rangle = -\langle\phi\rangle$, so $\langle\phi\rangle = 0$. A nonzero value proves that the vacuum is not invariant. For a scalar field $\phi$ in natural units the mean value has the dimension of a mass. It must be the same everywhere if the vacuum is invariant under translations.

**Where to look for it.** The mean field makes the [effective action](../functional-integral/effective-action.md) $\Gamma$ stationary, and a uniform one minimizes the effective potential $V_\text{eff}$. Both inherit the symmetry. If the action and the measure $\mathcal D\phi$ do not change under $\phi \to R\phi$, with $R$ a constant orthogonal matrix, then changing variables in the functional integral gives $W[RJ] = W[J]$. The Legendre transformation gives $\Gamma[R\varphi] = \Gamma[\varphi]$. So if $\varphi_0$ is a minimum of $V_\text{eff}$, all points $R\varphi_0$ are minima as well. To lowest order $V_\text{eff}$ is the classical potential $V$, which is used in the next two sections.

## Two examples

**A discrete symmetry.** Take a real field with

$$
\mathcal L = \tfrac12\partial_\mu\phi\,\partial^\mu\phi - V, \qquad V = -\tfrac12\mu^2\phi^2 + \tfrac\lambda4\phi^4, \qquad \mu^2 > 0,\ \lambda > 0 ,
$$

which is invariant under $\phi \to -\phi$. The derivative $V' = \phi(\lambda\phi^2 - \mu^2)$ vanishes at $\phi = 0$, where $V'' = -\mu^2 < 0$, a maximum, and at $\phi = \pm v$ with

$$
v = \frac{\mu}{\sqrt\lambda} , \qquad V''(\pm v) = 3\lambda v^2 - \mu^2 = 2\lambda v^2 .
$$

Choose the vacuum $+v$ and write $\phi = v + h$. Using $\mu^2 = \lambda v^2$ to eliminate $\mu$,

$$
V = -\tfrac\lambda4v^4 + \lambda v^2h^2 + \lambda vh^3 + \tfrac\lambda4h^4 .
$$

The field $h$ describes a particle of mass $m_h = \sqrt{2\lambda}\,v$. The cubic term is not symmetric under $h \to -h$, so an observer who sees only this vacuum finds no obvious reflection symmetry. A trace remains: three numbers, the mass and the two couplings, depend on two parameters, and the coefficient of $h^3$ must be $m_h^2/(2v)$. The symmetry is hidden in relations of this kind.

**A continuous symmetry.** Take a complex field with

$$
\mathcal L = \partial_\mu\phi^*\partial^\mu\phi - V, \qquad V = -\mu^2|\phi|^2 + \lambda|\phi|^4 ,
$$

invariant under $\phi \to e^{i\alpha}\phi$ for every constant angle $\alpha$. This group is called $U(1)$. The minima form a circle, $|\phi| = v/\sqrt2$ with the same $v = \mu/\sqrt\lambda$. We choose the vacuum $\langle\phi\rangle = v/\sqrt2$ and use coordinates that follow the circle:

$$
\phi = \frac{1}{\sqrt2}(v + h)\,e^{i\pi/v} .
$$

Here $h$ and $\pi$ are real fields. The potential depends only on $h$, exactly as in the first example. Since $|\partial_\mu\phi|^2$ is the sum of a radial and an angular part,

$$
\mathcal L = \tfrac12\partial_\mu h\,\partial^\mu h + \tfrac12\left(1 + \frac hv\right)^2\partial_\mu\pi\,\partial^\mu\pi - \lambda v^2h^2 - \lambda vh^3 - \tfrac\lambda4h^4 + \text{const} .
$$

The radial field has mass $\sqrt{2\lambda}\,v$. The field $\pi$ has no mass term, because moving along the circle costs no potential energy. That this holds in general is the content of the *Goldstone theorem*.

![Left: the potential along the real direction, for a positive quadratic term, dashed, with its minimum at zero, and for a negative one, solid, with two minima at plus and minus v marked by circles. Right: the plane of a complex field seen from above; the minima form the solid circle, the dot is the chosen vacuum, the radial field h climbs the wall and the angular field pi moves along the circle](../../../figures/quantum-field-theory/electroweak-theory/hidden-symmetry-potential.svg)

## Why the vacuum does not restore the symmetry

A quantum particle in a potential with two wells has a unique, symmetric ground state, because it tunnels between them. A field differs because it fills space. To estimate the effect, consider a region of volume $\mathcal V$ and only the uniform part $\bar\phi$ of the field. Its Lagrangian is $\mathcal V(\frac12\dot{\bar\phi}^2 - V)$, so $q = \sqrt{\mathcal V}\,\bar\phi$ is an oscillator coordinate of unit mass. Near each minimum its frequency is $m_h$, and its ground state is proportional to $e^{-m_h(q \mp \sqrt{\mathcal V}v)^2/2}$. The overlap of two such Gaussians, whose centres are $2\sqrt{\mathcal V}v$ apart, is

$$
\langle -v|{+v}\rangle \approx e^{-m_hv^2\mathcal V} .
$$

It vanishes for infinite volume, and so do matrix elements between the two vacua of any operator that acts in a finite region. A combination such as $(|{+v}\rangle + |{-v}\rangle)/\sqrt2$ would show no interference in any local measurement. It behaves as a statistical mixture of two separate worlds, and each world has a definite vacuum.

**The order of limits.** Add a weak source, $V \to V - J\phi$ with $J > 0$. It lowers one minimum relative to the other by about $2Jv$ per unit volume. Then

$$
\lim_{J \to 0^+}\ \lim_{\mathcal V \to \infty}\langle\phi\rangle = v, \qquad \lim_{\mathcal V \to \infty}\ \lim_{J \to 0}\langle\phi\rangle = 0 .
$$

In the first case an energy difference proportional to $\mathcal V$ overwhelms the exponentially weak tunnelling, however small $J$ is. In the second, tunnelling wins first. A precise definition of spontaneous breaking is that the first limit is nonzero.

## Worked example

Take $v = 246\unit{GeV}$ and $m_h = 125\unit{GeV}$, the values that describe the Higgs field of the Standard Model. There the symmetry is a gauge symmetry, which needs the additional treatment of the *Higgs mechanism*, but the potential is the same. To lowest order

$$
\lambda = \frac{m_h^2}{2v^2} = \frac{(125)^2}{2\,(246)^2} = 0.129 , \qquad \mu = \frac{m_h}{\sqrt2} = 88.4\unit{GeV} .
$$

The top of the hill lies above the valley by $\frac\lambda4v^4 = \frac18m_h^2v^2 = 1.18\times10^8\unit{GeV^4}$, which is $(104\unit{GeV})^4$.

**Overlap.** Use these numbers in the first example, with the discrete symmetry. For $\mathcal V = 1\unit{fm^3}$, less than half the volume of a proton, $\mathcal V = (1/0.1973\unit{GeV})^3 = 130\unit{GeV^{-3}}$ and $m_hv^2\mathcal V = 9.8\times10^8$. The overlap is $e^{-9.8\times10^8}$. Even this tiny region is effectively infinite.

**The circle.** For the continuous symmetry the uniform part of the angle $\theta = \pi/v$ has the Lagrangian $\frac12\mathcal Vv^2\dot\theta^2$, that of a rotor with moment of inertia $\mathcal Vv^2$. Its levels are $n^2/(2\mathcal Vv^2)$ with $n$ an integer. In $1\unit{fm^3}$ the first is at $63\unit{eV}$, and in $1\unit{m^3}$ it is lower by a factor $10^{45}$. States with a definite angle are superpositions of many $n$. As the volume grows their spread in energy becomes negligible, and they become true vacua.

## Checks

- **Dimensions.** $\lambda$ is dimensionless, $v$ and $\mu$ are masses, and $m_hv^2\mathcal V$ has dimension $1 + 2 - 3 = 0$.
- **Counting.** Both forms of the complex theory have two real fields. For $\mu^2 < 0$ they have the equal masses $\sqrt{-\mu^2}$ that the symmetry requires. For $\mu^2 > 0$ the masses are $\sqrt{2\lambda}\,v$ and $0$.
- **Approach to the symmetric phase.** As $\mu \to 0$, $v$ and $m_h$ both go to zero continuously.

## Common mistakes and limits

- **Saying that the symmetry is destroyed.** The Lagrangian is symmetric and the Noether current is conserved. What fails is the invariance of the vacuum.
- **Confusing it with explicit breaking,** in which a term of the Lagrangian violates the symmetry. Then the vacua no longer have equal energy.
- **Treating $\phi = 0$ as the vacuum with particles of imaginary mass.** The value $V'' < 0$ says that this point is unstable. Particles are the oscillations around a minimum.
- **Looking for two wells in the exact $V_\text{eff}$.** The exact potential is convex, as the page on the [effective action](../functional-integral/effective-action.md) explains. In infinite volume it is flat between $-v$ and $+v$, because mixtures of the two vacua give all intermediate means at no cost. The sign of breaking is the flat bottom, or the jump of $\langle\phi\rangle$ at $J = 0$.
- **Believing that a potential with a hill is enough.** Fluctuations can restore the symmetry. High temperature often does so. In one space dimension, at zero temperature, fluctuations prevent the breaking of a continuous symmetry in relativistic theories.
- **Taking the ferromagnet as typical.** Its magnetization commutes with $H$ in the Heisenberg model, and the magnetized states are exact ground states even for a finite magnet. Most broken symmetries behave as described above.

## Connections

This page uses the symmetry of the [effective action](../functional-integral/effective-action.md) to find the possible vacua. Where two different vacua meet in space there is a wall, the kink of the page on [solitons](../non-perturbative-solutions/solitons.md), which uses the same double well. The massless particle found here is studied in the *Goldstone theorem*, and its fate in a gauge theory in the *Higgs mechanism*. In QCD the approximate *chiral symmetry* of the light quarks is spontaneously broken, and *Landau theory* describes the same phenomenon as a function of temperature.
