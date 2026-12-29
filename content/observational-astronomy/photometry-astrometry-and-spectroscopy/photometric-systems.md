---
id: observational-astronomy/photometry-astrometry-and-spectroscopy/photometric-systems
title: Photometric systems
summary: Standard sets of filters such as Johnson UBVRI, SDSS ugriz and infrared JHK, how a magnitude through a filter is defined, and how zero points tied to Vega or to a flat spectrum make colours comparable between observatories.
prerequisites: [astrophysics/observational-foundations/magnitudes]
tags: [astronomy, photometry, filters, colour-index, magnitudes]
aliases: [sistemi fotometrici, sistema UBV, indice di colore]
references:
  - title: "Colors of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59891/index.cnxml
    license: CC-BY-4.0
    note: Checked the U, B, V central wavelengths, the zero colour of Vega, the B-V range from -0.4 to +2.0 with temperatures, and the Sun's B-V of about 0.65.
  - title: "Cosmic Dust"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59911/index.cnxml
    license: CC-BY-4.0
    note: Checked interstellar reddening by dust and that extinction is much smaller at 2.2 microns than in visible light.
  - title: "Observations outside Earth's Atmosphere"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59811/index.cnxml
    license: CC-BY-4.0
    note: Checked that water vapour is the main atmospheric obstacle to infrared observations from the ground.
  - title: "Euclid preparation. XVIII. The NISP photometric system"
    author: Euclid Collaboration, Schirmer, Jahnke et al.
    url: https://arxiv.org/abs/2203.01650
    license: CC-BY-4.0
    note: Checked the AB magnitude definition per unit frequency, its 8.90 constant for flux in janskys, the flat f_nu reference and transformations between systems.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A magnitude only means something once we say *which light* was measured. A detector behind a blue filter and one behind a red filter see different fractions of a star's spectrum, and a hot star will look brighter in the first and a cool star in the second. A **photometric system** fixes this by defining a set of filters, each with a specified range of wavelengths, together with a rule for the zero point of the magnitude scale in each filter. Observers anywhere who reproduce the filters and calibrate against the same standards get the same numbers, and differences between magnitudes in two filters, the *colours*, become a cheap and powerful substitute for a spectrum. Different scientific goals and detectors have led to several systems, and much careful work in photometry consists of moving between them.

## Filters, passbands and the magnitude in a band

A filter, combined with the telescope, the detector and the atmosphere, transmits a fraction $S(\lambda)$ of the light at each wavelength, the **passband** or response curve. A photon-counting detector behind it records a number of photons per unit time proportional to

$$
N = \int f_\lambda(\lambda)\,S(\lambda)\,\frac{\lambda}{hc}\,\dd\lambda ,
$$

where $f_\lambda$ is the flux per unit wavelength arriving from the star and $\lambda/hc$ converts energy into photons. The magnitude in that band is defined relative to a reference spectrum $f^\text{ref}_\lambda$ assigned magnitude $m^\text{ref}$:

$$
m = -2.5\log_{10}\frac{\int f_\lambda S\,\lambda\,\dd\lambda}{\int f^\text{ref}_\lambda S\,\lambda\,\dd\lambda} + m^\text{ref}.
$$

Everything specific to a photometric system is contained in two choices: the passbands $S(\lambda)$ and the reference spectrum with its magnitudes. The result is often summarised by an **effective wavelength**, the response-weighted mean wavelength of the band, though it shifts slightly with the colour of the star measured: a red star puts more of its photons near the red edge of the passband.

## The main systems

The **Johnson UBV** system is the classic broad-band standard. Its U, B and V filters transmit near $360$, $420$ and $540\unit{nm}$, in the near ultraviolet, blue and yellow-green, the last chosen to resemble the eye's sensitivity. It was later extended to the red and near infrared by R and I bands, which exist in more than one version, giving the **UBVRI** system. These are broad bands, which collect many photons but blend together many spectral features.

The **Sloan Digital Sky Survey** defined a set of five filters, **ugriz**, covering the range from the near ultraviolet to the near infrared that silicon detectors can record. Beyond the reach of silicon, near-infrared work uses the **J, H and K** bands (and others such as L and M at longer wavelengths), whose positions are set by the windows between the absorption bands of the atmosphere, chiefly those of water vapour. Their main appeal is that interstellar dust absorbs far less in the infrared, so they see through the Galactic plane and into star-forming clouds.

Narrow- and intermediate-band systems, with filters a few to a few tens of nanometres wide, isolate particular features: the Balmer jump, a hydrogen line, or bands sensitive to metal abundance. They trade photons for physical specificity.

## Zero points: Vega and AB

In the classical, **Vega-based** systems the reference spectrum is essentially that of the bright star Vega, defined to have nearly zero magnitude and, by agreement, zero colour in every band. A star of Vega's temperature, about $10\,000\unit{K}$, therefore has $B-V\approx0$; hotter stars have negative colours and cooler stars positive ones. The advantage is that standard stars can be compared directly with each other; the drawback is that a Vega magnitude does not translate simply into a physical flux, because Vega's spectrum is far from flat and is itself measured with some uncertainty.

The **AB system**, used for much extragalactic work and by survey missions such as Euclid, instead takes as reference a source whose flux per unit *frequency* $f_\nu$ is the same at all frequencies. A source with a flat $f_\nu$ has zero colour in every pair of AB bands, and an AB magnitude converts directly into a flux density by a single constant: $m_\text{AB} = -2.5\log_{10}(f_\nu/1\,\text{Jy}) + 8.90$, where $1\,\text{Jy} = 10^{-26}\unit{W\,m^{-2}\,Hz^{-1}}$. The same object therefore has different Vega and AB magnitudes in most bands, and published magnitudes must always state which system they use.

![Spectra of black bodies at 10 000 K, 5772 K and 4000 K, each scaled to the same flux at 540 nanometres, with the central wavelengths of the U, B and V filters shaded. The hot spectrum rises steeply towards the blue and the cool one falls, so the flux ratio between the B and V bands, and hence the colour index B minus V, tracks temperature.](../../../figures/observational-astronomy/photometry-astrometry-and-spectroscopy/photometric-systems-blackbody.svg)

## Worked example: the colour of a black-body Sun

How much of the Sun's $B-V$ is explained by temperature alone? Treat the B and V filters as narrow bands at $420$ and $540\unit{nm}$, treat stars as black bodies, and set the zero point with a $10\,000\unit{K}$ black body standing in for Vega. The colour is then

$$
B-V = -2.5\log_{10}\left[\frac{B_\lambda(420\unit{nm},T)/B_\lambda(540\unit{nm},T)}{B_\lambda(420\unit{nm},10^4\unit{K})/B_\lambda(540\unit{nm},10^4\unit{K})}\right],
$$

with $B_\lambda \propto \lambda^{-5}/(e^{hc/\lambda kT}-1)$. For $T = 5772\unit{K}$ the exponents $hc/\lambda kT$ are $5.93$ at $420\unit{nm}$ and $4.62$ at $540\unit{nm}$. The ratio of Planck functions is $0.933$ for the Sun and $1.578$ for the reference, so

$$
B-V = -2.5\log_{10}\frac{0.933}{1.578} = -2.5\times(-0.228) = 0.57 .
$$

```python
import numpy as np
h, c, k = 6.62607015e-34, 299792458.0, 1.380649e-23
B = lambda lam, T: lam**-5 / np.expm1(h * c / (lam * k * T))
def b_minus_v(T, T0=1e4, lb=420e-9, lv=540e-9):
    return -2.5 * np.log10(B(lb, T) / B(lv, T) / (B(lb, T0) / B(lv, T0)))
for T in (40000, 10000, 5772, 2000):
    print(f"T = {T:5d} K   B-V = {b_minus_v(T):+.2f}")
```

```output
T = 40000 K   B-V = -0.48
T = 10000 K   B-V = -0.00
T =  5772 K   B-V = +0.57
T =  2000 K   B-V = +3.26
```

## Checking the model against real stars

The measured $B-V$ of the Sun is about $0.65$, redder than the black-body estimate. Much of the difference comes from the many absorption lines that crowd the blue part of a solar-type spectrum and remove more light from B than from V. At the hot end the model gives $-0.48$ for $40\,000\unit{K}$, close to the observed bluest colours of about $-0.4$. At the cool end it fails badly: real stars near $2000\unit{K}$ have $B-V$ near $+2.0$, not $+3.3$, because their spectra are dominated by molecular bands and differ greatly from a black body. As the temperature rises without limit, the Planck ratio tends to $(540/420)^4$, the Rayleigh–Jeans value, so $B-V$ tends to a finite negative limit; colours lose their sensitivity to temperature for the hottest stars, which is one reason ultraviolet bands are added.

## Common mistakes

Magnitudes in different systems cannot be mixed without transformation. A $V$ magnitude from one instrument and a $g$ magnitude from another differ by an amount that depends on the star's colour, and transformation equations calibrated on standard stars are needed.

Zero colour does not mean a white or colourless object in any everyday sense. It means the object has the same spectral shape as the reference: Vega in the Vega system, a flat $f_\nu$ in the AB system.

A colour index is always written as the bluer minus the redder band, so larger values mean redder objects. Interstellar dust reddens starlight as well, so a large $B-V$ may reflect dust rather than a cool star.

## Connections

The page builds on [magnitudes](../../astrophysics/observational-foundations/magnitudes.md), which introduced the logarithmic scale and the colour index. How an observed count of photons becomes a standard magnitude, with extinction and colour terms, is the subject of *photometric calibration and standard stars*, and how those photons are measured on an image is covered by *aperture and PSF photometry*.
