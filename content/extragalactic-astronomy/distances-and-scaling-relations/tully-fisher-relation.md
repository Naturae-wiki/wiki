---
id: extragalactic-astronomy/distances-and-scaling-relations/tully-fisher-relation
title: The Tully-Fisher relation
summary: The correlation between the rotation speed and luminosity of spiral galaxies, its baryonic form and its use for distances.
prerequisites: [extragalactic-astronomy/distances-and-scaling-relations/extragalactic-distance-ladder, extragalactic-astronomy/galaxy-types/spiral-galaxies]
tags: [extragalactic-astronomy, spiral-galaxies, distance-ladder, scaling-relations, dark-matter]
aliases: [relazione di Tully-Fisher, relazione di Tully-Fisher barionica]
references:
  - title: "Blue supergiants and the zero point of the Tully-Fisher relation: a path to a new independent test of the Hubble constant"
    author: Rolf-Peter Kudritzki, Fabio Bresolin, Miguel A. Urbaneja, Eva Sextl
    url: https://arxiv.org/abs/2510.20652
    license: CC-BY-4.0
    note: Source of the I and W1 band relations, their scatter, the calibrator counts, the galaxy table used in the figure and example, and the Hubble constant results.
  - title: "Tully-Fisher relation"
    author: Khaled Said
    url: https://arxiv.org/abs/2310.16053
    license: CC-BY-4.0
    note: Checked the history, the V to the fourth argument, the 20 percent distance error, inclination and Malmquist effects, and the link with modified dynamics.
  - title: "The Turn-Down of the Baryonic Tully-Fisher Relation and Changing Baryon Fraction at Low Galaxy Masses"
    author: Kristen B. W. McQuinn et al.
    url: https://arxiv.org/abs/2203.10105
    license: CC-BY-4.0
    note: Source of the fitted baryonic relation (slope 3.61, intercept 2.39), its mass range and the deviation of the smallest dwarfs.
  - title: "The Baryonic Tully-Fisher Relation I: WISE/Spitzer Photometry"
    author: Francis Duey, James Schombert, Stacy McGaugh, Federico Lelli
    url: https://arxiv.org/abs/2404.02339
    license: CC-BY-4.0
    note: Checked the mass below which the luminous relation breaks down and the gas fractions of dwarfs.
  - title: "Astronomy 2e: The Extragalactic Distance Scale"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59960/index.cnxml
    license: CC-BY-4.0
    note: Checked the discovery by Tully and Fisher, the use of the 21 cm line and the distance range.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Fast-spinning spiral galaxies are luminous; slow ones are faint. The two quantities follow each other so closely that one predicts the other. This is the **Tully-Fisher relation**, published in 1977 by Brent Tully and Richard Fisher. It is valuable for a simple reason: the rotation speed comes from a Doppler shift, which does not depend on how far away the galaxy is, while the apparent brightness does. Measure the speed, read off the true luminosity, compare it with the apparent one, and you have a distance. The relation is also a puzzle, because the speed is set largely by dark matter and the luminosity by stars, and nothing obvious forces the two to agree so well.

## Measuring the rotation with one spectrum

The gas of a [spiral galaxy](../galaxy-types/spiral-galaxies.md) emits the 21 cm line of neutral hydrogen, at a sharply defined frequency. In a rotating disc one side approaches and the other recedes, so a radio telescope that receives the whole galaxy at once sees the line spread over a range of velocities. Rotation curves of spirals are flat over most of the disc, so much of the gas moves at nearly the same speed $V$, and the profile has two horns near its edges.

Only the component of velocity along the line of sight shifts the line. If $i$ is the *inclination*, the angle between the disc's axis and the line of sight ($90^\circ$ for a disc seen edge-on), the full width is

$$
W_\text{obs}\approx 2V\sin i ,\qquad W = \frac{W_\text{obs}}{\sin i}\approx 2V .
$$

The inclination comes from the image: a thin circular disc looks like an ellipse with axis ratio $\cos i$. Small corrections remove the width due to random motions of the gas and to the instrument.

![Left: line profiles computed for a model gas disc rotating at 200 km/s; the same galaxy gives a wide profile when seen nearly edge-on (solid) and a narrow one when seen nearly face-on (dashed). Right: absolute magnitude against corrected width for nine nearby galaxies, with bars showing the measurement errors. The solid line is the relation used in the example and the dotted lines lie 0.4 magnitudes above and below it. The open circle, NGC 3109, is a dwarf that falls below the relation.](../../../figures/extragalactic-astronomy/distances-and-scaling-relations/tully-fisher-width-and-magnitude.svg)

## The luminous relation

In the near-infrared I band a widely used calibration is

$$
M_I = -21.39-8.81\left(\log_{10}\frac{W}{\mathrm{km/s}}-2.5\right).
$$

Its slope was found from 267 galaxies in 13 clusters. The members of one cluster are all at practically the same distance, so differences in apparent magnitude are differences in luminosity and the slope can be measured without knowing any distance. The zero point then came from 36 nearby galaxies with distances from Cepheids or from the [tip of the red giant branch](tip-of-the-red-giant-branch-distances.md). The relation is thus a *secondary* indicator: it inherits every error of the rungs below.

Since $M = -2.5\log_{10}L+\text{const}$, a slope of $-8.81$ means

$$
L_I\propto W^{8.81/2.5} = W^{3.5}.
$$

The exponent depends on the filter. In the W1 band, at $3.4$ micrometres, the slope is $-9.47$ and $L\propto W^{3.8}$. The scatter also tends to be smaller in the near infrared, where dust absorbs less and light follows stellar mass more faithfully than in blue light, which is dominated by a few young stars.

## Why there should be a relation

Take a galaxy of total mass $M$ inside radius $R$. For circular orbits, up to a factor of order one for the geometry, $V^2 = GM/R$. Define the mean surface density $\Sigma = M/(\pi R^2)$, so $R^2 = M/(\pi\Sigma)$. Then

$$
V^4 = \frac{G^2M^2}{R^2} = \pi G^2\,\Sigma\,M
\quad\Longrightarrow\quad
L = \frac{V^4}{\pi G^2\,\Sigma\,(M/L)} .
$$

If all spirals had the same $\Sigma$ and the same ratio of total mass to light $M/L$, we would get $L\propto V^4$, close to what is seen. This is the traditional argument, and it is not a real explanation. Spirals of low surface brightness, whose $\Sigma$ is far smaller, should lie well off the relation, unless their $M/L$ were higher by just the factor that compensates. They lie on it.

Dark matter halos offer another route. A halo is conventionally bounded at the radius $R$ where its mean density is 200 times the critical density $3H^2/(8\pi G)$, with $H$ the Hubble parameter. So $M = \tfrac43\pi R^3\cdot200\cdot3H^2/(8\pi G) = 100H^2R^3/G$. Combining with $V^2 = GM/R$ gives $V = 10HR$, and

$$
M_\text{halo} = \frac{V^3}{10\,GH}.
$$

This predicts a tight relation, but with exponent 3 and for the total mass. To arrive at the observed exponent, the share of the halo's ordinary matter that ends up in the galaxy must rise with $V$ in a regular way. Models in which supernovae expel gas more easily from small galaxies go in that direction. Whether they explain the small scatter naturally is still debated.

## The baryonic relation

Below about $10^9\,M_\odot$ in stars the luminous relation breaks down: many dwarfs are fainter than their rotation suggests, like NGC 3109 in the figure. They are not short of matter, only of stars, since gas can make up $80$ to $90$ percent of their ordinary mass. Replace the luminosity with the **baryonic mass** $M_\text b = M_\text{stars}+M_\text{gas}$ and most dwarfs return to a single power law, which holds from about $10^8$ to $10^{12}\,M_\odot$. One recent fit is

$$
\log_{10}\frac{M_\text b}{M_\odot} = 3.61\,\log_{10}\frac{V_\text{max}}{\mathrm{km/s}}+2.39 ,
$$

where $V_\text{max}$ is the peak of the rotation curve. Other analyses, which use the speed of the flat outer part or convert starlight into mass differently, find an exponent close to 4. Below $10^8\,M_\odot$ the picture is uncertain. In most of these dwarfs the speed is still rising where the detected gas ends, so $V_\text{max}$ has to be estimated with a model of the dark halo. With one such model the baryonic mass falls under this line as well.

For $V_\text{max} = 200\unit{km/s}$ the fit gives $M_\text b = 5.0\times10^{10}\,M_\odot$, and for $50\unit{km/s}$, $3.3\times10^8\,M_\odot$. Set this against the halo formula with $H = 70\unit{km\,s^{-1}\,Mpc^{-1}}$. At $200\unit{km/s}$ the halo mass is $2.7\times10^{12}\,M_\odot$, so the galaxy holds $1.9$ percent of it; at $50\unit{km/s}$ the share is $0.8$ percent. Ordinary matter makes up about 16 percent of all [matter in the universe](../../cosmology/homogeneous-universe/cosmological-parameters.md). In this rough comparison, which takes the halo speed equal to $V_\text{max}$, most ordinary matter is missing from galaxies, and more so in small ones.

If the exponent is exactly 4, the combination $V^4/(GM_\text b)$ is the same for all galaxies. Its dimensions are $(\mathrm{m^4/s^4})/(\mathrm{m^3/s^2}) = \mathrm{m/s^2}$: it is an acceleration, of order $10^{-10}\unit{m/s^2}$. This is a main argument for modified Newtonian dynamics, which changes the law of motion below such an acceleration instead of adding dark matter. It gives $M_\text b\propto V^4$ directly, but has [difficulties elsewhere](../../cosmology/dark-matter-and-dark-energy/dark-matter-evidence.md), for example in galaxy clusters.

## Worked example: the distance to NGC 2403

For this spiral the corrected width is $\log_{10}W = 2.417\pm0.047$, that is $W = 261\unit{km/s}$, and the corrected apparent magnitude is $m_I = 7.11\pm0.20$.

1. Absolute magnitude: $M_I = -21.39-8.81\,(2.417-2.5) = -20.66$.
2. Distance modulus: $\mu = m_I-M_I = 7.11+20.66 = 27.77$.
3. Distance: $d = 10^{(27.77+5)/5}\unit{pc} = 3.6\unit{Mpc}$.

A direct distance from blue supergiant stars in the galaxy gives $\mu = 27.38\pm0.08$, or $3.0\unit{Mpc}$. We are too high by $0.39$ magnitudes, or 20 percent. That is not bad luck. The scatter of the calibrators about the line is $0.36$ magnitudes, and since $\sigma_d/d = \tfrac{\ln10}5\sigma_\mu$, a scatter of $0.4$ magnitudes means a typical error of 18 percent for a single galaxy.

The cure is numbers. The average of 20 galaxies in one cluster has a random error of $18/\sqrt{20} = 4$ percent. The error of the zero point is shared by all and does not average out.

## Practical limits and biases

**Inclination.** An error $\delta i$ changes $\log_{10}W$ by $\cot i\,\delta i/\ln10$, and the magnitude by $3.83\cot i\,\delta i$ with $\delta i$ in radians. For $\delta i = 3^\circ$ this is $0.04$ magnitudes at $i = 80^\circ$, $0.20$ at $45^\circ$ and $0.35$ at $30^\circ$. As $i\to0$ it diverges: a face-on disc shows no rotation. Samples therefore leave out galaxies seen too nearly face-on. Edge-on galaxies have the opposite problem, a large correction for their own dust.

**Selection.** Far away, a survey with a brightness limit keeps the galaxies that are too bright for their speed and loses the faint ones. The mean luminosity of what remains is above the relation, and distances come out too small unless this *Malmquist bias* is modelled.

**Type of galaxy.** The method needs a rotating disc with gas. Ellipticals have their own relation, between luminosity and velocity dispersion.

## Common misconceptions

- **"More light causes faster rotation."** Both follow from the mass. Outside the inner regions, stars supply only part of the gravity.
- **"It measures the Hubble constant by itself."** Without a zero point from nearby distances it gives only relative distances.
- **"The slope is 4."** For luminosity it depends on the filter and on how the width is defined. A value near 4 is found for the baryonic mass against the flat rotation speed.

## Connections

On the [distance ladder](extragalactic-distance-ladder.md) the relation is an alternative to supernovae: less precise for one object, but available for thousands of galaxies out to roughly $100\unit{Mpc}$, and with growing errors beyond. Recent applications give a [Hubble constant](hubble-constant-and-the-hubble-tension.md) above $73\unit{km\,s^{-1}\,Mpc^{-1}}$. With the redshift, each distance also yields a peculiar velocity, and so a map of cosmic flows. The counterpart for ellipticals is the [Faber-Jackson relation](faber-jackson-relation-and-fundamental-plane.md).
