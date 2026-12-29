---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/quasars
title: Quasars as observed objects
summary: How quasars were discovered, what their spectra look like, how luminous and how distant they are, which galaxies host them, and how surveys pick them out from the far more numerous stars.
prerequisites: [astrophysics/galaxies/active-galactic-nuclei]
tags: [astrophysics, extragalactic-astronomy, quasars, active-galaxies, spectroscopy, surveys]
aliases: [quasar, quasi-stellar object, sorgente quasi stellare]
references:
  - title: "Astronomy 2e, section 27.1: Quasars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59962/index.cnxml
    license: CC-BY-4.0
    note: Checked the 1963 identification of 3C 273, the radio-quiet objects, QSOs bright in infrared and X-rays, luminosities up to 10^14 solar, hosts with equal redshift, and counts of known quasars.
  - title: "Astronomy 2e, section 27.3: Quasars as probes of evolution in the universe"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59966/index.cnxml
    license: CC-BY-4.0
    note: Checked the Lyman line at 121.6 nm, that quasar numbers peaked when the universe was about a fifth of its present age and that quasars are seen a few hundred million years after the big bang.
  - title: "Astronomy 2e, section 27.2: Supermassive black holes, what quasars really are"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59965/index.cnxml
    license: CC-BY-4.0
    note: Checked that quasar visible light varies on timescales of 5 to 2000 days, limiting the emitting region to that many light-days.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

On a photograph a quasar is a point of light, indistinguishable from the thousands of faint stars around it. Its spectrum gives it away: broad emission lines from hot gas, displaced far to the red. That displacement places the object billions of light-years away, so the point of light must be enormously powerful, often outshining the whole galaxy around it. The [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md) page explains the engine, a black hole fed by a disk of gas. This page is about the quasar as an astronomer meets it: how it is recognised, what its light says, and how it is found among the stars.

## From radio stars to quasi-stellar objects

Radio surveys of the 1950s found many strong sources, and as positions improved some of them coincided with faint blue star-like objects. Their optical spectra showed emission lines that matched no known element. In 1963 Maarten Schmidt noticed that the lines of the source 3C 273 had the spacing of the hydrogen Balmer series, shifted to longer wavelengths. Read as a Doppler shift, the recession speed was about $45\,000\unit{km/s}$, some 15 percent of the speed of light, far beyond any star of the Milky Way, which would escape the Galaxy at a few hundred $\mathrm{km/s}$. The name *quasar*, from quasi-stellar radio source, records this history.

Later searches turned up objects with the same spectra but no detectable radio emission, and others that stood out in infrared or X-rays rather than radio. Astronomers therefore speak of quasi-stellar objects, QSOs, and use "quasar" for the whole class whatever its radio brightness. In the unified picture a quasar is simply the most luminous kind of type 1 active nucleus: the broad-line region and the accretion disk are seen directly, and the nucleus can outshine its whole host galaxy.

## What the spectrum shows

A quasar spectrum has three ingredients, and each tells something different.

The **continuum** is a broad hump rising into the ultraviolet, the summed glow of an accretion disk whose temperature falls with distance from the centre, with X-rays from hot gas above it and infrared from warm dust further out. This is why the first optical counterparts looked like faint blue stars.

The **broad emission lines** come from clouds moving at thousands of $\mathrm{km/s}$ around the black hole. The strongest in the rest-frame ultraviolet are hydrogen Lyman alpha at $121.6\unit{nm}$, triply ionised carbon (C IV) at $154.9\unit{nm}$ and singly ionised magnesium (Mg II) at $279.8\unit{nm}$; in the visible the Balmer lines such as H beta at $486.1\unit{nm}$ dominate. Narrow forbidden lines from more distant, slower gas sit on top of them.

The **absorption lines** are not made by the quasar at all. Every cloud of neutral hydrogen between us and the quasar absorbs at its own Lyman alpha wavelength, shifted by its own smaller redshift. The result, on the blue side of the quasar's Lyman alpha emission line, is a dense thicket of narrow lines called the Lyman alpha forest. Absorption lines of heavier elements mark denser gas, often in galaxies, along the same sightline. A quasar is thus also a background lamp shining through the intervening universe.

All three features share the same rule: a line emitted at wavelength $\lambda_\text{rest}$ by a source at redshift $z$ arrives at

$$
\lambda_\text{obs} = (1+z)\,\lambda_\text{rest}.
$$

Here $z$ is dimensionless and the two wavelengths have the same units. For a source at cosmological distance, $z$ measures how much the universe has expanded while the light travelled, as explained under [cosmological redshift](../../cosmology/homogeneous-universe/cosmological-redshift.md), not a speed through space.

![Observed wavelength of four strong quasar emission lines against redshift, with the band from 380 to 900 nanometres shaded. Each line is a straight line through its rest wavelength; Lyman alpha enters the optical band near redshift 2.1 and leaves it near 6.4, which is why different lines identify quasars at different distances.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/quasar-line-windows.svg)

## A worked example: which lines can we see?

Take a quasar at $z = 3$ observed with an optical spectrograph covering $380$ to $900\unit{nm}$. Multiplying each rest wavelength by $1+z = 4$ gives Lyman alpha at $486.4\unit{nm}$, C IV at $619.6\unit{nm}$, Mg II at $1119\unit{nm}$ and H beta at $1944\unit{nm}$. Only the first two fall in the band; the lines that identify nearby quasars have moved into the infrared. The Lyman alpha forest fills the spectrum blueward of $486\unit{nm}$, and below the hydrogen ionisation edge at $91.2\unit{nm}$, observed at $4\times91.2 = 364.8\unit{nm}$, intervening gas can absorb almost all the light.

Inverting the same relation gives the redshift range over which a line stays in the band, $z = \lambda_\text{obs}/\lambda_\text{rest}-1$:

```python
band = (380.0, 900.0)  # nm, optical spectrograph
lines = {"Lyman alpha": 121.6, "C IV": 154.9, "Mg II": 279.8, "H beta": 486.1}
for name, lam in lines.items():
    zmin, zmax = (max(0, band[0] / lam - 1), band[1] / lam - 1)
    print(f"{name:12s} z = {zmin:.2f} to {zmax:.2f}")
```

```output
Lyman alpha  z = 2.12 to 6.40
C IV         z = 1.45 to 4.81
Mg II        z = 0.36 to 2.22
H beta       z = 0.00 to 0.85
```

So above $z\approx6.4$ even Lyman alpha has left the optical band, and the most distant quasars must be confirmed with infrared spectrographs. A redshift is secure when two or more lines give the same $z$; a single line could be misidentified.

**Check.** At $z = 0$ every observed wavelength equals the rest wavelength, and each line in the figure starts at its laboratory value. Because $\lambda_\text{obs}$ is proportional to $\lambda_\text{rest}$, ratios of wavelengths are unchanged by redshift: the ratio of C IV to Lyman alpha is $154.9/121.6 = 1.274$ at every $z$. This invariance is what let Schmidt recognise the Balmer pattern in 3C 273, since the spacing in wavelength grows with $z$ but the ratios do not.

## Finding quasars in surveys

Quasars are rare on the sky compared with stars of the same apparent brightness, so the problem is one of selection. Several criteria are used, often together. **Colour selection** uses images in several filters: at low redshift the blue continuum makes a quasar stand out from most stars, while at high redshift the absorption shortward of Lyman alpha removes its light from the bluer filters, so the object looks unusually red. **Radio, X-ray and infrared emission** flag candidates independently of optical colour, since many quasars are bright in one or more of these bands. **Variability** in repeated images separates quasars, whose brightness changes over days to years, from most stars. **Spectroscopy** finally confirms candidates through their emission lines and gives their redshifts.

Large surveys combining these methods have catalogued more than a million quasars, with spectra for more than a hundred thousand. Every quasar redshift is positive; no blueshifted quasar has been found, as expected if their redshifts come from cosmic expansion.

## Luminosity, distance and hosts

Once the redshift is known, cosmology gives a distance and the apparent brightness gives a luminosity. Summed over all wavelengths, the most powerful quasars reach about $10^{14}$ solar luminosities, ten to a hundred times a luminous elliptical galaxy. Their variability on timescales of days to months limits the emitting region to light-days or light-months, the argument made on the [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md) page.

Whether the redshifts really mean distance was settled by imaging the faint galaxies around quasars, which is hard from the ground because turbulence spreads the quasar's light over its host. Space telescope images show quasars in the centres of both spiral and elliptical galaxies, with the host's starlight at the same redshift as the quasar. Many hosts are disturbed or have close companions, which links quasar activity to [galaxy interactions](../interactions-and-mergers/galaxy-interactions-and-tidal-tails.md) that drive gas towards the centre.

Counts at different redshifts show strong evolution. The number of luminous quasars per unit volume peaked when the universe was about a fifth of its present age and has fallen steeply since, roughly in step with the cosmic rate of star formation. Quasars are seen already a few hundred million years after the big bang, so their black holes grew very quickly.

## Common misconceptions

A quasar is not a special kind of star, nor a separate kind of object from other active nuclei: it is the luminous end of the same population, seen from a direction that exposes the broad-line region. A large redshift does not mean the quasar is racing through space at nearly the speed of light; the special relativistic Doppler formula sometimes quoted for this gives a number with no clear physical meaning for cosmological redshifts. Quasars are not rare because they are exotic but because they are a short-lived phase: the black holes that powered them still sit, mostly dormant, in present-day galaxies.

## Connections

This page builds on the engine and unified model of [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md) and uses the redshift of [cosmological redshift](../../cosmology/homogeneous-universe/cosmological-redshift.md). The dormant remnants of the quasar era are the subject of [supermassive black holes in galaxy centres](supermassive-black-holes-in-galaxy-centres.md). Later pages treat their relatives, *Seyfert galaxies*, *radio galaxies* and *blazars*, the methods of *measuring supermassive black hole masses*, and *AGN feedback*, through which quasars may limit star formation in their hosts.
