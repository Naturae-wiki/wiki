---
id: stellar-astronomy/spectra-and-classification/spectral-types-l-t-and-y
title: Spectral types L, T and Y
summary: The classes added below M for the coolest stars and brown dwarfs, defined by metal hydrides and alkali metals with dust in L, methane in T and ammonia in Y, and why chemistry rather than ionization sets the sequence.
prerequisites: [stellar-astronomy/spectra-and-classification/harvard-spectral-classification]
tags: [astrophysics, stars, spectroscopy, classification, brown-dwarfs]
aliases: [tipi spettrali L T Y, nane L, nane T]
references:
  - title: "The Spectra of Stars (and Brown Dwarfs), Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59892/index.cnxml
    license: CC-BY-4.0
    note: Checked the L, T and Y temperature ranges, features, Gliese 229B (T7), WISE 1828 (later than Y2), the loss of TiO to dust, the 2009 Y discovery, WISE 0855-0714 and the 13 to 80 Jupiter mass range.
  - title: "Planets beyond the Solar System: Search and Discovery, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59921/index.cnxml
    license: CC-BY-4.0
    note: Took the radii of Jupiter (71 400 km) and the Sun (695 700 km) used in the worked example.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

For most of the twentieth century the spectral sequence stopped at M, because no one had found anything cooler. Once large telescopes and sensitive infrared detectors began turning up objects fainter and redder than the latest M dwarfs, the scheme had to be extended. Three classes were added: **L**, **T** and **Y**. They continue the Harvard sequence towards lower temperature, but the features that define them are not atomic lines whose strength is set by ionization and excitation. They are set by chemistry: which molecules form, which solids condense out of the gas, and which absorbers are therefore left in the atmosphere to imprint the spectrum. The picture to keep in mind is an atmosphere cooling through a series of chemical thresholds, each of which changes the dominant opacity.

## The classes and what defines them

OpenStax *Astronomy 2e* gives the temperature ranges and features summarized here. The **L** dwarfs, roughly $2400$ to $1300\unit{K}$, have lost the titanium oxide bands that dominate M stars and show instead lines of metal hydrides and of neutral alkali metals (sodium, potassium, rubidium and caesium), together with bands of water vapour and carbon monoxide. The **T** dwarfs, about $1300$ to $700\unit{K}$, are marked by strong methane absorption, the same molecule that is found in the atmospheres of the giant planets; Gliese 229B is the classic case. The **Y** dwarfs, below about $700\unit{K}$, add absorption by ammonia, which becomes a defining feature only in this class. The class was created after the discovery in 2009 of objects at $500$ to $600\unit{K}$, and the coldest known when OpenStax was written, WISE 0855-0714, is near $250\unit{K}$, cooler than the human body.

L and T are divided into subclasses 0 to 9 like the older classes, with 0 the warmest. Y dwarfs are given numbered subclasses too: OpenStax places Gliese 229B at T7 and WISE 1828+2650 later than Y2.

![The cool end of the spectral sequence on a logarithmic temperature axis, warmest on the left: the M, L, T and Y boxes span each class's temperature range, the labels below name the absorbers that define each class, the dashed line marks where titanium is lost to dust at the M to L boundary, and the bottom row gives the wavelength of peak blackbody emission at each temperature, which moves from about 1 to about 10 micrometres.](../../../figures/stellar-astronomy/spectra-and-classification/lty-sequence.svg)

## Why chemistry takes over from ionization

In O to M stars the pattern of lines is controlled by the Saha and Boltzmann equations: temperature decides which ionization stage and which energy levels are populated. Below about $2500\unit{K}$ nearly every atom is neutral and in its ground state, so those equations stop distinguishing one temperature from another. What still changes is molecular equilibrium, and molecules absorb in broad bands rather than in narrow lines.

**Condensation (M to L).** As the gas cools, refractory elements can no longer stay in the vapour: they condense into solid grains. Titanium is one of them. Once it is locked in dust, there is no titanium left to form TiO, and the bands that define the M class fade. OpenStax gives this as the reason titanium oxide disappears in L dwarfs. The grains themselves form clouds that redden the emerging light. With the TiO bands gone, the atomic lines of the alkali metals, still present in the gas, stand out.

**Carbon chemistry (L to T).** In a gas dominated by molecular hydrogen, carbon is shared between carbon monoxide and methane through the net reaction

$$
\mathrm{CO} + 3\,\mathrm{H_2} \rightleftharpoons \mathrm{CH_4} + \mathrm{H_2O}.
$$

The forward reaction releases heat, so cooling pushes it to the right. Pressure matters as well. Write the equilibrium constant in partial pressures,

$$
K_p(T) = \frac{p_\mathrm{CH_4}\,p_\mathrm{H_2O}}{p_\mathrm{CO}\,p_\mathrm{H_2}^3}\,(p^\circ)^2,
$$

where $p^\circ = 1\ \mathrm{bar}$ keeps $K_p$ dimensionless. Each partial pressure is a mole fraction $x_i$ times the total pressure $P$, so

$$
\frac{x_\mathrm{CH_4}}{x_\mathrm{CO}} = K_p(T)\,\frac{x_\mathrm{H_2}^3}{x_\mathrm{H_2O}}\left(\frac{P}{p^\circ}\right)^2 .
$$

Four molecules on the left become two on the right, and the ratio of methane to carbon monoxide grows as $P^2$ at fixed temperature. Low temperature and the high pressure of a compact, dense atmosphere both favour methane; when it takes up most of the carbon, its infrared bands dominate and the object is a T dwarf.

**Nitrogen chemistry (T to Y).** The same argument applies to $\mathrm{N_2} + 3\,\mathrm{H_2} \rightleftharpoons 2\,\mathrm{NH_3}$, which also loses molecules going forward and also favours the product as the gas cools. Ammonia becomes abundant enough to absorb only at still lower temperatures, which is why its bands mark the Y class.

## How the types are observed

These objects emit most of their light in the infrared. Wien's law, $\lambda_\text{max} = 2.898\times10^{-3}\unit{m\,K}/T$, places the blackbody peak at about $1.4\unit{\mu m}$ for $2000\unit{K}$, $2.9\unit{\mu m}$ for $1000\unit{K}$ and $5.8\unit{\mu m}$ for $500\unit{K}$. Real spectra are far from blackbodies: the molecular bands carve deep troughs and the flux escapes through the windows between them, which is exactly what makes them good classifiers. Classification is therefore done mainly with near-infrared spectra, comparing the depth of the water, methane and ammonia bands with those of standard objects, the same matching procedure used for the visible classes. OpenStax notes one visible consequence of the alkali lines: strong sodium and potassium absorption makes Y dwarfs look somewhat less red than L dwarfs.

## A worked example: how faint the coolest types are

Brown dwarfs between about 13 and 80 Jupiter masses all have radii close to Jupiter's, according to OpenStax. Take $R = 71\,400\unit{km}$ and compare with the Sun, $R_\odot = 695\,700\unit{km}$ and $T_\odot \approx 5800\unit{K}$. From $L = 4\pi R^2\sigma T^4$,

$$
\frac{L}{L_\odot} = \left(\frac{R}{R_\odot}\right)^2\left(\frac{T}{T_\odot}\right)^4 .
$$

The radius ratio is $71\,400/695\,700 = 0.103$, whose square is $0.0105$. For an L dwarf at $2000\unit{K}$, $(2000/5800)^4 = 0.0141$, so $L/L_\odot \approx 1.5\times10^{-4}$. A T dwarf at $1000\unit{K}$ gives $(1000/5800)^4 = 8.8\times10^{-4}$ and $L/L_\odot \approx 9\times10^{-6}$. A Y dwarf at $500\unit{K}$ gives $L/L_\odot \approx 6\times10^{-7}$, and one at $250\unit{K}$ about $4\times10^{-8}$. Because the radius barely changes, the whole span from early L to late Y is a factor of $(2000/250)^4 = 4096$ in luminosity set by temperature alone, and these values are only blackbody estimates: the molecular bands redistribute the flux but cannot change the total, which is fixed by $R$ and $T_\text{eff}$.

## Checks and limiting cases

At the warm end the new classes must join smoothly onto the old ones, and they do: OpenStax notes that the spectra of brown dwarfs and of true stars are so alike from late M through L that the two cannot be told apart by spectrum alone. At the cold end the sequence should approach the giant planets, and it does: Jupiter, at about $125\unit{K}$, has methane and ammonia in its atmosphere, the defining absorbers of T and Y. The $P^2$ dependence also passes a check. If pressure were irrelevant to the methane balance, low-gravity objects of the same temperature would show the same methane strength; the derivation instead predicts that a puffier, lower-pressure atmosphere keeps more carbon in CO, so gravity enters the spectrum at fixed temperature.

## Common misconceptions

A spectral type is not a mass. An L dwarf may be a star just above the hydrogen-burning limit of about $0.075$ solar masses or a brown dwarf below it, and spectra from late M to L do not decide which; an independent mass measurement is needed. Nor is a brown dwarf's type fixed: with no sustained fusion it cools steadily, so a single object passes from late M through L, T and Y over a billion years or more. A spectral type therefore mixes mass and age, unlike the main-sequence classes, where it tracks mass. The colours are not what the names suggest either: brown dwarfs are not brown, and OpenStax describes T dwarfs as magenta in colour. Finally, the boundaries are defined by spectral features, not by fixed temperatures; the temperatures quoted are approximate calibrations.

## Place in the wiki

This page extends the [Harvard spectral classification](harvard-spectral-classification.md) past M and uses the line-formation physics of [stellar atmospheres](../../astrophysics/stars/stellar-atmospheres.md) only to explain why it stops working. How luminosity classes are added to a type is the subject of [luminosity classes and the MK system](luminosity-classes-and-the-mk-system.md). The objects themselves, their mass limits, degeneracy and cooling, are treated on the page on *brown dwarfs*, and the planets that continue the sequence downward on the pages about giant planets.
