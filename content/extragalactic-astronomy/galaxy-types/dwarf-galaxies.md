---
id: extragalactic-astronomy/galaxy-types/dwarf-galaxies
title: Dwarf galaxies
summary: Dwarf irregulars, dwarf spheroidals, ultra-faint and ultra-diffuse galaxies, how star velocities reveal their dark matter, and why the smallest ones stopped forming stars.
prerequisites: [extragalactic-astronomy/galaxy-types/irregular-galaxies, cosmology/dark-matter-and-dark-energy/dark-matter-evidence]
tags: [extragalactic-astronomy, galaxies, dark-matter, stellar-dynamics]
aliases: [galassie nane, galassie nane sferoidali, galassie ultra-deboli]
references:
  - title: "The Local Volume Database: a library of the observed properties of nearby dwarf galaxies and star clusters"
    author: Andrew B. Pace
    url: https://arxiv.org/abs/2411.07424
    license: CC-BY-4.0
    note: Source, with its catalogue v1.1.3 (CC0), of magnitudes, radii, dispersions and metallicities; checked the mass estimator, the galaxy criteria and the binary-star caveat.
  - title: "Baryonic solutions and challenges for cosmological models of dwarf galaxies"
    author: Laura V. Sales, Andrew Wetzel and Azadeh Fattahi
    url: https://arxiv.org/abs/2206.05295
    license: CC-BY-4.0
    note: Checked feedback, reionization and gas stripping, the state of the missing satellites problem and galaxies poor in dark matter.
  - title: "The Interstellar Medium of Dwarf Galaxies"
    author: Christian Henkel, Leslie K. Hunt and Yuri I. Izotov
    url: https://arxiv.org/abs/2202.08231
    license: CC-BY-4.0
    note: Checked the luminosity limits of dwarf and ultra-faint galaxies, the morphological types and the gas detection rates.
  - title: "Gas dynamics in dwarf galaxies as testbeds for dark matter and galaxy evolution"
    author: Federico Lelli
    url: https://arxiv.org/abs/2201.11752
    license: CC-BY-4.0
    note: Checked where star-forming and quiescent dwarfs are found, transition dwarfs, and ultra-diffuse galaxies as an extension of ordinary dwarfs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Large spirals fill the picture books, but most galaxies are small. A **dwarf galaxy** may have a hundredth of the Milky Way's light, or a hundred-millionth. The faintest known ones shine less than a single bright red giant star. What makes such a feeble group of stars a galaxy and not a star cluster? The answer lies in its gravity: the stars move too fast to be held by their own mass, so they must sit inside a much heavier halo of dark matter. This page sorts the types of dwarfs, derives the formula that weighs them, and asks why the smallest stopped making stars long ago.

## How small is a dwarf?

There is no natural boundary. A common convention puts dwarfs below an absolute visual magnitude of about $-18$, or $1.4\times10^9$ solar luminosities ($L_\odot$). The criterion is luminosity, not size, because some dwarfs are as wide as the visible disc of a much brighter galaxy. Within the class one finds:

| Type | Gas and young stars | Typical place | Example |
|---|---|---|---|
| Dwarf irregular (dIrr) | much gas, stars still forming | the field, edges of groups | NGC 6822 |
| Dwarf elliptical (dE) | little or none in most cases | clusters, near large galaxies | NGC 205 |
| Dwarf spheroidal (dSph) | no detectable gas, old or middle-aged stars | satellites of large galaxies | Draco, Fornax |
| Ultra-faint dwarf (UFD) | no detectable gas, very old stars | known mostly as satellites | Segue 1 |

The [irregulars](irregular-galaxies.md) have their own page. A dwarf spheroidal is a round, very thin haze of stars. "Ultra-faint" is the name for the low end of the same sequence, below about $10^5\,L_\odot$, or magnitudes fainter than about $-7.7$. A few *transition* dwarfs hold some gas but form no stars, and they suggest that one type can turn into another.

**Ultra-diffuse galaxies** cut across the table. They have the luminosity of a dwarf spread over a half-light radius of more than about $1.5\unit{kpc}$, so their surface brightness is extremely low. Some are gas-rich and some are not. Many astronomers regard them as the extended tail of the ordinary dwarf population and not as a separate kind.

![Size against luminosity for confirmed dwarf galaxies within 1.5 Mpc and for the globular clusters of the Milky Way, from the Local Volume Database. Dashed lines join systems of equal mean surface brightness, labelled in magnitudes per square arcsecond; larger numbers are fainter. At equal luminosity dwarfs are typically ten to a hundred times larger than clusters, and the contrast is greatest for the brighter ones. The shaded area is where ultra-diffuse galaxies are usually sought. M 32 is a rare compact exception.](../../../figures/extragalactic-astronomy/galaxy-types/dwarf-galaxies-size-luminosity.svg)

## Weighing a galaxy that does not rotate

Most dwarf spheroidals show little rotation. Their stars move in random directions, and the spread of the line-of-sight velocities, the dispersion $\sigma$, measures how strong gravity must be. The [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md) page derives the balance for a flat disc. For a steady spherical system with number density of stars $n(r)$ and equal random motion in all directions, the same argument gives

$$
\frac{\dd(n\sigma^2)}{\dd r} = -n\,\frac{GM(r)}{r^2},
$$

where $M(r)$ is all the mass inside $r$. If $\sigma$ does not change with radius, dividing by $n\sigma^2$ and solving for the mass gives

$$
M(r) = \frac{\sigma^2r}{G}\left(-\frac{\dd\ln n}{\dd\ln r}\right).
$$

The bracket is the steepness of the star density. In observed profiles it grows from near zero at the centre to large values outside, and it passes through 3 at some radius $r_3$, where $M(r_3) = 3\sigma^2r_3/G$. For profiles like those of real dwarfs $r_3$ is close to the radius $r_{1/2}$ of the *sphere* that contains half of the light, and this is about $\tfrac43$ of the half-light radius $R$ seen in projection on the sky. Therefore

$$
M_{1/2}\approx\frac{3\sigma^2}{G}\cdot\frac43R = \frac{4\sigma^2R}{G}.
$$

In practical units $M_{1/2}\approx930\,M_\odot\,(\sigma/\mathrm{km\,s^{-1}})^2\,(R/\mathrm{pc})$. Joe Wolf and collaborators showed in 2010 why this radius is special. The orbits of the stars may be preferentially radial or tangential, which cannot be seen in line-of-sight velocities and usually spoils a mass estimate, but near $r_3$ the effect almost cancels.

## Worked example: Draco

Draco is a satellite of the Milky Way at $82\unit{kpc}$. Its absolute magnitude is $M_V = -8.87$, its half-light radius $R = 220\unit{pc}$ and its dispersion $\sigma = 9.55\unit{km/s}$.

- **Light.** With $4.83$ for the Sun, $L = 10^{0.4(4.83+8.87)} = 3.0\times10^5\,L_\odot$, half of it, $1.5\times10^5\,L_\odot$, inside $r_{1/2}$.
- **Mass.** $M_{1/2} = 930\times9.55^2\times220 = 1.9\times10^7\,M_\odot$.
- **Ratio.** $M_{1/2}/(L/2) = 1.9\times10^7/1.5\times10^5\approx120$ solar masses per solar luminosity.

An old population of stars has a ratio near 2. Less than two percent of the mass inside the half-light radius is therefore stars, and no gas is seen. Turn the question round as a check. If only stars with a ratio of 2 were present, $\sigma$ would be smaller by $\sqrt{2/124}$, that is $1.2\unit{km/s}$. The measured value is eight times larger, far beyond the uncertainty.

The same steps give a ratio of about 10 for Fornax ($M_V = -13.4$, $695\unit{pc}$, $12.1\unit{km/s}$) and about 2000 for Segue 1 ($M_V = -1.3$, $20\unit{pc}$, $4.0\unit{km/s}$), whose light equals only 280 Suns. The luminosities differ by a factor of nearly 70,000 but the dispersions by only 3.

![Mass-to-light ratio inside the half-light radius, computed with the formula of this page for Local Group dwarfs without detected hydrogen and for globular clusters. Draco is in the crowded middle, at 300,000 Suns and a ratio of 124. Clusters mostly scatter around the values expected of old stars or somewhat below. Dwarfs depart from them more and more as they become fainter. The two clusters above 40 are faint, and their dispersions may be inflated by effects such as binary stars.](../../../figures/extragalactic-astronomy/galaxy-types/dwarf-galaxies-mass-to-light.svg)

This is the working definition of the smallest galaxies: a system with evidence of dark matter, or with a spread of heavy-element abundances showing that it held on to supernova debris over several generations of stars. Globular clusters of equal luminosity usually show neither.

## Why small halos make few stars

The trend in the figure does not mean that faint dwarfs have *more* dark matter than bright ones. They have less, but they lost or never used an even larger share of their ordinary matter. Three processes matter.

**Supernovae.** Suppose one star in every $100\,M_\odot$ formed explodes with $10^{44}\unit{J}$, a usual round figure. This is $5\times10^{11}\unit{J}$ per kilogram of stars. If a fraction $\varepsilon$ of it lifts gas out of a galaxy with escape speed $v_\text{esc}$, energy conservation, $\tfrac12M_\text{out}v_\text{esc}^2 = \varepsilon E$, gives

$$
\frac{M_\text{out}}{M_\text{stars}} = \varepsilon\left(\frac{1000\unit{km/s}}{v_\text{esc}}\right)^2 .
$$

For an illustrative $\varepsilon = 0.1$, a dwarf with $v_\text{esc} = 40\unit{km/s}$ ejects about 60 times the mass it turns into stars, a large galaxy with $550\unit{km/s}$ only a third of it. The estimate is crude, since much of the energy is radiated away, but the dependence on $v_\text{esc}^{-2}$ is robust. It also explains the low metal content, because the ejected gas carries fresh heavy elements. In Draco the average iron-to-hydrogen ratio is $10^{-2.2}$, or $1/160$, of the solar value.

**Reionization.** When the first galaxies and quasars ionized the gas between galaxies, they heated it to around $10^4\unit K$. The shallowest halos could no longer pull it in. Ultra-faint dwarfs are thought to be fossils of that time, with almost all their stars formed early.

**The neighbour.** A dwarf that falls into the halo of a large galaxy meets hot gas, which pushes its own gas out (*ram-pressure stripping*), while tides peel off its outer dark matter. This accounts for the pattern in the table: dwarfs without gas crowd around large galaxies and are rare in isolation.

## Caveats and misconceptions

- **"All dwarfs are dominated by dark matter."** Most are, but the compact M 32 has a ratio of only about 5 in the figure, not far above that of old stars alone, and a few ultra-diffuse galaxies appear to contain very little dark matter in their inner regions.
- **The ratio is local.** It refers to the region inside $r_{1/2}$. The total mass of the halo, mostly farther out where there are no stars to observe, must be inferred from models.
- **Binary stars.** Two stars orbiting each other add velocities of their own. When $\sigma$ is below about $5\unit{km/s}$ and only ten or twenty stars are measured, this can inflate the mass, and several published values have come down after repeated observations.
- **Equilibrium.** The formula assumes a steady state. It can fail for a dwarf being torn apart, such as the Sagittarius dwarf.
- **Counting.** The faintest dwarfs can be seen only nearby, so any census is incomplete and grows with each new survey.

## Connections

The page builds on [irregular galaxies](irregular-galaxies.md) and on the [evidence for dark matter](../../cosmology/dark-matter-and-dark-energy/dark-matter-evidence.md), which dwarfs extend to the smallest scales. Because they are dark, close and quiet, they are also favoured targets in [searches for dark matter](../../cosmology/dark-matter-and-dark-energy/dark-matter-searches.md). *The Local Group* describes where the nearest ones are, and *satellite galaxies and small-scale problems* compares their number and inner density with simulations.
