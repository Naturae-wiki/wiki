---
id: analytical-chemistry/spectroscopic-analysis/infrared-spectroscopy
title: "Infrared spectroscopy"
summary: "Bond vibrations as fingerprints of functional groups, characteristic wavenumbers from force constants and reduced masses, and Fourier-transform instruments."
prerequisites: [organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups, atomic-molecular-optical-physics/molecules/vibrational-spectra]
tags: [spectroscopy, infrared, functional-groups, molecular-vibrations, fourier-transform]
aliases: ["Spettroscopia infrarossa", "Spettroscopia IR", "Spettroscopia FTIR"]
references:
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bond energies: single, double and triple bonds between the same atoms grow stronger, and C=O has several hundred kJ/mol. Band positions and force constants are not in this source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shine infrared light on propanone and most of it passes, but near $1715\unit{cm^{-1}}$ a large part is absorbed. Other saturated open-chain ketones do the same at almost the same place, whatever the length of their chains. An infrared spectrum is therefore a quick test for [functional groups](../../organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups.md): it says which kinds of bond are present, and often, just as usefully, which are absent.

## Why a bond has its own place in the spectrum

The page on [vibrational spectra](../../atomic-molecular-optical-physics/molecules/vibrational-spectra.md) treats a diatomic molecule as two masses on a spring. A molecule of $N$ atoms has many coupled springs, and vibrates in $3N-6$ *normal modes* ($3N-5$ if it is linear). In each mode all atoms oscillate at one frequency, so in principle a vibration belongs to the whole molecule.

In practice some modes are nearly private to one bond. This happens when the bond would, by itself, vibrate at a frequency far from those of its neighbours. A pendulum attached weakly to another of very different length hardly disturbs it; two equal ones exchange energy freely. Bonds to hydrogen are special because hydrogen is light, double and triple bonds because they are stiff. Their stretching modes stay near a characteristic wavenumber from one molecule to the next. The C–C, C–N and C–O single bonds of a skeleton have similar masses and stiffness, so they mix into modes spread over many atoms.

## The wavenumber from stiffness and mass

For a stretching mode localised on the bond between atoms of masses $m_1$ and $m_2$, let $x$ be the extension and $k$ the **force constant** in $\mathrm{N/m}$. The restoring force $-kx$ acts on one atom and its opposite on the other, so their accelerations are $-kx/m_1$ and $+kx/m_2$ along the bond. The extension is the difference of the two displacements, hence

$$
\frac{\dd^2x}{\dd t^2}=-k\left(\frac1{m_1}+\frac1{m_2}\right)x=-\frac k\mu\,x,\qquad \mu=\frac{m_1m_2}{m_1+m_2}.
$$

This is a harmonic oscillation of frequency $\sqrt{k/\mu}/2\pi$. The light absorbed in the step from the lowest level to the next has the same frequency. Dividing by the speed of light $c$ gives the **wavenumber**, the number of waves per unit length:

$$
\tilde\nu=\frac1\lambda=\frac1{2\pi c}\sqrt{\frac k\mu}.
$$

With $c$ in $\mathrm{cm/s}$, $\tilde\nu$ comes out in $\mathrm{cm^{-1}}$. The usual organic spectrum covers $4000$ to $400\unit{cm^{-1}}$, wavelengths from $2.5$ to $25\unit{\mu m}$.

Two trends follow. At equal mass, a stiffer bond absorbs at higher wavenumber. At equal stiffness, lighter atoms do. The force constants in the table are rounded, typical values; the wavenumbers are calculated from them.

| Bond | $k$ (N/m) | $\mu$ (u) | $\tilde\nu$ ($\mathrm{cm^{-1}}$) |
|---|---|---|---|
| O–H | 750 | 0.948 | 3664 |
| C–H | 480 | 0.930 | 2960 |
| C≡C | 1550 | 6.000 | 2094 |
| C=O | 1200 | 6.856 | 1724 |
| C=C | 950 | 6.000 | 1639 |
| C–C | 450 | 6.000 | 1128 |

![Stretching wavenumber calculated from the harmonic formula against the force constant, for three pairs of atoms. For two carbon atoms the points of the single, double and triple bond climb along one curve as the bond stiffens. The C–H and C–D bonds have the same force constant, and only the mass lowers the second (dashed curve). The numbers are wavenumbers in reciprocal centimetres.](../../../figures/analytical-chemistry/spectroscopic-analysis/stretching-wavenumber-and-force-constant.svg)

Bending changes an angle, which costs less energy than stretching a bond by a comparable distance. Bending modes therefore lie lower than the stretches of the same atoms: the bends of $\mathrm{CH_2}$ and $\mathrm{CH_3}$ groups are found roughly between $1470$ and $1350\unit{cm^{-1}}$, C–H stretches around $3000\unit{cm^{-1}}$.

## Reading a spectrum

Spectra are often plotted as transmittance, the fraction of light that passes, against a wavenumber that decreases to the right. Absorption bands then point downwards. The regions follow from the formula, and the ranges below are approximate.

| Region ($\mathrm{cm^{-1}}$) | Vibration | What to look for |
|---|---|---|
| 3650–3200 | O–H, N–H stretch | broad for hydrogen-bonded alcohols; one or two bands for NH, $\mathrm{NH_2}$ |
| 3300–2500 | O–H stretch of carboxylic acids | very broad, overlapping C–H |
| 3300–2850 | C–H stretch | near 3300 on a triple bond, 3100–3000 on a double bond or ring, 3000–2850 on saturated carbon |
| 2260–2100 | C≡N, C≡C stretch | an otherwise nearly empty region |
| 1820–1630 | C=O stretch | usually among the strongest bands; amides at the lower end |
| 1680–1600 | C=C stretch | weak to medium |
| 1300–1000 | C–O stretch | strong, but in a crowded region |

Below about $1500\unit{cm^{-1}}$ lies the **fingerprint region**, full of bends and mixed skeletal modes. Few of its bands can be assigned by inspection, but the pattern as a whole is very specific, and comparison with a reference spectrum recorded in the same way can identify a substance.

**Intensity** is a second clue. A mode absorbs only if it changes the electric dipole moment of the molecule, and the intensity grows with the square of that change. The C=O bond is strongly polar and its stretch is intense. The C=C stretch is weaker, and in a molecule where the bond lies on a centre of symmetry, such as *trans*-but-2-ene, it is absent from the infrared spectrum. A missing band is thus not always a missing bond.

**Shifts** carry information on the surroundings. A [hydrogen bond](../../general-chemistry/chemical-bonding/hydrogen-bonding.md) weakens the O–H bond, which lowers its stretching wavenumber; it also exposes different molecules to different surroundings, which contributes to the breadth of the band. In an amide the nitrogen shares its lone pair with the carbonyl group, giving C=O some single-bond character. Its band falls to about $1690$–$1630\unit{cm^{-1}}$, while saturated esters absorb near $1740\unit{cm^{-1}}$.

## Worked examples

**A force constant from a band.** Take the carbonyl band at $1715\unit{cm^{-1}}$ and treat C=O as isolated. With $\mu=6.856\unit u=1.1385\times10^{-26}\unit{kg}$,

$$
k=\mu(2\pi c\tilde\nu)^2=1.1385\times10^{-26}\,\big(2\pi\times2.998\times10^{10}\times1715\big)^2\unit{N/m}\approx1.19\times10^3\unit{N/m}.
$$

One mole of such photons carries $N_\text Ahc\tilde\nu=20.5\unit{kJ/mol}$, far less than the bond energy of several hundred $\mathrm{kJ/mol}$. The light excites the vibration and does not break the bond.

**Two isomers.** A liquid has the formula $\mathrm{C_3H_6O}$ and is either propanone or prop-2-en-1-ol, $\mathrm{CH_2{=}CHCH_2OH}$. The first should show a strong band near $1715\unit{cm^{-1}}$ and nothing strong between $3600$ and $3200\unit{cm^{-1}}$. The second should show a broad O–H band around $3300\unit{cm^{-1}}$, a C=C band near $1645\unit{cm^{-1}}$ and no carbonyl band. One glance decides, although the two have the same formula and mass.

## Fourier-transform instruments

Older spectrometers dispersed the light and measured one narrow interval at a time. Most present instruments use a Michelson interferometer. A beam splitter divides the light of a hot source between a fixed and a moving mirror, and the two beams recombine, pass through the sample and reach the detector. Moving the mirror by $d$ changes the optical path difference by $\delta=2d$ (in air, at normal incidence).

Light of a single wavenumber gives a signal proportional to $1+\cos(2\pi\tilde\nu\delta)$. For a source with spectral distribution $B(\tilde\nu)$, as modified by the sample and the instrument, the part of the signal that varies is

$$
I(\delta)=\int_0^\infty B(\tilde\nu)\cos(2\pi\tilde\nu\delta)\,\dd\tilde\nu .
$$

This record is the **interferogram**. A cosine Fourier transform recovers $B$. Dividing the result with the sample by the result without it gives the transmittance, and removes most of the absorption by water vapour and carbon dioxide in the instrument if their amounts have not changed.

Two lines can be told apart if their cosines get out of step within the scan, so the resolution is about $1/\delta_\text{max}$. A path difference of $0.5\unit{cm}$, a mirror travel of $0.25\unit{cm}$, gives about $2\unit{cm^{-1}}$. The method collects all wavenumbers at once and needs no narrow slit, which gives a better signal in the same time when the noise comes mainly from the detector.

## Check: replacing hydrogen by deuterium

Isotopic substitution leaves the electrons, and hence $k$, practically unchanged. The formula predicts a ratio

$$
\frac{\tilde\nu_\mathrm{CD}}{\tilde\nu_\mathrm{CH}}=\sqrt{\frac{\mu_\mathrm{CH}}{\mu_\mathrm{CD}}}=\sqrt{\frac{0.9297}{1.7246}}=0.734,
$$

so a C–H stretch at $2960\unit{cm^{-1}}$ should move to about $2173\unit{cm^{-1}}$, into the quiet region of the spectrum. Labelling a position with deuterium is a real way to assign its band. Observed ratios are slightly closer to $1$, because anharmonicity lowers the C–H wavenumber more than the C–D one.

## Common mistakes and limits

- **Assigning every band.** Overtones, combinations and mixed modes make this unrealistic. Start with the regions above $1500\unit{cm^{-1}}$ and use the rest for comparison.
- **Reading a broad band near 3300 as proof of an alcohol.** Traces of water in the sample also absorb there.
- **Confusing a strong band with a large amount.** Intensity depends on the change of dipole moment as well as on concentration and path length.
- **Taking $k$ from the formula as exact.** The formula ignores coupling with the rest of the molecule and anharmonicity.
- **Expecting a full structure.** Infrared data reveal groups, not how they are joined. Two long-chain ketones with the carbonyl in different positions differ mainly in the fingerprint region.

## Connections

The oscillator, its selection rule and its anharmonicity come from [vibrational spectra](../../atomic-molecular-optical-physics/molecules/vibrational-spectra.md). *Raman scattering* sees vibrations that change the polarisability, and so complements infrared absorption for symmetric bonds. *NMR spectroscopy* supplies what is missing here, the way the atoms are connected, and *mass spectrometry* the molecular formula; *structure determination* combines the three.
