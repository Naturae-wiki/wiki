---
id: condensed-matter-physics/many-body-physics/mott-insulators
title: Mott insulators
summary: Materials that are insulating because of strong electron repulsion even though band theory predicts a metal.
prerequisites:
  - condensed-matter-physics/many-body-physics/hubbard-model
tags: [condensed-matter, many-body, strong-correlation, metal-insulator-transition, transition-metal-oxides]
aliases: [isolanti di Mott, isolante di Mott]
references:
  - title: The Hubbard Model
    author: D. P. Arovas, E. Berg, S. A. Kivelson, S. Raghu
    url: https://arxiv.org/abs/2103.12097
    license: CC-BY-4.0
    note: Checked the gap set by U and independent of magnetic order at strong coupling, the exchange 4t²/U, the gap for all U > 0 on the square lattice and the cuprate parent state.
  - title: Bulk-like Mott-Transition in ultrathin Cr-doped V2O3 films and the influence of its variability on scaled devices
    author: J. Mohr, T. Hennen, D. Bedau, R. Waser, D. J. Wouters
    url: https://arxiv.org/abs/2405.08287
    license: CC-BY-4.0
    note: "Checked the V2O3 facts: transition at about 150 K with a change of structure, chromium doping, no change of symmetry in the doped case, about 2 kbar to restore the metal."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Band theory has a simple rule for insulators. Each band holds two electrons per primitive cell, so a crystal with an odd number of electrons per cell must have a partly filled band and conduct. Several transition-metal oxides break this rule, and break it by a wide margin: they are good insulators with gaps of electronvolts. In a Mott insulator the electrons do not move because they are in each other's way.

## The idea in words

Think of a car park with exactly one car in every space. There is no wall and no closed gate, but no car can move unless two of them share a space. If sharing is very expensive, the traffic is frozen. Take away a few cars, and the neighbours of an empty space can move into it: the holes travel, and there is traffic again.

In a band insulator the electrons are stopped by the Pauli principle, because every state of the band is taken. In a Mott insulator half of the states are free, one for the other spin on every site, but using them costs the repulsion $U$. This difference leaves a clear trace. The filled band of an ordinary insulator has no spin freedom left. In a Mott insulator the charges are stuck while every site still carries a spin that can turn.

The problem was recognized in 1937, when Jan de Boer and Evert Verwey pointed out that nickel oxide and similar compounds contradict band theory, and Nevill Mott and Rudolf Peierls attributed the insulating behaviour to the repulsion between electrons.

## Precise statement

Let $E(N)$ be the ground-state energy of the crystal with $N$ electrons. The **charge gap** is

$$
\Delta = \big[E(N+1)-E(N)\big]-\big[E(N)-E(N-1)\big] = E(N+1)+E(N-1)-2E(N)
$$

It is the energy needed to take an electron from one place of the crystal and add it at another, far away. In a metal $\Delta\to0$ when the crystal grows, and in an insulator it stays finite.

For independent electrons $\Delta$ is the distance from the last filled level to the first empty one. A **Mott insulator** is a system in which $\Delta>0$ because of the repulsion, while its band structure without that repulsion has a partly filled band. The minimal description is the [Hubbard model](hubbard-model.md) with one electron per site, hopping $t$ and on-site repulsion $U$.

## Where the gap comes from

**Without hopping.** For $t = 0$, $N_\text{s}$ sites hold one electron each and $E(N_\text{s}) = 0$. Removing an electron costs nothing, $E(N_\text{s}-1) = 0$. An extra electron must share a site, $E(N_\text{s}+1) = U$. Therefore $\Delta = U$.

**With hopping.** The empty site left by the removed electron can move. When a neighbour hops into it, no energy $U$ is paid. The hole behaves as a particle with hopping of size $t$. If the spins do not hinder it, its lowest energy is $-W/2$, where $W$ is the bandwidth of the lattice: $4t$ for a chain, $8t$ for a square lattice, $12t$ for a cubic one. The doubly occupied site moves in the same way and gains the same amount. Thus

$$
\Delta\approx U-W
$$

The energies for removing and for adding an electron form two bands, called the lower and the upper **Hubbard band**. They are not bands of independent electrons, since the number of states in each depends on how many electrons are present.

**The transition.** The estimate vanishes at $U = W$. For smaller $U$ the two Hubbard bands overlap and the system should be a metal; for larger $U$ it is an insulator. This is the **Mott transition**. The true critical ratio $U/W$ is of order one, and its value depends on the lattice.

![Left: rough estimate of the energies for removing an electron (solid outline) and for adding one (dashed outline) against repulsion; the dash-dotted line is the chemical potential, and a gap opens for U larger than W. Right: exact gap of the half-filled chain (solid) and the estimate U minus 4t (dashed)](../../../figures/condensed-matter-physics/many-body-physics/mott-gap.svg)

**Two exact tests.** For two sites, $E(1) = -t$ and $E(3) = U-t$. The energy $E(2)$ is $\tfrac U2-\sqrt{U^2/4+4t^2}$, from the page on the Hubbard model. So

$$
\Delta = \sqrt{U^2+16t^2}-2t
$$

One electron on two sites has levels $\pm t$, thus $W = 2t$, and for $U\gg t$ indeed $\Delta\to U-W$. For the infinite chain the exact solution gives:

| $U/t$ | exact $\Delta/t$ | $(U-W)/t$ |
|---|---|---|
| $2$ | $0.17$ | $-2$ |
| $4$ | $1.29$ | $0$ |
| $8$ | $4.68$ | $4$ |
| $12$ | $8.46$ | $8$ |

At large $U$ the difference is $8\ln2\;t^2/U$. At small $U$ the estimate fails: the half-filled chain is an insulator for every $U>0$, with a gap that becomes exponentially small.

## The spins that remain

At $\Delta\gg k_\text{B}T$ the charges are frozen, but each site has a spin. Virtual hops couple neighbours with the antiferromagnetic exchange $4t^2/U$. Most Mott insulators therefore order antiferromagnetically at low temperature.

This raises a question. An antiferromagnet has a magnetic cell twice as large, which contains two electrons. Could one not say that its bands are filled, as in an ordinary insulator? John Slater proposed this in 1951. The test is temperature. If the order creates the gap, the gap must disappear when the order melts. If repulsion creates it, the insulator survives. At strong coupling the gap is set mainly by $U$ and does not need the order.

## Worked example

Take a simple cubic lattice with one electron per site, $t = 0.10\unit{eV}$ and $U = 5.0\unit{eV}$.

**Charge.** $W = 12t = 1.2\unit{eV}$, so $\Delta\approx3.8\unit{eV}$. At $300\unit K$, $k_\text{B}T = 0.0259\unit{eV}$, and the density of thermally excited carriers is suppressed by $e^{-\Delta/2k_\text{B}T}\approx10^{-32}$.

**Spin.** The exchange is $4t^2/U = 8.0\unit{meV}$. Mean-field theory for spins $S = \tfrac12$ with $z = 6$ neighbours gives an ordering temperature

$$
T_\text{N}\approx\frac{4t^2}U\,\frac{z\,S(S+1)}{3k_\text{B}} = 139\unit K
$$

and the real one is lower. Dividing the gap by $k_\text{B}$ gives $4.4\times10^4\unit K$. The two scales differ by a factor of about three hundred. At room temperature this crystal has lost its magnetic order and is still an excellent insulator.

**Pressure.** Squeezing the crystal increases the overlap of the orbitals. With $U$ fixed, the estimate $U = W$ is reached when $t = 0.42\unit{eV}$.

## Real materials

**Vanadium sesquioxide.** Each vanadium ion has two $3d$ electrons in overlapping bands that are only partly filled. Pure $\mathrm{V_2O_3}$ is a metal at room temperature and becomes insulating on cooling to about $150\unit K$, together with a change of crystal structure. With about $2\%$ of chromium it is insulating at room temperature, with a resistivity higher by many orders of magnitude, and the symmetry of the crystal does not change. A pressure of only about $2\unit{kbar}$ ($0.2\unit{GPa}$) restores the metal. Since the number of electrons and the symmetry stay the same, this is regarded as a prototype of the Mott transition.

**Copper oxides.** In $\mathrm{La_2CuO_4}$ each copper ion has nine $3d$ electrons, one less than a full shell. Band theory predicts a half-filled band, but the compound is an antiferromagnetic insulator. Replacing part of the lanthanum by strontium removes electrons. The holes move, and the material becomes a metal and a superconductor.

**Charge-transfer insulators.** In oxides the filled $p$ states of oxygen can lie between the two Hubbard bands. The cheapest excitation then moves an electron from oxygen to the metal ion, and the gap is smaller than $U$. Nickel oxide and the copper oxides are of this kind. The repulsion is still essential, because it keeps the upper Hubbard band away.

## Checks

**Dimensions.** $\Delta$, $U$, $W$ and $4t^2/U$ are energies.

**No repulsion.** For $U = 0$ the two-site gap is $2t$, the distance between its two levels. In a large crystal the level spacing vanishes, and so does the gap: a metal.

**Isolated atoms.** For $t\to0$, $\Delta\to U$. A crystal of sodium, with one outer electron per atom, would become a Mott insulator if its atoms were pulled far apart. Band theory without repulsion would still call it a metal.

## Common mistakes

- **Counting electrons and stopping there.** An odd number per cell excludes a band insulator, not an insulator.
- **Identifying Mott insulators with antiferromagnets.** Order is a consequence at low temperature, not the cause of the gap.
- **Expecting a fixed upper band.** Removing electrons does not only shift the chemical potential. It moves states from the upper to the lower Hubbard band.
- **Confusing Mott with Anderson.** In an *Anderson insulator* the electrons are localized by disorder, even without repulsion.

## Limits and connections

The single-band picture ignores the several $d$ orbitals of real ions, the lattice distortions that often accompany the transition, and the long-range part of the repulsion. Near $U\approx W$ no simple approximation works, because motion and repulsion are equally strong. Average-field theories such as the *Hartree-Fock approximation* obtain an insulator in the half-filled Hubbard model only by assuming some order, usually magnetic. The effective spin Hamiltonian is the *Heisenberg model*. Where the lattice frustrates the order, the spins may stay disordered down to zero temperature and form a spin liquid.
