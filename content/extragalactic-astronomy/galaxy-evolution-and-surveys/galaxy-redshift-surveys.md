---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-redshift-surveys
title: Galaxy redshift surveys
summary: Mapping the three-dimensional galaxy distribution from the CfA survey to 2dF, SDSS and DESI, and redshift-space distortions.
prerequisites: [cosmology/homogeneous-universe/cosmological-redshift, observational-astronomy/data-and-surveys/sky-surveys]
tags: [extragalactic-astronomy, surveys, large-scale-structure, spectroscopy, cosmology]
aliases: [survey di redshift, cataloghi di redshift di galassie, distorsioni nello spazio dei redshift]
references:
  - title: "Overview of the Instrumentation for the Dark Energy Spectroscopic Instrument"
    author: DESI Collaboration
    url: https://arxiv.org/abs/2205.10939
    license: CC-BY-4.0
    note: Checked SDSS and DESI fibre numbers, exposure and set-up times, redshift totals, target classes, the oxygen doublet, the acoustic scale and its first detections.
  - title: "DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints"
    author: DESI Collaboration
    url: https://arxiv.org/abs/2503.14738
    license: CC-BY-4.0
    note: Checked the number of redshifts from the first three years of DESI.
  - title: "Astronomy 2e: The Distribution of Galaxies in Space"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59972/index.cnxml
    license: CC-BY-4.0
    note: Checked the CfA work of Geller and Huchra, the SDSS plates and fibres, and the sizes of voids and superclusters.
  - title: "2dF Galaxy Redshift Survey"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/2dF_Galaxy_Redshift_Survey
    license: CC-BY-SA-4.0
    note: Checked the number of galaxy redshifts, the optical fibres and the 3.9 m telescope.
  - title: "Cosmology and fundamental physics with the Euclid satellite"
    author: Luca Amendola et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5897888/
    license: CC-BY-4.0
    note: Checked the linear distortion parameter as growth rate over bias, the Alcock-Paczynski effect and the 1989 CfA result on filaments.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A photograph of the sky is flat. It shows where galaxies are in direction but not in depth, and a dwarf nearby can look just like a giant far away. A **redshift survey** adds the missing coordinate: it takes a spectrum of every galaxy in a well-defined sample, measures its redshift, and converts the redshift into a distance. The result is a three-dimensional map. Such maps revealed that galaxies lie along filaments and walls around large voids, and they have become one of the main tools of cosmology. The map has a flaw, however. A redshift also contains the galaxy's own motion, so the map is distorted along the line of sight, and the distortion itself turns out to be useful.

## From a spectrum to a position

Lines in the spectrum of a galaxy, such as the absorption lines of calcium in old galaxies or the emission lines of hydrogen and oxygen in star-forming ones, give the [redshift](../../cosmology/homogeneous-universe/cosmological-redshift.md) $z$. A single line is ambiguous, because it could be any line at some redshift. Two or more lines, or a recognisable pair such as the oxygen doublet at $372.6$ and $372.9\unit{nm}$, settle the matter.

The comoving distance then follows from the expansion rate $H(z)$:

$$
\chi(z) = \int_0^z\frac{c\,\dd z'}{H(z')} \;\approx\; \frac{cz}{H_0}\quad (z\ll1).
$$

At $z = 0.1$, with $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$, the linear form gives $428\unit{Mpc}$ and the integral (for a flat universe with $\Omega_m = 0.3$) $418\unit{Mpc}$. At $z = 1$ they give $4280$ and $3300\unit{Mpc}$, so the cosmological model can no longer be ignored. Since $H_0$ itself is uncertain, distances are often quoted in units of $h^{-1}\,\mathrm{Mpc}$, where $h = H_0/(100\unit{km\,s^{-1}\,Mpc^{-1}})$.

## From one galaxy at a time to thousands

The number of galaxies grows with the volume, that is with the cube of the depth, so progress has depended on taking many spectra at once.

| Survey | How spectra were taken | Redshifts |
|---|---|---|
| CfA survey of Geller and Huchra (from the 1980s) | one galaxy at a time, 1.5 m telescope | 18 000 |
| 2dF Galaxy Redshift Survey | optical fibres, 3.9 m telescope | over 200 000 |
| SDSS and its successors to 2020 | 640, later 1000 fibres, 2.5 m telescope | 2.6 million |
| DESI, first three years | 5000 robotic fibres, 4 m telescope | over 30 million |

Margaret Geller, John Huchra and their collaborators at the Harvard-Smithsonian Center for Astrophysics (CfA) chose thin slices of sky. A slice through a structure shows its shape in a way that a sparse sampling of the whole sky does not. In 1989 they reported a sheet of galaxies hundreds of millions of light-years long, the *Great Wall*. Voids in such maps are typically about 150 million light-years ($50\unit{Mpc}$) across.

The Sloan Digital Sky Survey (SDSS) plugged fibres by hand into a metal plate drilled for each field. The Dark Energy Spectroscopic Instrument (DESI) moves its fibres with small robots.

**Worked comparison.** The later SDSS spectrographs took 1000 spectra in three exposures of 15 minutes, with about 19 minutes for calibration and changing the plate: 1000 in 64 minutes, or about 940 an hour. DESI in good conditions exposes for $1000\unit{s}$ and needs about $120\unit{s}$ to move on: $5000\times3600/1120\approx16\,000$ an hour, 17 times faster. In two hours it can observe more targets than that CfA survey did in years.

## What the map leaves out

No survey sees everything, and the gaps must be known as precisely as the galaxies.

**The brightness limit.** Suppose galaxies are chosen to be brighter than apparent magnitude $17.8$. At $z = 0.05$ the distance modulus is $36.7$, so the survey includes galaxies more luminous than absolute magnitude $-18.9$. At $z = 0.2$ the modulus is $40.0$ and only those above $-22.2$ remain, 20 times more luminous (ignoring the shift of the spectrum through the filter). The map thins out with depth even if the universe does not. The *selection function*, the fraction of galaxies that would be included at each redshift, corrects for this statistically.

**The choice of targets.** Because spectra are costly, distant surveys pick by colour the types that give a redshift easily: luminous red galaxies, star-forming galaxies with strong oxygen emission, quasars. Each type traces matter a little differently. On large scales the density contrast of galaxies is roughly proportional to that of matter, $\delta_g = b\,\delta$, and the factor $b$ is the *bias*.

**Holes.** Dust in the Milky Way hides part of the sky, bright stars mask small patches, and two fibres cannot be placed arbitrarily close together, so dense clusters lose members. Clustering is therefore measured against a random catalogue with the same boundaries, holes and selection function.

## Redshift-space distortions

A galaxy with peculiar velocity $v_\parallel$ along the line of sight (positive when receding) has its redshift changed by $v_\parallel(1+z)/c$. We read the change as distance and place the galaxy at

$$
s = \chi + \frac{(1+z)\,v_\parallel}{H(z)} .
$$

Near us $300\unit{km/s}$ becomes a displacement of $300/70 = 4.3\unit{Mpc}$. Positions across the line of sight are untouched. Two patterns result.

![Left: true positions in a computed toy model with a compact cluster (centre), a ring of galaxies around it falling inwards, and field galaxies. Right: the same galaxies placed according to their redshifts. The cluster is stretched along the line of sight and the infalling ring is squashed.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/redshift-space-distortions.svg)

**Stretching on small scales.** Inside a cluster galaxies move in all directions. With a velocity dispersion of $800\unit{km/s}$, as in the figure, a cluster $2\unit{Mpc}$ across is smeared over $\pm800/70 = \pm11\unit{Mpc}$ in depth. In a map it becomes a spike pointing at the observer, a **finger of God**. No such structure exists in space.

**Squashing on large scales.** Around a large overdensity galaxies are falling in. Those on the near side move away from us, so they appear farther than they are; those on the far side approach us and appear nearer. The structure looks flattened along the line of sight. This is the **Kaiser effect**.

The second effect can be calculated. In linear theory matter flows towards overdensities at a rate set by the growth rate $f = \dd\ln\delta/\dd\ln a$, where $a$ is the scale factor. For a plane wave of density $\delta$ with wavevector $\vec k$, mass conservation $\nabla\cdot\vec v = -aHf\delta$ (comoving coordinates) has the solution $\vec v = \mathrm{i}\,aHf\,\delta\,\vec k/k^2$, as substitution shows, since $\nabla\to\mathrm{i}\vec k$. The displacement in depth is $u = v_\parallel/(aH)$. Displacing galaxies changes their density by $-\partial u/\partial\chi$, which here is

$$
-\mathrm{i}k_\parallel\cdot\frac{\mathrm{i}f\,\delta\,k_\parallel}{k^2} = f\mu^2\delta ,\qquad \mu = \frac{k_\parallel}{k} .
$$

Adding this to the galaxies' own contrast $b\,\delta$ gives

$$
\delta_s = (b+f\mu^2)\,\delta = b\,(1+\beta\mu^2)\,\delta ,\qquad \beta = \frac fb .
$$

The [power spectrum](../../cosmology/large-scale-structure/matter-power-spectrum.md), quadratic in $\delta$, is multiplied by $(1+\beta\mu^2)^2$.

**Checks.** For waves across the line of sight, $\mu = 0$ and nothing changes. If structure did not grow, $f = 0$, the effect would vanish. In general relativity $f\approx\Omega_m(z)^{0.55}$, so today, with $\Omega_m = 0.3$, $f = 0.52$. For galaxies with $b = 1.5$ this means $\beta = 0.34$, and power along the line of sight is raised by $1.34^2 = 1.8$. The formula fails on small scales, where velocities are not linear and fingers of God take over.

## What the maps are used for

The anisotropy gives $\beta$, and with the clustering strength of the galaxies it measures how fast structure grows. This tests gravity itself: a different law of gravity could have the same expansion history but a different $f$.

The second use is a ruler. Sound waves in the early universe left a slight preference for galaxies to be separated by about $150\unit{Mpc}$ (comoving). These **baryon acoustic oscillations** were first detected in 2005, in SDSS and 2dF data. At $z = 0.5$, where $\chi = 1890\unit{Mpc}$, the ruler spans an angle of $150/1890 = 0.0794\unit{rad} = 4.5^\circ$ across the sky. Along the line of sight, with $H = 92\unit{km\,s^{-1}\,Mpc^{-1}}$ at that epoch, it spans $\Delta z = 150H/c = 0.046$. The first measures distance, the second the expansion rate. The excess of pairs at this separation is small, of the order of one percent or less, which is why very many redshifts are needed.

Converting redshifts with a wrong cosmological model also makes the clustering look anisotropic, the *Alcock-Paczyński effect*. Analyses fit both kinds of distortion together.

## Common misconceptions

- **"A redshift survey measures distances."** It measures redshifts. The distance is inferred with a model, and includes the error from peculiar motion.
- **"Fingers of God are real filaments."** Real filaments point in all directions. The fingers all point at us.
- **"Peculiar velocities matter most far away."** The shift in position is typically a few megaparsecs at any depth, so its *relative* size is largest nearby.
- **"The empty outskirts of a map are voids."** The thinning with depth comes from the brightness limit.

## Connections

These surveys follow up the images of [wide-field sky surveys](../../observational-astronomy/data-and-surveys/sky-surveys.md), from which their targets are chosen. Later pages use them for the *cosmic web*, for the *luminosity function* of galaxies, and to train *photometric redshifts*, which replace the spectrum with colours and lose precision in depth. The fit of the acoustic scale over many redshifts is part of the evidence for [accelerating expansion](../../cosmology/dark-matter-and-dark-energy/accelerating-expansion.md).
