---
id: stellar-astronomy/evolved-stars/horizontal-branch-and-red-clump
title: The horizontal branch and red clump
summary: Low-mass stars burning helium in their cores after the helium flash, why they all have nearly the same luminosity, why some are blue and some red, and how RR Lyrae and red clump stars serve as standard candles.
prerequisites: [stellar-astronomy/evolved-stars/red-giant-branch]
tags: [stellar-astronomy, stellar-evolution, distance-ladder, star-clusters]
aliases: [ramo orizzontale, red clump]
references:
  - title: "Further Evolution of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59928/index.cnxml
    license: CC-BY-4.0
    note: Checked the helium flash for 0.8 to 2 solar masses, the move to hotter and fainter after it, the 100 million K triple-alpha threshold and the short core helium phase.
  - title: "Variable Stars: One Key to Cosmic Distances"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59906/index.cnxml
    license: CC-BY-4.0
    note: Checked that RR Lyrae stars in one cluster share an apparent brightness, their luminosity of about 50 L_sun and their use for distances.
  - title: "The Architecture of the Galaxy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59948/index.cnxml
    license: CC-BY-4.0
    note: Checked that Shapley used RR Lyrae stars in globular clusters in 1917 to find their distances and the Sun's position away from the Galactic centre.
  - title: "Red-giant branch"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Red-giant_branch
    license: CC-BY-SA-4.0
    note: Checked the helium core of almost 0.5 solar masses at the tip, the tip luminosity of 2000 to 2500 L_sun, the clump near 5000 K and 50 L_sun, and thin envelopes giving hotter, fainter HB stars.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

When a low-mass red giant ignites helium in its core, it does not keep climbing in brightness. It drops by a factor of tens in luminosity, shrinks, heats up, and settles into a second long phase of steady burning. In the colour-magnitude diagram of a globular cluster these stars line up along a nearly flat band, the **horizontal branch**; in clusters richer in heavy elements they gather in a compact knot at the red end, the **red clump**. The striking fact about both groups is that their stars have almost the same luminosity, whatever their colour. That makes them a gift to the distance ladder, and the reason lies in the helium flash that came before.

## What these stars are

A star of roughly $0.8$ to $2\,M_\odot$ climbs the [red giant branch](red-giant-branch.md) with a degenerate helium core and a hydrogen-burning shell. When the core reaches about $10^8\unit{K}$, the triple-alpha process ignites in a flash. The flash lifts the degeneracy, and the core settles as an ordinary, non-degenerate gas burning helium into carbon and oxygen in its centre, while hydrogen keeps burning in a shell around it. In the diagram the star moves to the left of and below the tip of the giant branch: hotter and fainter.

Core helium burning lasts much less than the main sequence, because helium releases far less energy per kilogram than hydrogen and the star is now some fifty times more luminous than the Sun was on the main sequence. When the central helium is gone the star climbs again, as an asymptotic giant branch star with two burning shells.

![Schematic Hertzsprung-Russell diagram of core helium-burning stars. The red giant branch rises to its tip at about 2500 solar luminosities, where the helium flash moves stars, dashed arrow, down to a horizontal band near 50 solar luminosities. Metal-poor stars spread along this band from hot blue to cool, crossing a grey vertical band of RR Lyrae pulsators; metal-rich stars gather in an ellipse at the cool end, the red clump.](../../../figures/stellar-astronomy/evolved-stars/hb-red-clump.svg)

## Why the luminosity is nearly constant

The argument has two steps. First, the helium core at ignition has nearly the same mass in every low-mass star, close to half a solar mass, as the red giant branch page explains. Ignition happens when a degenerate core reaches $10^8\unit{K}$, and the temperature of a degenerate core is set by its mass, not by the size of the envelope piled on top. So a star of $0.8\,M_\odot$ and one of $1.8\,M_\odot$ arrive with nearly identical cores.

Second, the luminosity of a core helium burner is controlled by its core. Helium burning in the centre and hydrogen burning in the shell both take place deep inside, at temperatures and densities fixed by the gravity of the core. The envelope sits on top like a blanket: it changes the radius and surface temperature through which the energy escapes, but hardly the rate at which energy is made. Equal cores therefore give nearly equal luminosities.

The surface temperature, by contrast, depends sensitively on the envelope. A star with a very thin hydrogen envelope left after mass loss on the giant branch is small and hot, and sits at the blue end of the horizontal branch. A star with a thicker envelope is larger and cooler. Heavy elements make the envelope more opaque, which also makes the star bigger and redder. So in metal-poor globular clusters, where envelopes are thin and transparent, stars spread along a long horizontal sequence; in metal-rich populations, and in intermediate-age populations whose stars kept more envelope, nearly all of them pile up at the cool end as the red clump. The red clump and the horizontal branch are the same phase of evolution seen with different envelopes. How much envelope a star keeps depends on mass loss on the giant branch, and the fact that metallicity alone does not explain every cluster's horizontal branch, the *second parameter problem*, is still studied.

## Standard candles from the branch

Where the horizontal branch crosses the instability strip, the stars pulsate as **RR Lyrae variables** with periods under a day. Their colour and variability make them easy to pick out. All the RR Lyrae stars of one cluster have about the same apparent brightness, which, since they share a distance, means they share a luminosity, about $50\,L_\odot$. Harlow Shapley used them in 1917 to find the distances of globular clusters and so the size of the Galaxy and the Sun's off-centre position in it.

The red clump plays the same role for metal-rich, younger populations such as the Galactic disc and bulge. Because clump stars are so numerous, a clump can be identified statistically in a crowded field even without picking out individual stars, and its mean magnitude gives the distance. Its mean absolute magnitude still has to be calibrated, for instance with parallaxes of nearby clump stars, and corrected for the age and metallicity of the population.

## Worked example: distance to a globular cluster

Take a luminosity of $L = 50\,L_\odot$. With the Sun's absolute bolometric magnitude $M_{\text{bol},\odot} = 4.74$,

$$
M_\text{bol} = 4.74 - 2.5\log_{10}\frac{L}{L_\odot} = 4.74 - 2.5\log_{10}50 = 4.74 - 4.25 = 0.49 .
$$

RR Lyrae stars are yellow-white, at temperatures where the visual bolometric correction is small, so take $M_V \approx 0.5$. Suppose, as an illustration, that the RR Lyrae stars of a cluster have a mean apparent magnitude $V = 15.0$ and that extinction is negligible. The distance modulus is $m - M = 15.0 - 0.5 = 14.5$, and

$$
d = 10^{(m-M)/5+1}\unit{pc} = 10^{3.9}\unit{pc} \approx 7.9\unit{kpc},
$$

about $26\,000$ light-years.

```python
import math
M = 4.74 - 2.5 * math.log10(50)
d = 10 ** ((15.0 - round(M, 1)) / 5 + 1)
print(f"M = {M:.2f}, d = {d/1e3:.1f} kpc, 0.1 mag error -> {100*(10**0.02-1):.1f}% in d")
```

```output
M = 0.49, d = 7.9 kpc, 0.1 mag error -> 4.7% in d
```

An error of $0.1$ magnitude in the adopted absolute magnitude changes the distance by about $5$ percent, which is why the small dependence of RR Lyrae and clump luminosities on metallicity has to be calibrated.

## A check: brighter than the main sequence, fainter than the tip

The numbers must fit between the neighbouring phases. A horizontal-branch star at $50\,L_\odot$ is about $4.25$ magnitudes brighter than the Sun, so in an old cluster, whose turnoff stars are within a factor of a few of the Sun's luminosity, the horizontal branch should lie roughly $3$ to $4$ magnitudes above the turnoff. It is far fainter than the tip of the giant branch, about $2000$ to $2500\,L_\odot$ in models, consistent with the drop after the flash. If the luminosity did depend strongly on total mass, the branch in a cluster would be tilted and smeared in magnitude, which it is not over most of its length; the blue end does droop, partly because stars with the thinnest envelopes are somewhat less luminous in total, but much more in the visual band, because hot stars emit much of their light in the ultraviolet, a bolometric correction effect.

## Common misconceptions

The horizontal branch is not a track along which a star moves from blue to red; each star sits at a colour set by its envelope, and stars of different envelope mass populate different points. The red clump is not a separate kind of star from the horizontal branch, nor is it the same as the red giant bump, a brief pause on the giant branch itself. Stars more massive than about $2\,M_\odot$ ignite helium without a flash in a non-degenerate core of varying mass, so their helium-burning luminosity is not standard; the near-constancy applies to low-mass stars.

## Connections

This page continues the story of the red giant branch and the helium flash. It explains features of [cluster colour-magnitude diagrams](../clusters-and-populations/cluster-colour-magnitude-diagrams.md), supplies the RR Lyrae stars of the later pages on variable stars, and leads to *asymptotic giant branch stars*, the next phase. Its standard candles feed the [distance ladder](../../astrophysics/observational-foundations/astronomical-distances.md).
