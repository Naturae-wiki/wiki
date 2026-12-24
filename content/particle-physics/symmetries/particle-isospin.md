---
id: particle-physics/symmetries/particle-isospin
title: "Isospin of hadrons"
summary: "The approximate SU(2) symmetry that treats the up and down quarks as two states of one particle, grouping hadrons into charge multiplets of nearly equal mass."
prerequisites: [particle-physics/overview/particles-and-interactions]
tags: [particle-physics, symmetry, isospin, su2, hadrons, nucleon, pion, delta-baryon]
aliases: [isospin, spin isotopico, spin isobarico]
references:
  - title: "Isospin"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Isospin"
    license: "CC-BY-SA-4.0"
    note: "Heisenberg 1932, Wigner's term isotopic spin 1937, nucleon doublet, pion triplet, Delta quartet near 1232 MeV, quark assignments, Y = 2(Q - I3), symmetry only approximate."
  - title: "Nucleon"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nucleon"
    license: "CC-BY-SA-4.0"
    note: "Proton 938.272 MeV, neutron 939.565 MeV, quark contents uud and udd, isospin doublet; mass difference roughly from the up-down quark mass difference."
  - title: "Pion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pion"
    license: "CC-BY-SA-4.0"
    note: "Charged pion 139.570 MeV, neutral pion 134.977 MeV, isospin 1 with I3 = +1, 0, -1."
  - title: "Delta baryon"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Delta_baryon"
    license: "CC-BY-SA-4.0"
    note: "Four states uuu, uud, udd, ddd of mass 1232 MeV, J^P = 3/2+, isospin 3/2; decays to nucleon and pion, with charge states weighted by isospin couplings."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The proton and the neutron weigh almost the same: their masses differ by about one part in seven hundred. Nuclear forces between two protons, two neutrons or a proton and a neutron in the same state are also nearly the same. Heisenberg drew the conclusion in 1932: as far as the strong interaction is concerned, the proton and the neutron are two states of a single particle, the **nucleon**, just as an electron with spin up and an electron with spin down are two states of one electron. The mathematics that describes spin can then be reused for this new "direction", and in 1937 Wigner named the quantity **isotopic spin**, now **isospin**. In the quark picture of [particles and interactions](../overview/particles-and-interactions.md), isospin is the statement that the strong interaction treats the $u$ and $d$ quarks alike. This page states the symmetry, builds the multiplets of the lightest hadrons from it, and uses it to predict ratios of decay and scattering rates.

## Statement

The $u$ and $d$ quarks form a doublet of the group [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md):

$$
u = \left|\tfrac12,+\tfrac12\right\rangle,\qquad d = \left|\tfrac12,-\tfrac12\right\rangle,
$$

written as $|I, I_3\rangle$, with total isospin $I$ and third component $I_3$. All other quarks have $I = 0$. Three generators $I_1, I_2, I_3$ act on these states exactly as the spin operators act on a spin one half, with $[I_a, I_b] = i\,\varepsilon_{abc} I_c$; they act in an abstract internal space, not in ordinary space.

**Isospin symmetry** is the statement that the Hamiltonian of the strong interaction, $H_s$, commutes with all three generators:

$$
[H_s, I_a] = 0,\qquad a = 1,2,3 .
$$

Two consequences follow. Hadrons come in **multiplets** of $2I+1$ states with equal mass, labelled by $I_3 = -I, \dots, +I$; and in strong processes the total isospin $I$ and its component $I_3$ are conserved. For a hadron, $I_3$ counts quarks,

$$
I_3 = \tfrac12\,\big[(n_u - n_{\bar u}) - (n_d - n_{\bar d})\big],
$$

and the electric charge is fixed by the Gell-Mann–Nishijima relation

$$
Q = I_3 + \frac{Y}{2},
$$

where $Y$ is the hypercharge; for hadrons made of $u$, $d$ and $s$ quarks, $Y = B + S$, with $B$ the baryon number and $S$ the strangeness.

The symmetry is only approximate. Electromagnetism sees charge, which depends on $I_3$, and so it distinguishes the members of a multiplet. The $u$ and $d$ quarks also have slightly different masses. Both effects are small compared with the energies of the strong interaction, which is why isospin works.

## Building the multiplets from quarks

Coupling isospins follows the same rules as coupling angular momenta, with the same [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md).

**Mesons from a quark and an antiquark.** The antiquarks $\bar u$ and $\bar d$ also form a doublet, but with a relative sign: the pair $(-\bar d, \bar u)$ transforms exactly like $(u, d)$. Coupling two doublets gives $\tfrac12\otimes\tfrac12 = 1\oplus0$, a triplet and a singlet:

$$
|1,+1\rangle = -u\bar d,\qquad |1,0\rangle = \frac{u\bar u - d\bar d}{\sqrt2},\qquad |1,-1\rangle = d\bar u,\qquad |0,0\rangle = \frac{u\bar u + d\bar d}{\sqrt2}.
$$

With the quark spins coupled to zero, the triplet is the pion: $\pi^+$, $\pi^0$, $\pi^-$. The overall signs are conventions and do not change any probability.

**Baryons from three quarks.** Coupling three doublets gives $\tfrac12\otimes\tfrac12\otimes\tfrac12 = \tfrac32\oplus\tfrac12\oplus\tfrac12$. The quartet $I = \tfrac32$ is the $\Delta$ family, $\Delta^{++} = uuu$, $\Delta^+ = uud$, $\Delta^0 = udd$, $\Delta^- = ddd$, all with mass $1232\unit{MeV}$ and spin $\tfrac32$. A doublet, with spin $\tfrac12$, is the nucleon: $p = uud$ and $n = udd$. The $\Delta^+$ and the proton have the same quarks but different total isospin, as a spin triplet and a singlet built from the same two spins differ.

![Masses of the Delta quartet, the nucleon doublet and the pion triplet plotted against the third component of isospin from −3/2 to 3/2, on a mass axis from 0 to 1400 MeV. The members of each multiplet lie on one horizontal line; the legend lists the masses, 938.272 and 939.565 MeV for proton and neutron, 139.570 and 134.977 MeV for charged and neutral pions, and 1232 MeV for all four Deltas.](../../../figures/particle-physics/symmetries/isospin-multiplets.svg)

The figure shows the pattern: each multiplet is a horizontal row of $2I+1$ states, and the charges, from left to right, rise by one unit at each step of $I_3$.

## Worked example 1: how the $\Delta^+$ decays

The $\Delta^+$ decays by the strong interaction into a nucleon and a pion, either $p\,\pi^0$ or $n\,\pi^+$. The final states have $I_3 = \tfrac12$, and since isospin is conserved they must be in the combination with $I = \tfrac32$. The Clebsch-Gordan decomposition for $1\otimes\tfrac12$ gives

$$
\left|\tfrac32,+\tfrac12\right\rangle_{\Delta^+} = \sqrt{\tfrac23}\;|\pi^0\rangle|p\rangle + \sqrt{\tfrac13}\;|\pi^+\rangle|n\rangle .
$$

A short Python calculation with these coefficients gives the probabilities as their squares, $\tfrac23$ and $\tfrac13$:

$$
\frac{\Gamma(\Delta^+\to p\,\pi^0)}{\Gamma(\Delta^+\to n\,\pi^+)} = 2 .
$$

The same calculation gives the $\Delta^0$ a ratio of $2$ in favour of $n\pi^0$ over $p\pi^-$, while $\Delta^{++}\to p\pi^+$ and $\Delta^-\to n\pi^-$ each have a single channel.

## Worked example 2: pion–nucleon scattering at the $\Delta$ peak

A pion and a nucleon combine into $I = \tfrac32$ or $I = \tfrac12$. Near a pion energy where the $\Delta$ is formed, the $I = \tfrac32$ amplitude $\mathcal M_{3/2}$ dominates. Expanding each charge state in total isospin:

- $\pi^+p = |\tfrac32,+\tfrac32\rangle$ is pure $I = \tfrac32$, so the elastic amplitude is $\mathcal M_{3/2}$;
- $\pi^-p = \sqrt{\tfrac13}\,|\tfrac32,-\tfrac12\rangle - \sqrt{\tfrac23}\,|\tfrac12,-\tfrac12\rangle$, so the elastic amplitude is $\tfrac13\mathcal M_{3/2}$;
- the charge exchange $\pi^-p\to\pi^0 n$ goes through the overlap of $\pi^-p$ and $\pi^0n = \sqrt{\tfrac23}\,|\tfrac32,-\tfrac12\rangle + \sqrt{\tfrac13}\,|\tfrac12,-\tfrac12\rangle$, with amplitude $\tfrac{\sqrt2}{3}\mathcal M_{3/2}$.

Squaring, the Python script gives cross sections in the ratio

$$
\sigma(\pi^+p\to\pi^+p) : \sigma(\pi^-p\to\pi^-p) : \sigma(\pi^-p\to\pi^0n) = 1 : \tfrac19 : \tfrac29 = 9 : 1 : 2 ,
$$

and the total cross sections $\sigma(\pi^+p)$ and $\sigma(\pi^-p)$ in the ratio $9 : (1+2) = 3 : 1$. The $\pi^+p$ cross section near the peak is indeed several times that of $\pi^-p$, one of the signs that the $\Delta$ has $I = \tfrac32$.

## Checks

- **Charges.** With $Y = B = 1$ for the nucleon, $Q = \tfrac12 + \tfrac12 = 1$ for the proton and $-\tfrac12 + \tfrac12 = 0$ for the neutron. For the pions, $B = 0$ and $Q = I_3$. For $\Delta^{++}$, $\tfrac32 + \tfrac12 = 2$. The figure's script checks every member.
- **Size of the breaking.** The neutron is heavier than the proton by $939.565 - 938.272 = 1.293\unit{MeV}$, which is $0.14\,\%$ of the mean nucleon mass $938.9\unit{MeV}$. The charged and neutral pions differ by $4.59\unit{MeV}$, about $3\,\%$. These are tiny compared with the gaps of hundreds of MeV between multiplets, as the figure shows.
- **Counting states.** The quark products have $2\times2 = 3+1$ and $2\times2\times2 = 4+2+2$ states, as dimensions must.
- **Probabilities.** In each decomposition the squared coefficients add up to 1, for example $\tfrac23+\tfrac13$ for the $\Delta^+$.

## Common mistakes

- **Taking isospin for a spin in space.** It has nothing to do with rotations in ordinary space; only the algebra is shared.
- **Thinking isospin is exact.** Electromagnetism breaks it, so it fails in electromagnetic decays, and the weak interaction changes $I$ freely, as in $n\to p\,e^-\bar\nu_e$.
- **Expecting the heavier member to be the more charged one.** The neutron is heavier than the proton although it is neutral; the larger mass of the $d$ quark outweighs the electrostatic energy of the proton.
- **Confusing quark content with isospin.** The $\Delta^+$ and the proton are both $uud$ but have $I = \tfrac32$ and $I = \tfrac12$.
- **Forgetting the sign in the antiquark doublet.** Without the minus sign in $(-\bar d,\bar u)$ the states $|1,0\rangle$ and $|0,0\rangle$ come out exchanged.
- **Mixing conventions.** Particle physics gives the proton $I_3 = +\tfrac12$; many nuclear-physics texts use the opposite sign.

## Connections

Isospin is the first and simplest flavour symmetry. Adding the strange quark extends the doublet $(u,d)$ to a triplet $(u,d,s)$ and the group SU(2) to [SU(3)](../../algebra/lie-groups-and-lie-algebras/su3-group.md); in *flavor SU(3)* each isospin multiplet becomes a row inside a larger multiplet, with hypercharge as the second label, and the *quark model* explains why the nucleon and the $\Delta$ are the doublet and the quartet that appear. The [Wigner-Eckart theorem](../../algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md) is the general form of the ratios worked out above. Combined with *charge conjugation*, a rotation in isospin space defines G-parity, which extends C-parity to charged pions.
