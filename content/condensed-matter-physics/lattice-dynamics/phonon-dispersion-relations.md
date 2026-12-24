---
id: condensed-matter-physics/lattice-dynamics/phonon-dispersion-relations
title: Phonon dispersion relations
summary: Frequency as a function of wave vector for acoustic and optical branches of a crystal, from the monatomic and diatomic chains.
prerequisites:
  - condensed-matter-physics/lattice-dynamics/phonons
  - condensed-matter-physics/crystal-structure/reciprocal-lattice
tags: [condensed-matter, lattice-vibrations, acoustic-branch, optical-branch, brillouin-zone]
aliases: [relazioni di dispersione dei fononi, branche acustiche e ottiche]
references:
  - title: Phonon
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Phonon
    license: CC-BY-SA-4.0
    note: Checked the motion of unlike atoms in the acoustic and optical modes, the count of 3 acoustic and 3r-3 optical branches, the LA, TA, LO, TO labels and infrared activity.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A guitar string vibrates at a higher frequency when its waves are shorter, and in simple proportion. In a crystal the proportion fails, because matter comes in atoms. A wave cannot be shorter than the spacing of the atoms allows, and when a cell contains several atoms they can also move against each other. The **dispersion relation** $\omega_s(\vec k)$ records all of this: for each wave vector $\vec k$ and each type of motion $s$ it gives the angular frequency. From it follow the speed of sound, the energies of the [phonons](phonons.md), and the way a crystal stores heat and absorbs infrared light.

## The idea in words

The phonons page treated a chain of identical atoms. Its waves have one frequency for each $k$, so its dispersion relation is a single curve, or **branch**.

Now let light and heavy atoms alternate. The repeating unit contains two atoms, and for each wave there are two ways of moving. The two atoms of a cell may go the same way, following the wave together. At long wavelength this only shifts whole regions of the crystal, the springs are barely stretched, and the frequency is low. This is the **acoustic** branch, which begins as ordinary sound. Or the two atoms may go opposite ways. Then the springs between them are strongly stretched however long the wave is, and the frequency is high even at $k = 0$. This is the **optical** branch. The name comes from ionic crystals: if the two atoms carry opposite charges, their relative motion is an oscillating electric dipole, which light can drive.

## Precise statement

Consider a chain with **cell length** $a$. Each cell has an atom of mass $m_1$ at $na$ and one of mass $m_2$ at $na+a/2$, with $n$ an integer. Neighbours are joined by equal springs of stiffness $K$, in $\mathrm{N/m}$. The frequencies, in $\mathrm{rad/s}$, are

$$
\omega_\pm^2(k) = K\left(\frac1{m_1}+\frac1{m_2}\right)\pm K\sqrt{\left(\frac1{m_1}+\frac1{m_2}\right)^2-\frac4{m_1m_2}\sin^2\frac{ka}2} .
$$

The minus sign gives the acoustic branch and the plus sign the optical one. All different waves have $k$ in the first Brillouin zone, $-\pi/a<k\le\pi/a$.

In a three-dimensional crystal with $r$ atoms per primitive cell there are $3r$ branches, of which three are acoustic and $3r-3$ optical. Each satisfies

$$
\omega_s(\vec k+\vec G) = \omega_s(\vec k),\qquad \omega_s(-\vec k) = \omega_s(\vec k),
$$

where $\vec G$ is any vector of the [reciprocal lattice](../crystal-structure/reciprocal-lattice.md). A packet of waves travels at the **group velocity** $\vec v = \nabla_{\vec k}\,\omega_s$.

## Derivation for the diatomic chain

Call $u_n$ the displacement of the atom of mass $m_1$ in cell $n$, and $w_n$ that of the atom of mass $m_2$. The neighbours of $u_n$ are $w_n$ on its right and $w_{n-1}$ on its left; those of $w_n$ are $u_{n+1}$ and $u_n$. Newton's law gives

$$
m_1\ddot u_n = K(w_n+w_{n-1}-2u_n),\qquad m_2\ddot w_n = K(u_{n+1}+u_n-2w_n).
$$

Every cell is like every other, so we look for waves with a separate amplitude for each kind of atom:

$$
u_n = U e^{\mathrm i(kna-\omega t)},\qquad w_n = W e^{\mathrm i(kna-\omega t)} .
$$

Substituting and cancelling the common exponential leaves two equations, whatever the length of the chain:

$$
(2K-m_1\omega^2)\,U = K(1+e^{-\mathrm ika})\,W,\qquad (2K-m_2\omega^2)\,W = K(1+e^{\mathrm ika})\,U .
$$

A solution with nonzero amplitudes exists only if the product of the left-hand factors equals the product of the right-hand ones. Since $(1+e^{-\mathrm ika})(1+e^{\mathrm ika}) = 4\cos^2(ka/2)$, this reads

$$
m_1m_2\,\omega^4-2K(m_1+m_2)\,\omega^2+4K^2\sin^2\frac{ka}2 = 0 .
$$

It is a quadratic equation in $\omega^2$, and its two roots are the formula stated above.

**Long waves.** For $ka\ll1$ replace the sine by its argument. The smaller root is found by dropping $\omega^4$:

$$
\omega_-\approx v_\text{s}|k|,\qquad v_\text{s} = a\sqrt{\frac K{2(m_1+m_2)}} .
$$

The first equation then gives $W = U$: the atoms move together. The larger root tends to

$$
\omega_+^2(0) = 2K\left(\frac1{m_1}+\frac1{m_2}\right),\qquad \frac WU = -\frac{m_1}{m_2} .
$$

The atoms move in opposition, with amplitudes such that the centre of mass of the cell stays still.

**Zone boundary.** At $k = \pi/a$ the factor $1+e^{\pm\mathrm ika}$ vanishes and the two equations separate. One kind of atom vibrates while the other rests, with $\omega^2 = 2K/m_1$ or $2K/m_2$. The heavier atoms have the lower frequency, which ends the acoustic branch. No vibrational wave has a frequency between the two values: there is a **frequency gap**. Both curves are flat there, so the group velocity is zero and the waves are standing waves.

![Left: the two branches of a chain with the masses of sodium and chlorine; the dotted line is sound, and the shaded band contains no modes. Right: the displacements in the four modes marked A to D, drawn upwards for clarity. In A neighbours move together, in B they move in opposition, and at the zone boundary only one kind of atom moves](../../../figures/condensed-matter-physics/lattice-dynamics/diatomic-chain-branches.svg)

## From the chain to a real crystal

In three dimensions the displacement of atom $\alpha$ of a cell has components $u_{\alpha i}$, with $i = x,y,z$. Expand the energy to second order and call $\Phi_{\alpha i,\beta j}(\vec R)$ the second derivative with respect to $u_{\alpha i}$ in one cell and $u_{\beta j}$ in the cell displaced by $\vec R$. The same substitution of a wave turns Newton's law into

$$
\omega^2 e_{\alpha i} = \sum_{\beta j}D_{\alpha i,\beta j}(\vec k)\,e_{\beta j},\qquad
D_{\alpha i,\beta j}(\vec k) = \frac1{\sqrt{m_\alpha m_\beta}}\sum_{\vec R}\Phi_{\alpha i,\beta j}(\vec R)\,e^{\mathrm i\vec k\cdot\vec R} .
$$

Here $e_{\alpha i}$ is $\sqrt{m_\alpha}$ times the amplitude of atom $\alpha$ along $i$. The **dynamical matrix** $D$ is Hermitian and has $3r$ rows, hence $3r$ real eigenvalues $\omega^2$: this is why there are $3r$ branches. Replacing $\vec k$ by $\vec k+\vec G$ does not change $e^{\mathrm i\vec k\cdot\vec R}$, which proves the periodicity. The constants $\Phi$ are real, so replacing $\vec k$ by $-\vec k$ turns $D$ into its complex conjugate. A Hermitian matrix and its conjugate have the same real eigenvalues, hence $\omega_s(-\vec k) = \omega_s(\vec k)$.

Three eigenvalues vanish at $\vec k = 0$, because moving the whole crystal along $x$, $y$ or $z$ costs no energy. They start the acoustic branches. Along directions of high symmetry the motion is either parallel to $\vec k$ (**longitudinal**, LA and LO) or perpendicular to it (**transverse**, TA and TO). In a general direction it is a mixture.

## Worked example: sodium chloride

Along the $[111]$ direction, the body diagonal of the cube, a crystal of NaCl is a stack of equally spaced sheets, alternately all sodium and all chlorine. For transverse waves in this direction we treat it as a diatomic chain with springs between neighbouring sheets only. The cube edge is $0.564\unit{nm}$, and the stack repeats after $a = 0.564/\sqrt3 = 0.326\unit{nm}$. The masses are $m_1 = 22.99$ and $m_2 = 35.45$ atomic mass units.

**Fixing the spring.** The transverse optical mode at $k = 0$ has a frequency of about $4.92\unit{THz}$, that is $\omega_+ = 3.09\times10^{13}\unit{rad/s}$. The reduced mass is $\mu = m_1m_2/(m_1+m_2) = 2.316\times10^{-26}\unit{kg}$. From $\omega_+^2 = 2K/\mu$ we get $K = 11.05\unit{N/m}$ per atom.

**Zone boundary.** The acoustic branch ends at $\sqrt{2K/m_2}/2\pi = 3.08\unit{THz}$ and the optical branch at $\sqrt{2K/m_1}/2\pi = 3.83\unit{THz}$. The phonon energies $\hbar\omega$ are $12.8$ and $15.8\unit{meV}$.

**A test.** The model predicts a transverse speed of sound $v_\text{s} = 2.46\times10^3\unit{m/s}$. The measured elastic constants give about $2.7\times10^3\unit{m/s}$. An infrared frequency has predicted the speed of sound to about $10\%$, though forces between distant ions were neglected.

**Light.** Infrared light of $4.92\unit{THz}$ has wavelength $61\unit{\mu m}$ and wave number $1.0\times10^5\unit{m^{-1}}$, a hundred thousand times smaller than $\pi/a = 9.6\times10^9\unit{m^{-1}}$. Light therefore meets the optical branch practically at $k = 0$, where the ions of opposite charge move in opposition, and NaCl absorbs and reflects strongly near this frequency.

## Checks

**Dimensions.** $K/m$ is in $\mathrm{s^{-2}}$, and $a\sqrt{K/m}$ in $\mathrm{m/s}$.

**Equal masses.** With $m_1 = m_2 = m$ the root becomes $\tfrac2m|\cos(ka/2)|$, and $\omega_-^2 = \tfrac{2K}m(1-\cos\tfrac{ka}2) = \tfrac{4K}m\sin^2\tfrac{ka}4$. This is the monatomic result for spacing $a/2$. The gap closes, and the optical branch is the outer half of the single branch, folded back into a zone that is half as wide.

**Very different masses.** If $m_1\ll m_2$, $\omega_+$ is nearly $\sqrt{2K/m_1}$ for every $k$: each light atom vibrates alone between heavy walls. A flat branch of this kind is what the Einstein model of a solid assumes.

## Common mistakes and limits

- **Linking optical branches with light in every crystal.** Any crystal with $r\ge2$ has them. In silicon the two atoms are alike and uncharged, and the optical vibrations do not absorb infrared light at first order.
- **Confusing phase and group velocity.** At the boundary $\omega/k$ is finite but energy does not travel.
- **Believing that a gap must exist.** In three dimensions the branches of different directions and polarizations may overlap.
- **Expecting nearest-neighbour springs to be exact.** Real force constants reach further. In ionic crystals the electric field of a longitudinal wave adds a force, so that LO and TO frequencies differ even near $\vec k = 0$, which the chain cannot show.
- **Forgetting the harmonic approximation.** Real frequencies shift with temperature and have a finite width, the subject of *Anharmonicity*.

## Connections

Neutron and X-ray scattering measure $\omega_s(\vec k)$ point by point through the conservation rules given on the [phonons](phonons.md) page. *Lattice heat capacity* sums over all branches, and *Polaritons* describes how light and optical phonons mix. The mathematics, waves in a periodic medium with gaps at the zone boundary, returns for electrons in *Bloch's theorem* and in the *Tight-binding model*. The elementary case is that of [coupled oscillators](../../mechanics/oscillations/coupled-oscillators.md).
