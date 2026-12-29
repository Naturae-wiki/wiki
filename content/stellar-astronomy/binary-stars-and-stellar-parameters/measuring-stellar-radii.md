---
id: stellar-astronomy/binary-stars-and-stellar-parameters/measuring-stellar-radii
title: Measuring stellar radii
summary: Stars other than the Sun are far too small on the sky to see as discs, so their radii come from interferometric angular diameters, lunar occultations, eclipsing binaries, or the luminosity and effective temperature through the Stefan-Boltzmann law.
prerequisites: [stellar-astronomy/binary-stars-and-stellar-parameters/eclipsing-binaries, stellar-astronomy/spectra-and-classification/effective-temperature-determination]
tags: [stellar-astronomy, stellar-radii, interferometry, occultations, stefan-boltzmann-law]
aliases: [raggi stellari, diametri stellari]
references:
  - title: "Diameters of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59900/index.cnxml
    license: CC-BY-4.0
    note: Checked the lunar occultation method and its zodiac restriction, eclipsing binary radii, and the equal-temperature ratio argument, luminosity ratio 8200 giving radius ratio 91.
  - title: "Radio Telescopes"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59809/index.cnxml
    license: CC-BY-4.0
    note: Checked that an interferometer's resolution is set by the separation of its telescopes rather than their apertures.
  - title: "Measuring Stellar Masses"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59899/index.cnxml
    license: CC-BY-4.0
    note: Checked the luminosity of Sirius, 23 times the Sun's.
  - title: "The H–R Diagram"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59901/index.cnxml
    license: CC-BY-4.0
    note: Checked that Sirius B is hotter than Sirius A, being brighter in the ultraviolet.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The Sun is the only star whose disc we see easily; apart from a few large, nearby giants resolved with special techniques, every other star is so far away that even a large telescope shows it as a point blurred by the atmosphere. Its radius has to be found indirectly. There are two broad routes. The geometric route measures an angle, the angular diameter of the disc, and multiplies it by the distance; interferometry and lunar occultations work this way, and so, without needing the distance, do eclipsing binaries, which turn time into length through the orbital speed. The physical route uses the fact that a star's luminosity is its surface area times the flux from each square metre, so that the luminosity and the effective temperature together fix the radius. Each method has its own range, its own systematic errors, and its own class of stars it suits.

## Angle and distance

A sphere of radius $R$ at distance $d \gg R$ subtends an angular diameter $\theta = 2R/d$ in radians. For the Sun, about half a degree across, the radius follows at once. For other stars the angles are tiny: a star the size of the Sun at 10 parsecs subtends just under a milliarcsecond, $4.5\times10^{-9}$ radians. Measuring $\theta$ is the hard part; the distance usually comes from the parallax. The radius error then combines the fractional errors of both, $\delta R/R = \sqrt{(\delta\theta/\theta)^2 + (\delta d/d)^2}$ for independent errors.

## Interferometry

A single telescope of aperture $D$ cannot resolve detail finer than about $1.22\lambda/D$, so a disc of a few milliarcseconds would need a mirror tens of metres across at visible wavelengths, and atmospheric turbulence blurs far coarser scales than that. An interferometer combines light from two telescopes a baseline $B$ apart. The two beams interfere, and the contrast of the fringes, called the visibility $V$, measures how much the source is spread out on the sky in the direction of the baseline. The resolution is set by the separation of the telescopes, not by the size of each one.

For a point source the fringes have full contrast, $V = 1$. For an extended source each part of the disc makes its own fringe pattern, shifted slightly, and the sum is washed out. The van Cittert-Zernike theorem states that the visibility is the Fourier transform of the brightness on the sky, normalised to one at zero baseline. For a uniformly bright disc of angular diameter $\theta$ the transform of a circle is an Airy function:

$$
V(B) = \left|\frac{2J_1(x)}{x}\right|,\qquad x = \frac{\pi\theta B}{\lambda},
$$

where $J_1$ is the Bessel function of order one. The first zero of $J_1$ lies at $x = 3.832$, so the visibility first vanishes at $B_0 = 3.832\lambda/\pi\theta = 1.22\lambda/\theta$. Measuring $V$ at several baselines and fitting this curve gives $\theta$. Real stars are darker near the limb, because we see cooler, higher layers there, so the uniform-disc diameter is slightly smaller than the true one; models of limb darkening convert one to the other, a correction of a few per cent that depends on wavelength.

![Computed fringe visibility of a uniformly bright stellar disc against baseline at a wavelength of 700 nm, for angular diameters of 5.7 and 2.8 milliarcseconds, solid and dashed. Larger discs lose contrast at shorter baselines; the dots mark the first nulls, at 31 m for the larger disc and twice that for the smaller.](../../../figures/stellar-astronomy/binary-stars-and-stellar-parameters/uniform-disc-visibility.svg)

## Lunar occultations

When the Moon passes in front of a star, the star does not vanish instantly: its disc is covered over a short interval. The Moon moves against the stars at about $360^\circ$ per sidereal month of $27.32$ days, which is $0.55$ arcseconds per second. A disc of a few milliarcseconds is therefore covered in some milliseconds. With fast photometry the light curve, which shows diffraction fringes from the sharp lunar limb smeared by the finite size of the star, can be fitted for $\theta$. The method gives precise one-dimensional diameters and can split close binaries, but it works only for reasonably bright stars that lie near the ecliptic, along the band the Moon covers, and each star can be observed only when an occultation happens.

## Eclipsing binaries

In an [eclipsing binary](eclipsing-binaries.md) the radii come from time rather than angle. The duration of an eclipse, multiplied by the relative orbital speed from the radial velocities, gives each star's diameter in metres directly, with no distance involved. Double-lined eclipsing systems give radii accurate to a few per cent or better and, together with the masses, provide the strongest tests of stellar models. Their limitation is the sample: only binaries seen nearly edge-on eclipse, and the stars in close binaries may have been altered by their companions.

## The Stefan-Boltzmann method

A star radiating as a sphere of effective temperature $T_\text{eff}$ emits flux $\sigma T_\text{eff}^4$ from every square metre of its surface $4\pi R^2$. Its luminosity is therefore

$$
L = 4\pi R^2\sigma T_\text{eff}^4,\qquad\text{so}\qquad \frac{R}{R_\odot} = \left(\frac{L}{L_\odot}\right)^{1/2}\left(\frac{T_\odot}{T_\text{eff}}\right)^{2}.
$$

This is in fact the definition of $T_\text{eff}$, so the method is only as good as the luminosity, which needs the distance and a bolometric correction, and the temperature, which comes from spectra or colours. Because $R \propto T_\text{eff}^{-2}$, a 2 per cent error in temperature gives a 4 per cent error in radius. The method applies to any star with a known distance, which makes it the only one available for most stars, but it is not independent of the others: interferometric angular diameters are used to calibrate the temperature scales it relies on.

Two stars of the same temperature but very different luminosities must differ in radius. If one star emits 8200 times the light of another at the same temperature, its radius is $\sqrt{8200} \approx 91$ times larger. Introductory texts sometimes illustrate this with Sirius and its white-dwarf companion, but the companion is in fact considerably hotter than Sirius, so the equal-temperature assumption does not hold there.

## A worked example: Sirius

Take Sirius A with $L = 23\,L_\odot$ and $T_\text{eff} = 10\,000\unit{K}$, against $T_\odot = 5800\unit{K}$, round values used in introductory texts. Then

$$
\frac{R}{R_\odot} = \sqrt{23}\times\left(\frac{5800}{10\,000}\right)^2 = 4.80\times0.336 = 1.61.
$$

With $R_\odot = 6.957\times10^8\unit{m}$, $R = 1.12\times10^9\unit{m}$. At a distance of $8.6$ light-years, $8.14\times10^{16}\unit{m}$, the angular diameter would be

$$
\theta = \frac{2R}{d} = \frac{2.24\times10^{9}}{8.14\times10^{16}} = 2.76\times10^{-8}\unit{rad} = 5.7\unit{mas}.
$$

An interferometer at $\lambda = 700\unit{nm}$ would see the fringes vanish at $B_0 = 1.22\times7.0\times10^{-7}/2.76\times10^{-8} = 31\unit{m}$, the curve in the figure. At $1.6\unit{\mu m}$ in the near infrared the null moves out to $71\unit{m}$. A Moon passing across such a disc, if the star lay on its path, would take $5.7\times10^{-3}/0.549 \approx 0.010\unit{s}$ to cover it.

## Checks

For the Sun, $L = L_\odot$ and $T_\text{eff} = T_\odot$ give $R = R_\odot$, as the formula must. Dimensionally, $L/\sigma T^4$ has units $\mathrm{W}/(\mathrm{W\,m^{-2}}) = \mathrm{m^2}$. As the baseline goes to zero, $2J_1(x)/x \to 1$ and every source looks like a point, and as $\theta \to 0$ the null retreats to infinite baseline: an unresolved star cannot be measured at any finite baseline, only bounded.

## Misconceptions

A star that looks larger in a photograph is not physically larger: the size of a stellar image reflects its brightness, the optics and atmospheric seeing, not the disc. A first null in the visibility does not mean the star has disappeared; it means the fringe contrasts from the two halves of the disc cancel at that baseline. The Stefan-Boltzmann radius is not a direct measurement but an inference whose accuracy rests on the distance and temperature. Finally, "the radius" of a giant with an extended atmosphere depends on wavelength, because we see to different depths at different wavelengths.

## Connections

This page builds on the light-curve analysis of [eclipsing binaries](eclipsing-binaries.md) and the temperature methods of [determining effective temperatures](../spectra-and-classification/effective-temperature-determination.md), which in turn use measured angular diameters. With masses from [spectroscopic binaries](spectroscopic-binaries.md), radii give surface gravities and mean densities, test stellar structure models, and anchor the mass-radius relations of main-sequence stars. Asteroseismology offers a further route to radii for oscillating stars.
