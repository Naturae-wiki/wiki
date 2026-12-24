---
id: atomic-molecular-optical-physics/molecules/electronic-spectra
title: Electronic spectra
summary: Spectra from transitions between electronic states of a molecule, with vibrational and rotational structure.
prerequisites: [atomic-molecular-optical-physics/molecules/vibrational-spectra, atomic-molecular-optical-physics/molecules/rotational-spectra]
tags: [molecules, spectroscopy, band-spectra, band-head, selection-rules]
aliases: [spettri elettronici, spettri a bande]
references:
  - title: Vibronic spectroscopy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vibronic_spectroscopy
    license: CC-BY-SA-4.0
    note: "Checked the absence of a rule on v, the P, Q and R branches, the parabola of line positions, the band head, progressions from v = 0, and the shrinking spacing towards dissociation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An atom emits sharp, separate lines. A molecule, seen through a modest spectroscope in the visible or ultraviolet, shows *bands*: strips of light with one sharp edge that fade gradually on the other side. At high resolution each strip dissolves into hundreds of fine lines. These spectra arise when an electron passes from one state of the molecule to another. The nuclei cannot stay indifferent to such a change, so the vibration and the rotation change too, and each electronic jump becomes a whole system of bands. From it one can read the bond length and the stiffness of the bond in both states.

## The idea in words

In the Born-Oppenheimer picture each electronic state of a diatomic molecule has its own potential curve, with its own depth, width and equilibrium distance. Each curve carries a ladder of vibrational levels, and each vibrational level a finer ladder of rotational levels. An electronic transition connects a rung of one double ladder with a rung of another.

The three energies have very different sizes. The electronic jump, a few electronvolts, decides the region of the spectrum. The vibrational quanta, from some hundredths to some tenths of an electronvolt, decide which band we look at. The spacings of the rotational levels, usually thousandths of an electronvolt or less, place the lines within the band.

The sharp edge has a simple cause. The bond length usually changes in the transition, so the rotational levels have different spacings above and below. The lines of one branch then draw closer and closer, stop, and turn back. Where they turn, many lines pile up.

![Left: the lowest vibrational levels of the states X and B of CN and three of the emission bands between them, with a break in the energy scale. Right: calculated positions of the rotational lines of the 0-0 band against the line index m; the P branch, squares, turns back at the band head](../../../figures/atomic-molecular-optical-physics/molecules/cn-violet-band.svg)

## Precise statement

One prime marks the upper electronic state and two primes the lower one. In each state the energy divided by $hc$, with $h$ the Planck constant and $c$ the speed of light, is the sum of three terms in $\mathrm{cm^{-1}}$:

$$
\tilde T=\tilde T_e+\tilde\omega\left(v+\tfrac12\right)-\tilde\omega x_e\left(v+\tfrac12\right)^2+\tilde B_vJ(J+1).
$$

Here $\tilde T_e$ is the height of the minimum of the potential curve, zero for the ground state, $v$ and $J$ are the vibrational and rotational quantum numbers, $\tilde\omega$ and $\tilde\omega x_e$ the vibrational constants, and $\tilde B_v$ the rotational constant in the vibrational state $v$. It is written $\tilde B_v=\tilde B_e-\alpha_e(v+\tfrac12)$, where $\tilde B_e$ belongs to the equilibrium distance and $\alpha_e$ is a small measured constant.

A line has the wavenumber $\tilde\nu=\tilde T'-\tilde T''$. All the lines with the same pair $v'$, $v''$ form the band $v'$–$v''$. The value of the first three terms alone, without rotation, is the **band origin** $\tilde\nu_0$.

**Electronic states** of a diatomic molecule are labelled by $\Lambda$, the magnitude of the orbital angular momentum of the electrons along the axis in units of $\hbar$. States with $\Lambda=0,1,2$ are called $\Sigma,\Pi,\Delta$. A superscript in front gives $2S+1$, with $S$ the total electron spin. The ground state is called X, and the others usually A, B, C and so on.

**Selection rules** for electric dipole transitions:

- $\Delta\Lambda=0,\pm1$, and $\Delta S=0$ in light molecules.
- $\Delta J=0,\pm1$, except that $J=0\to0$ never occurs and that $\Delta J=0$ is absent between two $\Sigma$ states.
- No restriction on $v'-v''$.

The reflection symmetry of the electronic functions, and for two equal nuclei their behaviour under inversion, add further rules that are not needed here.

## Derivation

**The vibrational rule disappears.** Within one electronic state the rule $\Delta v=\pm1$ came from the orthogonality of the functions of *one* oscillator. The levels $v'$ and $v''$ belong to two different curves. Their wave functions are not orthogonal to each other, so any pair can be connected. How strongly is the subject of the *Franck-Condon principle*.

**The electronic rules.** The dipole operator depends on the positions of the electrons. It does not act on spin, hence $\Delta S=0$ as long as the coupling of spin and orbit is weak. When all the electrons are turned by an angle $\varphi$ about the axis, the wave functions are multiplied by $e^{\pm\mathrm i\Lambda\varphi}$. The component of the dipole along the axis does not change, and the transverse ones combine into parts that acquire $e^{\pm\mathrm i\varphi}$. The integral over $\varphi$ vanishes unless the phases cancel, which leaves $\Delta\Lambda=0$ or $\pm1$.

**Rotational lines.** For the **R branch**, $J'=J+1$, and for the **P branch**, $J'=J-1$, where $J$ belongs to the lower state. Define the line index $m=J+1$ for R and $m=-J$ for P. In the R branch the rotational terms are $\tilde B'm(m+1)-\tilde B''m(m-1)$. In the P branch, with $J=-m$, they are $\tilde B'(J-1)J-\tilde B''J(J+1)$, which gives the same expression in $m$. A single formula thus covers both:

$$
\tilde\nu=\tilde\nu_0+(\tilde B'+\tilde B'')\,m+(\tilde B'-\tilde B'')\,m^2,\qquad m=\pm1,\pm2,\dots
$$

If $\tilde B'$ and $\tilde B''$ were equal, this would be a series of equidistant lines on both sides of the origin.

**Band head.** The formula is a parabola in $m$, known as the Fortrat parabola. Treating $m$ as continuous and setting $\dd\tilde\nu/\dd m=0$,

$$
m_h=-\frac{\tilde B'+\tilde B''}{2(\tilde B'-\tilde B'')},\qquad
\tilde\nu_h-\tilde\nu_0=-\frac{(\tilde B'+\tilde B'')^2}{4(\tilde B'-\tilde B'')}.
$$

If the bond is shorter in the upper state, $\tilde B'>\tilde B''$. The head is then in the P branch, on the long-wavelength side, and the band fades toward the violet. If the bond is longer in the upper state, which is common for absorption from the ground state, the head is in the R branch and the band fades toward the red.

## Worked example: the violet system of CN

The molecule CN emits violet light in flames, electric arcs and comets, in transitions between the states B and X, both $^2\Sigma$. The measured constants, in $\mathrm{cm^{-1}}$, are:

| State | $\tilde T_e$ | $\tilde\omega$ | $\tilde\omega x_e$ | $\tilde B_e$ | $\alpha_e$ |
|---|---|---|---|---|---|
| X | $0$ | $2068.6$ | $13.09$ | $1.8997$ | $0.0174$ |
| B | $25\,752.0$ | $2163.9$ | $20.2$ | $1.9730$ | $0.023$ |

**Origin of the 0–0 band.** The zero-point terms are $1081.95-5.05=1076.90$ for B and $1034.30-3.27=1031.03$ for X. Therefore $\tilde\nu_0=25\,752.0+1076.9-1031.0=25\,797.9\unit{cm^{-1}}$, or $387.63\unit{nm}$.

**Head.** With $\tilde B'=1.973-0.0115=1.9615$ and $\tilde B''=1.8997-0.0087=1.8910$, the formulas give $m_h=-27.3$ and $\tilde\nu_h-\tilde\nu_0=-(3.8525)^2/(4\times0.0705)=-52.6\unit{cm^{-1}}$. The head is formed by the lines around $J=27$, at $25\,745.2\unit{cm^{-1}}$. This is $388.42\unit{nm}$ in vacuum and $388.31\unit{nm}$ in air. The band edge is observed at $388.3\unit{nm}$.

**Other bands.** The same calculation puts the head of the 1–1 band at $387.1\unit{nm}$ and that of the 0–1 band at $421.6\unit{nm}$. They are observed at $387.1$ and $421.5\unit{nm}$. Bands with the same $v'-v''$ lie close together and form a *sequence*.

**Bond lengths.** From $\tilde B_e$ and the reduced mass, $r_e=0.1172\unit{nm}$ in X and $0.1150\unit{nm}$ in B. The excited state has the shorter and stiffer bond, in agreement with the direction in which the band fades.

## Absorption, emission and continua

In absorption a cold gas starts almost only from $v''=0$. One then sees a *progression*, the bands $v'=0,1,2,\dots$, whose spacing gives the vibrational constants of the *upper* state. In emission from a given $v'$ the spacing gives those of the *lower* state.

The spacings within a progression shrink with $v'$ because of the anharmonicity. They tend to zero at the energy at which the upper state dissociates. Beyond it the atoms fly apart with any kinetic energy, and the absorption is continuous. The place where bands give way to a continuum is one of the direct ways to measure a dissociation energy, provided one knows in which states the separated atoms are left.

After absorption, an excited molecule may return with $\Delta S=0$ by **fluorescence**, often within nanoseconds. If it first passes to a state with a different spin, the emission is forbidden by the rule on $S$ and slow. This is **phosphorescence**, which can last from microseconds to many seconds.

## Checks

- **Sizes.** For CN the three scales are $25\,752$, $2068.6$ and $1.9\unit{cm^{-1}}$, that is $3.19\unit{eV}$, $0.256\unit{eV}$ and $0.24\unit{meV}$, in the order expected from the masses.
- **Equal bonds.** For $\tilde B'\to\tilde B''$ the head moves to infinite $m$. No head is then seen, as in pure rotational spectra.
- **Link with infrared bands.** If both states are vibrational levels of the same curve, with $\tilde B'=\tilde B_1$ and $\tilde B''=\tilde B_0$, the formula in $m$ reproduces the P and R branches of the vibrational spectrum.

## Common mistakes

- **Taking the head for the origin.** The bright edge is where lines pile up. The origin lies elsewhere, here $53\unit{cm^{-1}}$ away, in the gap between the first line of the P branch and the first of the R branch.
- **Requiring a permanent dipole.** An electronic transition needs a dipole *integral between two different states*. $\mathrm{N_2}$ and $\mathrm{O_2}$, which have no ordinary infrared or microwave dipole spectrum, have rich electronic spectra.
- **Expecting a missing line in every band.** The central gap exists between $\Sigma$ states. When $\Lambda$ changes there is also a **Q branch**, with $\Delta J=0$.
- **Trusting the simple formula at all $J$.** Centrifugal stretching has been left out, and so has the electron spin, which splits each line of CN into close components. In this case $J$ stands for the angular momentum without the spin.

## Connections

The page combines the [vibrational](vibrational-spectra.md) and [rotational](rotational-spectra.md) structures, both consequences of the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md). The positions of the bands are explained here, and their intensities by the *Franck-Condon principle*. The [stimulated emission](../../optics/lasers/stimulated-emission.md) of light between two electronic states of a molecule is the basis of the nitrogen and dye lasers.
