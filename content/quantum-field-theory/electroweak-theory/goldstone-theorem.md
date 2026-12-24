---
id: quantum-field-theory/electroweak-theory/goldstone-theorem
title: Goldstone theorem
summary: Each spontaneously broken continuous global symmetry produces a massless boson.
prerequisites: [quantum-field-theory/electroweak-theory/spontaneous-symmetry-breaking]
tags: [quantum-field-theory, electroweak-theory, goldstone-boson, spontaneous-symmetry-breaking, conserved-current]
aliases: [teorema di Goldstone, bosoni di Goldstone]
references:
  - title: Spontaneous Symmetry Breaking and the Higgs Mechanism
    author: G. Burdman
    url: https://arxiv.org/abs/2512.04741
    license: CC-BY-4.0
    note: "Section 3.3: proof with the mass matrix and counting by broken generators; reference list for the papers of 1961 and 1962."
  - title: An Introduction to Spontaneous Symmetry Breaking
    author: A. J. Beekman, L. Rademaker, J. van Wezel
    url: https://arxiv.org/abs/1909.01820
    license: CC-BY-4.0
    note: "Chapter 3 and section 4.2: assumptions of the theorem, proof with the charge commutator, counting without Lorentz invariance, low dimensions, pseudo-Goldstone modes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When a continuous symmetry is spontaneously broken, the possible vacua form a continuous family. Going from one vacuum to a neighbouring one costs no energy if the field is rotated by the same angle everywhere. Now rotate it by an angle that changes slowly from place to place. Over any small region the field is still in a vacuum, so the cost comes only from the gradient, and it goes to zero as the wavelength grows. An excitation whose energy vanishes at infinite wavelength is, in a relativistic theory, a particle without mass. This is the **Goldstone theorem**, and the particle is a **Goldstone boson**, also called a Nambu–Goldstone boson. Yoichiro Nambu and Giovanni Jona-Lasinio met a massless pion in a model inspired by superconductivity, Jeffrey Goldstone studied the effect in several field theories in 1961, and general proofs followed in 1962 in a paper by Goldstone, Abdus Salam and Steven Weinberg.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used. The notation is that of the page on [spontaneous symmetry breaking](spontaneous-symmetry-breaking.md).

## Statement

Consider a Lorentz-invariant quantum field theory in more than one space dimension, with a continuous global symmetry group $G$. *Global* means that the transformation is the same at all points. By [Noether's theorem](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md) each generator of $G$ has a conserved current $j_a^\mu$ and a charge $Q_a = \int\dd^3x\,j_a^0$, with $a = 1, \dots, \dim G$. The transformations that leave the vacuum unchanged form a subgroup $H$. A generator is **broken** if it does not belong to $H$, that is if some field $\phi$ has

$$
\langle\Omega|[Q_a, \phi]|\Omega\rangle \neq 0 .
$$

Then the theory contains one massless particle for each independent broken generator, in total

$$
n_\text{G} = \dim G - \dim H .
$$

If the fields that acquire a mean value are scalars, these particles have spin zero.

## Proof with the effective potential

Let $\varphi_1, \dots, \varphi_N$ be the mean values of $N$ real scalar fields. An infinitesimal transformation changes them by $\delta\varphi_i = \epsilon\sum_j(t_a)_{ij}\varphi_j$, where $\epsilon$ is a small number and $t_a$ a real antisymmetric matrix, one for each generator. The effective potential $V_\text{eff}$ has the symmetry of the theory, so it does not change:

$$
\sum_{i,j}\frac{\partial V_\text{eff}}{\partial\varphi_i}\,(t_a)_{ij}\,\varphi_j = 0 \quad\text{for all }\varphi .
$$

Differentiate with respect to $\varphi_k$ and set $\varphi = \varphi_0$, the vacuum. The term in which the derivative acts on $\varphi_j$ contains $\partial V_\text{eff}/\partial\varphi_i$, which is zero at a minimum. What is left is

$$
\sum_iM^2_{ki}\,(t_a\varphi_0)_i = 0, \qquad M^2_{ki} = \left.\frac{\partial^2V_\text{eff}}{\partial\varphi_k\,\partial\varphi_i}\right|_{\varphi_0} .
$$

If the generator is unbroken, $t_a\varphi_0 = 0$ and the equation says nothing. If it is broken, $t_a\varphi_0$ is a nonzero vector, and it is an eigenvector of $M^2$ with eigenvalue zero.

**From the potential to the particle.** On the [effective action](../functional-integral/effective-action.md) page, the second derivative of $\Gamma$ was $i$ times the inverse of the exact propagator. For fields constant in spacetime, $p = 0$, it equals $-M^2$. A zero eigenvalue of $M^2$ therefore means that the inverse propagator vanishes at $p^2 = 0$, so the propagator has a pole there. That is a massless particle. The coupling has not been assumed small. The argument does assume that $V_\text{eff}$ is smooth at $\varphi_0$; in the exact potential, which is flat inside the circle of vacua, the derivatives are taken from outside.

**Counting.** The map that sends a generator $t$ to the vector $t\varphi_0$ is linear. Its domain has dimension $\dim G$, and the generators sent to zero are those of $H$. The vectors $t\varphi_0$ thus span a space of dimension $\dim G - \dim H$, and each independent vector gives one massless field.

## Proof with the current

The second proof does not refer to a potential, and it works also when $\phi$ is a composite field. Consider

$$
F^\mu(p) = \int\dd^4x\,e^{ip\cdot x}\,\langle\Omega|j^\mu(x)\phi(0)|\Omega\rangle ,
$$

with $\phi$ a Hermitian scalar field. A set of intermediate states inserted between $j^\mu$ and $\phi$ contributes at $p$ equal to its total momentum, so $F^\mu$ measures which states both operators can create from the vacuum. Take $\langle\Omega|j^\mu|\Omega\rangle = 0$, as Lorentz invariance requires.

1. The only vector available is $p^\mu$. Hence $F^\mu(p) = p^\mu\,\theta(p^0)\,\rho(p^2)$ with some function $\rho$.
2. The current is conserved, $\partial_\mu j^\mu = 0$, so $p_\mu F^\mu = 0$ and $p^2\rho(p^2) = 0$. Therefore $\rho$ is zero except at $p^2 = 0$, and $\rho = C\,\delta(p^2)$.
3. If $C = 0$, then $\langle j^0(x)\phi(0)\rangle$ vanishes identically, and so does its complex conjugate. The commutator $\langle[Q, \phi]\rangle$ is built from the two, so it would be zero. A broken symmetry requires $C \neq 0$.

So there are states with $p^2 = 0$ that both $j^\mu$ and $\phi$ connect to the vacuum. These are the states of the massless boson $\pi$. Its coupling to the current has the form $\langle\Omega|j^\mu(x)|\pi(p)\rangle = ip^\mu f\,e^{-ip\cdot x}$. The constant $f$, with the dimension of a mass, measures the strength of the breaking. Conservation of the current gives $f\,p^2 = 0$, which is the theorem in one line: $f \neq 0$ requires $m_\pi = 0$.

## Examples of counting

**$N$ real fields.** Take $V = -\frac12\mu^2\phi^2 + \frac\lambda4(\phi^2)^2$ with $\phi^2 = \sum_i\phi_i^2$, symmetric under rotations $O(N)$. The minima have $\phi^2 = v^2 = \mu^2/\lambda$. The second derivative is $(\lambda\phi^2 - \mu^2)\delta_{ki} + 2\lambda\phi_k\phi_i$, and at the minimum

$$
M^2_{ki} = 2\lambda\,\varphi_{0k}\,\varphi_{0i} .
$$

This matrix has the eigenvalue $2\lambda v^2$ along $\varphi_0$ and $0$ in the $N - 1$ perpendicular directions. The group of rotations in $N$ dimensions has $\frac12N(N-1)$ generators. Those that leave a vector fixed are the rotations in $N - 1$ dimensions, and the difference is $\frac12N(N-1) - \frac12(N-1)(N-2) = N - 1$, as found.

| symmetry | unbroken | broken generators | massless | massive |
|---|---|---|---|---|
| reflection of one field | none | 0 (not continuous) | 0 | 1 |
| $U(1)$, or rotations for $N = 2$ | none | $1 - 0 = 1$ | 1 | 1 |
| rotations, $N = 3$ | rotations, $N = 2$ | $3 - 1 = 2$ | 2 | 1 |
| rotations, $N = 4$ | rotations, $N = 3$ | $6 - 3 = 3$ | 3 | 1 |

## Worked example: Goldstone bosons barely interact at low energy

For the complex field of the previous page, the radial field $h$ has mass $m_h = \sqrt{2\lambda}\,v$, and the angular field $\pi$ appears in the Lagrangian only through its derivatives, as $\frac12(1 + h/v)^2\,\partial_\mu\pi\,\partial^\mu\pi$. Every interaction of $\pi$ then brings powers of its momentum. Compute the scattering $\pi\pi \to \pi\pi$ at tree level.

The term $\frac hv\,\partial_\mu\pi\,\partial^\mu\pi$ gives a vertex $-is/v$ for two incoming $\pi$ of total momentum $P$ with $P^2 = s$, since $2p_1\cdot p_2 = s$ for massless particles. Two such vertices joined by the propagator $i/(s - m_h^2)$, plus the two exchanged versions, give the amplitude

$$
\mathcal M = \frac{1}{v^2}\left(\frac{s^2}{m_h^2 - s} + \frac{t^2}{m_h^2 - t} + \frac{u^2}{m_h^2 - u}\right) \approx \frac{s^2 + t^2 + u^2}{m_h^2v^2} ,
$$

where $t$ and $u$ are the squares of the two possible momentum transfers, $s + t + u = 0$, and the last form holds for energies far below $m_h$. The amplitude falls as the fourth power of the energy.

**Numbers.** Let $v = 246\unit{GeV}$ and $m_h = 125\unit{GeV}$, a centre-of-mass energy $\sqrt s = 10\unit{GeV}$ and scattering at $90°$, so $t = u = -s/2$. Then $s^2 + t^2 + u^2 = 1.5\times10^4\unit{GeV^4}$, and the low-energy formula gives $\mathcal M = 1.59\times10^{-5}$. The same process can be computed with the real and imaginary parts of $\phi$ as fields. There the quartic term contributes $-6\lambda = -0.775$ and the exchange of $h$ contributes $+0.775$. The two cancel to about two parts in $10^5$. In those variables the cancellation looks like an accident, and the theorem explains it.

![Left: energy against momentum for the radial particle, dashed, which has a gap equal to its mass, for the Goldstone boson, solid, whose energy goes to zero, and for a pseudo-Goldstone boson of small mass, dotted. Right: amplitude for the scattering of two Goldstone bosons at 90 degrees, solid, falling as the fourth power of the energy, compared with the size of its quartic part alone, dashed](../../../figures/quantum-field-theory/electroweak-theory/goldstone-spectrum-and-amplitude.svg)

## Approximate symmetries: the pions

If the symmetry is also slightly broken in the Lagrangian, the boson gets a small mass and is called a **pseudo-Goldstone boson**. Add $-c\,\phi_1$ to the potential of the $N$ fields, with $c$ small and positive. The minimum lies along $\phi_1$ at a value $v'$ with $\lambda v'^3 - \mu^2v' = c$, and the mass in the perpendicular directions is given by

$$
m_\pi^2 = \lambda v'^2 - \mu^2 = \frac c{v'} .
$$

The squared mass is proportional to the explicit breaking. The pions are the standard case. QCD with two massless quarks has a chiral symmetry with 6 generators, of which 3 are broken, and there are three pions. The $u$ and $d$ quarks have small masses, so the pions are light but not massless: their average mass is $138.0\unit{MeV}$, against $938.9\unit{MeV}$ for the nucleons, and $(138.0/938.9)^2 = 0.022$.

## Checks

- **Dimensions.** $\mathcal M$ for two particles going to two is dimensionless, as is $s^2/(m_h^2v^2)$. In $c/v'$ the powers are $3 - 1 = 2$.
- **No breaking.** If $\varphi_0 = 0$, all $t_a\varphi_0$ vanish and no massless particle is predicted.
- **Symmetric limit.** For $c \to 0$, $m_\pi \to 0$ and the theorem is recovered.

## Common mistakes and limits

- **Applying it to discrete symmetries.** They have no generators and no current. The double well has no massless particle.
- **Applying it to gauge symmetries.** With a gauge field the assumptions fail together: quantization either gives up manifest Lorentz invariance or introduces unphysical states, and the massless boson can appear only among the latter. This is the opening for the *Higgs mechanism*.
- **Counting without Lorentz invariance.** In a Heisenberg ferromagnet two rotations are broken but there is one spin wave, with energy proportional to the square of the wave number. The theorem then guarantees at least one gapless mode, not one per generator.
- **Forgetting the dimension of space.** In one space dimension the mean square fluctuation of a massless field contains $\int\dd k/|k|$, which diverges at small $k$. The fluctuations destroy the mean value, and in a relativistic theory a continuous symmetry is not broken.
- **Taking every massless particle for a Goldstone boson.** The photon is massless for another reason, gauge invariance.

## Connections

The theorem builds on the symmetry of the [effective potential](../functional-integral/effective-action.md) and on the family of vacua of [spontaneous symmetry breaking](spontaneous-symmetry-breaking.md). In the *Higgs mechanism* the Goldstone fields become the longitudinal polarizations of massive gauge bosons. *Chiral symmetry* and *chiral Lagrangians* apply the theorem to pions, whose interactions are expanded in powers of momentum for the reason seen in the worked example.
