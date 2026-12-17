---
id: quantum-field-theory/canonical-quantization/free-scalar-field
title: Free scalar field
summary: Quantization of the Klein-Gordon field as an infinite set of harmonic oscillators, with particles as excitations.
prerequisites: []
tags: [quantum-field-theory, canonical-quantization, klein-gordon-field, harmonic-oscillator, particles]
aliases: [campo scalare libero]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: Canonical quantization
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Canonical_quantization
    license: CC-BY-SA-4.0
    note: "Scalar field example: equal-time commutators, modes as oscillators, normal ordering, vacuum."
  - title: Quantum field theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_field_theory
    license: CC-BY-SA-4.0
    note: "Principles: normal modes as harmonic oscillators, creation and annihilation operators, free versus interacting theory."
  - title: Klein–Gordon equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Klein%E2%80%93Gordon_equation
    license: CC-BY-SA-4.0
    note: "The equation with its SI factors, negative-frequency solutions, failure of the one-particle reading."
  - title: Pion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pion
    license: CC-BY-SA-4.0
    note: "Neutral pion: mass 134.9768 MeV/c^2, its own antiparticle."
  - title: Planck constant
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Planck_constant
    license: CC-BY-SA-4.0
    note: "Reduced Planck constant, 6.582119569e-16 eV s, used in the worked example."
  - title: Casimir effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Casimir_effect
    license: CC-BY-SA-4.0
    note: "The vacuum energy of the quantized field depends on the position of conductors, which gives a force."
---

A free scalar field is the simplest quantum field: one real number $\phi$ at every point of space, obeying a linear wave equation, with nothing to interact with. Classically it is a continuum of coupled oscillators, like the string on the [Lagrangian density](../../mechanics/classical-field-theory/lagrangian-density.md) page. Its [normal modes](../../mechanics/oscillations/normal-modes.md) are plane waves, and each of them oscillates on its own as a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md). Quantizing the field means quantizing every one of these oscillators. A quantum oscillator can only hold energies on a ladder of equal steps, and one step of the mode with wave vector $\vec p$ adds energy and momentum in exactly the proportion that a relativistic particle of mass $m$ has. That is the picture to keep in mind: **the field is the basic object, and particles are the quanta of its modes**. It explains why all particles of one kind are identical, and why their number is something a state has rather than something fixed once and for all.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used throughout, so mass, energy, momentum and frequency share one unit. Operators are written without hats, and $[A, B] = AB - BA$ is the commutator.

## The classical field and its modes

The real Klein–Gordon field $\phi(t, \vec x)$ with mass parameter $m \ge 0$ has the Lagrangian density

$$
\mathcal{L} = \tfrac12\,\partial_\mu\phi\,\partial^\mu\phi - \tfrac12 m^2\phi^2 = \tfrac12(\partial_t\phi)^2 - \tfrac12|\nabla\phi|^2 - \tfrac12 m^2\phi^2 ,
$$

whose field equation is the Klein–Gordon equation $\partial_t^2\phi - \nabla^2\phi + m^2\phi = 0$. The momentum density conjugate to $\phi$ is $\pi = \partial\mathcal{L}/\partial(\partial_t\phi) = \partial_t\phi$, and the energy is

$$
H = \int\dd^3x\left[\tfrac12\pi^2 + \tfrac12|\nabla\phi|^2 + \tfrac12 m^2\phi^2\right] \ge 0 .
$$

The gradient term couples the field at each point to its neighbors. A [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) in space, $\phi(t, \vec x) = \int\frac{\dd^3p}{(2\pi)^3}\,\tilde\phi(t, \vec p)\,e^{i\vec p\cdot\vec x}$, removes the coupling: since $\nabla^2 e^{i\vec p\cdot\vec x} = -|\vec p|^2 e^{i\vec p\cdot\vec x}$, the field equation becomes, for each $\vec p$ separately,

$$
\partial_t^2\tilde\phi(t, \vec p) + \omega_{\vec p}^2\,\tilde\phi(t, \vec p) = 0, \qquad \omega_{\vec p} = \sqrt{|\vec p|^2 + m^2} .
$$

This is the equation of a harmonic oscillator of frequency $\omega_{\vec p}$. The free field is a set of independent oscillators, one for each wave vector. "Free" means exactly that $\mathcal{L}$ is quadratic in $\phi$: the equation is then linear and the modes never exchange energy.

![Left: the frequency $\omega_{\vec p} = \sqrt{|\vec p|^2 + m^2}$ of the mode with momentum $p$ along one direction, in units of $m$; the dashed lines are the massless case $\omega = |\vec p|$. Right: each mode is a quantum harmonic oscillator with energies $n\,\omega_{\vec p}$ above the vacuum, drawn for the three marked modes; $n$ is the number of particles with that momentum.](../../../figures/quantum-field-theory/canonical-quantization/free-scalar-field-modes.svg)

## Canonical quantization

In quantum mechanics a coordinate $q$ and its momentum $p$ become operators with $[q, p] = i$, the commutator taking the place of the classical [Poisson bracket](../../mechanics/hamiltonian-mechanics/poisson-brackets.md). The field has one coordinate $\phi(\vec x)$ and one momentum $\pi(\vec x)$ for every point, so the same rule, imposed at one common time $t$, reads

$$
[\phi(t, \vec x), \pi(t, \vec y)] = i\,\delta^3(\vec x - \vec y), \qquad [\phi(t, \vec x), \phi(t, \vec y)] = [\pi(t, \vec x), \pi(t, \vec y)] = 0 ,
$$

with a [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md) where a discrete set of coordinates would have a Kronecker delta. These are the **equal-time canonical commutation relations**. They are solved, at $t = 0$, by the mode expansion

$$
\begin{aligned}
\phi(\vec x) &= \int\frac{\dd^3p}{(2\pi)^3}\frac{1}{\sqrt{2\omega_{\vec p}}}\left(a_{\vec p}\,e^{i\vec p\cdot\vec x} + a_{\vec p}^\dagger\,e^{-i\vec p\cdot\vec x}\right), \\
\pi(\vec x) &= -i\int\frac{\dd^3p}{(2\pi)^3}\sqrt{\frac{\omega_{\vec p}}{2}}\left(a_{\vec p}\,e^{i\vec p\cdot\vec x} - a_{\vec p}^\dagger\,e^{-i\vec p\cdot\vec x}\right),
\end{aligned}
$$

in which the operators $a_{\vec p}$ and their adjoints $a_{\vec p}^\dagger$ obey

$$
[a_{\vec p}, a_{\vec q}^\dagger] = (2\pi)^3\delta^3(\vec p - \vec q), \qquad [a_{\vec p}, a_{\vec q}] = [a_{\vec p}^\dagger, a_{\vec q}^\dagger] = 0 .
$$

The state of lowest energy, the **vacuum** $|0\rangle$, is defined by $a_{\vec p}|0\rangle = 0$ for every $\vec p$. The result derived below is that $a_{\vec p}^\dagger$ **creates** and $a_{\vec p}$ **annihilates** a particle of momentum $\vec p$ and energy $\omega_{\vec p}$.

## From oscillators to particles

**One oscillator.** For $H = \tfrac12 p^2 + \tfrac12\omega^2q^2$ with $[q, p] = i$ (here $p$ is the momentum of the oscillator, not a wave vector), define $a = \sqrt{\omega/2}\,q + ip/\sqrt{2\omega}$. Then $[a, a^\dagger] = -i[q, p] = 1$, and multiplying out gives $a^\dagger a = H/\omega - \tfrac12$, that is $H = \omega\left(a^\dagger a + \tfrac12\right)$. Because $[H, a^\dagger] = \omega a^\dagger$, applying $a^\dagger$ to a state of energy $E$ gives a state of energy $E + \omega$, and $a$ lowers the energy by $\omega$. Since $H \ge 0$ the lowering must stop, at a state with $a|0\rangle = 0$, and the energies are $\left(n + \tfrac12\right)\omega$ with $n = 0, 1, 2, \dots$

**The field commutator.** Inserting the expansions, only the terms with one $a$ and one $a^\dagger$ survive, and the factors $1/\sqrt{2\omega_{\vec p}}$ and $\sqrt{\omega_{\vec p}/2}$, the same as for one oscillator, multiply to $\tfrac12$:

$$
[\phi(\vec x), \pi(\vec y)] = \frac{i}{2}\int\frac{\dd^3p}{(2\pi)^3}\left(e^{i\vec p\cdot(\vec x - \vec y)} + e^{-i\vec p\cdot(\vec x - \vec y)}\right) = i\,\delta^3(\vec x - \vec y),
$$

using $\int\frac{\dd^3p}{(2\pi)^3}e^{i\vec p\cdot\vec r} = \delta^3(\vec r)$.

**The Hamiltonian.** Substituting the expansions into $H$, each integral over $\vec x$ gives $(2\pi)^3\delta^3(\vec p \pm \vec q)$. Inside the overall factor $\tfrac12$, the terms $a_{\vec p}a_{-\vec p}$ and $a_{\vec p}^\dagger a_{-\vec p}^\dagger$ get the coefficient $(|\vec p|^2 + m^2)/(2\omega_{\vec p}) - \omega_{\vec p}/2$ from the gradient and mass terms and from $\pi^2$, which vanishes because $\omega_{\vec p}^2 = |\vec p|^2 + m^2$. The mixed terms get the same two pieces with a plus sign, which is $\omega_{\vec p}$, so

$$
H = \int\frac{\dd^3p}{(2\pi)^3}\,\frac{\omega_{\vec p}}{2}\left(a_{\vec p}a_{\vec p}^\dagger + a_{\vec p}^\dagger a_{\vec p}\right) = \int\frac{\dd^3p}{(2\pi)^3}\,\omega_{\vec p}\left(a_{\vec p}^\dagger a_{\vec p} + \tfrac12[a_{\vec p}, a_{\vec p}^\dagger]\right).
$$

The last term adds up the zero-point energies $\tfrac12\omega_{\vec p}$ of all the oscillators. It is infinite twice over: $(2\pi)^3\delta^3(0)$ is the volume of space, and the integral over $\vec p$ diverges. It is a constant, so it drops out of every energy difference, and the zero of energy is moved to remove it. This is **normal ordering**: every $a^\dagger$ is written to the left of every $a$. With the momentum $-\int\dd^3x\,\pi\nabla\phi$ of the field (see [energy-momentum tensor](../../mechanics/classical-field-theory/energy-momentum-tensor.md)) treated in the same way,

$$
H = \int\frac{\dd^3p}{(2\pi)^3}\,\omega_{\vec p}\,a_{\vec p}^\dagger a_{\vec p}, \qquad \vec P = \int\frac{\dd^3p}{(2\pi)^3}\,\vec p\,a_{\vec p}^\dagger a_{\vec p} .
$$

**Particles.** The commutators give $[H, a_{\vec p}^\dagger] = \omega_{\vec p}\,a_{\vec p}^\dagger$ and $[\vec P, a_{\vec p}^\dagger] = \vec p\,a_{\vec p}^\dagger$, while the vacuum has zero energy and momentum. So $a_{\vec p}^\dagger|0\rangle$ has momentum $\vec p$ and energy $\omega_{\vec p} = \sqrt{|\vec p|^2 + m^2}$, the relation between energy and momentum of a relativistic particle of mass $m$: it is a state of one particle, and the parameter $m$ of the Lagrangian is the particle's mass. A state $a_{\vec p_1}^\dagger\cdots a_{\vec p_n}^\dagger|0\rangle$ has energy $\omega_{\vec p_1} + \dots + \omega_{\vec p_n}$: $n$ particles that ignore each other. The creation operators commute, so exchanging two momenta gives the same state, and the particles are identical bosons. They have no spin, because the field has a single component, which rotations leave unchanged.

**Time dependence.** In the Heisenberg picture $\dot a_{\vec p} = i[H, a_{\vec p}] = -i\omega_{\vec p}a_{\vec p}$, so $a_{\vec p}(t) = a_{\vec p}e^{-i\omega_{\vec p}t}$ and

$$
\phi(t, \vec x) = \int\frac{\dd^3p}{(2\pi)^3}\frac{1}{\sqrt{2\omega_{\vec p}}}\left(a_{\vec p}\,e^{-i(\omega_{\vec p}t - \vec p\cdot\vec x)} + a_{\vec p}^\dagger\,e^{i(\omega_{\vec p}t - \vec p\cdot\vec x)}\right),
$$

which obeys the Klein–Gordon equation as an equation between operators.

## Worked example and checks

A real scalar field describes a neutral particle of spin 0 that is its own antiparticle. The neutral pion is one, with $mc^2 = 135.0\unit{MeV}$, as long as its internal structure and its decay are ignored. With $\hbar$ and $c$ restored, a quantum of the mode with wave vector $\vec k$ has momentum $\vec p = \hbar\vec k$ and energy $E = \hbar\omega = \sqrt{(pc)^2 + (mc^2)^2}$.

Take the mode with $pc = 100.0\unit{MeV}$. One quantum has $E = \sqrt{100.0^2 + 135.0^2}\unit{MeV} = 168.0\unit{MeV}$. The mode oscillates at $\omega = E/\hbar = 168.0\unit{MeV}/(6.582\times10^{-22}\unit{MeV\,s}) = 2.55\times10^{23}\unit{rad/s}$ and has wavelength $2\pi\hbar c/(pc) = 2\pi\times197.3\unit{MeV\,fm}/100.0\unit{MeV} = 12.4\unit{fm}$. The pion travels at the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md) $\dd\omega/\dd k = pc^2/E = 0.595\,c$. A state with two quanta in this mode and one in the mode $\vec p = 0$ holds three pions; it lies $2\times168.0\unit{MeV} + 135.0\unit{MeV} = 471.0\unit{MeV}$ above the vacuum and has total momentum $200.0\unit{MeV}/c$.

**Dimensional check.** In natural units every quantity has the dimension of a power of mass. The action is dimensionless and $\dd^4x$ has dimension $[M]^{-4}$, so $\mathcal{L}$ has dimension $[M]^4$ and $\phi$ has $[M]$. The commutator of $a$ and $a^\dagger$ is a delta function of momentum, of dimension $[M]^{-3}$, so $a_{\vec p}$ has $[M]^{-3/2}$. The expansion of $\phi$ then has $[M]^3[M]^{-1/2}[M]^{-3/2} = [M]$ and $H$ has $[M]^3[M][M]^{-3} = [M]$, an energy, as they must.

**Limiting cases.** For $m \to 0$, $\omega_{\vec p} = |\vec p|$ and the quanta move at the speed of light, as photons do. For $|\vec p| \ll m$, $\omega_{\vec p} \approx m + |\vec p|^2/2m$: the rest energy plus the Newtonian kinetic energy. In a cubic box of side $L$ with periodic boundary conditions only $\vec p = 2\pi\vec n/L$ occur, with $\vec n$ a vector of integers, the integrals $\int\dd^3p/(2\pi)^3$ become sums $L^{-3}\sum_{\vec n}$, and with $b_{\vec n} = a_{\vec p}/L^{3/2}$ one finds $[b_{\vec n}, b_{\vec n'}^\dagger] = \delta_{\vec n\vec n'}$ and $H = \sum_{\vec n}\omega_{\vec n}\left(b_{\vec n}^\dagger b_{\vec n} + \tfrac12\right)$: a plain sum of the single oscillators above.

## Common mistakes, limits and connections

- **The field operator is not a wavefunction.** $\phi(t, \vec x)$ is an observable attached to each point, like the displacement of a string, and the Klein–Gordon equation is its equation of motion. Read as a wave equation for one particle, the same equation has solutions $e^{+i\omega t}$ of negative energy, and its conserved density is not positive, so it cannot be a probability density. Here those solutions multiply $a^\dagger$ and create particles of positive energy.
- **$\vec x$ is a label, not the position of a particle.** The state $\phi(\vec x)|0\rangle$ holds one particle near $\vec x$, but it is a superposition of all momenta, and such states at two points overlap over a distance of about $1/m$, the Compton wavelength ($\hbar/mc = 1.46\unit{fm}$ for the pion).
- **Plane-wave states are not normalizable**, since $\langle 0|a_{\vec p}a_{\vec p}^\dagger|0\rangle = (2\pi)^3\delta^3(0)$. A physical particle is a wave packet $\int\frac{\dd^3p}{(2\pi)^3}f(\vec p)\,a_{\vec p}^\dagger|0\rangle$.
- **The zero-point energy is set aside, not shown to vanish.** That is allowed while only energy differences matter. It is not allowed when the modes themselves change: moving a boundary changes the zero-point energy by a finite amount, which is one way to derive the Casimir force between conducting plates for the electromagnetic field. Nor is it allowed once gravity, which responds to all energy, is included.
- **Normalizations differ between books.** Some use $[a_{\vec p}, a_{\vec q}^\dagger] = \delta^3(\vec p - \vec q)$ or put $2\omega_{\vec p}$ in the integration measure, and the factors in the expansion change to match. Check the convention before combining formulas.

The model has no interactions: the number of particles $\int\frac{\dd^3p}{(2\pi)^3}a_{\vec p}^\dagger a_{\vec p}$ commutes with $H$, so particles never scatter, appear or disappear. Terms beyond the quadratic ones, such as $\lambda\phi^4$, couple the modes and change this. A real field also carries no charge; charged particles need a complex field, whose phase symmetry gives a conserved current by [Noether's theorem for fields](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md).

Later pages start from here. The page on Fock space organizes the states $a_{\vec p_1}^\dagger\cdots a_{\vec p_n}^\dagger|0\rangle$ into the Hilbert space of the theory. The page on causality and microcausality uses the time-dependent expansion to show that fields at spacelike separation commute. The page on solitons keeps the classical field but replaces $\tfrac12m^2\phi^2$ by a potential with several minima, whose nonlinear field equation can hold localized lumps of energy. The Dirac and electromagnetic fields are quantized by the same steps.
