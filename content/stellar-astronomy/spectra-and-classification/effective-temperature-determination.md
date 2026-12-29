---
id: stellar-astronomy/spectra-and-classification/effective-temperature-determination
title: Determining stellar effective temperatures
summary: How astronomers measure the effective temperature of a star, from angular diameters combined with bolometric flux, through the infrared flux method, to colours and ratios of spectral lines, and why the methods differ in how much they lean on models.
prerequisites: [stellar-astronomy/spectra-and-classification/colour-indices-and-bolometric-corrections]
tags: [astrophysics, stellar-atmospheres, photometry, spectroscopy, interferometry]
aliases: [temperatura efficace, temperatura effettiva delle stelle]
references:
  - title: "Diameters of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59900/index.cnxml
    license: CC-BY-4.0
    note: Checked the flux law F = sigma T^4, L as area times flux, lunar occultations and eclipsing binaries as diameter methods, and the Sun's angular diameter near half a degree.
  - title: "Some Useful Constants for Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59997/index.cnxml
    license: CC-BY-4.0
    note: Took the solar radius 6.960e8 m, the astronomical unit 1.496e11 m and the solar constant 1.368e3 W/m^2 used in the worked example.
  - title: "Fundamental stellar parameters of benchmark stars from CHARA interferometry. I. Metal-poor stars"
    author: Karovicova, White, Nordlander, Casagrande et al.
    url: https://arxiv.org/abs/2006.05411
    license: CC-BY-4.0
    note: Checked T_eff = (4 F_bol / sigma theta^2)^(1/4), limb-darkened versus uniform-disc diameters, and that interferometry reaches only bright stars with large angular diameters.
  - title: "Empirical colour--effective temperature relations in the SDSS system from IRFM temperatures of GALAH and APOGEE stars"
    author: Zhou, Casagrande, Zhang et al.
    url: https://arxiv.org/abs/2606.11594
    license: CC0-1.0
    note: Checked that the IRFM compares bolometric and monochromatic infrared fluxes, depends only weakly on models, and calibrates colour-temperature relations for dwarfs and giants.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A star's effective temperature is not the temperature of any particular layer. It is a bookkeeping quantity: the temperature a black body of the same radius would need in order to emit the same total power. That makes it the natural horizontal coordinate of the Hertzsprung-Russell diagram and an input to nearly everything else we deduce about a star, from its radius to its chemical composition. Yet there is no thermometer one can point at a star. Every method infers the temperature from light, and the methods differ in what they measure and how much they rely on models of stellar atmospheres. The most direct method needs the angular size of the star, which is hard to get; the others trade directness for reach.

## The definition and what it implies

The effective temperature $T_\text{eff}$ is defined by

$$
L = 4\pi R^2\,\sigma T_\text{eff}^4 ,
$$

where $L$ is the bolometric luminosity, $R$ the radius and $\sigma = 5.670\times10^{-8}\unit{W\,m^{-2}\,K^{-4}}$ the Stefan-Boltzmann constant. The flux leaving each square metre of the surface is $\sigma T_\text{eff}^4$ by construction, whatever the actual shape of the spectrum.

At distance $d$ the luminosity is spread over a sphere of area $4\pi d^2$, so the bolometric flux received above the atmosphere is

$$
F_\text{bol} = \frac{L}{4\pi d^2} = \left(\frac{R}{d}\right)^2\sigma T_\text{eff}^4 .
$$

For a distant star the ratio $R/d$ is half the angular diameter $\theta$ in radians. Substituting and solving gives

$$
T_\text{eff} = \left(\frac{4F_\text{bol}}{\sigma\,\theta^2}\right)^{1/4}.
$$

The distance has dropped out. Two measured quantities, a total flux and an angle, give the temperature with no model of the atmosphere. Because of the fourth root, a 4 per cent error in $F_\text{bol}$ becomes a 1 per cent error in $T_\text{eff}$, and a 2 per cent error in $\theta$ also becomes 1 per cent.

## The direct method: angular diameters

Stellar angular diameters are tiny, typically milliarcseconds or less, far below what a single telescope resolves through the atmosphere. They come from a few techniques. Long-baseline optical and infrared interferometers combine light from telescopes tens to hundreds of metres apart and measure how the contrast of the fringes falls with baseline; the fall-off gives the size of the disc. Lunar occultations time how quickly a star fades as the edge of the Moon crosses it, which works for bright stars near the ecliptic. Eclipsing binaries give radii in kilometres from the timing of the eclipses and the orbital speeds; combined with a distance, these become angles.

A correction is always needed for limb darkening. A stellar disc is fainter at the edge than at the centre, because near the limb we see higher, cooler layers. A uniform disc fitted to the data gives a slightly smaller diameter than the true one, and the limb-darkened diameter is what enters the formula. The bolometric flux is assembled by integrating measured fluxes from the ultraviolet to the infrared, using the bolometric correction where coverage is incomplete, and after correcting for interstellar extinction.

The direct method is the standard against which the others are calibrated, but it reaches only bright, nearby or large stars.

## The infrared flux method

The infrared flux method avoids measuring $\theta$ by comparing two fluxes. The flux received at one infrared wavelength $\lambda$ is $F_\lambda = (\theta/2)^2\,\phi_\lambda$, where $\phi_\lambda$ is the flux per unit wavelength leaving the stellar surface. Dividing the bolometric flux by it cancels the unknown angle:

$$
\frac{F_\text{bol}}{F_\lambda} = \frac{\sigma T_\text{eff}^4}{\phi_\lambda(T_\text{eff})} .
$$

The surface flux $\phi_\lambda$ must come from a model atmosphere, but in the infrared that dependence is mild. For a black body the surface flux is $\pi B_\lambda$, and at long wavelengths, where $hc/\lambda kT$ is small, the Planck function tends to $B_\lambda \approx 2ckT/\lambda^4$. The flux ratio then grows as $T_\text{eff}^3$, so it is a sensitive thermometer, while the infrared flux depends on temperature only linearly and so is little affected by errors in the model. The figure shows how much more steeply blue and ultraviolet fluxes respond to temperature.

![The logarithmic sensitivity of black-body surface flux to temperature, plotted against wavelength from 0.3 to 5 micrometres for stars of 4000, 6000 and 10000 K. At 0.3 micrometres the exponent is about 5 to 12, so small temperature errors change the flux a lot, while in the infrared it falls towards 1, the Rayleigh-Jeans value. The bolometric flux always varies as the fourth power, shown by a horizontal dashed line.](../../../figures/stellar-astronomy/spectra-and-classification/teff-flux-sensitivity.svg)

The ratio for a black body at the near-infrared $K$ band, $2.2\unit{\mu m}$, can be computed directly; it has the dimension of a length because $F_\lambda$ is a flux per unit wavelength:

```python
import numpy as np
h, c, k, s = 6.626e-34, 2.998e8, 1.381e-23, 5.670e-8
lam = 2.2e-6
for T in (5000, 5772, 6500):
    B = 2*h*c**2/lam**5/np.expm1(h*c/(lam*k*T))
    print(T, f"{s*T**4/(np.pi*B)*1e6:.2f} micrometres")
```

```output
5000 13.17 micrometres
5772 18.24 micrometres
6500 24.18 micrometres
```

From $5000$ to $6500\unit{K}$, a factor $1.30$ in temperature, the ratio grows by $1.84$, close to $1.30^{2.3}$; the exponent is below 3 because $2.2\unit{\mu m}$ is not yet fully in the Rayleigh-Jeans regime. A real application uses model atmospheres in place of the black body, and calibrates the result against stars with interferometric diameters.

## Colours and line ratios

For faint stars, temperatures usually come from calibrated relations. A colour index measures the slope of the spectrum between two bands, and once a relation between colour and $T_\text{eff}$ has been fitted to stars with direct or infrared-flux temperatures, a colour gives a temperature for any star. The method needs a correction for reddening by dust and depends somewhat on metallicity and surface gravity, as discussed with [colour indices](colour-indices-and-bolometric-corrections.md).

Spectra offer other thermometers. The ratio of the depths of two nearby absorption lines that arise from levels of different excitation energy depends on the Boltzmann factor between those levels, and so on temperature; because the lines are close in wavelength, the ratio is almost unaffected by reddening and by the continuum level. In a detailed abundance analysis the temperature is often chosen so that lines of the same element from levels of low and high excitation give the same abundance. The wings of the hydrogen Balmer lines in cool stars are a further indicator. All of these lean on model atmospheres, so they are precise for comparing similar stars but less accurate in absolute terms than the direct method.

## Worked example: the Sun as a distant star

Treat the Sun as if it were a star of measured angular size. The solar constant, the bolometric flux at Earth, is $F_\text{bol} = 1.368\times10^{3}\unit{W/m^2}$. The solar radius is $6.960\times10^{8}\unit{m}$ and the mean distance $1.496\times10^{11}\unit{m}$, so the angular diameter is

$$
\theta = \frac{2\times6.960\times10^{8}}{1.496\times10^{11}} = 9.305\times10^{-3}\ \text{rad} = 0.533^\circ ,
$$

matching the half degree seen by eye. Then

$$
T_\text{eff} = \left(\frac{4\times1368}{5.670\times10^{-8}\times(9.305\times10^{-3})^2}\right)^{1/4} = (1.115\times10^{15})^{1/4}\unit{K} = 5780\unit{K}.
$$

Note that the distance entered only through the angle: an observer who measured $\theta$ directly would not need it.

## Checks and limits

A dimensional check: $F_\text{bol}/\sigma$ has units of $\mathrm{K^4}$ and $\theta$ is dimensionless, so the result is a temperature. As a limiting case, if the star were a perfect black body, colour, line ratios and the direct method would all return the same number; differences between methods measure how far real atmospheres depart from that picture. The definition also assumes a single radius. For red supergiants with extended atmospheres the radius depends on wavelength, and for rapidly rotating stars the poles are hotter than the equator, so a single $T_\text{eff}$ is an average.

## Common mistakes

The effective temperature is not the temperature at the base of the photosphere, nor the colour temperature from a fit to part of the spectrum; it refers to the total flux only. Forgetting limb darkening gives a diameter that is too small and a temperature that is too high. Applying a colour-temperature relation to a reddened star without correction gives a temperature that is too low.

## Connections

The method builds on [colour indices and bolometric corrections](colour-indices-and-bolometric-corrections.md) and on the [Harvard spectral classification](harvard-spectral-classification.md), whose classes are a sequence in $T_\text{eff}$. Effective temperatures are needed for *luminosity classes and the MK system*, for placing stars on the Hertzsprung-Russell diagram and for radii of stars with known luminosity.
