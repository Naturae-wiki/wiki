---
id: extragalactic-astronomy/distances-and-scaling-relations/extragalactic-distance-ladder
title: The extragalactic distance ladder
summary: How parallax, Cepheids and secondary indicators are chained to measure distances to galaxies, and how errors propagate.
prerequisites: [astrophysics/observational-foundations/astronomical-distances, stellar-astronomy/variable-stars/period-luminosity-relation]
tags: [extragalactic-astronomy, distance-ladder, cepheids, megamasers, error-propagation]
aliases: [scala delle distanze extragalattiche, scala delle distanze cosmiche, indicatori di distanza]
references:
  - title: "The Local Distance Network: a community consensus report on the measurement of the Hubble constant at 1% precision"
    author: H0DN Collaboration
    url: https://arxiv.org/abs/2510.23823
    license: CC-BY-4.0
    note: "Anchor and host distance moduli, maser and eclipsing binary methods, metallicity term -0.217 mag/dex, definitions of anchor, primary and secondary indicator, peculiar velocities."
  - title: "The Hubble Constant (Living Reviews in Relativity 18, 2)"
    author: N. Jackson
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5253801/
    license: CC-BY-4.0
    note: "Maser disc method, the three stages of the ladder, bias against faint Cepheids, the 73 and 62.3 values from the same Cepheid photometry."
  - title: "The CosmoVerse White Paper: Addressing observational tensions in cosmology with systematics and fundamental physics"
    author: Di Valentino et al.
    url: https://arxiv.org/abs/2504.01669
    license: CC-BY-4.0
    note: "Cepheid range of about 50 Mpc, crowding, HST and JWST agreement to 0.01 mag."
  - title: "Astronomy 2e, The Extragalactic Distance Scale"
    author: "Fraknoi, Morrison, Wolff et al. (OpenStax)"
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59960/index.cnxml
    license: CC-BY-4.0
    note: "Ranges and galaxy types of planetary nebulae, Cepheids, Tully-Fisher and Type Ia supernovae."
  - title: "Type Ia supernova progenitors: a contemporary view of a long-standing puzzle"
    author: A. J. Ruiter, I. R. Seitenzahl
    url: https://arxiv.org/abs/2412.01766
    license: CC-BY-4.0
    note: "Estimated Galactic rate of about 0.5 Type Ia supernovae per century."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most galaxies are far beyond the reach of parallax, and other geometrical methods work for only a handful of them. The objects that can be seen that far, such as exploding white dwarfs, are so rare that hardly any go off close enough to be measured by geometry. The extragalactic distance ladder bridges this gap with intermediaries. A few nearby systems have distances from geometry. Pulsating stars in those systems are compared with the same kind of star in farther galaxies. Some of those galaxies have also hosted a supernova, which is compared with supernovae much farther away.

The page on [astronomical distances](../../astrophysics/observational-foundations/astronomical-distances.md) introduced the individual rungs. Here the question is how they are joined when the target is another galaxy, and how sure one can be of the result.

## Three rungs and their names

An **anchor** is a system whose distance is found by geometry alone. A **primary indicator** is a kind of star bright enough to be seen in other galaxies, yet common enough to be found in the anchors. Cepheids are the classic case, the *tip of the red giant branch* is another. A **secondary indicator** is too rare or too poorly understood to be calibrated in an anchor, but reaches much farther. It is calibrated in **hosts**, galaxies that contain both a primary and a secondary indicator.

| Indicator | Works in | Approximate reach |
|---|---|---|
| planetary nebulae | all types | $20\unit{Mpc}$ |
| Cepheids | spirals, irregulars | tens of $\mathrm{Mpc}$ |
| *Tully–Fisher relation* | spirals | $90\unit{Mpc}$ |
| Type Ia supernovae | all types | thousands of $\mathrm{Mpc}$ |

These figures follow a textbook table, rounded. Reach depends on the telescope: for Cepheids the table gives about $34\unit{Mpc}$, while a recent review puts the present limit near $50\unit{Mpc}$. The type of galaxy matters too. Cepheids are young, massive stars, so a typical elliptical galaxy has none.

## The anchors: distance from geometry

**Parallax** of Cepheids in our own Galaxy is the first anchor. The second is the pair of *Magellanic Clouds*. In a detached eclipsing binary, the light curve and the orbital velocities give the radius of each star in metres, and the colour gives its surface brightness and hence its angular size. Radius divided by angle is distance. Twenty such pairs put the Large Cloud at $49.6\unit{kpc}$, a distance modulus $\mu = 18.477\pm0.024$.

The third anchor is the spiral galaxy NGC 4258. Clouds of water vapour orbit its central black hole in a thin disc seen almost edge-on, and they emit narrow microwave lines at $22\unit{GHz}$. Radio interferometry maps them to a fraction of a milliarcsecond. For a circular orbit three things can be observed:

- the orbital speed $v$, from the Doppler shift of clouds at the edges of the disc, which move straight towards us or away;
- the angular radius $\theta$ of the orbit on the sky, in radians;
- the acceleration $a$ of clouds in front of the centre, from the slow drift of their Doppler shift over the years.

The radius in metres is $r = \theta D$, with $D$ the distance. Circular motion requires $a = v^2/r$. Eliminating $r$,

$$
D = \frac{v^2}{a\,\theta} .
$$

No luminosity appears. With round numbers of the right size, chosen for illustration, $v = 1080\unit{km/s}$, $\theta = 4.0$ milliarcseconds $= 1.94\times10^{-8}\unit{rad}$ and a drift of $8.1\unit{km/s}$ per year, or $2.57\times10^{-4}\unit{m/s^2}$, one finds $D = 2.34\times10^{23}\unit m = 7.6\unit{Mpc}$. The real analysis fits a warped disc to many clouds and gives $7.58\pm0.11\unit{Mpc}$, or $\mu = 29.397\pm0.032$.

## The middle rung: comparing Cepheids

The [period-luminosity relation](../../stellar-astronomy/variable-stars/period-luminosity-relation.md) says that Cepheids obey $M = \alpha\,(\log_{10}P-1)+\beta$, with $P$ in days. In a galaxy at distance modulus $\mu$ their apparent magnitudes, corrected for dust, are

$$
m = \alpha\,(\log_{10}P-1)+b,\qquad b = \beta+\mu .
$$

Fit the same slope to the Cepheids of an anchor A and of a host H, and subtract the intercepts $b$. The unknown $\beta$ drops out:

$$
\mu_\text H = \mu_\text A+(b_\text H-b_\text A) .
$$

So the luminosity of a Cepheid never has to be predicted by theory. It only has to be the same function of period in both places. If the stars are also observed with one telescope and one filter, an error in the magnitude zero point cancels as well.

![(a) The period-luminosity relation of Cepheids in visual light, placed at the measured distance moduli of four galaxies. The slope is common; the vertical shift between two lines is the difference of their distance moduli. (b) Error of the distance scale against the number of calibrating galaxies. Errors that differ from galaxy to galaxy average out, but the error of the anchors is shared by all and leaves a floor.](../../../figures/extragalactic-astronomy/distances-and-scaling-relations/ladder-shift-and-error-floor.svg)

"The same function" needs one correction. At fixed period, Cepheids richer in heavy elements are brighter, by about $0.22$ magnitudes for a factor of ten in oxygen abundance. If a host were richer than the anchor by a factor of three ($0.48$ in the logarithm), ignoring this would make it seem $0.10$ magnitudes, or 5 percent, too near.

## The whole chain in one line

The third rung repeats the trick. If a supernova in H peaks at corrected magnitude $m_\text H$ and a distant one in galaxy X at $m_\text X$, equal luminosities mean $\mu_\text X = \mu_\text H+(m_\text X-m_\text H)$. Together,

$$
\mu_\text X = \mu_\text A+(b_\text H-b_\text A)+(m_\text X-m_\text H) .
$$

The absolute scale enters once, through the anchor. Everything else is a difference between magnitudes of similar objects. Because $\mu$ is a logarithm, adding differences multiplies distance ratios.

**Worked example.** The magnitudes here are invented, the anchor is real. The Cepheids of a host lie $2.10$ magnitudes below those of NGC 4258, so $\mu_\text H = 29.397+2.10 = 31.497$ and $d_\text H = 10^{1+31.497/5}\unit{pc} = 19.9\unit{Mpc}$. A supernova there peaked at $12.25$, and one in a remote galaxy at $16.30$. The step is $4.05$ magnitudes, a ratio of $10^{4.05/5} = 6.46$, and

$$
\mu_\text X = 31.497+4.05 = 35.547,\qquad d_\text X = 129\unit{Mpc} .
$$

As a by-product, the supernova has absolute magnitude $12.25-31.497 = -19.25$.

## How errors add up

Errors in $\mu$ become relative errors in distance through $\sigma_d/d = \tfrac{\ln10}{5}\,\sigma_\mu = 0.461\,\sigma_\mu$. In the example take $0.032$ for the anchor, $0.05$ for the shift between the Cepheids and $0.15$ for the scatter of each supernova. If they are independent, the variances add:

$$
\sigma_\mu = \sqrt{0.032^2+0.05^2+0.15^2+0.15^2} = 0.22,
$$

a 10 percent distance. One chain is weak, so many are used. Consider $N$ hosts. Each has its own error $\sigma_i$, here $\sqrt{0.05^2+0.15^2} = 0.158$, plus the *same* anchor error $\sigma_\text A$, because all hang from one anchor. Write the error of host $k$ as $e_\text A+e_k$. The mean over hosts is $e_\text A+\frac1N\sum_k e_k$, with variance

$$
\sigma^2 = \sigma_\text A^2+\frac{\sigma_i^2}{N} .
$$

The second term can be made small by patience. The first cannot. With 40 hosts, and 300 distant supernovae that add $0.15^2/300$, the total is $0.042$ magnitudes, or $1.9$ percent. Even infinitely many of both would leave $0.032$ magnitudes, $1.5$ percent.

Only better or more numerous anchors lower the floor. Two independent anchors, combined with weights $1/\sigma^2$, have the error $(1/0.024^2+1/0.032^2)^{-1/2} = 0.019$ magnitudes for the Large Cloud and NGC 4258. The total becomes $1.5$ percent and the floor $0.9$ percent.

## Checks and systematic errors

**Limiting case.** If H is the anchor itself, then $b_\text H = b_\text A$ and $\mu_\text H = \mu_\text A$, as it must be. If a supernova occurred in an anchor, the Cepheid term would vanish and the ladder would have two rungs. Our Galaxy is estimated to have about one Type Ia supernova every two centuries, so this is rare.

**Consistency.** Several anchors and indicators overlap, so the ladder is really a network in which the same host can be reached by different routes. Agreement between routes is the test for errors that no single route reveals.

**What can go wrong.** In a distant galaxy a Cepheid's image blends with those of its neighbours, which makes it look too bright; statistical corrections are applied, and sharper images from the James Webb Space Telescope agree with those from Hubble to about $0.01$ magnitudes on average. Near the detection limit only the brighter of the short-period Cepheids are seen, which biases distances low by up to a few percent if uncorrected. The choice of corrections can dominate. Around 2005 two teams used the same Hubble photometry of Cepheids and obtained expansion rates of $73$ and $62\unit{km\,s^{-1}\,Mpc^{-1}}$, mainly because they treated the heavy-element correction differently.

## Common misconceptions

- **"Errors grow with each rung, so far distances are hopeless."** Variances add, once per rung. The supernova step to $1000\unit{Mpc}$ carries the same calibration error in percent as the step to $100\unit{Mpc}$.
- **"More supernovae will fix it."** They reduce only their own term.
- **"The ladder assumes Hubble's law."** It does not. Distances come first; comparing them with redshifts is a separate step.
- **"Every distance needs the ladder."** Maser discs well beyond NGC 4258 can be measured in one step by the method above, though few suitable ones are known.

## Connections

The page extends [astronomical distances](../../astrophysics/observational-foundations/astronomical-distances.md) beyond the Local Group. The physics of the last candle is in [Type Ia supernovae](../../stellar-astronomy/evolved-stars/type-ia-supernovae.md), and *Type Ia supernovae as standardisable candles* explains what "corrected magnitude" means. *Measuring the Hubble constant* joins these distances to redshifts, where the floor set by the anchors becomes decisive.
