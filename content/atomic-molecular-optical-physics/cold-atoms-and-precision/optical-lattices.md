---
id: atomic-molecular-optical-physics/cold-atoms-and-precision/optical-lattices
title: Optical lattices
summary: Periodic potentials for atoms made from interfering laser beams, used to simulate solid-state systems.
prerequisites: [atomic-molecular-optical-physics/cold-atoms-and-precision/laser-cooling]
tags: [optical-lattice, dipole-potential, bose-hubbard-model, mott-insulator, quantum-simulation]
aliases: [reticoli ottici]
references:
  - title: Optical lattice
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Optical_lattice
    license: CC-BY-SA-4.0
    note: Checked trapping at intensity maxima or minima, lattice geometries, tunnelling, the superfluid-Mott transition, heating by scattered photons and the 1968 proposal.
  - title: "Trapping, manipulating and probing ultracold atoms: a quantum technologies tutorial"
    author: L. Wolswijk, L. Cavicchioli, G. Vinelli et al.
    url: https://arxiv.org/abs/2510.20790
    license: CC-BY-4.0
    note: Checked the half-wavelength spacing, the roles of tunnelling and on-site interaction, the 2002 Mott transition experiment, microscopes and lattice clocks (Sec. 2.4).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two laser beams that meet head-on form a standing wave, a regular sequence of bright and dark layers half a wavelength apart. Cold atoms can be held in these layers like eggs in a carton. Such an **optical lattice** is an artificial crystal: the atoms play the part of the electrons, and light replaces the ions. The artificial crystal can be free of defects, its depth can be changed with the laser power, and the light can be switched off to look at the atoms. It is used to study models of solids that are hard to calculate.

## The idea in words

Laser cooling uses light close to resonance, which the atom absorbs and scatters. Light far from resonance acts differently. It is rarely absorbed, but its electric field makes the electron cloud oscillate, and the energy of the atom in the field changes slightly. If the light frequency is below the atomic one, the energy goes down and the atom is drawn to where the light is brightest. If it is above, the energy goes up and the atom is pushed to the dark places.

In a standing wave the brightness is periodic, so the potential energy is a row of wells. An atom in one well can pass to the next by quantum **tunnelling**, even if its energy is less than the height of the barrier. Two atoms in the same well interact, and in the cases described here they repel each other. The competition between these two effects is what makes the system interesting, and both are set by the light.

## Precise statement

For two opposite beams of wavelength $\lambda$, with wave number $k=2\pi/\lambda$, the potential along the beams is

$$
V(z)=V_0\sin^2(kz),\qquad d=\frac\lambda2 ,
$$

where $V_0$, in joules, is the **lattice depth**, $d$ is the distance between wells, and $z=0$ is placed at the bottom of a well. The natural unit of energy is the **recoil energy** $E_\text{r}=\hbar^2k^2/2m$, the kinetic energy that an atom of mass $m$, initially at rest, gains by absorbing one photon of the lattice light.

Three perpendicular pairs of beams, with slightly different frequencies so that the pairs do not interfere, give a cubic lattice, $V(x)+V(y)+V(z)$. If the atoms occupy only the lowest state of each well, two energies describe them:

- $J$, the **hopping energy**, which measures tunnelling between neighbouring wells;
- $U$, the **on-site interaction**, the energy cost of two atoms in the same well.

Bosons with these two energies form the **Bose-Hubbard model**. It is the bosonic relative of the *Hubbard model* of electrons, where the hopping energy is usually called $t$.

## Where the potential comes from

Use the two-level atom of the page on [Rabi oscillations](../radiation-matter-interaction/rabi-oscillations.md), with Rabi frequency $\Omega$ and detuning $\Delta=\omega-\omega_{ba}$. Its equations are $i\dot c_a=\tfrac12\Omega c_b$ and $i\dot c_b=-\Delta c_b+\tfrac12\Omega c_a$. A stationary solution $e^{-iEt/\hbar}$ requires

$$
\frac E\hbar\left(\frac E\hbar+\Delta\right)=\frac{\Omega^2}4 .
$$

If $|\Delta|\gg\Omega$ and $|\Delta|\gg\Gamma$, with $\Gamma$ the decay rate of the upper state, the solution that starts from the lower state has $|E|\ll\hbar|\Delta|$, so that

$$
E\approx\frac{\hbar\Omega^2}{4\Delta} .
$$

This is the **light shift**. It is proportional to the intensity, and negative for red detuning, $\Delta<0$. Where the intensity varies in space, the shift acts as a potential energy.

The atom is in the upper state with probability $\Omega^2/4\Delta^2$, and it scatters photons at the rate $\Gamma$ times this value. The scattering rate is therefore $(\Gamma/|\Delta|)\,|E|/\hbar$. At fixed potential, a larger detuning makes it smaller, at the price of more laser power.

**The standing wave.** At the bright points the two fields add and the intensity is four times that of one beam. At the dark points it is zero. In between it varies as the square of a sine. So $V_0$ is four times the light shift of a single beam.

## Energy bands

In a periodic potential the states of one atom are waves labelled by a **quasimomentum** $\hbar q$, with $q$ between $-k$ and $k$. Since

$$
V_0\sin^2(kz)=\frac{V_0}2-\frac{V_0}4\left(e^{2ikz}+e^{-2ikz}\right),
$$

the lattice changes the momentum of an atom in steps of $2\hbar k$: a photon is absorbed from one beam and emitted into the other. Write the state as $\sum_lc_l\,e^{i(q+2lk)z}$ with integer $l$. The Schrödinger equation becomes

$$
\left[\left(\frac qk+2l\right)^2E_\text{r}+\frac{V_0}2\right]c_l-\frac{V_0}4\left(c_{l+1}+c_{l-1}\right)=E\,c_l .
$$

This is a matrix, and a computer finds its eigenvalues from a few terms. For each $q$ they form a ladder of **bands** separated by gaps.

![Left: the lowest energy bands against quasimomentum. For a depth of 2 recoil energies, dashed, the bands are strongly curved; for 10, solid, the lowest one is almost flat, with a width of 0.08 recoil energies, and a wide gap lies above it. Right: interaction U, solid, and hopping J, dashed, for rubidium-87 against depth on a logarithmic scale. J falls much faster than U rises; the dotted line at 13.2 recoil energies separates superfluid and Mott insulator](../../../figures/atomic-molecular-optical-physics/cold-atoms-and-precision/lattice-bands-and-hubbard.svg)

In a deep lattice the lowest band is $E(q)\approx\text{const}-2J\cos(qd)$, as in the *tight-binding model* of electrons, with total width $4J$. For $V_0\gg E_\text{r}$ a known approximation is

$$
J\approx\frac4{\sqrt\pi}\,E_\text{r}\left(\frac{V_0}{E_\text{r}}\right)^{3/4}e^{-2\sqrt{V_0/E_\text{r}}} .
$$

**Interaction.** Near its bottom a well is a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md), since $V\approx V_0k^2z^2$. Comparing with $\tfrac12m\omega_\text{s}^2z^2$ gives $\hbar\omega_\text{s}=2\sqrt{V_0E_\text{r}}$. The lowest state is a Gaussian of size $\ell=\sqrt{\hbar/m\omega_\text{s}}=(E_\text{r}/V_0)^{1/4}/k$. Atoms with scattering length $a$ interact with the energy $g=4\pi\hbar^2a/m$ times the density, so

$$
U=g\int|w|^4\,\dd^3r=\frac{g}{(2\pi)^{3/2}\ell^3}=\sqrt{\frac8\pi}\,ka\,E_\text{r}\left(\frac{V_0}{E_\text{r}}\right)^{3/4},
$$

where $w$ is the normalized Gaussian. Deeper wells squeeze the atoms, so $U$ rises slowly while $J$ falls exponentially.

## From superfluid to Mott insulator

Put on average one boson on each site and let the temperature be close to zero. If $J\gg U$, each atom spreads over the whole lattice. The atoms form a condensate and can flow, a **superfluid**. The number on a given site is uncertain: without interactions it is zero with probability $0.37$, one with $0.37$, and two or more with $0.26$.

If $U\gg J$, double occupation costs too much. The state of lowest energy has exactly one atom on each site, apart from small fluctuations. To move an atom one must put it on an occupied site and pay about $U$. The gas is a **Mott insulator**, blocked by repulsion and not by the shape of the bands.

For a cubic lattice, computer simulations place the change at $U/J=29.3$. It is a *quantum phase transition*, which can occur at zero temperature by changing a parameter. A group in Munich observed it in 2002 with rubidium atoms.

## Worked example: rubidium at 1064 nm

Take rubidium-87, $m=1.443\times10^{-25}\unit{kg}$, $a=5.3\unit{nm}$, and $\lambda=1064\unit{nm}$. Then $d=532\unit{nm}$, and $E_\text{r}=h\times2.03\unit{kHz}=k_\text{B}\times97\unit{nK}$.

The values below come from the exact band matrix and the true localized states:

| $V_0/E_\text{r}$ | $J/h$ | $U/h$ | $U/J$ |
|---|---|---|---|
| $5$ | $133\unit{Hz}$ | $217\unit{Hz}$ | $1.6$ |
| $10$ | $39\unit{Hz}$ | $434\unit{Hz}$ | $11$ |
| $15$ | $13\unit{Hz}$ | $627\unit{Hz}$ | $47$ |
| $20$ | $5.1\unit{Hz}$ | $805\unit{Hz}$ | $159$ |

The ratio reaches $29.3$ at $V_0=13.2\,E_\text{r}$. There $J/k_\text{B}$ is only $0.9\unit{nK}$ and $U/k_\text{B}$ is $27\unit{nK}$, so the gas must be extremely cold. At $10\,E_\text{r}$ the approximate formulas give $J/h=46\unit{Hz}$ and $U/h=570\unit{Hz}$, too large by about $19\,\%$ and $31\,\%$.

**Light.** The strong rubidium lines nearest to the laser are at $795$ and $780\unit{nm}$. For the second, which is the stronger, $\Delta/2\pi=-102\unit{THz}$, against $\Gamma/2\pi=6.1\unit{MHz}$. For a shift of $10\,E_\text{r}$ the scattering rate is about $0.008\unit{s^{-1}}$, one photon in two minutes. This is an upper estimate. The two-level formulas assume $|\Delta|\ll\omega_{ba}$, and here $|\Delta|$ is a quarter of $\omega_{ba}$; without that approximation the rate is about half as large. Including the other line changes it by only a few per cent.

**Seeing the coherence.** If the lattice is switched off suddenly, a superfluid splits into clouds whose momenta differ by $2\hbar k$. Their speeds differ by $8.6\unit{mm/s}$, so after $15\unit{ms}$ they are $0.13\unit{mm}$ apart. Deep in the Mott phase these sharp peaks disappear.

## Checks

**Dimensions.** $ka$ is a pure number, so $U$ has the units of $E_\text{r}$. In the example $ka=0.031$.

**Shallow lattice.** For $V_0\to0$ the bands become the parabola $\hbar^2q^2/2m$, folded into the range of $q$. For small $V_0$ the gap at $q=k$ is $V_0/2$, the splitting of two equal levels coupled by $V_0/4$. At $V_0=2E_\text{r}$ the matrix gives $0.996\,E_\text{r}$.

**Deep lattice.** For $V_0\to\infty$, $J\to0$ and the wells are independent.

## Common mistakes

- **Mixing depth and recoil units.** $E_\text{r}$ depends on both mass and wavelength.
- **Assuming that atoms always sit in bright places.** In a blue-detuned lattice they sit in the dark ones.
- **Taking a Mott insulator for a band insulator.** A band insulator needs filled bands. In the Mott state the band is not filled, and without repulsion the atoms would flow.
- **Expecting a uniform crystal.** Beams have finite width, which adds a smooth trap. Mott regions with different integer filling can coexist, separated by superfluid.

## Limits and connections

Higher bands and interactions between neighbouring sites are neglected here. The Bose-Hubbard model needs $U$ and $k_\text{B}T$ to be well below the band gap. Atoms are neutral, so the long-range repulsion of electrons is absent.

The atoms are prepared by [laser cooling](laser-cooling.md) and usually by evaporation, as for *Bose-Einstein condensates*. *Quantum gas microscopes* image single atoms on single sites. Fermionic atoms realize the *Hubbard model* itself. In *atomic clocks* a lattice holds the atoms so tightly that their motion hardly disturbs the line.
