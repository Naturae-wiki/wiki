---
id: stellar-astronomy/variable-stars/mira-and-long-period-variables
title: Mira and long-period variables
summary: Cool, luminous giants on the asymptotic giant branch that pulsate with periods of hundreds of days and huge visual amplitudes. Why their periods are long, why the amplitude is so much smaller in the infrared, and how their infrared period-luminosity relation gives distances.
prerequisites: [stellar-astronomy/variable-stars/stellar-pulsation-and-the-kappa-mechanism]
tags: [astrophysics, stars, variable-stars, pulsation, distance-scale]
aliases: [variabili di tipo Mira, variabili a lungo periodo]
references:
  - title: "The period-luminosity relation for Mira variables in the Milky Way using Gaia DR3: a further distance anchor for H0"
    author: J. L. Sanders
    url: https://arxiv.org/abs/2304.01671
    license: CC-BY-4.0
    note: Checked that Miras are thermally pulsing AGB stars, periods of 100 to 1000 days, amplitudes above 2.5 mag in V and 0.3 to 1 mag in Ks, PL scatter, O-rich and C-rich types and a Ks calibration.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Mira variables are the giants among pulsating stars. They are cool, swollen stars late in their lives, on the asymptotic giant branch, and they expand and contract with periods of hundreds of days. In visible light the change is spectacular: such a star can brighten by a factor of ten or more and then fade almost from view over a cycle. In the infrared, where most of its energy comes out, the same star changes by less than a magnitude. Both facts follow from simple physics. The long period is the sound-crossing time of a very large, very tenuous star, and the contrast between visible and infrared amplitudes comes from how steeply the visible light of a cool body depends on its temperature. Miras also obey a period-luminosity relation, tightest in the infrared, which makes them distance indicators for old and intermediate-age populations. The broader group of *long-period variables* includes Miras and the many red giants that vary with smaller amplitudes, less regularly or with several periods at once.

## What makes a star a Mira

Sanders (2023), in a study calibrating their distances with Gaia parallaxes, describes Mira variables as thermally pulsing stars of the asymptotic giant branch (AGB), with characteristic periods between $100$ and $1000$ days and large amplitudes: more than about $2.5$ magnitudes in the visual $V$ band, but only about $0.3$ to $1$ magnitude in the near-infrared $K_s$ band at $2.2\,\mu\mathrm{m}$. Thermally pulsing refers to the AGB stage in which a thin helium-burning shell switches on and off; it is a different process from the pulsation that makes the star variable, and it should not be confused with it. Mira pulsation is a radial oscillation of the vast envelope, of the kind described on [stellar pulsation and the kappa mechanism](stellar-pulsation-and-the-kappa-mechanism.md).

AGB stars dredge freshly made carbon up to their surfaces. Depending on how much, and so largely on the star's initial mass and composition, the atmosphere is dominated either by oxygen-rich molecules or by carbon-rich ones, and Miras come in both kinds. Both follow period-luminosity relations, but the oxygen-rich ones give tighter relations in the near-infrared, which Sanders attributes to significant circumstellar dust around the carbon-rich stars.

## Why the periods are so long

The pulsation page shows that the fundamental period of a star scales with its mean density as $\Pi\propto\bar\rho^{-1/2}$, and for a uniform-density model

$$
\Pi \approx \sqrt{\frac{3\pi}{2\gamma G\bar\rho}},
$$

with $\gamma$ the ratio of specific heats. An AGB star of about a solar mass can have a radius of a few hundred solar radii. Taking, for illustration, $M = 1\,M_\odot$ and $R = 300\,R_\odot$,

$$
\bar\rho = \frac{M}{\tfrac43\pi R^3} = \frac{1.989\times10^{30}\unit{kg}}{\tfrac43\pi\,(2.09\times10^{11}\unit{m})^3} \approx 5.2\times10^{-5}\unit{kg\,m^{-3}},
$$

about twenty thousand times less dense than air at sea level. With $\gamma = 5/3$,

$$
\Pi \approx \sqrt{\frac{3\pi}{2\times\tfrac53\times6.674\times10^{-11}\times5.2\times10^{-5}}}\unit{s} \approx 2.8\times10^{7}\unit{s} \approx 330\ \text{days}.
$$

The same mass with $R = 200\,R_\odot$ gives about $180$ days. The crude model, which ignores the star's strong central concentration, lands inside the observed range of $100$ to $1000$ days, and it explains the trend: as an AGB star grows, its density falls and its period lengthens.

## Why the visual amplitude is so much larger

Over a cycle a Mira's effective temperature changes by several hundred kelvin. For a cool star the visual band lies far out on the short-wavelength side of the Planck curve, where the emitted intensity depends exponentially on temperature, roughly as $e^{-hc/\lambda k_BT}$. At $2.2\,\mu\mathrm{m}$ the band lies near the peak and on the long-wavelength side, where intensity rises only roughly in proportion to $T$. The bolometric flux, proportional to $T^4$, sits in between.

As a worked example, hold the radius fixed and let the temperature swing between $3200$ and $2600\unit{K}$. The change in magnitude in a band at wavelength $\lambda$ is $2.5\log_{10}[B_\lambda(3200)/B_\lambda(2600)]$:

```python
import math
h, c, k = 6.626e-34, 2.998e8, 1.381e-23
B = lambda lam, T: 1 / (lam**5 * (math.exp(h * c / (lam * k * T)) - 1))
for name, lam in (("V", 0.55e-6), ("K", 2.2e-6)):
    print(f"{name}: {2.5 * math.log10(B(lam, 3200) / B(lam, 2600)):.2f} mag")
print(f"bolometric: {2.5 * math.log10((3200 / 2600)**4):.2f} mag")
```

```output
V: 2.05 mag
K: 0.57 mag
bolometric: 0.90 mag
```

The model gives a visual amplitude of about two magnitudes and an infrared amplitude about a quarter as large, close to the observed pattern. It still falls short of the largest visual amplitudes, because a second effect is at work: as the atmosphere cools, molecules such as titanium oxide in oxygen-rich stars form in larger amounts and absorb strongly in the visible, pushing the visual minimum deeper. Radius changes, which the model ignores, matter much less in the visible than the temperature does.

![Model light curves over two cycles for a star whose temperature swings between 3200 and 2600 kelvin at fixed radius, computed from the Planck function. The solid V-band curve dims by about two magnitudes at minimum, while the dashed K-band curve dims by only about 0.6 magnitude.](../../../figures/stellar-astronomy/variable-stars/mira-colour-amplitude.svg)

## The infrared period-luminosity relation

Like Cepheids, Miras of longer period are more luminous. In the $K_s$ band, where dust extinction is small and the light curve varies least, the relation is tight; Sanders quotes a typical scatter of about $0.2$ magnitude for single observations and $0.1$ magnitude for mean magnitudes. One calibration cited in that paper, from Miras in globular clusters and with radio parallaxes, has the form

$$
M_{K} = -7.25 - 3.50\,(\log_{10}P - 2.38),
$$

with $P$ in days and the brightness increasing (the magnitude becoming more negative) with period.

Apply it to an illustrative oxygen-rich Mira with $P = 300$ days and a mean apparent magnitude $K = 4.0$, neglecting extinction. Then $\log_{10}P = 2.477$, so $M_K = -7.25 - 3.50\times0.097 = -7.59$. The distance modulus is $m - M = 11.59$, and

$$
d = 10^{(m - M + 5)/5}\unit{pc} = 10^{3.318}\unit{pc} \approx 2.1\unit{kpc}.
$$

A $0.1$ magnitude scatter corresponds to a $10^{0.02}-1\approx5$ per cent error in distance for a single star. Miras are older and fainter than long-period Cepheids, but they are far more common in old populations and much brighter in the infrared than RR Lyrae stars, which is why they have been used as an independent route to the Hubble constant.

## Checks and limits

Two checks support the picture. The period estimate scales correctly: doubling the radius at fixed mass multiplies $\Pi$ by $2^{3/2}\approx2.8$, so the sequence of periods tracks the star's growth up the AGB. And the amplitude estimate reverses in the right limit: for a hot star, where the visual band lies near the Planck peak, the visual and infrared amplitudes for the same temperature change become similar, as they are for Cepheids. The models fail in detail for good reasons. Mira atmospheres are extended, shocked by each pulsation and filled with molecules and dust, so a single effective temperature is a rough description, and the periods of some stars drift over time.

## Common misconceptions

A ten-fold change in visible brightness does not mean a ten-fold change in power output; the bolometric change is under a magnitude, and much of the visual swing is a shift of light between wavelengths and its absorption by molecules. The thermal pulses of the AGB are not the Mira pulsation; they are episodes of shell burning deep inside, on a much longer timescale. Not every red variable is a Mira: semiregular and irregular red giants have smaller amplitudes and less regular cycles, and the dividing line is drawn by convention on amplitude. Finally, Miras are not young massive supergiants like Cepheids: they are evolved stars of low or intermediate mass, whose luminosity comes from shell burning around a small, dense core.

## Place in the wiki

This page applies the period-density relation and driving discussed on [stellar pulsation and the kappa mechanism](stellar-pulsation-and-the-kappa-mechanism.md) to the extreme case of AGB stars, and sits among the families of [classification of variable stars](classification-of-variable-stars.md). The stars reach this stage after the [red giant branch](../evolved-stars/red-giant-branch.md) and [horizontal branch](../evolved-stars/horizontal-branch-and-red-clump.md), and their heavy mass loss leads on to planetary nebulae and [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md). Their use as a distance indicator connects with *the period-luminosity relation* for Cepheids, and the region of the HR diagram where the hotter pulsators live is the subject of *the instability strip*.
