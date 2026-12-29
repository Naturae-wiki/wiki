---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/high-redshift-galaxies
title: High-redshift galaxies
summary: Finding galaxies in the first billion years with the Lyman-break technique, Lyman-alpha emitters and infrared space telescopes.
prerequisites: [extragalactic-astronomy/galaxy-evolution-and-surveys/photometric-redshifts]
tags: [astronomy, galaxies, high-redshift, lyman-break, early-universe]
aliases: [galassie ad alto redshift, tecnica del Lyman-break]
references:
  - title: "Spectroscopic confirmation of two luminous galaxies at a redshift of 14"
    author: S. Carniani, K. Hainline, F. D'Eugenio et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11390484/
    license: CC-BY-4.0
    note: Checked redshift, break near 1.85 micrometres, magnitude, radius, mass, star formation rate, metallicity, UV slope and the comparison with predictions.
  - title: "Witnessing the onset of reionization through Lyman-α emission at redshift 13"
    author: J. Witstok, P. Jakobsen, R. Maiolino et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11946913/
    license: CC-BY-4.0
    note: Checked the Lyman-alpha line at redshift 13, the 5 to 10 percent transmission, the test against a Balmer break, the ALMA redshift of JADES-GS-z14-0 and the cosmological parameters.
  - title: "Confirmation and refutation of very luminous galaxies in the early universe"
    author: P. Arrabal Haro, M. Dickinson, S. L. Finkelstein et al.
    url: https://arxiv.org/abs/2303.15431
    license: CC-BY-4.0
    note: Checked the candidate at redshift 16 that proved to be at 4.912, and why its colours misled.
  - title: "The evolution of the galaxy UV luminosity function at redshifts z ~ 8-15 from deep JWST and ground-based near-infrared imaging"
    author: C. T. Donnan, D. J. McLeod, J. S. Dunlop et al.
    url: https://arxiv.org/abs/2207.12356
    license: CC-BY-4.0
    note: Checked the double power law and its parameters (Table 7), the Hubble wavelength limit, contaminants and the published redshift 16.4 candidate.
  - title: "Lyman-break galaxy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lyman-break_galaxy
    license: CC-BY-SA-4.0
    note: Checked the absorption below the Lyman limit and the selection from the ground at redshift 3.
  - title: "Astronomy 2e, Observations of Distant Galaxies"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59970/index.cnxml
    license: CC-BY-4.0
    note: Checked that distant galaxies are smaller, clumpier, bluer and more irregular than those nearby.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The light of the most distant galaxies known left them when the universe was about $2\%$ of its present age. They are faint, a few specks among tens of thousands of nearer galaxies in the same deep image, and taking a spectrum of each speck is impossible. The first problem is therefore not to study them but to *find* them.

Nature helps with a sharp signature. Hydrogen, in the galaxy and in the space in front of it, blocks light below a certain ultraviolet wavelength. A distant galaxy is bright in one filter and absent in the next one towards the blue. It "drops out". The expansion of the universe moves the edge into the infrared, and so the search for the first galaxies became a task for infrared telescopes in space.

## The Lyman break

Two wavelengths of hydrogen matter. Photons shorter than $91.2\unit{nm}$, the Lyman limit, can ionize a hydrogen atom from its ground state. Photons of $121.6\unit{nm}$, Lyman-alpha, lift the atom to its first excited level.

Beyond the Lyman limit a star-forming galaxy is dark for reasons of its own. The atmospheres of its stars emit little there and its own gas absorbs most of the rest. Seen at redshift $z$, the edge falls at $91.2\,(1+z)\unit{nm}$. At $z=3$ this is $365\unit{nm}$, in the near ultraviolet just accessible from the ground, and at this redshift the technique had its first great success in the 1990s.

Between the two wavelengths the galaxy shines, but its light must cross the intergalactic medium. A photon that starts slightly bluer than Lyman-alpha is stretched on its way until it matches the line exactly, and any neutral atom there can scatter it out of the beam. At $z=3$ this [forest of lines](lyman-alpha-forest-and-intergalactic-medium.md) removes part of the light. The optical depth of fully neutral gas at mean density is about $4\times10^5$ at $z=6$, so even one neutral atom in $10^5$ is enough to block most of it. Beyond $z\approx6$ practically no light survives between $91.2$ and $121.6\unit{nm}$, and the visible edge moves to Lyman-alpha:

$$
\lambda_\text{break} \approx 121.6\unit{nm}\times(1+z).
$$

The name "Lyman break" is kept for both. A galaxy missing in all filters up to one wavelength and present in the following ones has its redshift bracketed by them. This is a [photometric redshift](photometric-redshifts.md) that rests on a single strong feature.

![Schematic spectra (lines) behind five wide near-infrared filters (grey bands, named by their central wavelength). With increasing redshift the Lyman-alpha break moves to the right and one filter after another goes dark. The dashed spectrum is an old galaxy at redshift 4.1, whose Balmer break falls at the same wavelength as the Lyman-alpha break of a galaxy at 14.2. Its flux drops there but does not vanish.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/lyman-break-dropouts.svg)

## Impostors

A drop between two filters can have other causes. The spectra of older stellar populations fall below $364.6\unit{nm}$, the Balmer limit. The two edges coincide in the observed spectrum when

$$
1+z_\text{low} = \frac{121.6}{364.6}\,(1+z) \approx \frac{1+z}{3}.
$$

A galaxy apparently at $z=14.2$ might be one at $z=4.1$. Three tests separate them. The Balmer break is modest, while the Lyman-alpha break removes practically all the light, so very deep images blueward of the edge are essential. Young galaxies are blue redward of the break, and old or dusty ones are red. Finally, the nearer galaxy is much more common, which has to be weighed in any probability. Cool brown dwarfs in our own Galaxy can also mimic the colours.

The danger is real. One of the first analyses of images from the James Webb Space Telescope (JWST) proposed a bright galaxy at $z\approx16.4$. A spectrum placed it at $z=4.912$. It was a dusty galaxy, and extremely strong emission lines happened to brighten just the filters that made it look blue beyond a break.

## Lyman-alpha emitters

Hot young stars ionize the gas around them, and the recombining hydrogen emits Lyman-alpha. Some galaxies show it as a strong line, and can be found with a **narrow filter**: they are much brighter in it than in a wide filter around the same wavelength. Take an illustrative filter centred at $921\unit{nm}$ and $13\unit{nm}$ wide. It selects

$$
z = \frac{921}{121.6}-1 = 6.57,\qquad \Delta z = \frac{13}{121.6} = 0.11,
$$

a slice of space about $40\unit{Mpc}$ deep in comoving distance. The strength of a line is given by its **equivalent width**, the width of continuum that carries the same energy. It is stretched like any wavelength. A rest-frame width of $5\unit{nm}$ becomes $5\times7.57 = 38\unit{nm}$, and the galaxy appears $1+38/13 = 3.9$ times brighter in the filter than its continuum alone, by $1.5$ magnitudes.

Narrow filters reach galaxies whose continuum is too faint to detect, but only those with a line, in one thin slice at a time. Lyman-alpha is also a fragile messenger. Its photons scatter again and again on neutral hydrogen, wander through the galaxy and may be absorbed by dust, and neutral intergalactic gas in front can remove most of the rest. The share of galaxies showing the line is thus a probe of *cosmic reionization*. The line is not always lost, however: it has been seen in a galaxy at $z=13.0$, with an estimated $5$ to $10\%$ getting through.

## Why infrared, and why from space

The camera with which the Hubble Space Telescope made its deep infrared images records little beyond $1.6\unit{\mu m}$. A break at that wavelength means $z = 1600/121.6-1 = 12.2$, but at least one filter is needed on the red side to see the galaxy at all, so Hubble's practical limit was near $z\approx10$ to $11$. From the ground, the glow of the atmosphere and of the warm telescope drowns such faint infrared sources. JWST has a cold $6.5\unit{m}$ mirror far from the Earth, and its near-infrared instruments cover $0.6$ to $5\unit{\mu m}$. Clusters of galaxies help further by [magnifying](../../cosmology/large-scale-structure/gravitational-lensing.md) what lies behind them.

## Worked example: JADES-GS-z14-0

A JWST spectrum of this galaxy shows no flux below $1.85\unit{\mu m}$. The first fit to the shape of the break gave $z = 14.32$, with an error of up to $0.2$. Later an oxygen line, emitted in the far infrared at $88\unit{\mu m}$ and observed with the ALMA radio telescopes, confirmed $z\approx14.18$. Use a flat universe with $H_0 = 67.4\unit{km\,s^{-1}\,Mpc^{-1}}$ and $\Omega_m = 0.315$.

- **Redshift from the break.** $1850/121.6-1 = 14.2$.
- **Age.** So early, matter dominates and $t\approx\frac23H_0^{-1}\Omega_m^{-1/2}(1+z)^{-3/2}$. With $H_0^{-1} = 14.5\unit{Gyr}$ this is $17.2\unit{Gyr}/15.2^{1.5} = 0.29\unit{Gyr}$, against $13.8\unit{Gyr}$ today.
- **Brightness.** The [luminosity distance](../../cosmology/homogeneous-universe/cosmological-distances.md) is $1.57\times10^5\unit{Mpc}$, a distance modulus of $50.98$. The absolute magnitude at $150\unit{nm}$ is $-20.81$. For a flux per unit frequency the bandwidth is squeezed by $1+z$, which gains $2.5\log_{10}15.18 = 2.95$ magnitudes. The apparent magnitude is $-20.81+50.98-2.95 = 27.2$, some $300$ million times fainter than a star just visible to the naked eye (magnitude 6).
- **Size.** The half-light radius is $0.079$ arcseconds. At the angular diameter distance of $1.57\times10^5/15.18^2 = 681\unit{Mpc}$ this is $0.26\unit{kpc}$, far smaller than the Milky Way.
- **Growth.** Models of its light give a stellar mass near $4\times10^8$ solar masses and $19$ solar masses of new stars per year. At that rate the stars seen would form in only $20\unit{Myr}$, so the galaxy was growing explosively. The mass is uncertain by a factor of several.

## What the early galaxies are like

Compared with galaxies today they are small, clumpy, irregular and blue. Blue colours mean young stars, little dust and few heavy elements. JADES-GS-z14-0 has an estimated metallicity of a few percent of the Sun's, but its oxygen shows that earlier stars had already lived and died.

Their numbers are summarised by the ultraviolet [luminosity function](galaxy-luminosity-function.md). It falls towards higher redshift. One set of fits gives about $25$ times fewer galaxies of magnitude $-19$ at $z\approx13$ than at $z=8$, with large errors. At these epochs a double power law describes the bright end better than Schechter's exponential, perhaps because dust and the processes that halt star formation had not yet become important. The decline is slower than expected: the number of luminous galaxies at $z\approx14$ is more than ten times what was extrapolated before JWST. Proposed explanations include less dust, bursts or higher efficiency of star formation, and a larger share of massive stars. None is yet established.

## Common mistakes

- **Calling a dropout a confirmed redshift.** Without a spectrum it is a candidate with a probability.
- **"The galaxy is red, so its stars are old."** Its *observed* light is infrared because of redshift. In their own frame most such galaxies are blue.
- **Treating the known galaxies as typical.** They are mostly the brightest of their time. Most star formation may occur in galaxies below the detection limit.
- **Confusing the two edges.** The Lyman limit governs the selection near $z=3$, Lyman-alpha beyond $z\approx6$, and in between both matter.

## Connections

This page applies [photometric redshifts](photometric-redshifts.md) at their extreme. *Observations of cosmic reionization* asks whether these galaxies produced enough ionizing light, and the *cosmic star formation history* adds up the stars they made.
