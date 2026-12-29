---
id: stellar-astronomy/spectra-and-classification/colour-indices-and-bolometric-corrections
title: Colour indices, bolometric corrections and colour-colour diagrams
summary: How a colour index such as B minus V measures a star's temperature, how a bolometric correction turns a magnitude in one band into total luminosity, and how a colour-colour diagram separates the effects of temperature and interstellar reddening.
prerequisites: [astrophysics/observational-foundations/magnitudes, astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction]
tags: [astrophysics, stars, photometry, magnitudes]
aliases: [indice di colore, correzione bolometrica, diagramma colore-colore]
references:
  - title: "Colors of Stars, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59891/index.cnxml
    license: CC-BY-4.0
    note: Checked the U, B, V band centres, the zero point at about 10 000 K, the B-V range from -0.4 at 40 000 K to +2.0 at 2000 K and the solar value of about +0.65.
  - title: "SN 2017hpa: A carbon-rich type Ia supernova"
    author: Dutta, Singh, Anupama, Sahu, Kumar
    url: https://arxiv.org/abs/2102.08121
    license: CC-BY-4.0
    note: Checked the Galactic value 3.1 of the ratio of total to selective extinction R_V, used with A_V = R_V E(B-V).
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A magnitude measured through one filter tells how bright a star is in one slice of the spectrum. Two magnitudes through two filters tell much more: their difference, the **colour index**, measures the slope of the spectrum and therefore, for a star, its temperature, without needing the distance. Two further tools complete the kit of photometry. The **bolometric correction** converts a magnitude in one band into the magnitude the star would have if all its light were counted, which is what luminosity requires. The **colour-colour diagram**, a plot of one colour index against another, lets an observer separate what the star's temperature does to its colours from what interstellar dust does to them. This page builds on the definitions on [magnitudes](../../astrophysics/observational-foundations/magnitudes.md) and the reddening law of [interstellar dust](../../astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction.md).

## Colour as a thermometer

In the standard $UBV$ system the filters are centred near $360$, $420$–$440$ and $540$–$550\unit{nm}$, and the zero points are chosen so that a star with a surface temperature of about $10\,000\unit{K}$, such as Vega, has $U-B = B-V = 0$. The index is always the bluer magnitude minus the redder one, so

$$
B-V = -2.5\log_{10}\frac{F_B}{F_V} + C_{BV},
$$

where $F_B$ and $F_V$ are the fluxes collected in the two bands and $C_{BV}$ is fixed by the zero points. Distance dims both bands by the same factor and cancels in the ratio.

For a blackbody the ratio follows from the Planck function $B_\lambda(T)$. On the long-wavelength side of the peak, where $hc/\lambda k_BT \ll 1$, the Planck function approaches $2ck_BT/\lambda^4$ and the ratio $F_B/F_V$ tends to a constant set only by the band wavelengths: the colour stops changing however hot the star becomes. On the short-wavelength side, where $hc/\lambda k_BT \gg 1$, the Planck function falls as $e^{-hc/\lambda k_BT}$, so

$$
B-V \approx \frac{2.5}{\ln 10}\,\frac{hc}{k_BT}\left(\frac{1}{\lambda_B}-\frac{1}{\lambda_V}\right) + \text{const},
$$

which grows as $1/T$ and is very sensitive to temperature. Real stars lie between these limits. The index therefore works best for cool and intermediate stars and loses its grip on the hottest ones, whose $B-V$ crowds towards about $-0.4$.

![Left: blackbody spectra at 4000, 6000, 10 000 and 20 000 K, scaled to equal flux at 550 nm, with the B and V bands shaded; the cooler the body, the less light falls in B compared with V, so B minus V is larger. Right: the bolometric correction in V of a blackbody, computed with a top-hat V band and fixed to minus 0.09 for a 5772 K blackbody; it is close to zero near 6500 to 7000 K and becomes strongly negative for both cool and hot bodies, whose light falls mostly outside the band.](../../../figures/stellar-astronomy/spectra-and-classification/blackbody-colours-and-bc.svg)

## The bolometric correction

A luminosity needs all the light, but every detector collects a band. The **bolometric magnitude** $m_\text{bol}$ is the magnitude computed from the total flux at all wavelengths, and the bolometric correction in $V$ is defined as

$$
BC_V = m_\text{bol} - V = M_\text{bol} - M_V .
$$

Since it is a difference of two magnitudes of the same star, it does not depend on distance. Writing both magnitudes in terms of fluxes,

$$
BC_V = 2.5\log_{10}\frac{F_V}{F_\text{bol}} + \text{const},
$$

so $BC_V$ measures the fraction of the total flux that falls in the $V$ band. With the conventional zero point it is negative for most stars and closest to zero for stars whose light is concentrated near $550\unit{nm}$, around spectral type F. For hot stars, which radiate mostly in the ultraviolet, and cool stars, which radiate mostly in the infrared, it becomes large and negative. The right panel of the figure shows this for blackbodies. Real values differ, especially for M stars, whose molecular bands remove light from the $V$ band and push the correction further down. The Sun has $M_V = 4.83$ and $M_\text{bol} = 4.74$, as given on the magnitudes page, so its bolometric correction is $-0.09$.

Once $M_\text{bol}$ is known, the luminosity follows from the Sun's:

$$
\frac{L}{L_\odot} = 10^{-0.4\,(M_\text{bol} - M_{\text{bol},\odot})} .
$$

## Colour-colour diagrams and reddening

Dust dims blue light more than red. A reddened star has a larger observed $B-V$ than its intrinsic one, by the colour excess $E(B-V)$, and is dimmed in $V$ by $A_V = R_V\,E(B-V)$, with $R_V \approx 3.1$ for typical Galactic dust. In a plot of $U-B$ against $B-V$, intrinsic stellar colours lie on a definite curve, set by temperature and by the Balmer jump of hydrogen, which affects the $U$ band. Reddening moves each star from its point on that curve along a straight line, because both excesses are proportional to the amount of dust. Writing the slope as $s = E(U-B)/E(B-V)$, which depends only on the dust law, the combination

$$
Q = (U-B) - s\,(B-V)
$$

is unchanged by reddening: adding $E(B-V)$ to $B-V$ and $s\,E(B-V)$ to $U-B$ leaves $Q$ the same. For hot main-sequence stars the intrinsic curve is steep and $Q$ can be calibrated against intrinsic colour, so measuring $Q$ gives the intrinsic colour, then $E(B-V)$, then $A_V$, from photometry only. The method fails where the intrinsic curve runs nearly parallel to the reddening line, because a shift along the curve and a shift along the reddening line can then not be told apart.

## A worked example

The numbers in this example are chosen for illustration. A star with the spectrum of the Sun, so intrinsic $(B-V)_0 = 0.65$, has parallax $10\unit{mas}$, so its distance is $100\unit{pc}$ and its distance modulus is $5\log_{10}(100/10) = 5.00$. It is observed with $V = 9.00$ and $B-V = 0.86$.

The colour excess is $E(B-V) = 0.86 - 0.65 = 0.21$, so $A_V = 3.1\times0.21 = 0.65$ magnitude. The absolute magnitude is $M_V = 9.00 - 5.00 - 0.65 = 3.35$. With the solar bolometric correction, $M_\text{bol} = 3.35 - 0.09 = 3.26$, and

$$
\frac{L}{L_\odot} = 10^{-0.4\,(3.26-4.74)} = 10^{0.592} = 3.9 .
$$

Had the reddening been ignored, the star would have been taken as $0.65$ magnitude fainter, a factor $10^{0.26} = 1.8$ in luminosity, and its colour would have suggested a cooler star.

```python
import numpy as np
h, c, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
planck = lambda lam, T: 2 * h * c**2 / lam**5 / np.expm1(h * c / (lam * k * T))
def band(a, b, T):
    lam = np.linspace(a, b, 41) * 1e-9
    return np.trapezoid(planck(lam, T), lam)
bv = lambda T: -2.5 * np.log10(band(395, 485, T) / band(505, 595, T))
for T in (3000, 5772, 40000):
    print(T, "K:", round(bv(T) - bv(10000), 2))
```

```output
3000 K: 1.58
5772 K: 0.49
40000 K: -0.42
```

## Checks and limits

The blackbody colours computed above, with top-hat bands and the zero set at $10\,000\unit{K}$, can be checked against observed stars. At $40\,000\unit{K}$ the model gives $-0.42$, close to the observed $-0.4$ for the bluest stars, as expected where a hot atmosphere is near a blackbody in the visible. At $5772\unit{K}$ the model gives $0.49$, but the Sun's measured index is about $0.65$. The difference is real physics, not a numerical error: thousands of metal absorption lines crowd the blue part of a cool star's spectrum and remove light from the $B$ band, making the star redder than a blackbody of the same temperature. For this reason calibrations from colour to temperature use model atmospheres or stars with directly measured temperatures, the subject of *Determining stellar effective temperatures*.

## Common mistakes

A colour index is a ratio of fluxes, so it is independent of distance but not of dust: a red colour may mean a cool star or a reddened hot one. The bolometric correction is also not a correction for extinction; the two are applied separately, and confusing them gives wrong luminosities. A bolometric correction depends on the band, so $BC_V$ cannot be applied to a $K$ magnitude. And the sign convention is not universal: some tables define $BC$ with the opposite sign, so a source's definition should be checked before use.

## Connections

Colour indices are the photometric counterpart of the [Harvard spectral classification](harvard-spectral-classification.md) and form the horizontal axis of observed [Hertzsprung–Russell diagrams](../../astrophysics/stars/hertzsprung-russell-diagram.md). Bolometric corrections link the magnitudes of [magnitudes](../../astrophysics/observational-foundations/magnitudes.md) to luminosities. The reddening machinery here is used in later pages on *Main-sequence fitting and cluster distances* and *Colour-magnitude diagrams of star clusters*.
