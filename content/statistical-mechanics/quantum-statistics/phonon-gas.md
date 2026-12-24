---
id: statistical-mechanics/quantum-statistics/phonon-gas
title: Phonon gas
summary: Quantised lattice vibrations treated as a gas of bosonic quasiparticles.
prerequisites:
- statistical-mechanics/quantum-statistics/bose-einstein-statistics
- statistical-mechanics/canonical-and-grand-canonical-ensembles/einstein-and-debye-solids
tags: [statistical-mechanics, phonons, bosons, quasiparticles, lattice-vibrations]
aliases: [gas di fononi, fononi]
references:
  - title: Phonon
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Phonon
    license: CC-BY-SA-4.0
    note: Checked the zero chemical potential, the number of acoustic and optical branches, the meaning of crystal momentum and the origin of the concept and name.
  - title: Debye model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Debye_model
    license: CC-BY-SA-4.0
    note: Checked the linear dispersion and its failure at high frequency, the average over polarizations and the Debye temperature 343 K of copper.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The atoms of a crystal push and pull on their neighbours so strongly that no atom moves on its own. A gas of nearly free atoms would be a hopeless starting point. Yet the thermal properties of the crystal are those of a dilute gas, whose particles are not the atoms but the quanta of their collective vibrations. These quanta are called phonons. Treating them as a gas gives the heat capacity again, and also what the oscillator picture hides: how heat travels, and why a crystal expands when warmed.

## The idea in words

Small vibrations of a crystal can be decomposed into [normal modes](../../mechanics/oscillations/normal-modes.md), waves in which all atoms move with one frequency. Each mode is an independent harmonic oscillator. Quantum mechanics gives the oscillator equally spaced levels, so its energy above the lowest level is a whole number of equal steps.

Equal steps invite a change of language. Instead of "this mode is in its third excited state" we say "there are three phonons in this mode". Raising the oscillator by one level creates a phonon, and lowering it destroys one. Any number can share a mode, and exchanging two phonons means nothing, because only the number is defined. These are the rules for identical bosons. A phonon is a **quasiparticle**: it carries energy and moves through the crystal like a particle, but it exists only as a motion of the atoms.

The closest relative is light in a box, where the quanta of the modes are photons. The differences are that sound has a maximum frequency, three polarizations instead of two, and a much lower speed.

## Precise statement

Label the modes by a wave vector $\vec k$ and a branch index $s$, with angular frequency $\omega_s(\vec k)$. A phonon in such a mode has energy $\varepsilon = \hbar\omega_s(\vec k)$, where $\hbar$ is the reduced Planck constant. A state of the crystal is fixed by the occupation numbers $n_{\vec ks} = 0,1,2,\dots$, with energy

$$
E = E_0+\sum_{\vec k,s}n_{\vec ks}\,\hbar\omega_s(\vec k)
$$

Here $E_0$ is the energy of the crystal in its ground state, including $\tfrac12\hbar\omega$ for each mode. In equilibrium at absolute temperature $T$, phonons follow the [Bose-Einstein distribution](bose-einstein-statistics.md) with zero chemical potential:

$$
\bar n(\omega) = \frac{1}{e^{\hbar\omega/k_\text{B}T}-1}
$$

with $k_\text{B}$ the Boltzmann constant. A crystal of $N$ atoms has $3N$ modes in all. Three of the branches are **acoustic**: they are sound waves, with $\omega\to0$ when $k = |\vec k|\to0$. If the primitive cell contains $r$ atoms, there are also $3r-3$ **optical** branches, in which the atoms of a cell vibrate against each other at a frequency that stays finite.

## Where the description comes from

**A chain of atoms.** Take identical atoms of mass $m$ at spacing $a$, joined by springs of stiffness $K$. If $u_j$ is the displacement of atom $j$, Newton's law is $m\ddot u_j = K(u_{j+1}-2u_j+u_{j-1})$. A wave $u_j = A\cos(kja-\omega t)$ satisfies $u_{j+1}+u_{j-1} = 2u_j\cos ka$, so $m\omega^2 = 2K(1-\cos ka) = 4K\sin^2(ka/2)$ and

$$
\omega(k) = 2\sqrt{\frac Km}\,\left|\sin\frac{ka}{2}\right|
$$

For long waves this is $\omega = vk$, with the speed of sound $v = a\sqrt{K/m}$. At short wavelength the curve bends and ends at a maximum frequency. Replacing $k$ by $k+2\pi/a$ changes no displacement, so only wave numbers between $-\pi/a$ and $\pi/a$ are distinct. In three dimensions the same holds for vectors $\vec G$ of the reciprocal lattice.

**From oscillators to bosons.** The total energy of a harmonic crystal is a sum over modes, each with levels $\hbar\omega(n+\tfrac12)$. The partition function, with $\beta = 1/k_\text{B}T$, is therefore

$$
Z = e^{-\beta E_0}\prod_{\vec k,s}\sum_{n=0}^{\infty}e^{-\beta n\hbar\omega_s(\vec k)} = e^{-\beta E_0}\prod_{\vec k,s}\frac{1}{1-e^{-\beta\hbar\omega_s(\vec k)}}
$$

Apart from the constant factor, this is exactly the grand partition function of non-interacting bosons with energies $\hbar\omega$ and chemical potential $\mu = 0$. The two descriptions cannot be told apart by any thermal measurement.

**Why $\mu = 0$.** The number of phonons is not conserved: collisions and contact with the walls create and destroy them. In equilibrium it takes the value that minimizes the free energy $F$, so $\mu = (\partial F/\partial N_\text{ph})_{T,V} = 0$, where $N_\text{ph}$ is the number of phonons.

## How many phonons, and with what energy

Use the [Debye model](../canonical-and-grand-canonical-ensembles/einstein-and-debye-solids.md): all branches are replaced by sound waves of average speed $v_\text{D}$, with $g(\omega) = 9N\omega^2/\omega_\text{D}^3$ modes per unit frequency up to $\omega_\text{D} = k_\text{B}\theta_\text{D}/\hbar$. Multiplying by $\bar n$ and putting $x = \hbar\omega/k_\text{B}T$,

$$
N_\text{ph} = 9N\left(\frac{T}{\theta_\text{D}}\right)^3\int_0^{\theta_\text{D}/T}\frac{x^2}{e^x-1}\,\dd x
$$

**Cold crystal, $T\ll\theta_\text{D}$.** The upper limit becomes infinite and the integral is $2\zeta(3) = 2.404$, where $\zeta(3) = \sum_j1/j^3$. So $N_\text{ph} = 21.6\,N(T/\theta_\text{D})^3$. The thermal energy has an extra factor $\hbar\omega = xk_\text{B}T$, which makes the integral $\pi^4/15$. The mean energy per phonon is the ratio, $2.70\,k_\text{B}T$, the same as for photons. The energy grows as $T^4$ because there are $T^3$ phonons with energy proportional to $T$, and its derivative is the $T^3$ law.

**Hot crystal, $T\gg\theta_\text{D}$.** Now $\bar n\approx k_\text{B}T/\hbar\omega$, and the integral tends to $\tfrac12(\theta_\text{D}/T)^2$. So $N_\text{ph}\approx\tfrac92N\,T/\theta_\text{D}$: the number grows only linearly. The energy per phonon settles at $\tfrac23k_\text{B}\theta_\text{D}$, and the total is the classical $3Nk_\text{B}T$.

![Left: frequency of a chain of atoms (solid) against wave number; long waves follow the straight line of ordinary sound (dashed), short ones are slower and end at a maximum frequency. Right: thermal phonon energy per unit frequency in the Debye spectrum, divided by 9NkT/ω of the cut-off, with k here the Boltzmann constant; at the Debye temperature it is close to the classical curve at low frequency, and in a colder crystal the high-frequency modes are nearly empty](../../../figures/statistical-mechanics/quantum-statistics/phonon-dispersion-and-energy.svg)

## Worked example: phonons in copper

Copper has $8.49\times10^{28}$ atoms per cubic metre, $\theta_\text{D} = 343\unit K$ and $v_\text{D}\approx2.6\times10^3\unit{m/s}$.

- **At $1\unit K$:** the phonon density is $21.6\times8.49\times10^{28}\times(1/343)^3 = 4.6\times10^{22}\unit{m^{-3}}$, one phonon for about two million atoms. The mean energy is $2.70\,k_\text{B}T = 0.23\unit{meV}$, and a wave of that energy has wavelength $2\pi\hbar v_\text{D}/\varepsilon = 46\unit{nm}$, some two hundred atomic spacings. An empty box at $1\unit K$ contains only $2.0\times10^7$ photons per cubic metre. The factor of about $2\times10^{15}$ comes from $\tfrac32(c/v_\text{D})^3$, where $c$ is the speed of light.
- **At $300\unit K$:** the integral, done numerically, gives $2.6$ phonons per atom with mean energy $18.6\unit{meV}$, or $0.72\,k_\text{B}T$. The thermal energy density is $u = 6.7\times10^8\unit{J/m^3}$.

## What the gas picture adds

**Heat conduction.** In an insulating crystal phonons carry the heat. For a gas of particles with heat capacity per volume $c_V$, speed $v$ and mean free path $\ell$, the kinetic estimate of the thermal conductivity is $\kappa = \tfrac13c_Vv\ell$. For silicon at $300\unit K$, with $\kappa\approx150\unit{W/(m\,K)}$, $c_V\approx1.64\times10^6\unit{J/(m^3\,K)}$ and $v\approx6400\unit{m/s}$, this gives $\ell\approx43\unit{nm}$. It is only an effective average, since long waves travel much further. In a very cold pure crystal, $\ell$ is limited by the size of the sample, and $\kappa$ follows $c_V\propto T^3$.

**Pressure and expansion.** Suppose that all frequencies fall when the volume $V$ grows, as $\omega\propto V^{-\gamma}$. The number $\gamma$ is the **Grüneisen parameter**. The thermal part of the free energy is $F_\text{th} = k_\text{B}T\sum\ln(1-e^{-\hbar\omega/k_\text{B}T})$, and with $\partial\omega/\partial V = -\gamma\omega/V$,

$$
p_\text{th} = -\frac{\partial F_\text{th}}{\partial V} = -\sum\bar n\,\hbar\frac{\partial\omega}{\partial V} = \gamma\,\frac{U_\text{th}}{V}
$$

where $U_\text{th} = \sum\bar n\hbar\omega$. For copper $\gamma\approx2$, so at $300\unit K$ the phonons push outwards with about $1.3\unit{GPa}$. The crystal expands until elastic forces balance this pressure. For photons $\omega\propto V^{-1/3}$, and the formula returns the radiation pressure $u/3$.

## Checks

**Dimensions.** $\kappa$ from $\mathrm{(J\,m^{-3}K^{-1})(m\,s^{-1})(m)}$ is $\mathrm{W\,m^{-1}K^{-1}}$. The pressure $\gamma U_\text{th}/V$ is an energy per volume.

**Harmonic limit.** If the springs are perfectly harmonic, as in the chain above, $K$ does not depend on the spacing, so $\gamma = 0$ and there is no thermal expansion. Expansion is a sign of anharmonic forces.

## Common mistakes and limits

- **Counting phonons as conserved.** Heating a crystal creates them. Because $\mu$ is fixed at zero, there is no Bose-Einstein condensation of phonons in equilibrium.
- **Reading $\hbar\vec k$ as an ordinary momentum.** It is a **crystal momentum**, defined only up to $\hbar\vec G$. In a collision the sum of the $\hbar\vec k$ may change by $\hbar\vec G$; such **Umklapp** events are what limits heat conduction in a pure warm crystal. A mode with $\vec k\ne0$ carries no net mechanical momentum of the atoms.
- **Forgetting that phonons are only approximately independent.** Anharmonic forces make them collide and give them a finite lifetime. The gas picture works when a phonon lives for many oscillation periods, and becomes poor close to melting.
- **Using the Debye spectrum for optical branches.** These have nearly constant frequency and are better described by an Einstein term.

## Connections

The concept was introduced by Igor Tamm in 1930, and the name was suggested by Yakov Frenkel. The page combines [Bose-Einstein statistics](bose-einstein-statistics.md) with the [Einstein and Debye models](../canonical-and-grand-canonical-ensembles/einstein-and-debye-solids.md), and follows the same path as *blackbody radiation*. It relies on the periodicity of [crystal lattices](../../condensed-matter-physics/crystal-structure/crystal-lattices.md). In condensed-matter physics phonons scatter electrons, which contributes to electrical resistance, and mediate the attraction responsible for conventional superconductivity. The *electron gas in metals* is the fermionic partner of the phonon gas in a solid.
