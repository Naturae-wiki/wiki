---
id: stellar-astronomy/spectra-and-classification/luminosity-classes-and-the-mk-system
title: Luminosity classes and the MK system
summary: How the pressure in a stellar photosphere, set by surface gravity, changes line widths and ionisation so that dwarfs, giants and supergiants of the same temperature can be told apart, and how the Morgan-Keenan system combines spectral type and luminosity class.
prerequisites: [stellar-astronomy/spectra-and-classification/harvard-spectral-classification]
tags: [astrophysics, spectroscopy, stellar-classification, stellar-atmospheres]
aliases: [classi di luminosità, sistema MK, classificazione di Morgan-Keenan]
references:
  - title: "Using Spectra to Measure Stellar Radius, Composition, and Motion"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59896/index.cnxml
    license: CC-BY-4.0
    note: Checked that low photospheric pressure in giants gives narrower lines through fewer collisions and favours ionised atoms by slowing recombination.
  - title: "The H–R Diagram and Cosmic Distances"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59907/index.cnxml
    license: CC-BY-4.0
    note: Checked the luminosity classes Ia, Ib, II, III, IV and V, the notation F3 V and M2 III, the G2 giant near 100 solar luminosities and spectroscopic distances.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The Harvard sequence sorts stars by temperature, but temperature alone does not fix a star's luminosity. A star of type G2 could be a main-sequence star like the Sun, a giant a hundred times brighter, or a supergiant brighter still, and all three have nearly the same colour and the same set of absorption lines. What differs is size. A larger star of the same mass has a weaker surface gravity, a more tenuous atmosphere and a lower pressure where its light escapes, and pressure leaves small but readable marks on the spectrum. The Morgan-Keenan (MK) system turns those marks into a second coordinate, the luminosity class, so that a spectrum alone places a star in two dimensions on the Hertzsprung-Russell diagram.

## The classes and the notation

The MK system gives each star a spectral type from the Harvard sequence followed by a Roman numeral for its luminosity class. The main classes are Ia for the most luminous supergiants, Ib for less luminous supergiants, II for bright giants, III for ordinary giants, IV for subgiants and V for main-sequence stars, often called dwarfs. The Sun is G2 V. A main-sequence star of type F3 is written F3 V and a giant of type M2 is M2 III. Further labels exist for stars outside this range, and suffixes mark peculiarities such as emission lines.

The system is defined by standard stars, not by physical formulas. A star is classified by comparing its spectrum, at a fixed resolution and wavelength range, with spectra of agreed standards and finding the closest match in both dimensions. This makes the classification reproducible and independent of any model atmosphere, which is its strength; turning a class into a luminosity requires a separate calibration.

## Why pressure follows surface gravity

The surface gravity of a star of mass $M$ and radius $R$ is $g = GM/R^2$. In the photosphere the atmosphere is in hydrostatic equilibrium, $\dd P/\dd r = -\rho g$. Write the optical depth as $\dd\tau = -\kappa\rho\,\dd r$, where $\kappa$ is the opacity per unit mass. Dividing the two equations gives

$$
\frac{\dd P}{\dd\tau} = \frac{g}{\kappa}.
$$

Light escapes from around $\tau \approx 2/3$, so if $\kappa$ were constant the photospheric pressure would be

$$
P_\text{phot} \approx \frac{2}{3}\,\frac{g}{\kappa}.
$$

At fixed temperature, and so roughly fixed opacity, the photospheric pressure is proportional to the surface gravity. A giant with ten times the solar radius and a similar mass has a hundred times lower gravity, and its photosphere is correspondingly thinner. In real atmospheres the opacity itself depends on pressure, especially in cool stars where the negative hydrogen ion dominates, so the true dependence is weaker than linear, but the direction is the same.

## How pressure shows in the spectrum

Two effects make lower pressure visible. The first is **pressure broadening**. An atom that is disturbed by collisions or by the electric fields of passing charged particles while absorbing or emitting has its energy levels shifted and its absorption spread over a range of wavelengths. More frequent encounters, in a denser gas, give broader line wings. The narrow core of a line is set by thermal motion and depends on temperature, but the wings depend on pressure. In a supergiant the wings are weak and the lines are sharp.

![Model absorption line profiles for the same number of absorbing atoms in a dwarf and a supergiant of the same temperature. The dwarf line, solid, has broad wings from strong pressure broadening and a shallower core. The supergiant line, dashed, is narrow and deep, because collisions in its thin photosphere are rare. The damping widths are illustrative.](../../../figures/stellar-astronomy/spectra-and-classification/luminosity-class-line-profiles.svg)

The second effect is on **ionisation**. The Saha equation for the ratio of ionised to neutral atoms of an element,

$$
\frac{n_{\text{II}}}{n_{\text{I}}} \propto \frac{T^{3/2}}{n_e}\,e^{-\chi/kT},
$$

where $\chi$ is the ionisation energy and $n_e$ the electron density, shows that at fixed temperature a lower electron density favours the ionised state. Ions find electrons to recombine with less often in a thin gas. A giant therefore shows stronger lines of ionised metals relative to neutral ones than a dwarf of the same temperature.

Classifiers use both effects through ratios of lines chosen so that they change with luminosity but little with temperature. In hot stars of types B and A, the widths of the hydrogen Balmer lines are a sensitive indicator, because in these stars the hydrogen lines are broadened strongly by the electric fields of ions and electrons. In cooler stars, ratios of lines of ionised metals to lines of neutral metals serve the same purpose, and in the coolest giants molecular bands also respond to gravity.

## Worked example: a dwarf and a giant of type G

Take the Sun, with $M = 1.989\times10^{30}\unit{kg}$ and $R = 6.960\times10^{8}\unit{m}$. Its surface gravity is

$$
g_\odot = \frac{6.674\times10^{-11}\times1.989\times10^{30}}{(6.960\times10^{8})^2} = 274\unit{m/s^2}.
$$

Astronomers often quote $\log g$ in cgs units, here $\log_{10}(27\,400) = 4.44$. Now take, for illustration, a G-type giant of $1.2$ solar masses and $10$ solar radii. Its gravity is $274\times1.2/100 = 3.29\unit{m/s^2}$, so $\log g = 2.52$, almost two orders of magnitude lower. By the argument above its photospheric pressure is lower by a similar factor if the opacity stays the same, and the Saha ratio of ionised to neutral atoms rises roughly in proportion to the fall in electron density.

With the same effective temperature, $L = 4\pi R^2\sigma T_\text{eff}^4$ makes the giant $10^2 = 100$ times as luminous as the Sun, the factor quoted for G2 giants. A spectroscopist who recognises the narrower lines and stronger ionised lines and assigns class III has thereby gained a factor of a hundred in luminosity, and with an apparent magnitude, a distance: the method called spectroscopic parallax.

## Checks and limits

A dimensional check of $P \approx \tfrac23 g/\kappa$: $g$ in $\mathrm{m\,s^{-2}}$ divided by $\kappa$ in $\mathrm{m^2\,kg^{-1}}$ gives $\mathrm{kg\,m^{-1}\,s^{-2}}$, a pressure. As a limiting case, letting $g$ grow at fixed $\kappa$ raises the pressure without bound, and the wings of pressure-broadened lines keep widening; this is why the most compact stars, white dwarfs, show very broad hydrogen lines, the opposite extreme from a supergiant.

Luminosity classes are not luminosities. The class measures gravity, and gravity depends on mass as well as radius, so stars of the same class and type spread over a range of luminosity, and the calibration differs between spectral types. Classes are also less clear at the ends of the sequence: O stars and the coolest M stars need special criteria, and chemically peculiar stars can mimic the line ratios of another class.

## Common misconceptions

A dwarf in the MK sense is an ordinary main-sequence star, not a white dwarf; the Sun is a dwarf. The Roman numeral does not describe evolutionary stage directly: a class IV star is identified by its spectrum, and only a model says it is leaving the main sequence. Brighter does not mean hotter, either. A K giant is cooler than an A dwarf and can be far more luminous.

## Connections

This page extends the temperature sequence of the [Harvard spectral classification](harvard-spectral-classification.md) into a second dimension and uses temperatures of the kind discussed in [determining stellar effective temperatures](effective-temperature-determination.md). The resulting positions on the Hertzsprung-Russell diagram feed into spectroscopic distances and into later pages on *chemically peculiar stars* and *spectral types L, T and Y*, which extend the classification beyond the classical range.
