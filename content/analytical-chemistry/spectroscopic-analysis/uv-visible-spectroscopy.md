---
id: analytical-chemistry/spectroscopic-analysis/uv-visible-spectroscopy
title: "UV-visible spectroscopy"
summary: "Electronic absorption by conjugated molecules and ions in solution, chromophores, solvent effects, and quantitative analysis of mixtures."
prerequisites: [analytical-chemistry/spectroscopic-analysis/beer-lambert-law, general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation]
tags: [spectroscopy, uv-visible, chromophore, conjugation, quantitative-analysis, isosbestic-point]
aliases: ["Spettroscopia UV-visibile", "Spettrofotometria", "Cromofori"]
references:
  - title: "Ultraviolet–visible spectroscopy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ultraviolet%E2%80%93visible_spectroscopy"
    license: "CC-BY-SA-4.0"
    note: "Types of transition, lamps and their ranges, detectors, quartz cells, solvent and pH effects, stray light of single and double monochromators, isosbestic points."
  - title: "Chemistry 2e, Spectroscopic and Magnetic Properties of Coordination Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68844/index.cnxml"
    license: "CC-BY-4.0"
    note: "Colours of complexes from d-d transitions; the hexaaquatitanium(III) ion absorbs at 499 nm and looks purple."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Water is colourless, carrots are orange, and a solution of titanium(III) is purple. The difference lies in how much energy it takes to move an electron from an occupied orbital to an empty one. When that energy matches a photon of visible light, the substance takes some colours out of white light and we see what remains. When it is larger, the substance absorbs in the ultraviolet and looks colourless to us, though not to an instrument.

UV-visible spectroscopy records the absorbance of a sample, usually a solution, from about $200$ to $800\unit{nm}$. It gives modest information on structure, because the bands are few and broad. Its strength is quantitative: the bands are intense, and the [Beer-Lambert law](beer-lambert-law.md) turns their height into a concentration.

## The energies involved

A photon of wavelength $\lambda$ has the energy $hc/\lambda$, with $h$ the Planck constant and $c$ the speed of light. For one mole of photons

$$
E = \frac{N_\mathrm{A}hc}{\lambda} = \frac{1.196\times10^{5}\unit{kJ\,nm/mol}}{\lambda}
$$

which is $598\unit{kJ/mol}$ at $200\unit{nm}$, $299$ at $400\unit{nm}$ and $160$ at $750\unit{nm}$. These are energies of the order of those of chemical bonds, and they are what it costs to rearrange valence electrons. Not all electrons are within reach:

- **σ → σ\***. Electrons in $\sigma$ bonds are held tightly. Their excitation needs wavelengths well below $200\unit{nm}$, where air and most solvents absorb too. This is why alkanes and water make transparent solvents.
- **π → π\***. The electrons of a [π bond](../../general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation.md) overlap less strongly and can be raised to the empty antibonding orbital $\pi^*$ (the star marks an orbital that weakens the bond when occupied). These bands are strong, often with $\varepsilon$ from $10^3$ to $10^5\unit{L\,mol^{-1}\,cm^{-1}}$.
- **n → π\***. Lone pairs, called n for non-bonding, lie higher in energy than bonding pairs. In a C=O group their transition falls at longer wavelength than π → π\*, but it is weak, with $\varepsilon$ typically of $10$ to $100$. The lone pair and the $\pi^*$ orbital occupy different regions of space, so light couples them poorly.

A group of atoms responsible for a band is a **chromophore**. A substituent such as $\mathrm{-OH}$ or $\mathrm{-NH_2}$, whose lone pair interacts with the chromophore and shifts or strengthens its band, is an **auxochrome**.

## Why conjugation moves the band

Two double bonds separated by one single bond are **conjugated**: the four $p$ orbitals are parallel neighbours, and the $\pi$ electrons are no longer confined to one pair of atoms. The consequence for the energies can be followed step by step.

1. An isolated C=C bond has one filled level $\pi$ and one empty level $\pi^*$.
2. When two such bonds interact, the two $\pi$ levels combine into one that is lower and one that is higher than before. The two $\pi^*$ levels do the same.
3. The highest filled level has gone up and the lowest empty level has gone down. The gap between them has shrunk.
4. A longer chain repeats the argument, and the first band moves to longer wavelength and usually grows stronger.

![Left: energy levels of the pi electrons for chains of one, two, three and four conjugated double bonds. Filled levels are solid, with two electrons each, and empty levels are dashed; the arrow from the highest filled to the lowest empty level shortens from 2.00 to 1.24, 0.89 and 0.69 units. Right: spectra of dye X (long dashes), dye Y (dots) and their mixture (solid), which is their sum; the points mark the two absorbances used in the worked example.](../../../figures/analytical-chemistry/spectroscopic-analysis/conjugation-gap-and-mixture-spectrum.svg)

The left panel shows the simplest calculation, the *Hückel method*, with energies in units of a constant $|\beta|$. The trend is right. The numbers are only rough: from one to two double bonds the calculated gap falls by a factor $2.000/1.236 = 1.62$, while the measured bands, near $170\unit{nm}$ for ethene and near $217\unit{nm}$ for butadiene, give a factor of about $1.3$. The model leaves out the repulsion between electrons and treats all C–C distances as equal.

With about eight or more conjugated double bonds the band usually reaches the visible. The orange pigment of carrots, β-carotene, has eleven. It absorbs blue light, and the light that is left looks orange. In general the colour seen is complementary to the colour absorbed.

## Ions of metals

Many transition-metal ions are coloured because their partly filled $d$ levels are split by the surrounding molecules or ions. In $\mathrm{[Ti(H_2O)_6]^{3+}}$ a single $d$ electron is raised by light near $499\unit{nm}$, green, and the solution looks purple. This corresponds to $240\unit{kJ/mol}$. Such *d-d* bands are weak, with $\varepsilon$ usually below $100$ in octahedral complexes.

**Charge-transfer** bands are much stronger. Here the electron moves from the ligand to the metal or the reverse. The deep violet of permanganate, $\mathrm{MnO_4^-}$, is of this kind, since manganese(VII) has no $d$ electrons to excite. For the analysis of a pale ion one therefore adds a reagent that forms a complex with a charge-transfer band or with a coloured organic ligand.

## Broad bands and solvent effects

A free atom absorbs sharp lines. A molecule in solution absorbs a band tens of nanometres wide, because each electronic transition can be accompanied by many different vibrations, and because every molecule has slightly different neighbours. The maximum, $\lambda_\text{max}$, is quoted with its $\varepsilon$ and with the solvent, since the solvent shifts it:

- For **n → π\*** in a solvent such as water or ethanol, hydrogen bonds hold the lone pair and lower its energy. Excitation removes an electron from it and weakens those bonds. More energy is needed, and the band moves to *shorter* wavelength.
- For **π → π\*** the excited state is often more polar than the ground state. A polar solvent stabilises it more, and the band moves to *longer* wavelength, usually by a small amount.

Comparing spectra in hexane and in ethanol is a classical way to tell the two apart. The solvent must also be transparent in the range used: propanone, with its own C=O group, is useless in much of the ultraviolet. The pH matters whenever the chromophore gains or loses a proton. Indicators change colour for this reason.

## The instrument

A deuterium lamp ($190$ to $400\unit{nm}$) and a tungsten lamp (above about $300\unit{nm}$) provide continuous light. A **monochromator**, with a grating and slits, selects a narrow band, which passes through the cell to a photomultiplier or photodiode. Alternatively, white light crosses the sample first, and a grating then spreads it over an array of diodes that record all wavelengths together. Cells are usually $1\unit{cm}$ wide. Quartz transmits throughout the range, while ordinary glass absorbs in the ultraviolet. A blank with solvent is measured in the same way and supplies $I_0$. Stray light limits the highest readable absorbance; a double monochromator reduces it greatly.

## Worked example: two dyes in one solution

Absorbances of independent species add. With two unknown concentrations, two wavelengths give two equations. The dyes X and Y of the figure have, from solutions of the pure substances, these coefficients in $\mathrm{L\,mol^{-1}\,cm^{-1}}$:

| | $430\unit{nm}$ | $540\unit{nm}$ |
|---|---|---|
| $\varepsilon_\mathrm{X}$ | $1.50\times10^4$ | $3.0\times10^3$ |
| $\varepsilon_\mathrm{Y}$ | $2.0\times10^3$ | $9.0\times10^3$ |

The mixture in a $1.00\unit{cm}$ cell gives $A_{430} = 0.620$ and $A_{540} = 0.418$:

$$
\begin{aligned}
0.620 &= 1.50\times10^4\,c_\mathrm{X} + 2.0\times10^3\,c_\mathrm{Y}\\
0.418 &= 3.0\times10^3\,c_\mathrm{X} + 9.0\times10^3\,c_\mathrm{Y}
\end{aligned}
$$

Multiply the first by $9.0$ and the second by $2.0$ and subtract, which removes $c_\mathrm{Y}$: $5.580-0.836 = 4.744 = (1.350\times10^5-6.0\times10^3)\,c_\mathrm{X}$. Hence

$$
c_\mathrm{X} = \frac{4.744}{1.290\times10^5} = 3.68\times10^{-5}\unit{mol/L}, \qquad
c_\mathrm{Y} = \frac{0.418-0.110}{9.0\times10^3} = 3.42\times10^{-5}\unit{mol/L}
$$

*Check:* $1.50\times10^4\times3.68\times10^{-5}+2.0\times10^3\times3.42\times10^{-5} = 0.552+0.068 = 0.620$. Ignoring Y at $430\unit{nm}$ would have given $4.13\times10^{-5}$, an error of $12\,\%$.

The method fails when the two spectra are proportional, because then the two equations say the same thing. If they are merely similar, small errors in $A$ become large errors in $c$. One chooses wavelengths where the ratio $\varepsilon_\mathrm{X}/\varepsilon_\mathrm{Y}$ differs most, or measures at many wavelengths and fits all of them by least squares.

## Isosbestic points

Suppose X turns into Y, one for one, so that $c_\mathrm{X}+c_\mathrm{Y} = c$ stays constant. Then

$$
A = \ell\left[\varepsilon_\mathrm{X}c_\mathrm{X}+\varepsilon_\mathrm{Y}(c-c_\mathrm{X})\right] = \ell\left[\varepsilon_\mathrm{Y}c+(\varepsilon_\mathrm{X}-\varepsilon_\mathrm{Y})\,c_\mathrm{X}\right]
$$

Where $\varepsilon_\mathrm{X} = \varepsilon_\mathrm{Y}$ the absorbance does not depend on how far the change has gone. All the spectra cross there, at an **isosbestic point**. A sharp crossing supports the idea of two species only; a crossing that drifts points to a third. The reverse is not proven: a third species kept in fixed proportion to the others leaves the point intact.

The same equation gives the $\mathrm{p}K_\mathrm{a}$ of an indicator. Let the acid form alone give $A = 0.110$ at a chosen wavelength, the basic form alone $0.830$, and the same total concentration at $\mathrm{pH}\ 7.00$ give $0.390$. The ratio of base to acid is $(0.390-0.110)/(0.830-0.390) = 0.636$, and $\mathrm{p}K_\mathrm{a} = 7.00-\log_{10}0.636 = 7.20$.

## Common mistakes and limits

- **Identifying a substance from one maximum.** Many compounds share the same chromophore. A spectrum can exclude a structure more easily than prove it.
- **Believing that the substance has the colour it absorbs.** It is seen in the light it does not absorb.
- **Comparing coefficients in different solvents or at different pH** as if they were the same quantity.
- **Forgetting that turbidity looks like absorption.** A rising background towards short wavelengths, without a band, suggests scattering.
- **Counting double bonds instead of conjugated ones.** Two C=C separated by two or more single bonds absorb nearly as if each were alone.

## Connections

The quantitative part is the [Beer-Lambert law](beer-lambert-law.md) applied to several species. The energy levels sketched here are computed in the *Hückel method*, and those of metal ions in *crystal field theory*. *Fluorescence spectroscopy* observes the light some of these molecules give back, *liquid chromatography* often uses a UV detector, and *infrared spectroscopy* supplies the information on functional groups that broad electronic bands lack.
