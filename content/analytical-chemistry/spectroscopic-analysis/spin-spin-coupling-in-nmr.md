---
id: analytical-chemistry/spectroscopic-analysis/spin-spin-coupling-in-nmr
title: "Spin-spin coupling in NMR"
summary: "The splitting of signals by neighbouring nuclei, the n + 1 rule and its limits, and coupling constants as a probe of geometry."
prerequisites: [analytical-chemistry/spectroscopic-analysis/nmr-spectroscopy]
tags: [nmr, spin-spin-coupling, multiplet, coupling-constant, karplus-curve]
aliases: [accoppiamento spin-spin, costante di accoppiamento]
references:
  - title: "High Resolution NMR Spectroscopy as a Structural and Analytical Tool for Unsaturated Lipids in Solution"
    author: "Eleni Alexandri, Raheel Ahmed, Hina Siddiqui, Muhammad I. Choudhary, Constantinos G. Tsiafoulis, Ioannis P. Gerothanassis"
    url: "https://doi.org/10.3390/molecules22101663"
    license: "CC-BY-4.0"
    note: "Vicinal couplings near 15 Hz (trans) and 10 Hz (cis) at C=C, methyl triplets with J of 6.9 to 7.5 Hz, second-order patterns at small shift differences. Karplus parameters not covered: illustrative."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At good resolution many lines of a proton spectrum turn out to be groups of finer lines. The $\mathrm{CH_3}$ signal of ethyl ethanoate is three lines, not one, and the $\mathrm{CH_2}$ signal beside it is four. The cause is that a proton feels the spins of its neighbours. A neighbour can point along the field or against it, and through the bonding electrons each choice moves the resonance slightly, one way or the other. Some molecules in the sample have the neighbour up, others down, so the signal appears in both places.

The pattern therefore says how many neighbours a proton has, and the spacing says how they are arranged in space. The [chemical shift](nmr-spectroscopy.md) tells what surroundings a proton has; **spin-spin coupling** tells what it is next to.

## How one spin reaches another

Two nuclear magnets also act on each other directly through space. In a liquid the molecules tumble quickly in all directions, and this direct interaction averages to zero. What survives passes through the bonds.

Consider two nuclei joined by one bond. The electrons have a finite probability of being *at* a nucleus, where their spin interacts strongly with the nuclear spin. An electron near the first nucleus has a slight preference for one relative orientation. The other electron of the bonding pair has the opposite spin, and carries the information to the second nucleus. Over more bonds the message is passed on from bond to bond and weakens, so that between protons it is usually negligible beyond three bonds. Exceptions occur when pi electrons or a rigid zigzag of bonds lie between them.

Two properties follow. The energy of the interaction depends on the product of the two spin components, and its strength does not depend on the applied field, because no external field is needed to produce it.

## Energy levels and the doublet

Take two protons A and X with resonance frequencies $\nu_\mathrm{A}$ and $\nu_\mathrm{X}$, in hertz, far apart from each other. Let $m_\mathrm{A}$ and $m_\mathrm{X}$, each $\pm\tfrac12$, be their spin components along the field. The energy, divided by $h$, is

$$
\frac{E}{h}=-\nu_\mathrm{A}m_\mathrm{A}-\nu_\mathrm{X}m_\mathrm{X}+J\,m_\mathrm{A}m_\mathrm{X},
$$

where $J$ is the **coupling constant**, in hertz. Flip A from $+\tfrac12$ to $-\tfrac12$ while X stays as it is. The frequency absorbed is

$$
\nu=\frac{E(-\tfrac12,m_\mathrm{X})-E(+\tfrac12,m_\mathrm{X})}{h}=\nu_\mathrm{A}-J\,m_\mathrm{X}.
$$

With $m_\mathrm{X}=\pm\tfrac12$ the signal of A becomes two lines at $\nu_\mathrm{A}\mp J/2$, separated by $J$. The two orientations of X are almost equally populated, so the lines are equally high. By the symmetry of the formula in A and X, the signal of X is split by the *same* $J$. This is the practical key to a spectrum: partners share their spacing.

## The n + 1 rule

Now let A have $n$ equivalent neighbours of spin $\tfrac12$, all with the same $J$. Then $m_\mathrm{X}$ is replaced by the sum $M=\sum m_i$. If $k$ of the neighbours are down, $M=\tfrac n2-k$, with $k=0,1,\dots,n$. There are $n+1$ different values, hence **$n+1$ lines** spaced by $J$. The number of ways of choosing which $k$ are down gives the relative heights:

$$
\binom{n}{k}=\frac{n!}{k!\,(n-k)!}.
$$

One neighbour gives a doublet $1:1$, two a triplet $1:2:1$, three a quartet $1:3:3:1$, and six a septet $1:6:15:20:15:6:1$. The heights add up to $2^n$, the total number of arrangements, as they must. For $n=0$ there is a single line, a singlet.

Equivalent protons do not split *one another*: the three protons of a methyl group are coupled, but no transition frequency depends on that coupling. This is why propanone, with six equivalent protons, gives one sharp line.

![Left: computed quartet of a CH2 group with three neighbours, heights 1, 3, 3, 1, and triplet of the CH3 group with two neighbours, heights 1, 2, 1, both with spacing J of 7 Hz. Right: illustrative Karplus curve, about 2.8 Hz at 60 degrees and 10.3 Hz at 180 degrees.](../../../figures/analytical-chemistry/spectroscopic-analysis/ethyl-multiplets-and-karplus-curve.svg)

When the neighbours are of different kinds the rule is applied once for each kind. A proton with one neighbour at $J_1=15\unit{Hz}$ and another at $J_2=6\unit{Hz}$ is a doublet of doublets, four lines of equal height at $\pm10.5$ and $\pm4.5\unit{Hz}$ from the centre. If $J_1$ and $J_2$ happened to be equal, the middle lines would coincide and the $1:2:1$ triplet would return.

## Worked example: an isopropyl group

A signal of area 6 is a doublet with spacing 6.5 Hz, and one of area 1 is a septet with the same spacing. The doublet means one neighbour, the septet six equivalent neighbours. Six equivalent protons split by a single one, with a common $J$, are the two methyl groups of $\mathrm{CH(CH_3)_2}$. An ethyl group would instead give a triplet of area 3 and a quartet of area 2.

Is a splitting really a coupling, or are the two lines signals of different protons? Change the magnet. At 400 MHz a spacing of 6.5 Hz is $6.5/400=0.016$ ppm, at 800 MHz it is 0.008 ppm. A coupling stays constant in hertz, while a difference of chemical shifts stays constant in ppm.

## Coupling constants and geometry

A coupling through three bonds, $\mathrm{H{-}C{-}C{-}H}$, is called **vicinal** and written $^3J$. It depends on the dihedral angle $\varphi$ between the two $\mathrm{C{-}H}$ bonds, because the spin information passes best when the bonds are parallel or antiparallel and their orbitals overlap well, and worst when they are perpendicular. The dependence is described by the **Karplus relation**

$$
^3J(\varphi)=A\cos^2\varphi+B\cos\varphi+C ,
$$

with $A$, $B$ and $C$ in hertz, fitted to compounds of known geometry. The figure uses the illustrative values $A=7.8$, $B=-1.1$ and $C=1.4\unit{Hz}$. For two protons anti to each other ($180^\circ$) they give $7.8+1.1+1.4=10.3\unit{Hz}$, and for a gauche pair ($60^\circ$) $1.95-0.55+1.4=2.8\unit{Hz}$. In a six-membered ring in the chair form, a large coupling of about 10 Hz therefore indicates two axial neighbours, and a small one of a few hertz a pair with at least one equatorial proton.

In a freely turning ethyl group only an average is seen. Three staggered forms of equal weight would give $(2\times2.8+10.3)/3=5.3\unit{Hz}$. Methyl triplets in real chains have $J$ near 7 Hz, so the curve has the right size but not the right number. The parameters depend on the substituents, and must be taken from compounds similar to the one studied.

Across a double bond the angle is fixed at $0^\circ$ (*cis*) or $180^\circ$ (*trans*). Typical values are about 10 and 15 Hz, and the difference is one of the standard ways to tell the two isomers apart when both alkene carbons carry one hydrogen.

## Where the rule fails

The $n+1$ rule assumes that the distance between the signals, $\Delta\nu=|\nu_\mathrm{A}-\nu_\mathrm{X}|$ in hertz, is much larger than $J$. When it is not, the two spins no longer flip independently and the spectrum is **second order**. For two coupled protons an exact calculation still gives four lines, but with unequal heights:

$$
\frac{\text{outer}}{\text{inner}}=\frac{R-J}{R+J},\qquad R=\sqrt{(\Delta\nu)^2+J^2}.
$$

For $J=10\unit{Hz}$ and $\Delta\nu=100\unit{Hz}$, $R=100.5\unit{Hz}$ and the ratio is 0.82: two doublets that lean towards each other. For $\Delta\nu=10\unit{Hz}$, $R=14.1\unit{Hz}$ and it is 0.17. In the limit $\Delta\nu\to0$ the outer lines vanish and the inner ones merge into a singlet, in agreement with the statement that equivalent protons show no splitting. In the opposite limit the ratio tends to 1 and the simple doublets return.

Since $\Delta\nu$ grows with the field and $J$ does not, a stronger magnet makes spectra simpler.

## Common mistakes

- **Counting the protons of the signal itself.** The multiplicity counts neighbours; the area counts the protons that give the signal.
- **Expecting every OH proton to split its neighbours.** Acidic protons that exchange quickly between molecules do not stay long enough to split their neighbours, and often give a broad singlet.
- **Adding inequivalent neighbours blindly.** The rule with $n=n_1+n_2$ holds only if the coupling constants are equal, or too close to be resolved.
- **Applying $n+1$ to other spins.** A nucleus of spin $I$ has $2I+1$ orientations, so $n$ of them give $2nI+1$ lines: one deuterium, with $I=1$, makes a $1:1:1$ triplet.

## Connections

This page adds to [NMR spectroscopy](nmr-spectroscopy.md) the information on which nuclei are close in the network of bonds. The next step, *carbon-13 and two-dimensional NMR*, uses the coupling between carbon and hydrogen: it is first removed, to simplify carbon spectra, and then exploited to draw maps of connected atoms. Dihedral angles from $^3J$ also test the ideas on [conformations of alkanes](../../organic-chemistry/structure-of-organic-molecules/conformations-of-alkanes.md).
