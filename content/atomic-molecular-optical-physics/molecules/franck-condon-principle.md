---
id: atomic-molecular-optical-physics/molecules/franck-condon-principle
title: Franck-Condon principle
summary: Electronic transitions occur at fixed nuclear positions, so intensities follow vibrational wave function overlaps.
prerequisites: [atomic-molecular-optical-physics/molecules/electronic-spectra]
tags: [molecules, spectroscopy, franck-condon-factor, vibronic-transitions, harmonic-oscillator]
aliases: [principio di Franck-Condon, fattori di Franck-Condon]
references:
  - title: Franck–Condon principle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Franck%E2%80%93Condon_principle
    license: CC-BY-SA-4.0
    note: "Checked the 1926 papers of Franck and Condon, the factorized dipole integral, the Condon approximation, the mirror symmetry of absorption and fluorescence, and the use for impurities in solids."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When a molecule absorbs ultraviolet light, an electron jumps to a new state and the molecule may start to vibrate. No selection rule fixes how much: a whole progression of bands appears, some strong and some weak. In some molecules the first band carries almost all the intensity. In others the strongest band is the third or one much further up. The Franck-Condon principle explains the pattern with one idea: the electron jumps so quickly that the nuclei have no time to move.

## The idea in words

Two heavy balls are joined by a spring at its rest length. Suddenly the spring is replaced by a longer and softer one. At that instant the balls are where they were, and they are still at rest. But for the new spring this is a compressed position, so they begin to oscillate. The greater the difference between the two rest lengths, the more violent the vibration.

The change of electronic state is such a replacement. On a diagram of energy against internuclear distance, the transition is a *vertical* line, because the distance does not change while it takes place. The line starts from the middle of the lower curve and meets the upper curve at the energy that the molecule most probably reaches. James Franck proposed this argument, and Edward Condon turned it into a quantitative rule, first with classical orbits and then with quantum mechanics.

## Precise statement

In the Born-Oppenheimer approximation the state of a molecule is a product $\phi(\vec r;R)\,\chi_v(R)$, where $\phi$ is the electronic wave function, $\vec r$ stands for the positions of all the electrons, $R$ is the distance between the nuclei, and $\chi_v$ is the vibrational wave function with quantum number $v$. We leave rotation aside. One prime marks the upper state, two primes the lower one.

**Franck-Condon principle.** The intensity of the band that connects $v''$ with $v'$ is proportional to the **Franck-Condon factor**

$$
q_{v'v''}=\left|\int\chi'^*_{v'}(R)\,\chi''_{v''}(R)\,\dd R\right|^2 ,
$$

the squared overlap of the two vibrational wave functions. The number $q$ is dimensionless and lies between $0$ and $1$. At fixed $v''$ the factors add up to one:

$$
\sum_{v'}q_{v'v''}=1 ,
$$

where the sum includes the continuum of states above the dissociation energy. An absorption strength also contains one factor of the light frequency, and the power emitted in a band contains its fourth power.

## Derivation

**Factorizing the dipole integral.** The transition probability is proportional to the square of the matrix element of the electric dipole moment, $\vec d=\vec d_e(\vec r)+\vec d_n(R)$, with contributions from the electrons and the nuclei:

$$
\vec D=\int\!\!\int\phi'^*\chi'^*_{v'}\,(\vec d_e+\vec d_n)\,\phi''\chi''_{v''}\,\dd\vec r\,\dd R .
$$

At each $R$ the electronic functions $\phi'$ and $\phi''$ are orthogonal, since they are different eigenfunctions of the same electronic Hamiltonian. The term with $\vec d_n$, which does not depend on $\vec r$, therefore vanishes. In the other term, define the electronic transition moment $\vec D_e(R)=\int\phi'^*\vec d_e\,\phi''\,\dd\vec r$. Then

$$
\vec D=\int\chi'^*_{v'}(R)\,\vec D_e(R)\,\chi''_{v''}(R)\,\dd R .
$$

Up to here everything is exact within the Born-Oppenheimer picture. The **Condon approximation** consists in replacing $\vec D_e(R)$, which usually varies slowly, by its value $\vec D_e$ at a typical distance. It comes out of the integral, and $|\vec D|^2=|\vec D_e|^2\,q_{v'v''}$.

**Sum rule.** The functions $\chi'_{v'}$ are the eigenfunctions of one Hamiltonian and form a complete set. The $q_{v'v''}$ are the squared coefficients of $\chi''_{v''}$ expanded in that set, so their sum is the norm of $\chi''_{v''}$, which is one. The electronic transition has a fixed total strength, and the vibrations only distribute it among the bands.

**Mean energy.** The quantity $\sum_{v'}q_{v'v''}E'_{v'}$ is, by the same expansion, the average of the upper Hamiltonian in the state $\chi''_{v''}$: the average of the upper curve over the initial distribution, plus the initial kinetic energy. This is the exact version of the vertical line.

**Two shifted parabolas.** Suppose that both curves are harmonic, with the same angular frequency $\omega$ and reduced mass $\mu$, and that their minima are a distance $d$ apart. Let $a$ be the lowering operator of the upper oscillator, $a=(x/s+s\,\dd/\dd x)/\sqrt2$, with $x$ measured from the upper minimum and $s=\sqrt{\hbar/\mu\omega}$. The lower ground state is proportional to $e^{-(x+d)^2/2s^2}$. Differentiating it shows that $a\chi''_0=-(d/\sqrt2\,s)\,\chi''_0$. Let $c_v$ be the overlap of $\chi''_0$ with the upper state $v$. From $a\chi'_{v+1}=\sqrt{v+1}\,\chi'_v$ we obtain $\sqrt{v+1}\,c_{v+1}=-(d/\sqrt2\,s)\,c_v$. Repeated use and the sum rule give

$$
q_{v0}=e^{-S}\,\frac{S^v}{v!},\qquad S=\frac{\mu\omega d^2}{2\hbar}.
$$

This is a Poisson distribution. Its mean $S$, the **Huang-Rhys factor**, is the average number of vibrational quanta created. The energy $S\hbar\omega=\tfrac12\mu\omega^2d^2$ is just the height of the upper parabola above its minimum, at the point reached by the vertical line.

![Left: potential curves of the states X and A of carbon monoxide with the vertical transition from the ground vibrational state, which meets the upper curve at the level v = 2; the energy scale has a break. Right: calculated Franck-Condon factors for CO, filled bars, and for CN, open bars](../../../figures/atomic-molecular-optical-physics/molecules/franck-condon-co.svg)

## Worked example: carbon monoxide

Carbon monoxide absorbs in the far ultraviolet by a transition from the ground state X to a state called A. The bond length grows from $0.1128$ to $0.1235\unit{nm}$, so $d=0.0107\unit{nm}$. The vibrational wavenumber falls from $2170$ to $1518\unit{cm^{-1}}$.

**Estimate.** The reduced mass is $\mu=1.1385\times10^{-26}\unit{kg}$. The two frequencies differ, and we use the mean, $1844\unit{cm^{-1}}$, or $\omega=3.473\times10^{14}\unit{rad/s}$:

$$
S=\frac{1.1385\times10^{-26}\times3.473\times10^{14}\times(1.070\times10^{-11})^2}{2\times1.0546\times10^{-34}}=2.15 .
$$

**Better calculation.** Morse curves with the measured constants of each state can be solved numerically. The table compares the two results. It also gives the band origins from the measured vibrational constants; they agree with the observed bands within about $0.1\unit{nm}$.

| $v'$ | origin (nm) | $q$, equal parabolas | $q$, Morse curves |
|---|---|---|---|
| 0 | 154.4 | 0.117 | 0.111 |
| 1 | 151.0 | 0.251 | 0.210 |
| 2 | 147.8 | 0.269 | 0.224 |
| 3 | 144.8 | 0.193 | 0.179 |
| 4 | 142.0 | 0.103 | 0.120 |
| 5 | 139.4 | 0.044 | 0.072 |

The strongest band is $v'=2$. The vertical line agrees: at $R=0.1128\unit{nm}$ the upper Morse curve lies about $3650\unit{cm^{-1}}$ above its minimum, and the level $v'=2$ is at $3674\unit{cm^{-1}}$.

**A contrasting case.** In the violet system of CN the bond changes by only $0.0022\unit{nm}$. The same calculation gives $0.91$ for the 0–0 band and $0.08$ for its neighbour: almost no vibration is excited.

## Checks

- **Is the jump fast enough?** The transition energy of CO is about $8\unit{eV}$. The corresponding electronic time, $\hbar/E\approx8\times10^{-17}\unit s$, is about 200 times shorter than one vibration, $1/(c\tilde\omega)=1.5\times10^{-14}\unit s$.
- **No displacement.** For $d\to0$ with equal curves, $S\to0$ and only $v'=v''$ survives, because the two sets of functions coincide and are orthogonal.
- **Sum rule.** The Morse factors for CO, summed over the levels up to $v'=13$, give more than $0.999$.
- **Dimensions.** $\mu\omega d^2/\hbar$ has units $\mathrm{kg\,s^{-1}\,m^2/(J\,s)}=1$.

## Absorption and fluorescence

In a liquid or a large molecule, an excited molecule usually loses its vibrational energy before it emits. Emission then starts from $v'=0$ and is vertical too, but from the minimum of the *upper* curve. For equal parabolas the mean absorbed energy lies $S\hbar\omega$ above that of the 0–0 transition and the mean emitted energy $S\hbar\omega$ below it. Fluorescence is thus shifted to longer wavelengths by $2S\hbar\omega$ in energy, the **Stokes shift**, and its spectrum resembles the mirror image of the absorption.

## Common mistakes and limits

- **Taking the vertical line as an exact law.** It gives the maximum of a distribution. The bands on both sides exist because $\chi''_0$ has a finite width.
- **Applying the picture from the centre to excited levels.** For $v''\ge1$ the wave function has nodes and is large near the turning points. The factors then have several maxima. From $v''=1$ in CO they are $0.26$, $0.16$, $0.02$, $0.02$, $0.08$, $0.11$ for $v'=0$ to $5$.
- **Looking for it in infrared spectra.** Within one electronic state the functions $\chi_v$ are orthogonal, and the intensity comes from the *variation* of the dipole with $R$.
- **Forgetting the Condon approximation.** If $\vec D_e(R)$ varies strongly, or vanishes by symmetry at the equilibrium position, the overlap alone is not enough. Near a crossing of two electronic curves the Born-Oppenheimer product itself fails.

## Connections

The page explains the intensities of the bands whose positions are given in [electronic spectra](electronic-spectra.md). It uses the oscillator levels and Morse curves of [vibrational spectra](vibrational-spectra.md) and the separation of motions of the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md). Molecules with overlaps close to one for the 0–0 band can absorb and emit many times without changing their vibration, which makes them candidates for *laser cooling*. In solids, the same Poisson law with the same factor $S$ describes the optical bands of impurities coupled to the vibrations of the crystal.
