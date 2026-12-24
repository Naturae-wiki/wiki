---
id: atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation
title: Born-Oppenheimer approximation
summary: Separation of fast electronic and slow nuclear motion, giving potential energy surfaces for nuclei.
prerequisites: []
tags: [molecules, quantum-mechanics, potential-energy-surface, adiabatic]
aliases: [approssimazione di Born-Oppenheimer, approssimazione adiabatica]
references:
  - title: Born–Oppenheimer approximation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Born%E2%80%93Oppenheimer_approximation
    license: CC-BY-SA-4.0
    note: Checked the 1927 paper, the two-step procedure, the benzene coordinate count, the nonadiabatic couplings and the breakdown near crossings and conical intersections.
  - title: Morse potential
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Morse_potential
    license: CC-BY-SA-4.0
    note: Checked the form of the potential, its width parameter, and that the dissociation energy is the well depth minus the zero-point energy.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A molecule is a quantum system of electrons and nuclei all pulling on one another, and its Schrödinger equation cannot be solved exactly for anything bigger than the simplest cases. The Born–Oppenheimer approximation, proposed by Max Born and J. Robert Oppenheimer in 1927, makes the problem tractable by exploiting one fact: nuclei are thousands of times heavier than electrons. The electrons rearrange almost instantly whenever the nuclei move, so the nuclei feel only an average, smoothly varying potential produced by the electron cloud. That potential, computed point by point, is the **potential energy surface** on which chemistry, molecular vibrations and rotations all take place.

## The idea in words

Picture the nuclei as slow, heavy bodies and the electrons as a swarm of light, fast ones. Freeze the nuclei at some arrangement and solve for the electrons: you get a set of electronic states and their energies. Move the nuclei a little and solve again. Because the electrons are so quick, they follow the nuclei *adiabatically*: an electron that starts in the lowest electronic state stays in the lowest state of each new arrangement.

The electronic energy, plus the repulsion between the nuclei, then plays the role of a potential energy for the nuclei. For a diatomic molecule it is a single curve against the internuclear distance, as in the figure for hydrogen; for a polyatomic molecule it is a surface in many dimensions. Vibrations are oscillations in a well of that surface, rotations are the tumbling of the whole frame, and a chemical reaction is a path from one valley to another.

## Precise statement

Write the molecular Hamiltonian, with nuclear coordinates $\vec R$ and electronic coordinates $\vec r$, as

$$
H = T_N + T_e + V(\vec r, \vec R),\qquad T_N = -\sum_A \frac{\hbar^2}{2M_A}\nabla_A^2,\quad T_e = -\sum_i\frac{\hbar^2}{2m_e}\nabla_i^2
$$

where $V$ contains all the Coulomb interactions (electron–electron, electron–nucleus and nucleus–nucleus) and $M_A$ is the mass of nucleus $A$. The approximation has two steps.

**1. Clamped nuclei.** For each fixed $\vec R$, solve the electronic eigenvalue problem

$$
\big(T_e + V(\vec r, \vec R)\big)\,\phi_k(\vec r;\vec R) = U_k(\vec R)\,\phi_k(\vec r;\vec R)
$$

in which $\vec R$ enters only as a parameter. The eigenvalue $U_k(\vec R)$, measured in joules or electronvolts, is the potential energy surface of electronic state $k$.

**2. Nuclear motion.** Approximate the full wave function by a single product, $\Psi(\vec r,\vec R) \approx \phi_k(\vec r;\vec R)\,\chi(\vec R)$, and solve for the nuclei on that surface:

$$
\big(T_N + U_k(\vec R)\big)\,\chi(\vec R) = E\,\chi(\vec R)
$$

The total energy $E$ then splits into an electronic part (the minimum of $U_k$), a vibrational part and a rotational part.

## Where it comes from

**Separating the equation.** Insert the more general expansion $\Psi = \sum_k \phi_k(\vec r;\vec R)\,\chi_k(\vec R)$, which is exact because the $\phi_k$ at each $\vec R$ form a complete set, into $H\Psi = E\Psi$. Multiply on the left by $\phi_j^*$ and integrate over the electron coordinates. The electronic part gives $U_j\chi_j$ by construction. The nuclear kinetic energy acts on both factors of each product, and by the product rule

$$
\nabla_A^2(\phi_k\chi_k) = \phi_k\nabla_A^2\chi_k + 2\nabla_A\phi_k\cdot\nabla_A\chi_k + \chi_k\nabla_A^2\phi_k
$$

The first term gives $T_N\chi_j$. The other two produce **nonadiabatic couplings**, matrix elements such as $\langle\phi_j|\nabla_A\phi_k\rangle$ that mix electronic states. The Born–Oppenheimer approximation neglects them, leaving the single equation of step 2.

**Why the neglect is justified.** An electron confined to a region of size $a$ has kinetic energy $\sim\hbar^2/(m_e a^2)$, a few electronvolts for $a$ of about $0.1\unit{nm}$. The electronic wave function changes appreciably only when the nuclei move by a comparable distance $a$, so $\nabla_A\phi$ is of order $\phi/a$. The term with two derivatives of $\phi$ is therefore about $\hbar^2/(M a^2)$, smaller than the electronic energies by the factor $m_e/M$, which is below $1/1836$ even for hydrogen. The term with one derivative on each factor is larger, because the vibrational wave function $\chi$ is narrower than $a$, but it is still smaller than the vibrational spacing by about $(m_e/M)^{1/4}$, the expansion parameter of Born and Oppenheimer's original treatment. The same counting sets the hierarchy of molecular energies. The curvature of $U$ near its minimum is about (electronic energy)$/a^2$, so a vibration has $\hbar\omega \sim \sqrt{m_e/M}$ times the electronic scale, and a rotation, with moment of inertia $\sim Ma^2$, has energy $\sim\hbar^2/(Ma^2)$, a further factor $\sqrt{m_e/M}$ down:

$$
E_\text{el} : E_\text{vib} : E_\text{rot} \approx 1 : \sqrt{m_e/M} : m_e/M
$$

![Potential energy curve of H₂ in the Born–Oppenheimer approximation, modelled as a Morse curve with well depth 4.74 eV and minimum at 0.0741 nm, with the lowest vibrational levels of H₂ (solid) and D₂ (dashed) on the same curve](../../../figures/atomic-molecular-optical-physics/molecules/h2-potential-curve.svg)

## Worked example: the hydrogen molecule

The ground-state curve of $\mathrm{H_2}$ has its minimum at $r_e = 0.0741\unit{nm}$ and a well depth $D_e = 4.74\unit{eV}$; its vibrational wavenumber is $4401\unit{cm^{-1}}$. A convenient model for the curve is the Morse potential, $U(r) = D_e\big(1 - e^{-a(r - r_e)}\big)^2$.

**Fixing the width.** Near the minimum $U \approx \tfrac12 k(r - r_e)^2$ with $k = 2D_e a^2$. The nuclei vibrate as a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) with the [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md) $\mu = m_\mathrm{H}/2 = 0.504\unit u = 8.37\times10^{-28}\unit{kg}$. The wavenumber gives $\omega = 2\pi c\times440\,100\unit{m^{-1}} = 8.29\times10^{14}\unit{rad/s}$, so $k = \mu\omega^2 = 575\unit{N/m}$ and $a = \sqrt{k/2D_e} = 1.95\times10^{10}\unit{m^{-1}}$, about $19\unit{nm^{-1}}$.

**Zero-point energy and bond energy.** The vibrational quantum is $\hbar\omega = 0.546\unit{eV}$, so even in its ground state the molecule sits $\hbar\omega/2 = 0.27\unit{eV}$ above the bottom of the well. The energy needed to separate the atoms is $D_0 = D_e - \hbar\omega/2 = 4.47\unit{eV}$, close to the measured $4.48\unit{eV}$.

**Rotation.** The rotational constant is $B = \hbar^2/(2\mu r_e^2) = 7.5\times10^{-3}\unit{eV}$, or $60.9\unit{cm^{-1}}$.

**The hierarchy.** For $\mathrm{H_2}$, $\sqrt{m_e/\mu} = 0.033$ and $m_e/\mu = 1.1\times10^{-3}$. With electronic excitations of about $10\unit{eV}$, the estimate gives vibrations near $0.3\unit{eV}$ and rotations near $0.01\unit{eV}$, which matches the computed $0.55\unit{eV}$ and $0.0075\unit{eV}$ to within a factor of two.

## Checks

**Isotopes.** The electronic problem contains no nuclear masses, so $\mathrm{D_2}$ has *the same* curve $U(r)$ as $\mathrm{H_2}$. Only the reduced mass changes, doubling to $1.007\unit u$. Hence $\omega$ falls by $\sqrt2$: the prediction $4401/\sqrt{2} = 3112\unit{cm^{-1}}$ agrees with the measured value for $\mathrm{D_2}$, about $3116\unit{cm^{-1}}$, to $0.1$ per cent. The smaller zero-point energy, $0.193\unit{eV}$, makes $D_0(\mathrm{D_2}) = 4.55\unit{eV}$, larger than for $\mathrm{H_2}$: bonds to deuterium are slightly stronger, a purely nuclear-mass effect that the approximation explains.

**Dimensions.** $k = 2D_e a^2$ has units $\mathrm{J\,m^{-2}} = \mathrm{N/m}$, and $\sqrt{k/\mu}$ has units $\mathrm{s^{-1}}$, as an angular frequency should.

**Limit.** As $M \to \infty$ the nuclei stop moving, the couplings vanish and the clamped-nuclei problem becomes exact: the approximation is the leading term of an expansion in the small ratio $m_e/M$.

## Common mistakes

- **Thinking the nuclei are treated classically.** The nuclei remain fully quantum; they simply move on a potential surface instead of interacting with each electron directly. Their zero-point energy, as computed above, is a real quantum effect.
- **Forgetting the nuclear repulsion.** The potential surface is the electronic energy *plus* the Coulomb repulsion of the nuclei. Without it the curve has no inner wall.
- **Assuming it always works.** The neglected couplings scale as $1/(U_j - U_k)$, so the approximation fails where two surfaces come close or cross, at avoided crossings and conical intersections. There, molecules can jump between electronic states; such jumps govern photochemistry, including the first step of vision.
- **Confusing $D_e$ and $D_0$.** The well depth $D_e$ is a property of the surface; the measurable bond energy $D_0$ is smaller by the zero-point energy and differs between isotopes.
- **Expecting a curve for big molecules.** A molecule with $N$ nuclei has a surface in $3N - 6$ internal dimensions. Benzene, with 12 nuclei and 42 electrons, has a 30-dimensional surface, which is mapped only near its important points.

## Connections

The approximation uses the quantum mechanics of the [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) and the idea of [anharmonic oscillations](../../mechanics/oscillations/anharmonic-oscillations.md) for real wells, and the [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md) of a two-body system. The *hydrogen molecular ion* is the simplest case where step 1 can be solved exactly. *Vibrational spectra* and *rotational spectra* study the nuclear motion of step 2 in detail, with the energy hierarchy derived here explaining why the two kinds of spectra lie in the infrared and the microwave. The same separation of fast and slow degrees of freedom underlies the phonons of solids and the [adiabatic invariants](../../mechanics/hamiltonian-mechanics/adiabatic-invariants.md) of classical mechanics.
