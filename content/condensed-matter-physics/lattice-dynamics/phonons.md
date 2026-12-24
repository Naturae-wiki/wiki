---
id: condensed-matter-physics/lattice-dynamics/phonons
title: Phonons
summary: Quantized normal modes of lattice vibrations, behaving as bosonic quasiparticles carrying energy and crystal momentum.
prerequisites:
  - condensed-matter-physics/crystal-structure/bravais-lattices
tags: [condensed-matter, lattice-vibrations, quasiparticles, normal-modes, crystal-momentum]
aliases: [fononi, fonone]
references:
  - title: Phonon
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Phonon
    license: CC-BY-SA-4.0
    note: Checked the equivalence of wave numbers differing by 2π/a, the meaning of crystal momentum, the count of acoustic and optical branches, and the origin of concept and name.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The atoms of a crystal are never at rest. Each one is tied to its neighbours, so a push on one atom spreads through the whole solid as a wave. In quantum mechanics the energy of such a wave cannot take any value: it changes in equal steps. One step is called a **phonon**. Phonons are to sound what photons are to light. They store most of the heat in a solid, carry it in insulators, scatter electrons in metals, and exchange energy with the neutrons and X-rays used to study crystals.

## The idea in words

Following the motion of $10^{23}$ coupled atoms one by one is hopeless. The way out is to change variables. When the forces are proportional to the displacements, the motion splits into independent patterns, the [normal modes](../../mechanics/oscillations/normal-modes.md). In each pattern all atoms oscillate with the same frequency, and patterns do not disturb each other. In a crystal the patterns are waves, because every cell is like every other.

Each mode behaves as a single [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md). A quantum oscillator of angular frequency $\omega$ has energy levels $\hbar\omega(n+\tfrac12)$ with $n = 0,1,2,\dots$, where $\hbar$ is the reduced Planck constant. We then say that the mode contains $n$ phonons. A phonon is not an extra object sitting among the atoms. It is a unit of excitation of a motion shared by all of them. It is called a **quasiparticle** because it has an energy and a wave vector, can be created, absorbed and scattered, and in a packet travels at a definite speed.

## Precise statement

Consider a crystal of $N$ primitive cells with $r$ atoms in each. In the **harmonic approximation** the potential energy is expanded to second order in the displacements of the atoms from equilibrium. The energy operator of the vibrations is then

$$
\hat H = \sum_{\vec k,s}\hbar\omega_s(\vec k)\left(\hat a^\dagger_{\vec ks}\hat a_{\vec ks}+\tfrac12\right),
\qquad [\hat a_{\vec ks},\hat a^\dagger_{\vec k's'}] = \delta_{\vec k\vec k'}\delta_{ss'} .
$$

- $\vec k$ is the wave vector, in $\mathrm{m^{-1}}$. It takes $N$ distinct values.
- $s$ labels the **branch**. There are $3r$ branches, so $3rN$ modes in all, one for each coordinate of each atom.
- $\omega_s(\vec k)$ is the angular frequency, in $\mathrm{rad/s}$.
- $\hat a^\dagger_{\vec ks}$ **creates** a phonon in the mode and $\hat a_{\vec ks}$ **annihilates** one. The number of phonons $\hat a^\dagger\hat a$ has the eigenvalues $0,1,2,\dots$.

Any number of phonons can occupy a mode, and phonons in the same mode cannot be told apart, so phonons are **bosons**.

Three branches are **acoustic**: their frequency goes to zero at long wavelength, where they are ordinary sound. The other $3r-3$, present only if $r\ge2$, are **optical**: atoms in the same cell move against each other, and the frequency stays finite at $\vec k = 0$.

## Derivation for a chain

A single row of atoms shows every step. Take $N$ identical atoms of mass $m$ in a ring, with spacing $a$, joined by springs of stiffness $K$ (N/m). Let $\hat u_j$ be the displacement of atom $j$ along the ring and $\hat p_j$ its momentum, with $[\hat u_j,\hat p_l] = \mathrm i\hbar\delta_{jl}$:

$$
\hat H = \sum_{j=1}^N\left[\frac{\hat p_j^2}{2m}+\frac K2(\hat u_{j+1}-\hat u_j)^2\right].
$$

**Waves as variables.** Define

$$
\hat Q_k = \frac1{\sqrt N}\sum_j\hat u_j\,e^{-\mathrm ikja},\qquad
\hat P_k = \frac1{\sqrt N}\sum_j\hat p_j\,e^{\mathrm ikja}.
$$

The ring closes after $N$ atoms, so $e^{\mathrm ikNa} = 1$ and $k = 2\pi l/(Na)$ with $l$ an integer. Adding $2\pi/a$ to $k$ changes no factor $e^{\mathrm ikja}$, so there are only $N$ different values. We take them between $-\pi/a$ and $\pi/a$. For these, $\sum_je^{\mathrm i(k-k')ja} = N\delta_{kk'}$, because for $k\ne k'$ the terms are equally spaced around a circle and cancel. It follows that $[\hat Q_k,\hat P_{k'}] = \mathrm i\hbar\delta_{kk'}$ and $\hat u_j = N^{-1/2}\sum_k\hat Q_ke^{\mathrm ikja}$.

**The modes separate.** The stretch of a spring is $\hat u_{j+1}-\hat u_j = N^{-1/2}\sum_k\hat Q_k(e^{\mathrm ika}-1)e^{\mathrm ikja}$. Squaring and summing over $j$ leaves only pairs $k,-k$, with the factor $|e^{\mathrm ika}-1|^2 = 4\sin^2(ka/2)$. Hence

$$
\hat H = \sum_k\left[\frac{\hat P_k\hat P_{-k}}{2m}+\frac12m\omega_k^2\,\hat Q_k\hat Q_{-k}\right],
\qquad \omega_k = 2\sqrt{\frac Km}\left|\sin\frac{ka}2\right| .
$$

The springs no longer couple different waves, apart from the pairing of $k$ with $-k$, which the next step removes.

**The quanta.** For $k\ne0$ define

$$
\hat a_k = \sqrt{\frac{m\omega_k}{2\hbar}}\left(\hat Q_k+\frac{\mathrm i}{m\omega_k}\hat P_{-k}\right).
$$

The displacements are real, so $\hat Q_k^\dagger = \hat Q_{-k}$ and $\hat P_k^\dagger = \hat P_{-k}$. The commutator is

$$
[\hat a_k,\hat a_{k'}^\dagger] = \frac{m\omega_k}{2\hbar}\cdot\frac{1}{m\omega_k}\left(-\mathrm i[\hat Q_k,\hat P_{k'}]+\mathrm i[\hat P_{-k},\hat Q_{-k'}]\right) = \delta_{kk'} .
$$

Multiplying out,

$$
\hbar\omega_k\hat a_k^\dagger\hat a_k = \frac{\hat P_k\hat P_{-k}}{2m}+\frac12m\omega_k^2\hat Q_{-k}\hat Q_k+\frac{\mathrm i\omega_k}2\left(\hat Q_{-k}\hat P_{-k}-\hat P_k\hat Q_k\right).
$$

Summed over $k$ and $-k$, the last bracket becomes $\sum_k[\hat Q_k,\hat P_k]$, and each term contributes $\tfrac{\mathrm i\omega_k}2\,\mathrm i\hbar = -\tfrac12\hbar\omega_k$. So the modes with $k\ne0$ give $\sum_k\hbar\omega_k(\hat a_k^\dagger\hat a_k+\tfrac12)$, as stated. The commutator alone fixes the eigenvalues of $\hat a^\dagger_k\hat a_k$ as $0,1,2,\dots$, as for any oscillator.

The value $k = 0$ is special: $\omega = 0$ and there is no spring force, so only the kinetic energy $\hat P_0^2/2m$ remains and there is no ladder of levels. It is the motion of the ring as a whole, not a vibration.

![Left: displacements of 12 atoms in one mode, drawn upwards for clarity. Two waves whose wave numbers differ by 2π/a, solid and dashed, pass through the same atoms, so they are the same motion. Right: each allowed k has its own ladder of equally spaced energies, measured from its lowest level; the marks show one, two and three phonons. The open circle at k = 0 is the motion of the whole ring, which has no ladder](../../../figures/condensed-matter-physics/lattice-dynamics/phonon-modes-of-a-chain.svg)

## Crystal momentum

A phonon carries the **crystal momentum** $\hbar\vec k$. The name warns that it is not mechanical momentum. The total momentum of the atoms in the chain is $\sum_j\hat p_j = \sqrt N\,\hat P_0$, which involves only the $k = 0$ motion. A phonon with $k\ne0$ adds nothing to it.

Its importance comes from symmetry. A crystal looks the same after a shift by a lattice vector $\vec R$, and a state with occupation numbers $n_{\vec ks}$ is multiplied by the phase $e^{-\mathrm i\vec K_\text{tot}\cdot\vec R}$ under such a shift, with $\vec K_\text{tot} = \sum n_{\vec ks}\vec k$. This phase is conserved. It determines $\vec K_\text{tot}$ only up to the vectors $\vec G$ for which $e^{\mathrm i\vec G\cdot\vec R} = 1$ for all $\vec R$, the vectors of the *reciprocal lattice*. In the chain they are the multiples of $2\pi/a$.

This gives the rules of neutron scattering. A neutron that creates one phonon, going from momentum $\vec p$ to $\vec p'$ and energy $E$ to $E'$, satisfies

$$
E-E' = \hbar\omega_s(\vec k),\qquad \vec p-\vec p' = \hbar\vec k+\hbar\vec G .
$$

Measuring both changes gives one point of $\omega_s(\vec k)$.

## Worked example: copper

Copper is face-centred cubic with lattice constant $0.3615\unit{nm}$ and one atom per primitive cell, so it has three acoustic branches and no optical ones. Consider longitudinal waves along a cube edge. Planes of atoms, $a = 0.1808\unit{nm}$ apart, move as rigid sheets, and the crystal behaves like a chain. We keep only springs between neighbouring planes and fix $K$ from the speed of sound.

At long wavelength $\omega_k\approx a\sqrt{K/m}\,k$, so the speed of sound is $v = a\sqrt{K/m}$. For these waves $v\approx4.34\times10^3\unit{m/s}$. With $m = 1.055\times10^{-25}\unit{kg}$ this gives $K = mv^2/a^2 = 61\unit{N/m}$ for each atom of a plane. The highest frequency, at $k = \pi/a$, is

$$
\omega_\text{max} = \frac{2v}a = 4.80\times10^{13}\unit{rad/s},
$$

or $7.6\unit{THz}$. Such a phonon has energy $\hbar\omega_\text{max} = 31.6\unit{meV}$, much less than the electronvolts of electrons in atoms. It equals $k_\text{B}T$ at $367\unit K$, where $k_\text{B}$ is the Boltzmann constant. That is close to the characteristic temperature of $343\unit K$ obtained from copper's heat capacity.

In thermal equilibrium the mean number of phonons in a mode is $1/(e^{\hbar\omega/k_\text{B}T}-1)$, as explained on the page on the *phonon gas*. For this mode it is $0.42$ at $300\unit K$ and $0.009$ at $77\unit K$: cooling freezes out the fast vibrations first.

How much does one phonon move the atoms? Inverting the definition of $\hat a_k$ shows that it raises the mean square displacement of every atom by $\hbar/(m\omega N)$. For the mode above in a chain of $N = 10^8$ atoms, the root of this is $4.6\times10^{-16}\unit m$, smaller than an atomic nucleus. One phonon is a tiny motion of very many atoms.

## Checks

**Dimensions.** $\sqrt{K/m}$ has units $\sqrt{\mathrm{(kg\,s^{-2})/kg}} = \mathrm{s^{-1}}$, and $\hat a_k$ is dimensionless, since $m\omega\,u^2/\hbar$ is an action over an action.

**Long wavelengths.** For $|k|a\ll1$ the sine equals its argument and $\omega = v|k|$: all waves have the same speed, as for sound in a continuous medium.

**Counting.** A chain of $N$ atoms has $N$ coordinates and $N$ values of $k$. No motion is lost or counted twice.

## Common mistakes and limits

- **Imagining a phonon as one vibrating atom.** It belongs to a mode of the whole crystal. A localized pulse is a superposition of many modes.
- **Taking $\hbar\vec k$ as mechanical momentum**, or thinking that $k$ and $k+2\pi/a$ are different vibrations.
- **Assuming that the number of phonons is conserved.** Warming the crystal creates them.
- **Forgetting the zero-point motion.** Even with no phonons each mode keeps the energy $\tfrac12\hbar\omega$.
- **Pushing the harmonic approximation too far.** Terms of third and higher order in the displacements make phonons collide and decay. Without them a crystal would not expand when heated and would conduct heat without resistance.

## Connections

Igor Tamm introduced the concept in 1930, and Yakov Frenkel suggested the name. The page builds on the periodicity of [Bravais lattices](../crystal-structure/bravais-lattices.md) and on [coupled oscillators](../../mechanics/oscillations/coupled-oscillators.md). *Phonon dispersion relations* studies $\omega_s(\vec k)$ with several atoms per cell, *Lattice heat capacity* counts the thermal energy, and *Anharmonicity* treats the collisions. Phonons also provide the attraction between electrons in *BCS theory* and mix with light in *Polaritons*. The same step from modes to quanta gives the particles of the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md).
