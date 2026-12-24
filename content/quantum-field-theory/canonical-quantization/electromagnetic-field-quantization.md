---
id: quantum-field-theory/canonical-quantization/electromagnetic-field-quantization
title: Quantization of the electromagnetic field
summary: Quantization of the radiation field with gauge fixing, giving photons with two polarizations.
prerequisites: [quantum-field-theory/canonical-quantization/fock-space]
tags: [quantum-field-theory, canonical-quantization, photons, gauge-fixing, polarization, photon-propagator]
aliases: [quantizzazione del campo elettromagnetico, quantizzazione covariante del campo elettromagnetico]
references:
  - title: Gupta–Bleuler formalism
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gupta%E2%80%93Bleuler_formalism
    license: CC-BY-SA-4.0
    note: "The two 1950 papers, negative norm of time-like polarizations, physical space as a quotient by the zero-norm states."
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Sections 9 and 14: the quadratic form of the photon field has no inverse without gauge fixing; propagator with parameter xi."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The electromagnetic field is described by a potential $A_\mu$ with four components, but light has only two independent polarizations. Half of the description is redundant. The redundancy is **gauge freedom**: many different potentials give the same electric and magnetic fields. In the classical theory this is a convenience. In the quantum theory it is an obstacle, because the rules of canonical quantization assume that every component of the field is an independent variable with its own momentum. The picture to keep in mind is a map with too many coordinates. One can either remove the superfluous ones before quantizing, and lose the visible symmetry between space and time, or keep all four, and afterwards discard the states that they add. This page does both and shows that they agree.

The page [Quantization of the electromagnetic field](../../optics/quantum-optics/field-quantization.md) in quantum optics treats the modes of a cavity as harmonic oscillators, with SI units and field strengths. Here the subject is what a relativistic theory of interacting charges needs: the choice of gauge, the sums over polarizations and the photon propagator. [Natural units](../../particle-physics/overview/natural-units.md) $\hbar = c = \varepsilon_0 = 1$ and the metric $g_{\mu\nu} = \operatorname{diag}(1,-1,-1,-1)$ are used.

## The obstacle

With $A^\mu = (A^0, \vec A)$ and $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$, the Lagrangian density is

$$
\mathcal L = -\tfrac14F_{\mu\nu}F^{\mu\nu} = \tfrac12\left(|\vec E|^2 - |\vec B|^2\right), \qquad \vec E = -\nabla A^0 - \partial_t\vec A, \quad \vec B = \nabla\times\vec A .
$$

It does not change under $A_\mu \to A_\mu + \partial_\mu\Lambda$ for any function $\Lambda(x)$. Two symptoms follow.

- No time derivative of $A^0$ appears in $\mathcal L$. The momentum conjugate to $A^0$ is identically zero, so a rule such as $[A^0, \pi^0] = i\delta^3$ is impossible.
- In momentum space $\mathcal L$ contains the matrix $-k^2g^{\mu\nu} + k^\mu k^\nu$. Multiplied by $k_\nu$ it gives zero, so it has no inverse. The propagator of a field is $i$ times this inverse, and here it does not exist.

Both are cured by **fixing the gauge**.

## Coulomb gauge: two polarizations

Choose $\Lambda$ so that $\nabla\cdot\vec A = 0$. Gauss's law becomes $\nabla^2A^0 = -\rho$, with $\rho$ the charge density. It has no time derivative: $A^0$ is not a dynamical variable but is fixed at each instant by the charges, and without charges it vanishes. What remains is $\mathcal L = \tfrac12|\partial_t\vec A|^2 - \tfrac12|\nabla\times\vec A|^2$, whose equation of motion is $(\partial_t^2 - \nabla^2)\vec A = 0$. The solution is a sum of plane waves with $\omega = |\vec k|$, and the gauge condition requires each amplitude to be perpendicular to $\vec k$:

$$
\vec A(x) = \int\frac{\dd^3k}{(2\pi)^3}\frac{1}{\sqrt{2\omega}}\sum_{\lambda=1,2}\left(a_{\vec k}^\lambda\,\vec\epsilon^{\,\lambda}(\vec k)\,e^{-ik\cdot x} + a_{\vec k}^{\lambda\dagger}\,\vec\epsilon^{\,\lambda*}(\vec k)\,e^{ik\cdot x}\right), \qquad \vec k\cdot\vec\epsilon^{\,\lambda} = 0 .
$$

Impose $[a_{\vec k}^\lambda, a_{\vec q}^{\lambda'\dagger}] = (2\pi)^3\delta^3(\vec k - \vec q)\,\delta_{\lambda\lambda'}$. As for the [scalar field](free-scalar-field.md), $H = \int\frac{\dd^3k}{(2\pi)^3}\,\omega\sum_\lambda a^{\lambda\dagger}_{\vec k}a^\lambda_{\vec k}$ after normal ordering, and the quanta fill a bosonic [Fock space](fock-space.md). They are **photons**: massless, with two polarizations each.

**Polarization sum.** The vectors $\vec\epsilon^{\,1}$, $\vec\epsilon^{\,2}$ and $\hat k = \vec k/|\vec k|$ form an orthonormal basis, so completeness gives

$$
\sum_{\lambda=1,2}\epsilon_i^\lambda\epsilon_j^{\lambda*} = \delta_{ij} - \hat k_i\hat k_j .
$$

Insert the expansion in the equal-time commutator. This projector appears under the integral:

$$
[A_i(t, \vec x), \partial_tA_j(t, \vec y)] = i\int\frac{\dd^3k}{(2\pi)^3}\left(\delta_{ij} - \hat k_i\hat k_j\right)e^{i\vec k\cdot(\vec x - \vec y)} .
$$

It is not simply $i\delta_{ij}\delta^3(\vec x - \vec y)$. That would contradict $\nabla\cdot\vec A = 0$, while the divergence of the expression above vanishes because $k_i(\delta_{ij} - \hat k_i\hat k_j) = 0$.

## Covariant quantization

Coulomb gauge singles out a frame. To treat the four components alike, add to the Lagrangian the **gauge-fixing term** $-\frac{1}{2\xi}(\partial_\mu A^\mu)^2$, with an arbitrary number $\xi$. The added term gives $A^0$ a momentum. For $\xi = 1$, the **Feynman gauge**, integration by parts turns the sum into $\mathcal L = -\tfrac12\partial_\mu A_\nu\partial^\mu A^\nu$. This is four massless scalar fields, except that $A_0$ has the wrong overall sign. Hence $\pi^\mu = -\partial_tA^\mu$ and

$$
[A_\mu(t, \vec x), \partial_tA_\nu(t, \vec y)] = -i\,g_{\mu\nu}\,\delta^3(\vec x - \vec y), \qquad
[a_{\vec k}^\lambda, a_{\vec q}^{\lambda'\dagger}] = -g^{\lambda\lambda'}(2\pi)^3\delta^3(\vec k - \vec q), \quad \lambda = 0, 1, 2, 3 .
$$

The polarization vectors are now $\epsilon^0 = (1, \vec 0)$, the two transverse ones and the longitudinal $\epsilon^3 = (0, \hat k)$. For $\lambda = 0$ the commutator is negative, so the state $a^{0\dagger}_{\vec k}|0\rangle$ has negative norm and cannot be assigned a probability.

**The Gupta–Bleuler condition.** Suraj Gupta and Konrad Bleuler showed in 1950 how to remove these states. The operator equation $\partial_\mu A^\mu = 0$ would contradict the commutators. One requires only that its annihilation part $(\partial_\mu A^\mu)^{(+)}$ give zero on physical states. Since $k\cdot\epsilon^0 = \omega$ and $k\cdot\epsilon^3 = -\omega$, this means

$$
\left(a_{\vec k}^0 - a_{\vec k}^3\right)|\text{phys}\rangle = 0 \quad\text{for every }\vec k .
$$

Scalar and longitudinal quanta can then appear only in the combination $a^{3\dagger} - a^{0\dagger}$. The state $(a^{3\dagger}_{\vec k} - a^{0\dagger}_{\vec k})|0\rangle$ satisfies the condition, because $-[a^0, a^{0\dagger}] - [a^3, a^{3\dagger}]$ is zero, and its norm is $+1 - 1 = 0$ times the delta function. Its polarization vector is $\epsilon^3 + \epsilon^0 = k^\mu/\omega$, so adding it to a state is a gauge transformation. The Hamiltonian is $\int\frac{\dd^3k}{(2\pi)^3}\,\omega\,(\sum_{\lambda=1}^3a^{\lambda\dagger}a^\lambda - a^{0\dagger}a^0)$. On physical states $\langle a^{3\dagger}a^3\rangle = \langle a^{0\dagger}a^0\rangle$, so the energy comes from the two transverse polarizations. States that differ by a zero-norm state are identified, and what is left is the Fock space of the Coulomb gauge.

![Left: for a photon with wave vector (3, 0, 4) eV, the two transverse polarization vectors, solid and dashed, span the plane perpendicular to k. Right: the norm of a one-quantum state for each of the four modes of the covariant theory; the scalar mode has norm minus one, and on physical states its energy cancels that of the longitudinal mode](../../../figures/quantum-field-theory/canonical-quantization/photon-polarization-modes.svg)

## The photon propagator

The propagator is the vacuum expectation value of a time-ordered product, $\langle0|T A_\mu(x)A_\nu(y)|0\rangle = \int\frac{\dd^4k}{(2\pi)^4}D_{\mu\nu}(k)\,e^{-ik\cdot(x-y)}$. With gauge fixing, the matrix in the quadratic Lagrangian is invertible, and $D_{\nu\rho}$ solves

$$
\left[-k^2g^{\mu\nu} + \Big(1 - \frac1\xi\Big)k^\mu k^\nu\right]D_{\nu\rho} = i\,\delta^\mu_\rho .
$$

By covariance $D_{\nu\rho} = -\frac{i}{k^2}(g_{\nu\rho} + b\,k_\nu k_\rho/k^2)$ with a number $b$. Inserting it, the terms with $k^\mu k_\rho$ cancel if $b - (1 - \frac1\xi)(1 + b) = 0$, so $b = \xi - 1$:

$$
D_{\mu\nu}(k) = \frac{-i}{k^2 + i\epsilon}\left[g_{\mu\nu} - (1 - \xi)\frac{k_\mu k_\nu}{k^2}\right].
$$

Here $\epsilon \to 0^+$ selects time ordering. In Feynman gauge $D_{\mu\nu} = -ig_{\mu\nu}/(k^2 + i\epsilon)$. The space components have the sign of a scalar propagator, $+i/k^2$, and the time component the opposite one, as the commutators require. The choice $\xi = 0$ is called Landau gauge.

**The gauges agree.** The potential couples to a conserved current, $\partial_\mu j^\mu = 0$, which means $k_\mu j^\mu(k) = 0$. The term with $\xi$ therefore drops out between two currents $j$ and $j'$. In Coulomb gauge there are two pieces: the instantaneous $A^0$, contributing $i/|\vec k|^2$, and transverse photons. Using $\vec k\cdot\vec j = k^0j^0$,

$$
\frac{i\,j^0j'^0}{|\vec k|^2} + \frac{i}{k^2}\left(\vec j\cdot\vec j\,' - \frac{(k^0)^2j^0j'^0}{|\vec k|^2}\right) = \frac{i}{k^2}\left(\vec j\cdot\vec j\,' - j^0j'^0\right) = \frac{-i}{k^2}\,j^\mu j'_\mu ,
$$

because $\frac{1}{|\vec k|^2}\big(1 - \frac{(k^0)^2}{k^2}\big) = -\frac{1}{k^2}$. This is the Feynman-gauge result. The instantaneous interaction of the Coulomb gauge is only one part of a causal whole.

## Worked example: a polarization sum

A photon has $\vec k = (3, 0, 4)\unit{eV}$, so $\omega = 5\unit{eV}$ and its wavelength is $1239.8\unit{eV\,nm}/5\unit{eV} = 248\unit{nm}$, in the ultraviolet. Two transverse vectors are $\vec\epsilon^{\,1} = (0.8, 0, -0.6)$ and $\vec\epsilon^{\,2} = (0, 1, 0)$. Their sum of products is

$$
\sum_\lambda\epsilon_i^\lambda\epsilon_j^\lambda = \begin{pmatrix}0.64&0&-0.48\\0&1&0\\-0.48&0&0.36\end{pmatrix} = \delta_{ij} - \hat k_i\hat k_j, \qquad \hat k = (0.6, 0, 0.8) .
$$

Suppose that the amplitude to emit this photon is $\epsilon^*_\mu M^\mu$, with $M^\mu = (1, 3, 2, -1)$ in some unit. It respects current conservation: $k_\mu M^\mu = 5 - 9 + 4 = 0$. The two transverse amplitudes have modulus $0.8\cdot3 + 0.6\cdot1 = 3$ and $2$, and the sum of their squares is $13$. The covariant shortcut gives the same number:

$$
\sum_{\lambda=1,2}|\epsilon^*_\mu M^\mu|^2 = -g_{\mu\nu}M^\mu M^{\nu*} = -1 + 9 + 4 + 1 = 13 .
$$

The replacement $\sum\epsilon_\mu\epsilon_\nu^* \to -g_{\mu\nu}$ is used in the cross-section calculations of the next pages. It holds because $k_\mu M^\mu = 0$ gives $M^0 = \hat k\cdot\vec M$, so the scalar and longitudinal terms cancel.

## Checks

- **Static charges.** For charges $q$ and $q'$ at rest, $k^0 = 0$ and the exchange amplitude $(-iq)(-iq')\,i/|\vec k|^2 = -iqq'/|\vec k|^2$ equals $-i\tilde V(\vec k)$, where $\tilde V$ is the Fourier transform of the potential energy. Transforming back, $V = qq'/(4\pi r)$: equal charges repel. For two protons at $1\unit{fm}$, $\alpha\hbar c/r = 1.44\unit{MeV}$, with $\alpha = e^2/4\pi \approx 1/137.04$.
- **Dimensions.** $\mathcal L$ has mass dimension 4, so $A_\mu$ has dimension 1. In the expansion, $\dd^3k$, $\omega^{-1/2}$ and $a$ contribute $3 - \tfrac12 - \tfrac32 = 1$.
- **Counting.** Four components, minus one for the gauge condition, minus one for the zero-norm state that the condition leaves, make two.

## Common mistakes and limits

- **Using $-g_{\mu\nu}$ when the current is not conserved.** Dropping one diagram of a set usually breaks $k_\mu M^\mu = 0$, and the shortcut then fails.
- **Using it with several gluons.** In non-abelian theories $-g_{\mu\nu}$ for two or more external gluons counts unphysical states, unless *ghosts* are included.
- **Taking a photon mass to zero and expecting three polarizations.** A massive vector particle has three. In the limit the longitudinal one decouples from conserved currents.
- **Treating $\xi$ as physical.** Propagators depend on it, but cross sections must not. This is a useful test of a calculation.

## Connections

The method extends the [free scalar field](free-scalar-field.md) and [Fock space](fock-space.md). Current conservation comes from [Noether's theorem](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md). Coupled to the *Dirac field*, the photon field gives the *tree-level QED processes*. The path integral repeats the gauge fixing in a form that also works for *Yang–Mills theory*, through *Faddeev–Popov ghosts*.
