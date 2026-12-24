---
id: analytical-chemistry/spectroscopic-analysis/nmr-spectroscopy
title: "NMR spectroscopy"
summary: "Nuclear spins in a magnetic field, shielding and the chemical shift, and what the number, position and area of proton signals say about a molecule."
prerequisites: [organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups, nuclear-physics/nuclear-properties/nuclear-spin]
tags: [nmr, chemical-shift, shielding, structure-determination, spectroscopy]
aliases: [spettroscopia NMR, risonanza magnetica nucleare, spostamento chimico]
references:
  - title: "High Resolution NMR Spectroscopy as a Structural and Analytical Tool for Unsaturated Lipids in Solution"
    author: "Eleni Alexandri, Raheel Ahmed, Hina Siddiqui, Muhammad I. Choudhary, Constantinos G. Tsiafoulis, Ioannis P. Gerothanassis"
    url: "https://doi.org/10.3390/molecules22101663"
    license: "CC-BY-4.0"
    note: "Spin 1/2, gyromagnetic ratio and abundance of the proton; TMS as zero of the shift scale; deuterated solvents; areas proportional to protons after full relaxation. Usual shift ranges not checked here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A proton in a magnetic field behaves like a tiny magnet with two allowed orientations, and radio waves of exactly the right frequency can turn it from one to the other. That frequency is set by the field *at the nucleus*, and the electrons around the nucleus change this field by a few parts per million. A proton next to an oxygen atom therefore answers at a slightly different frequency from a proton in a methyl group. **Nuclear magnetic resonance (NMR) spectroscopy** measures these small differences. In effect every kind of hydrogen in a molecule reports its own electronic surroundings, and does so with a signal whose area counts the nuclei.

Three questions are put to a proton spectrum on this page: how many signals there are, where they lie, and how large they are. A fourth, how each signal is split into finer lines, belongs to *spin-spin coupling in NMR*.

## Two levels in a magnetic field

A nucleus with [spin](../../nuclear-physics/nuclear-properties/nuclear-spin.md) quantum number $I$ has a magnetic moment $\vec\mu=\gamma\vec I$, where $\gamma$ is its **gyromagnetic ratio**, in $\mathrm{rad\,s^{-1}\,T^{-1}}$. In a field $B$ along $z$ its energy is

$$
E=-\mu_z B=-\gamma\hbar M_I B ,
$$

with $M_I=-I,\dots,I$. The proton has $I=\tfrac12$ and so two levels, $M_I=+\tfrac12$ and $M_I=-\tfrac12$. Their separation is

$$
\Delta E=\gamma\hbar B .
$$

Radiation of frequency $\nu$ is absorbed when $h\nu=\Delta E$. Since $\hbar=h/2\pi$, Planck's constant cancels:

$$
\nu=\frac{\gamma B}{2\pi}.
$$

Dimensions agree: $\mathrm{(rad\,s^{-1}\,T^{-1})\times T}$ is a frequency. For the proton $\gamma=2.675\times10^8\unit{rad\,s^{-1}\,T^{-1}}$, so in a magnet of $9.40\unit{T}$ the resonance lies at $400\unit{MHz}$, in the radio range. Chemists usually name a spectrometer by this proton frequency.

Nuclei with $I=0$, such as $\mathrm{^{12}C}$ and $\mathrm{^{16}O}$, have no magnetic moment and give no signal. The common elements of organic molecules other than hydrogen are therefore mostly silent, which keeps proton spectra simple.

## Why the signal is weak

The two levels are extremely close. At $9.40\unit{T}$, $\Delta E=2.65\times10^{-25}\unit{J}$, or $0.160\unit{J/mol}$, while $k_\mathrm{B}T$ at $298\unit{K}$ is $4.12\times10^{-21}\unit{J}$. The Boltzmann ratio of the populations is $e^{-\Delta E/k_\mathrm{B}T}$, and because the exponent is only $6.4\times10^{-5}$ the relative excess in the lower level is

$$
\frac{N_\text{low}-N_\text{high}}{N_\text{low}+N_\text{high}}\approx\frac{\Delta E}{2k_\mathrm{B}T}=3.2\times10^{-5}.
$$

About 32 protons in every million make the net magnetisation that is observed; the others cancel in pairs. This is why NMR needs far more substance than *mass spectrometry*, and why strong magnets help: the excess grows in proportion to $B$.

A modern instrument does not scan the frequency. A short radio pulse excites all the protons at once, the tipped magnetisation precesses and induces a decaying voltage in a coil, and a Fourier transform turns this decay into a spectrum. Many repetitions are added to bring the signal out of the noise.

## Shielding and the chemical shift

The applied field $B_0$ makes the electrons of the molecule circulate, and their currents produce a small extra field proportional to $B_0$. The nucleus feels

$$
B=B_0(1-\sigma),\qquad \nu=\frac{\gamma B_0}{2\pi}(1-\sigma),
$$

where $\sigma$, a pure number, is the **shielding constant**. More electron density around a proton usually means larger $\sigma$ and a lower frequency.

Because $\nu$ depends on the magnet, a frequency in hertz would be useless in a table. The position is given instead relative to a reference compound, tetramethylsilane (TMS), $\mathrm{Si(CH_3)_4}$, by the **chemical shift**

$$
\delta=\frac{\nu-\nu_\text{ref}}{\nu_\text{ref}}\times10^{6}\ \text{(in ppm)} .
$$

Insert the expression for $\nu$ in both places. The factor $\gamma B_0/2\pi$ cancels, leaving

$$
\delta=\frac{\sigma_\text{ref}-\sigma}{1-\sigma_\text{ref}}\times10^{6}\approx(\sigma_\text{ref}-\sigma)\times10^{6},
$$

since $\sigma_\text{ref}\ll1$. The shift is thus independent of the field, and it *increases* when shielding *decreases*. Spectra are drawn with $\delta$ growing to the left. The twelve equivalent protons of TMS are more shielded than most others in organic compounds, so TMS gives one sharp line at the right-hand end, defined as $\delta=0$.

## What moves a signal

- **Electronegative neighbours.** Oxygen or a halogen draws electron density away from the $\mathrm{C{-}H}$ bonds nearby and deshields the protons. The effect fades within a few bonds.
- **Circulating pi electrons.** In a benzene ring the induced current adds to the applied field outside the ring, where the hydrogens are. Ring protons appear near 7 ppm, further left than electronegativity alone would suggest. See *aromaticity*.
- **Carbonyl groups.** An aldehyde proton combines an electron-poor carbon with the anisotropic field of the $\mathrm{C{=}O}$ bond and lies between about 9 and 10 ppm.
- **Hydrogen bonding and exchange.** Protons on oxygen or nitrogen have shifts that depend on concentration, temperature and solvent, and their lines are often broad. Shaking the solution with $\mathrm{D_2O}$ replaces exchangeable $\mathrm{H}$ by $\mathrm{D}$, and their signal disappears.

![Top: usual ranges of proton shifts, from carboxylic acids and aldehydes on the left to alkyl groups on the right. Bottom: schematic spectrum of methoxypropanone, with three lines at 4.0, 3.4 and 2.2 ppm; the dashed integral rises in steps of 2, 3 and 3.](../../../figures/analytical-chemistry/spectroscopic-analysis/proton-shift-ranges-and-integral.svg)

The ranges in the figure are guides, not limits: two electron-withdrawing groups on the same carbon push a signal beyond its usual band.

## Counting signals and areas

Protons that are **chemically equivalent**, that is, exchanged by a symmetry of the molecule or by a rapid motion such as the rotation of a methyl group, have the same shift and give one signal. The number of signals is the number of different kinds of proton, apart from accidental overlap. Benzene gives one signal, and so does propanone.

The area of a signal is proportional to the number of nuclei behind it, provided that the spins return to equilibrium between pulses. The spectrometer draws it as an **integral**, a curve that climbs by a step at each signal. Only ratios of steps have meaning: steps of 1 and 1.5 may be 2 H and 3 H, or 4 H and 6 H. The molecular formula settles which.

## Worked examples

**A small structure.** A compound $\mathrm{C_4H_8O_2}$ shows three unsplit signals at 4.0, 3.4 and 2.2 ppm with areas $2:3:3$. The sum $2+3+3=8$ matches the formula. The line at 3.4 ppm with 3 H fits a methyl group on oxygen, and the one at 2.2 ppm a methyl group next to a carbonyl. The remaining $\mathrm{CH_2}$ must stand between the two, and being deshielded by both it lies furthest to the left. The structure is methoxypropanone, $\mathrm{CH_3OCH_2COCH_3}$. Its isomer ethyl ethanoate would also give three signals of areas $2:3:3$, but one of its methyl groups would lie near 1.3 ppm.

**Hertz and ppm.** On a $400\unit{MHz}$ instrument the line at 3.40 ppm lies $3.40\times400=1360\unit{Hz}$ above TMS. At $600\unit{MHz}$ the distance is $2040\unit{Hz}$, but the shift is still 3.40 ppm. Two lines 0.05 ppm apart are separated by 20 Hz on the first instrument and 30 Hz on the second, which is the other reason to pay for a stronger magnet.

**Amounts in a mixture.** A solution contains propanone (one line, 6 H) and benzene (one line, 6 H) with areas $1.00:0.25$. Both have six protons, so the molar ratio is $4:1$. If the second compound were TMS, with 12 H, the ratio would be $(1.00/6):(0.25/12)=8:1$. No calibration curve for each substance is needed, unlike in *UV-visible spectroscopy*.

## Common mistakes and limits

- **Reading height instead of area.** A broad line can be low and still stand for more protons than a sharp one.
- **Taking the shift for a frequency.** It is a ratio. Differences in ppm must be multiplied by the spectrometer frequency in MHz to become hertz.
- **Forgetting the solvent.** Samples are dissolved in deuterated solvents such as $\mathrm{CDCl_3}$, so that the solvent does not swamp the spectrum; the small remainder of undeuterated solvent still gives a weak line, near 7.26 ppm for chloroform.
- **Expecting separate signals from fast exchange.** Nuclei that swap places quickly compared with their frequency difference appear as one averaged line.
- **Pulsing too fast.** Slowly relaxing protons are then partly saturated and their areas are too small.
- **Different samples.** Unpaired electrons shift and broaden lines strongly, and solids give broad spectra unless special techniques are used.

## Connections

This page builds on the energy levels of [nuclear spin](../../nuclear-physics/nuclear-properties/nuclear-spin.md) and on the families of [organic molecules and functional groups](../../organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups.md). The splitting of signals by neighbouring nuclei is the subject of *spin-spin coupling in NMR*, and the same principles applied to carbon lead to *carbon-13 and two-dimensional NMR*. With a field that varies in space the resonance frequency tells position instead of structure, which is the idea of [magnetic resonance imaging](../../medical-physics/medical-physics/magnetic-resonance-imaging.md).
