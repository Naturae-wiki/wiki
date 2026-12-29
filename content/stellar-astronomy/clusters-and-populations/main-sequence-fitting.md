---
id: stellar-astronomy/clusters-and-populations/main-sequence-fitting
title: Main-sequence fitting and cluster distances
summary: The stars of a cluster share one distance and one dust column, so its main sequence is a calibrated main sequence shifted in colour by the reddening and in magnitude by extinction plus the distance modulus. Measuring the two shifts gives the cluster's reddening and distance.
prerequisites: [stellar-astronomy/clusters-and-populations/cluster-colour-magnitude-diagrams]
tags: [stellar-astronomy, star-clusters, distances, photometry, extinction]
aliases: [fitting della sequenza principale, distanza degli ammassi]
references:
  - title: "The H–R Diagram and Cosmic Distances"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59907/index.cnxml
    license: CC-BY-4.0
    note: Checked that luminosities read from the H-R diagram give distances only once anchored by stars with parallaxes, and that such distances carry scatter of 10 per cent or more.
  - title: "Cosmic Dust"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59911/index.cnxml
    license: CC-BY-4.0
    note: Checked that dust both dims and reddens starlight, that extinction is much smaller in the infrared, and the Pleiades distance of about 400 light-years.
  - title: "A Homogeneous Determination of the Interstellar Extinction Law and Metallicity for 105 Galactic Open Clusters"
    author: Ramezani
    url: https://arxiv.org/abs/2607.03774
    license: CC-BY-4.0
    note: Checked the canonical diffuse value R_V of about 3.1, the range of roughly 2.5 to 4.5 found for open clusters, and reddening from ultraviolet colour-colour diagrams.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A star cluster is a ready-made experiment in distance measurement. Its stars formed together, so they share one age and one composition, and they are packed so closely compared with their distance from us that for all but the nearest clusters they are equally far away to within a few per cent. Their light also crosses roughly the same column of interstellar dust. On a colour-magnitude diagram, then, the cluster's main sequence has exactly the shape of a main sequence of nearby stars whose distances are known, only moved: to the right by the reddening, which makes every star redder by the same amount, and downwards by the dimming from dust plus the extra faintness of distance. Sliding a calibrated main sequence until it lies on the cluster's and reading off the two shifts gives both the reddening and the distance. The method is called main-sequence fitting, and it has long been a principal bridge from parallaxes of nearby stars to the distances of clusters across the Galaxy.

## The two shifts

For each star the apparent magnitude $V$, absolute magnitude $M_V$ and distance $d$ are related by

$$
V = M_V + 5\log_{10}\!\left(\frac{d}{10\unit{pc}}\right) + A_V,
$$

where $A_V$ is the extinction by dust in the $V$ band, in magnitudes. The quantity $\mu = 5\log_{10}(d/10\unit{pc})$ is the true distance modulus. The observed colour is the intrinsic colour plus the colour excess,

$$
(B-V) = (B-V)_0 + E(B-V),
$$

because dust dims blue light more than red. Extinction and colour excess are tied together: their ratio $R_V = A_V/E(B-V)$ depends on the size distribution of the dust grains. For diffuse interstellar dust a canonical value of $R_V \approx 3.1$ is commonly adopted, but measurements towards open clusters give values from about 2.5 to 4.5.

If every star in the cluster has the same $d$, $A_V$ and $E(B-V)$, every point $\big((B-V)_0,\,M_V\big)$ of the true main sequence maps to $\big((B-V)_0 + E,\; M_V + \mu + R_VE\big)$. The whole sequence moves rigidly by a vector with a horizontal part $E$ and a vertical part $\mu + R_VE$. The quantity $V - M_V = \mu + A_V$ is the apparent distance modulus.

![An illustrative calibrated main sequence, solid, and the same sequence as seen in a reddened, distant cluster, dashed, as in the worked example. The short arrow is the reddening vector, which moves stars right by the colour excess and down by the extinction; the long arrow is the shift by the true distance modulus. Magnitude increases downwards.](../../../figures/stellar-astronomy/clusters-and-populations/main-sequence-fitting.svg)

## Why the reddening must be found separately

There is a catch. A shift along the reddening vector, of slope $\Delta V/\Delta(B-V) = R_V \approx 3$, is not very different from a shift along the main sequence itself, which over much of its length has a slope of roughly five or six magnitudes per magnitude of colour. Sliding one curve over the other therefore matches about equally well for a range of combinations of $E$ and $\mu$.

The size of the problem follows from a short calculation. Let the calibrated sequence be $M_V = f\big((B-V)_0\big)$ with local slope $s = \dd f/\dd(B-V)_0$. A cluster star at observed colour $c$ has $V = f(c-E) + \mu + R_VE$. If we adopt a wrong excess $E' = E + \delta E$ and fit for the modulus, we get $\mu'$ from $V = f(c - E') + \mu' + R_VE'$. Subtracting, and expanding $f(c-E') \approx f(c-E) - s\,\delta E$,

$$
\delta\mu = \mu' - \mu = (s - R_V)\,\delta E.
$$

The error in the distance modulus is the error in the reddening multiplied by $s - R_V$, about 2.4 for $s = 5.5$. A sequence parallel to the reddening vector, $s = R_V$, would give no information on $E$ at all.

In practice the reddening is measured independently. The classic route uses a second colour, $U - B$ against $B - V$: in that diagram the intrinsic sequence of main-sequence stars is strongly curved, and reddening moves it along a different direction, so the shift can be found without knowing the distance. Spectral types of individual members give intrinsic colours directly, and infrared photometry, where extinction is several times smaller, reduces the sensitivity further.

## A worked example

Take an illustrative calibrated main sequence passing through $M_V = 5.00$ at $(B-V)_0 = 0.70$, with local slope $s = 5.5$, the solid curve of the figure. In a cluster, a two-colour diagram gives $E(B-V) = 0.18$, and the cluster sequence passes through $V = 11.12$ at $B - V = 0.88$. These numbers are invented for illustration.

Remove the reddening first. The observed colour $0.88$ corresponds to $(B-V)_0 = 0.88 - 0.18 = 0.70$, where the calibrated sequence has $M_V = 5.00$. The extinction is $A_V = 3.1\times0.18 = 0.56$, so the extinction-corrected magnitude is $V_0 = 11.12 - 0.56 = 10.56$. The true distance modulus is

$$
\mu = V_0 - M_V = 10.56 - 5.00 = 5.56,
$$

and the distance is

$$
d = 10^{1 + \mu/5}\unit{pc} = 10^{2.112}\unit{pc} = 130\unit{pc}.
$$

Had we ignored the dust and matched only vertically at the same colour, we would have mistaken the colour for intrinsic, read $M_V$ at $(B-V)_0 = 0.88$, which is $5.5\times0.18 \approx 1.0$ magnitudes fainter, and found a modulus too small by about $(5.5 - 3.1)\times0.18 = 0.43$ mag, a distance too small by 18 per cent. An uncertainty of $0.02$ in $E(B-V)$ changes $\mu$ by $2.4\times0.02 = 0.048$ mag, or 2.2 per cent in distance.

## Checks and complications

If the cluster were at 10 pc with no dust, both shifts vanish and the sequences coincide, as they should. Dimensionally every term is a magnitude, a logarithm of a flux ratio.

Real clusters add three complications. Unresolved binaries lie above the single-star sequence, by up to $2.5\log_{10}2 = 0.75$ mag for equal-mass pairs, so fits use the lower, single-star edge. The position of the main sequence depends on composition, so a calibration made with nearby stars must be corrected to the cluster's metallicity, or the distance is biased. And the upper main sequence evolves away from the zero-age line within tens of millions of years for massive stars, so the fit uses the unevolved lower part. The method's precision depends on all three, which is why distances derived from the H-R diagram typically carry uncertainties of some ten per cent unless these effects are controlled.

## Misconceptions

Main-sequence fitting is not a geometric method: its distances are only as good as the calibrating sequence, which ultimately rests on trigonometric parallaxes. The reddening is not the same thing as the extinction; one is a change in colour, the other a loss of light, linked through $R_V$, which itself varies. Dust does not add red light; it removes more blue than red. And a good fit by eye does not guarantee a correct distance, because of the near-degeneracy between reddening and distance described above.

## Connections

This page uses the features of [cluster colour-magnitude diagrams](cluster-colour-magnitude-diagrams.md) and the magnitude system of [magnitudes](../../astrophysics/observational-foundations/magnitudes.md), with dust from [interstellar dust and extinction](../../astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction.md). The clusters involved are mostly [open clusters](open-clusters.md), though [globular clusters](globular-clusters.md) are fitted with metal-poor calibrations. Once the distance is fixed, isochrone fitting gives the age, and cluster distances in turn calibrate Cepheids and the next rungs of the [distance ladder](../../astrophysics/observational-foundations/astronomical-distances.md).
