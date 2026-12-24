---
id: condensed-matter-physics/topological-phases/fractional-quantum-hall-effect
title: Fractional quantum Hall effect
summary: Hall plateaus at fractional filling arising from strongly correlated states such as Laughlin's wavefunction.
prerequisites:
  - condensed-matter-physics/topological-phases/integer-quantum-hall-effect
tags: [condensed-matter, fractional-quantum-hall-effect, laughlin-state, fractional-charge, composite-fermions]
aliases: [effetto Hall quantistico frazionario, stato di Laughlin]
references:
  - title: Fractional quantum Hall effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fractional_quantum_Hall_effect
    license: CC-BY-SA-4.0
    note: Checked the 1982 discovery, Laughlin's 1983 paper, the 1998 prize, the charge measurements of 1995 and 1997, composite fermions, the state at 5/2 and the 2020 statistics experiments.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The integer quantum Hall effect can be understood with electrons that ignore one another. In 1982 Daniel Tsui, Horst Störmer and Arthur Gossard studied a very clean layer of gallium arsenide and found a plateau where that theory allows none: at one third of a full Landau level, with Hall resistance $3h/e^2$. Its origin is the repulsion between electrons. Together they form a liquid with an energy gap, and its elementary excitations carry a fraction of the charge of an electron.

## The idea in words

When the lowest Landau level is only partly full, there is an enormous number of ways to distribute the electrons, all with the same kinetic energy. Independent electrons would have no reason to prefer one. The repulsion decides, and it is the only energy left in the problem. It cannot be treated as a small correction, because there is nothing for it to be small against.

At special fillings the electrons find an especially good arrangement. Each keeps away from all the others, more than the exclusion principle demands, while the density stays uniform. At one third filling there are three flux quanta for each electron, and the wave function uses them to place a triple zero at the position of every other electron. Compressing or diluting this liquid costs a finite energy. That is a gap, and with a gap and some disorder the plateau follows as in the [integer effect](integer-quantum-hall-effect.md).

## Precise statement

Near certain fillings $\nu = nh/eB$, with $n$ the electrons per unit area and $B$ the field along $+z$, and at low enough temperature, the Hall resistance is constant and

$$
\frac{|V_\text H|}I = \frac1\nu\,\frac h{e^2},\qquad \nu = \frac13,\ \frac25,\ \frac37,\ \frac23,\ \dots
$$

while the resistance along the current vanishes. Most observed fractions have an odd denominator. An exception is $\nu = 5/2$.

**One-electron states.** Measure lengths in units of the magnetic length $\ell_B = \sqrt{\hbar/eB}$ and put $z = (x-\mathrm iy)/\ell_B$. The minus sign belongs to negative charges in a field along $+z$. In the symmetric gauge the states of the lowest *Landau level* are

$$
\phi_l(z)\propto z^l\,e^{-|z|^2/4},\qquad l = 0,1,2,\dots
$$

They are rings with $\langle|z|^2\rangle = 2(l+1)$. Any state of the lowest level is a polynomial in $z$ times the Gaussian.

**Laughlin's state.** For $N$ electrons with parallel spins and an odd integer $q$,

$$
\Psi_q = \prod_{i<j}(z_i-z_j)^q\ \exp\Big(-\tfrac14\sum_i|z_i|^2\Big) .
$$

An odd $q$ makes it antisymmetric. For $q = 1$ it is the determinant of a full level. Laughlin proposed it in 1983 for $\nu = 1/q$.

## Why the filling is $1/q$

Write the probability of a configuration as a Boltzmann factor:

$$
|\Psi_q|^2 = e^{-W},\qquad W = -2q\sum_{i<j}\ln|z_i-z_j|+\tfrac12\sum_i|z_i|^2 .
$$

This is the statistical weight of a classical gas. In two dimensions the electrostatic potential of a point charge is a logarithm, so the first term describes particles that repel like equal charges, and the second attracts them to the centre like a uniform background. This is Laughlin's **plasma analogy**. A plasma is neutral on large scales, and this fixes the density.

Let $\rho$ be the number of particles per unit area in units $\ell_B^{-2}$. On a scale larger than their distance, the total potential felt by a particle must be flat inside the droplet, otherwise the particles would move. We need two Laplacians: $\nabla^2\ln|z| = 2\pi\delta^2(z)$ and $\nabla^2|z|^2 = 4$. The condition is

$$
-2q\cdot2\pi\rho+2 = 0\quad\Longrightarrow\quad \rho = \frac1{2\pi q} .
$$

A full level has $1/2\pi$ electrons per unit area in these units, so $\nu = 1/q$. The argument requires the plasma to be a liquid that screens, which is true for small $q$. For very large $q$ the particles would form a crystal.

**A count that agrees.** The highest power of any $z_i$ in $\Psi_q$ is $q(N-1)$. The electrons use the orbitals from $l = 0$ to $q(N-1)$, that is $q(N-1)+1$ of them, and $N$ divided by this number tends to $1/q$.

## Fractional charge

Push the liquid away from a point $\eta$ by multiplying the wave function by a factor that vanishes there:

$$
\Psi_q^{(\eta)} = \prod_i(z_i-\eta)\ \Psi_q .
$$

This is a **quasihole**. Now $W$ contains the extra term $-2\sum_i\ln|z_i-\eta|$. An electron at $\eta$ would give the same term multiplied by $q$. The plasma sees an object with $1/q$ of the strength of an electron, and it screens it by removing $1/q$ of an electron from its surroundings. The quasihole has charge

$$
e^* = +\frac eq .
$$

**Check.** With $q$ quasiholes at the same point the factor is $\prod_i(z_i-\eta)^q$. This is what one more electron, fixed at $\eta$, would give in $\Psi_q$. The state is the liquid with one electron missing, with charge $+e$. Each quasihole has a $q$-th part.

The same value follows from the Hall conductance. Increase slowly a flux through a point from $0$ to $h/e$. The circular electric field drives a radial current with conductance $e^2/(qh)$, and the charge that flows is $(e^2/qh)(h/e) = e/q$.

![Left: exact energies of seven electrons at one third filling against total angular momentum. A single ground state with zero angular momentum is separated by a gap of 0.081 Coulomb units from all the other levels. Right: electrons missing within a given distance of a quasihole. The count settles at one third for the state with q = 3, solid, and at one for a full level, dashed](../../../figures/condensed-matter-physics/topological-phases/laughlin-spectrum-and-charge.svg)

The right panel tests the argument by random sampling of $|\Psi_q|^2$ for $30$ electrons. After an oscillation within a few magnetic lengths, the missing number between $6$ and $8\,\ell_B$ lies within $0.006$ of $1/3$.

## Worked example: how good is the state, and how large is the gap

**Exact calculation.** Laughlin's function is not the exact ground state for the Coulomb force. For a few electrons one can compare. We placed $7$ electrons on a sphere crossed by $18$ flux quanta, a geometry without edges in which $\Psi_3$ needs $q(N-1) = 18$ quanta. In the lowest level, and for zero component $L_z$ of the angular momentum, there are $1656$ configurations. Diagonalizing the Coulomb energy gives the left panel. The ground state has angular momentum zero, as a uniform liquid must. Its overlap with $\Psi_3$ is $0.9964$, although $\Psi_3$ contains no adjustable parameter. The gap is $0.081$ in units of $e^2/(4\pi\epsilon_0\epsilon_\text r\ell_B)$. It is the smallest energy that excites the liquid without adding charge or flux. The current along a sample is instead carried by quasiparticles and quasiholes far from each other, and creating such a pair costs somewhat more.

**In a sample.** Take $n = 1.0\times10^{15}\unit{m^{-2}}$ in gallium arsenide, with relative permittivity $\epsilon_\text r = 12.9$.

- The filling is $1$ at $4.14\unit T$ and $1/3$ at $12.4\unit T$, where the plateau is at $3h/e^2 = 77.4\unit{k\Omega}$.
- There $\ell_B = 7.28\unit{nm}$, and the Coulomb unit is $15.3\unit{meV}$.
- The gap is $0.081\times15.3 = 1.2\unit{meV}$, equivalent to $14\unit K$.

This estimate is for a small system in an ideally thin layer. The thickness of a real layer, disorder and mixing with higher levels, whose spacing here is only $21\unit{meV}$, make measured gaps smaller. Hence the need for very clean samples and temperatures often below $1\unit K$.

## Other fractions: composite fermions

Many plateaus lie at $\nu = p/(2p\pm1)$ with $p$ an integer. Jainendra Jain's picture explains the sequence. Each electron binds two flux quanta and becomes a **composite fermion**. On average the bound flux cancels part of the field, and the new particles feel

$$
B^* = B-2n\,\frac he .
$$

They interact weakly and fill $p$ Landau levels of their own when $|B^*| = nh/(pe)$. Then $B = (nh/e)(2\pm1/p)$, so $\nu = p/(2p\pm1)$. For the sample above, $\nu = 2/5$ occurs at $10.34\unit T$. Subtracting $2nh/e = 8.27\unit T$ leaves $B^* = 2.07\unit T$, half of $4.14\unit T$: exactly two filled levels. For $p = 1$ the upper sign gives $1/3$. At $\nu = 1/2$ the effective field is zero, and the layer behaves like a metal of composite fermions, without a plateau. This is a mean-field picture, not a derivation from the Hamiltonian.

## Is a fraction compatible with topology?

The [Chern number](chern-number.md) is an integer, and Laughlin's flux argument moves a whole number of electrons. Both assume that the ground state is unique. On a torus the liquid at $\nu = 1/q$ has $q$ ground states of equal energy, up to corrections that vanish for a large sample. A flux $h/e$ takes one into the next. Only after $q$ flux quanta does the system return to its initial state, and then one electron has been transferred. The conductance is therefore $1/q$ of $e^2/h$. This degeneracy depends on the topology of the surface and not on a symmetry.

## Common mistakes

- **Taking the electron as split.** Electrons remain whole. The fraction belongs to a collective rearrangement of many of them, and an isolated liquid with a whole number of electrons has a total charge that is a multiple of $e$.
- **Explaining the $1/3$ plateau with a third of a full level.** Without interactions that filling has no gap.
- **Taking the filling for the charge of the excitations.** At $\nu = 2/5$ the smallest charge is $e/5$, not $2e/5$.
- **Taking Laughlin's function as exact.** It is exact for an idealized very short-range repulsion, and an excellent approximation for the Coulomb one.

## Evidence and connections

Laughlin, Störmer and Tsui received the 1998 Nobel Prize. The charge $e/3$ was measured in 1995 by resonant tunnelling around a small region emptied of electrons, and in 1997 from the fluctuations of a weak current, which are proportional to the charge of the carriers. In 2020 two experiments at $\nu = 1/3$ gave results consistent with a phase of $\pi/3$ for the exchange of two quasiparticles, neither the $0$ of bosons nor the $\pi$ of fermions.

The page builds on the [integer quantum Hall effect](integer-quantum-hall-effect.md). The ground-state degeneracy is the first sign of *topological order*, and particles with intermediate statistics are the subject of *anyons*.
