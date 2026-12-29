---
id: extragalactic-astronomy/interactions-and-mergers/starburst-galaxies
title: Starburst galaxies
summary: Galaxies forming stars far faster than they can sustain, how the pace is measured in ultraluminous infrared galaxies, how supernovae drive galactic winds, and what triggers a burst.
prerequisites: [extragalactic-astronomy/interactions-and-mergers/galaxy-mergers]
tags: [extragalactic-astronomy, star-formation, galactic-winds, infrared-astronomy]
aliases: [galassie starburst, galassie con formazione stellare intensa]
references:
  - title: Starburst galaxy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Starburst_galaxy
    license: CC-BY-SA-4.0
    note: Checked the definitions, the depletion times of 0.1 and 1 to 2 billion years, the Milky Way's rate, the local shares, M82 and M81, and post-starburst galaxies.
  - title: High-redshift star formation in the Atacama large millimetre/submillimetre array era
    author: J. A. Hodge, E. da Cunha
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7813222/
    license: CC-BY-4.0
    note: Checked main-sequence outliers (about 2 percent), gas content against efficiency, and luminosities, rates and abundance of submillimetre galaxies.
  - title: "DUVET: sub-kiloparsec resolved star formation driven outflows in a sample of local starbursting disk galaxies"
    author: B. Reichardt Chu et al.
    url: https://arxiv.org/abs/2402.17830
    license: CC-BY-4.0
    note: Checked the mass loading of ionised gas (about 0.1 to 10) and the gas phases of winds in ultraluminous galaxies.
  - title: "A Review of Galaxy Quenching, Part II: Theoretical Solutions and Direct Observational Tests"
    author: Asa F. L. Bluck
    url: https://arxiv.org/abs/2608.07247
    license: CC-BY-4.0
    note: Checked supernova energy, wind speeds of hot, warm and cold gas, M82, post-starburst spectra, and the halo mass above which such winds do not escape.
  - title: Cosmic Star-Formation History Measured at 1.4 GHz
    author: A. M. Matthews, J. J. Condon, W. D. Cotton, T. Mauch
    url: https://arxiv.org/abs/2104.11756
    license: CC-BY-4.0
    note: Checked the conversion from infrared luminosity to star formation rate for a Kroupa initial mass function.
  - title: NOEMA High Fidelity Imaging of the Molecular Gas in and around M 82
    author: N. Krieger et al.
    url: https://arxiv.org/abs/2105.07440
    license: CC-BY-4.0
    note: Checked the distance of M82, its nearly edge-on view, the tidal streamers towards M81 and the shrinking of clouds in the wind.
  - title: Measuring Star Formation and Black Hole Accretion Rates in Tandem using Mid-Infrared Spectra of Local Infrared-Luminous Galaxies
    author: M. Stone et al.
    url: https://arxiv.org/abs/2206.05301
    license: CC-BY-4.0
    note: Checked the luminosity limits of luminous and ultraluminous infrared galaxies, and infrared lines as a way to separate star formation from an active nucleus.
  - title: Constraints on the active galactic nucleus and starburst activity of local ultraluminous infrared galaxies from a broad range of torus models
    author: C. Varnava, A. Efstathiou, D. Farrah, D. Rigopoulou
    url: https://arxiv.org/abs/2502.14101
    license: CC-BY-4.0
    note: Checked that local ultraluminous galaxies are commonly mergers and that many also contain an active nucleus.
  - title: "Astronomy 2e, section 20.1: The Interstellar Medium"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59909/index.cnxml
    license: CC-BY-4.0
    note: Checked the mass of interstellar matter in the Milky Way, about 10 billion solar masses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Milky Way turns two or three solar masses of gas into stars each year. At that pace its ten billion solar masses of interstellar gas would last for over three billion years. Some galaxies burn through the gas that feeds their star formation in about a hundred million. They are **starburst galaxies**, and the name describes a phase, not a species. Like a fire with the damper wide open, a starburst is brilliant because it is burning through its supply.

The phase matters because it shows star formation at extreme densities, builds the compact centres of future ellipticals, and blows gas and heavy elements out of galaxies altogether.

## What counts as a starburst

A high rate alone is not enough, since a large galaxy naturally forms more stars than a small one. The rate $\psi$ has to be compared with something. The most physical comparison is with the mass $M_g$ of star-forming gas, through the **depletion time**

$$
t_\text{dep} = \frac{M_g}{\psi},
$$

the time in which the present rate would use the gas up if none arrived and none were lost. For normal star-forming galaxies it is $1$ to $2$ billion years, for starbursts about $10^8$ years. A second criterion is the *birthrate parameter* $b = \psi/\langle\psi\rangle$, the present rate divided by the average over the galaxy's past. A common threshold is $b\ge3$. A third uses the **main sequence**, the relation between stellar mass and star formation rate that most active galaxies follow at a given epoch: starbursts are the outliers well above it.

These definitions do not select the same objects, so counts of starbursts depend on the choice. In the local universe they are about 1 percent of star-forming galaxies and account for some 3 to 6 percent of star formation. In samples selected by stellar mass, outliers above the main sequence are typically about 2 percent at all redshifts according to one review, while other studies find a share that grows with redshift.

![Star formation rate against the mass of star-forming gas. A diagonal line joins galaxies that would use up their gas in the same time. Normal galaxies fill the band between 1 and 2 billion years. The example calculated on this page lies above the dashed line of 0.1 billion years.](../../../figures/extragalactic-astronomy/interactions-and-mergers/starburst-depletion-times.svg)

## Why compressed gas forms stars faster

Do starbursts simply have more gas, or do they use it better? Both, but studies of outliers find that the extra gas is usually not enough to explain the rate. The gas is also consumed faster, and density offers a reason.

A cloud with no support against its own gravity collapses in the free-fall time

$$
t_\text{ff} = \sqrt{\frac{3\pi}{32\,G\rho}} .
$$

If a fraction $\epsilon$ of the gas becomes stars in each free-fall time, then $\psi = \epsilon M_g/t_\text{ff}$ and $t_\text{dep} = t_\text{ff}/\epsilon\propto\rho^{-1/2}$. For $100$ hydrogen molecules per cubic centimetre, with helium added, $\rho = 4.7\times10^{-19}\unit{kg/m^3}$ and $t_\text{ff} = 3.1$ million years. At a density a hundred times higher it is $0.31$ million years. With the same $\epsilon$, the same mass of gas forms stars ten times faster. That is the typical difference between a normal galaxy and a starburst.

This simple argument assumes a constant $\epsilon$. Whether it really stays the same in such turbulent gas is an open question.

## Triggers: how to bring gas to the centre

To raise the density, gas must move inwards, and its angular momentum prevents that. In a disc where the rotation speed $v$ is about the same at all radii, a mass $m$ on a circular orbit has angular momentum $mvr$. Moving it from $r = 5$ to $0.5$ kiloparsecs requires the loss of $90$ percent of it. Something must exert a torque.

A close encounter or a [merger](galaxy-mergers.md) does. Tides distort each disc into a bar or an open spiral. The gas loses energy in shocks and settles slightly ahead of the stars in the direction of rotation, so their gravity pulls it back and drains its angular momentum. The gas collects in the inner region and is compressed. Many nearby starbursts are found in the middle of an encounter, and the most luminous local ones are commonly mergers.

An encounter is not required. A *bar* in an isolated disc can feed a central burst, and dwarf galaxies have bursts on a small scale. Conversely, many interacting galaxies show only a modest increase, because the result depends on their gas and on the geometry of the orbit.

## Hidden in dust: ultraluminous infrared galaxies

Stars are born in dusty clouds, and a starburst packs so many together that dust can absorb nearly all their ultraviolet light and return it as infrared radiation. Galaxies emitting more than $10^{11}\,L_\odot$ in the infrared are called *luminous*, and above $10^{12}\,L_\odot$ **ultraluminous infrared galaxies** (ULIRGs).

If the dust intercepts everything, infrared luminosity measures the star formation rate. For the common Kroupa initial mass function,

$$
\frac{\psi}{M_\odot\unit{yr^{-1}}} = 3.88\times10^{-37}\,\frac{L_\text{IR}}{\mathrm W},
$$

so one solar mass per year corresponds to $6.7\times10^9\,L_\odot$. The method overestimates $\psi$ if an accreting black hole also heats the dust, as happens in many ULIRGs. Hard X-rays, radio structure and infrared emission lines help to separate the two sources.

**Worked example.** Take a galaxy with $L_\text{IR} = 10^{12}\,L_\odot = 3.83\times10^{38}\unit{W}$, powered by stars alone, and assume $M_g = 10^{10}\,M_\odot$.

- The rate is $\psi = 3.88\times10^{-37}\times3.83\times10^{38} = 149\,M_\odot$ a year, at least 50 times that of the Milky Way.
- The depletion time is $10^{10}/149 = 67$ million years, less than one turn of the Sun around the Galaxy.
- With this initial mass function one star above $8\,M_\odot$ forms for roughly every $90\,M_\odot$ of new stars. After the first tens of millions of years about $149/90 = 1.7$ of them die per year, most as supernovae.

## Galactic winds

Each supernova releases about $10^{44}\unit{J}$ in moving gas. In a starburst the explosions are so close in space and time that the hot bubbles merge before they can cool. The pressure drives gas out along the easiest path, perpendicular to the disc, and drags cooler clouds along.

![Section through a starburst galaxy seen edge-on, not to scale. Gas flows inwards along the disc and feeds a compact burst. Supernovae heat part of it, and the hot gas leaves along both poles, carrying slower and cooler clouds with it.](../../../figures/extragalactic-astronomy/interactions-and-mergers/starburst-galactic-wind.svg)

The strength of a wind is given by its **mass loading** $\eta = \dot M_\text{out}/\psi$. Energy conservation limits it. With one supernova per $100\,M_\odot$ of stars, the energy per unit mass of stars is $e = 10^{44}\unit{J}/(100\,M_\odot) = 5\times10^{11}\unit{J/kg}$. If a share $\varepsilon$ becomes motion of the wind at speed $v$, then $\frac12\eta v^2 = \varepsilon e$ and

$$
\eta = \frac{2\varepsilon e}{v^2} .
$$

For $\varepsilon = 0.1$, an assumed value, $\eta$ is $0.4$ at $500\unit{km/s}$ and $2.5$ at $200\unit{km/s}$. A slow wind can carry away more gas than turns into stars. Resolved spectra of nearby starburst discs give $\eta$ from about $0.1$ to $10$ for ionised gas alone. In ULIRGs most of the outflowing mass is cold molecular gas, which is harder to detect. Winds shorten the burst: with $\eta = 1$ the gas of our example would last only half as long, $34$ million years.

Not everything escapes for good. In haloes heavier than about $10^{12}\,M_\odot$ typical supernova winds are slower than the escape speed, and the gas can fall back.

M82, $3.5$ megaparsecs away and seen nearly edge-on, shows most of this. Streams of gas link it with its neighbour M81, whose close passage set off the burst. X-rays reveal hot gas on both sides of the disc, and images of carbon monoxide show molecular clouds in the outflow. On the southern side they become smaller and lighter with distance, perhaps because they evaporate in the hot wind.

## Bursts in the early universe

At $z\approx2$ to $3$ telescopes at submillimetre wavelengths find dusty galaxies forming $10^2$ to $10^3\,M_\odot$ of stars a year. Galaxies as luminous as ULIRGs were hundreds of times more common then than now. Yet many are not starbursts in the sense of this page. Galaxies held much more gas, the whole main sequence was higher, and a massive galaxy could form $100\,M_\odot$ a year steadily. That is why a definition based on the rate alone misleads.

## Afterwards, and common mistakes

When the gas is spent or expelled, the most massive stars vanish within tens of millions of years. Stars of two to three solar masses live roughly a billion years and dominate the light for a while. Their strong hydrogen absorption, without the emission lines of young stars, marks a **post-starburst galaxy**, one possible road to the red sequence.

- **"Starbursts are all giants with hundreds of solar masses a year."** A dwarf forming $0.5\,M_\odot$ a year can be a violent burst for its size.
- **"The stars collide."** In a merger it is the gas that collides. Stars pass by one another.
- **"All of the gas becomes stars."** Winds and returned stellar gas take a share, so $t_\text{dep}$ measures the present pace and is not a forecast.

## Connections

The page applies the physics of [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md) to the gas delivered by [galaxy mergers](galaxy-mergers.md). The share of bursts in the total is discussed in the *cosmic star formation history*, and what makes the silence permanent in *galaxy evolution and quenching*.
