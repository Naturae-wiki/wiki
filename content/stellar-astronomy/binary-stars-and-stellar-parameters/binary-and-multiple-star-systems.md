---
id: stellar-astronomy/binary-stars-and-stellar-parameters/binary-and-multiple-star-systems
title: Binary and multiple star systems
summary: How common binary and higher-order multiple stars are, how they are classified by the way they are detected, why stable multiples are hierarchical, and how Kepler's law and selection effects shape the observed spread of periods and mass ratios.
prerequisites: [mechanics/gravitation-and-central-forces/keplers-laws]
tags: [stellar-astronomy, binary-stars, multiple-stars, orbits]
aliases: [stelle binarie, sistemi stellari multipli, stelle doppie]
references:
  - title: "Measuring Stellar Masses"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59899/index.cnxml
    license: CC-BY-4.0
    note: Checked that about half of stars are binaries, Mizar (Pickering 1889, quadruple), Castor, binary classes, spectroscopic periods and separations, L as M^4.
  - title: "Surveying the Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59905/index.cnxml
    license: CC-BY-4.0
    note: Checked that Alpha Centauri is a binary and that Proxima, if bound to it, would have a period longer than 500,000 years.
  - title: "Comparison with Other Planetary Systems"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59874/index.cnxml
    license: CC-BY-4.0
    note: Checked that roughly half of collapsing protostars fragment or bind to others, forming binary or multiple systems.
  - title: "Diameters of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59900/index.cnxml
    license: CC-BY-4.0
    note: Checked that only a small percentage of binaries are oriented so that they eclipse.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The Sun is a single star, but this is not the rule. Roughly half of the stars we see are members of binary systems: two stars bound by gravity, each orbiting their common centre of mass. Many others belong to triples, quadruples and larger groups. Binaries matter for two reasons. They are the only direct way to weigh stars, through [Kepler's third law](../../mechanics/gravitation-and-central-forces/keplers-laws.md). And when the two stars are close, they change each other's evolution, producing objects that no single star can, from novae to X-ray sources. This page introduces the population: what kinds of binaries exist, how they are found, why multiples are arranged as they are, and what the spread of their orbits tells us.

## What counts as a binary

Two stars that appear close together on the sky are a *double star*, but not necessarily a binary. An optical double is a chance alignment of stars at very different distances. A true binary is physically bound: its members share a centre of mass and follow closed orbits about it. The distinction is made by watching the stars move. Herschel's observations of Castor in the early nineteenth century showed the fainter star shifting relative to the brighter one, the first evidence that gravity acts beyond the Solar System.

For two point masses $M_1$ and $M_2$ the [two-body problem](../../mechanics/gravitation-and-central-forces/two-body-problem.md) reduces to a single relative orbit, an ellipse of semi-major axis $a$ with period $P$:

$$
P^2 = \frac{4\pi^2 a^3}{G\,(M_1+M_2)} .
$$

In units of years, astronomical units and solar masses the constants cancel and $a^3 = (M_1+M_2)P^2$. Each star moves on its own ellipse around the centre of mass, with semi-major axes in the inverse ratio of the masses, $a_1/a_2 = M_2/M_1$, so the heavier star moves less. The mass ratio is usually written $q = M_2/M_1$, with $M_1$ the more massive component, so $0<q\le1$.

## Classification by detection

Binaries are named after the way they reveal themselves, and one system can belong to several classes.

A *visual binary* is resolved into two stars in a telescope, and its relative orbit is traced over years or decades. These are wide, nearby pairs. An *astrometric binary* shows only one star, but that star wobbles on the sky about the unseen centre of mass. A *spectroscopic binary* looks like a single point, but its spectral lines shift back and forth periodically through the Doppler effect. If lines from both stars are seen, the system is double-lined; if only the brighter star's, single-lined. Pickering found the first in 1889, when he noticed that the lines of Mizar's brighter component periodically split and merged. An *eclipsing binary* is one whose orbit we see nearly edge-on, so that the stars pass in front of each other and the total light dips periodically.

Binaries are also sorted by their physical state. In a wide or *detached* system the stars evolve independently. In a close system one star may grow large enough to spill gas onto the other. That division, and the Roche geometry behind it, is the subject of *close binaries and Roche lobes*.

![Orbital period against semi-major axis on logarithmic axes for total masses of 0.5, 2 and 20 solar masses, three parallel straight lines of slope three halves. A grey band at the left marks separations too small for two Sun-sized stars to fit, a hatched box marks the periods of days to months and separations under 1 AU typical of spectroscopic binaries, and a square at about 8000 AU and 500,000 years marks the orbit of Proxima Centauri around Alpha Centauri.](../../../figures/stellar-astronomy/binary-stars-and-stellar-parameters/binary-period-separation.svg)

## The range of periods

Kepler's law fixes how wide the distribution of periods can be. The smallest possible separation is set by the stars touching. Two stars like the Sun, each of radius $0.00465\unit{AU}$, touch at $a = 0.0093\unit{AU}$. With a total mass of 2 solar masses,

$$
P = \sqrt{\frac{a^3}{M_1+M_2}} = \sqrt{\frac{(0.0093)^3}{2}}\ \mathrm{yr} = 6.3\times10^{-4}\ \mathrm{yr} = 0.23\ \mathrm{d},
$$

about five and a half hours. Smaller stars can orbit even faster. At the other extreme, pairs separated by thousands of astronomical units are still bound, though weakly. Proxima Centauri lies near the bright binary Alpha Centauri, and if it is bound to that pair, its orbital period is longer than 500,000 years. With an assumed total mass of 2 solar masses, $a = (2\times(5\times10^5)^2)^{1/3} \approx 7900\unit{AU}$.

So binary periods can span from hours to hundreds of thousands of years, nearly nine powers of ten. Because $P\propto a^{3/2}$, every factor of 100 in separation is a factor of 1000 in period, and the total mass shifts the relation only by $\sqrt{M}$, a small effect compared with the range of separations. The figure shows these lines. For this reason the period distribution is always plotted against the logarithm of $P$; on a linear axis everything would crowd against zero.

## Worked example: how far apart is a spectroscopic pair?

Take a spectroscopic binary with a period of 104 days and a total mass of 4 solar masses, values assumed for illustration. The mass is not needed for an order of magnitude. Then

$$
a = \left[(M_1+M_2)P^2\right]^{1/3} = \left[4\times\left(\tfrac{104}{365.25}\right)^2\right]^{1/3}\ \mathrm{AU} = (4\times0.0811)^{1/3}\ \mathrm{AU} = 0.69\ \mathrm{AU}.
$$

Halving or doubling the assumed mass changes $a$ only by a factor $2^{1/3}=1.26$. The answer, under 1 AU, matches the typical separations of spectroscopic binaries, whose periods range from a few days to a few months. At a distance of tens of parsecs, 0.69 AU subtends a few hundredths of an arcsecond, which is why such pairs are usually found by spectroscopy and not by imaging. A dimensional check: $a^3/P^2$ in $\mathrm{AU^3/yr^2}$ equals the total mass in solar masses only because the Earth's orbit defines those units, with $GM_\odot = 4\pi^2\unit{AU^3/yr^2}$.

## Mass ratios and selection effects

The observed mass ratios are shaped strongly by what can be detected. On the main sequence luminosity rises roughly as the fourth power of mass, so the secondary's light compared with the primary's is about $q^4$. For $q = 0.5$ the secondary gives only $0.5^4 = 6$ percent of the primary's light, and for $q=0.3$ less than 1 percent. Its lines are then lost in the primary's spectrum, and the system appears single-lined or single. Double-lined binaries and visual pairs of similar brightness are therefore biased towards $q$ near 1.

Orientation biases the sample too. The Doppler amplitude scales with $\sin i$, where $i$ is the inclination of the orbit to the sky, so face-on orbits show no velocity variation at all. Eclipses need the orbit to be nearly edge-on: the stars must pass within the sum of their radii, which happens for random orientations with probability about $(R_1+R_2)/a$. For two Sun-sized stars at $0.1\unit{AU}$ that is $0.0093/0.1\approx9$ percent, and at $1\unit{AU}$ under 1 percent. Only a small fraction of binaries eclipse, and those that do are mostly close pairs. Any statement about the true distribution of periods or mass ratios is the result of correcting for these effects, and the corrections are a large part of the work.

## Multiple systems and hierarchy

Three stars at comparable distances from one another do not stay together. In the [three-body problem](../../mechanics/gravitation-and-central-forces/three-body-problem.md), three comparable masses at comparable separations are generally unstable: close encounters exchange energy until one star is flung out, leaving a tighter pair. Long-lived multiples are *hierarchical*. A close pair orbits a third star at a distance many times larger, so that from far away the pair acts almost as a single mass and each orbit is nearly a two-body ellipse. Mizar shows the pattern with four stars on two levels: Mizar A and Mizar B are each spectroscopic binaries, and the two pairs form a visual binary. Alcor, visible to the naked eye beside Mizar, has long been described as an optical companion, although whether it is loosely bound to Mizar has since been debated. Alpha Centauri with Proxima is a likely triple of the same hierarchical kind, a binary with a distant third star.

## Misconceptions

"One star orbits the other" is not quite right: both orbit the centre of mass, which lies nearer the heavier star. A double star seen on the sky is not necessarily bound. The fraction of stars in binaries, about half, does not mean half of all *systems* are binary: if half of stars are in pairs, binaries make up a third of the systems, since each binary contains two stars. And the observed distributions of period and mass ratio are not the true ones until selection effects are removed.

## Where this leads

This page uses [Kepler's laws](../../mechanics/gravitation-and-central-forces/keplers-laws.md) and the [reduced two-body problem](../../mechanics/gravitation-and-central-forces/reduced-mass.md). The following pages treat each class in detail: *visual binaries and orbit determination*, *spectroscopic binaries and the mass function*, *eclipsing binaries and their light curves*, and then *measuring stellar masses*, which combines them. Close pairs lead to *close binaries and Roche lobes*, *mass transfer and binary evolution*, *cataclysmic variables* and *X-ray binaries*.
