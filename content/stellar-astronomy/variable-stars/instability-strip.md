---
id: stellar-astronomy/variable-stars/instability-strip
title: The instability strip
summary: The narrow, nearly vertical band of the HR diagram, at surface temperatures around 6000 kelvin, where stars pulsate. Why it has a blue and a red edge, which variables lie in it, and how stars cross it as they evolve.
prerequisites: [stellar-astronomy/variable-stars/stellar-pulsation-and-the-kappa-mechanism]
tags: [astrophysics, stars, variable-stars, pulsation]
aliases: [striscia di instabilità, fascia di instabilità]
references:
  - title: "Challenges in Cepheid Evolution and Pulsation Modeling"
    author: J. A. Guzik, J. Jackiewicz, N. R. Evans
    url: https://arxiv.org/abs/2307.12386
    license: CC-BY-4.0
    note: Checked Cepheid types F to K near 6000 K, the link to the RR Lyrae region, three crossings, helium driving near 50,000 K and 20 to 30 per cent non-pulsators.
  - title: "Variable Stars: One Key to Cosmic Distances, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59906/index.cnxml
    license: CC-BY-4.0
    note: Checked Cepheid periods of 3 to 50 days and luminosities of 1000 to 10,000 Suns, RR Lyrae periods under a day and luminosities near 50 Suns.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Plot the stars that pulsate regularly on a Hertzsprung-Russell diagram and most of the classical radial pulsators fall in one narrow band. It runs almost vertically, from bright supergiants down through the horizontal branch towards the main sequence, at surface temperatures around $6000\unit{K}$ and spectral types from F to K. This band is the **instability strip**. Inside it, the partial ionization zones of helium and hydrogen sit at the depth where they can drive a pulsation; on its hot side they lie too close to the surface, and on its cool side convection takes over the transport of heat and smothers the valve. The strip is therefore a statement about envelopes, not about how a star came to be there: any star, of any mass and age, that evolves into the band begins to pulsate, and stops when it leaves.

## The strip on the HR diagram

Guzik, Jackiewicz and Evans (2023) describe classical Cepheids as stars of spectral types F to K with photospheric temperatures around $6000\unit{K}$, lying on an instability strip that, extended to lower luminosities, meets the region of the RR Lyrae stars on the horizontal branch. OpenStax *Astronomy 2e* places most Cepheids at periods of $3$ to $50$ days and luminosities of $1000$ to $10\,000$ times the Sun's, and RR Lyrae stars below a day, near $50$ solar luminosities. The two classes thus occupy different heights in the same band. Further down, where the band approaches the main sequence, it continues to hold pulsating stars of shorter period and smaller amplitude, which are treated elsewhere.

Two boundaries define the band. The hotter one is the **blue edge**, the cooler one the **red edge**. The band is narrow in temperature compared with its height in luminosity; the edges in the figure are drawn schematically to show the shape, not taken from a particular model.

![Schematic HR diagram with temperature increasing to the left. The shaded band between the solid blue edge and the dashed red edge is the instability strip, drawn schematically; the two dots are the worked-example stars, a Cepheid of 5000 solar luminosities and an RR Lyrae star of 50 solar luminosities, and dotted lines mark constant radii of 5 and 70 solar radii.](../../../figures/stellar-astronomy/variable-stars/instability-strip-hr.svg)

## Why there is a blue edge

The kappa mechanism needs a partial ionization zone, mainly that of singly ionized helium, which Guzik and colleagues place at about $50\,000\unit{K}$ in a Cepheid envelope. To do net work on the pulsation, the zone must hold enough mass that the heat it traps and releases matters to the motion of the layers above. How deep that temperature lies depends on the surface temperature. In a hotter star, the temperature of $50\,000\unit{K}$ is reached closer to the surface, where the density is low and the overlying mass small. The driving region then carries too little mass to overcome the damping from the rest of the star, and the oscillation decays. Moving towards cooler surface temperatures, the zone sinks deeper into denser gas and the driving grows until it wins; the temperature at which driving and damping balance is the blue edge.

## Why there is a red edge

On the cool side, the envelope becomes convective. Convection carries much of the heat in the ionization zones, so the outward energy flow is no longer controlled by the opacity alone, and the valve that the kappa mechanism relies on stops working: blocking radiation does little if convection simply carries the heat around the block. In addition, the convective motions can absorb energy from the pulsation. Where these effects defeat the driving, the pulsation dies; that is the red edge. Because the red edge depends on how convection interacts with the oscillation, a process that one-dimensional models must approximate, it is harder to predict than the blue edge, and Guzik and colleagues list predicting the strip's boundaries among the open problems of Cepheid modelling.

## A worked example: periods along the strip

Why do Cepheids pulsate for weeks and RR Lyrae stars for hours, if both sit in the same band? Combine the period-mean density relation from the kappa-mechanism page with the luminosity relation $L = 4\pi R^2\sigma T_\text{eff}^4$. The radius is $R = \sqrt{L/4\pi\sigma T_\text{eff}^4}$, so at nearly fixed temperature a more luminous star is larger, less dense and slower. Take, for illustration, a Cepheid with $L = 5000\,L_\odot$, $T_\text{eff} = 5800\unit{K}$ and $M = 5\,M_\odot$, and an RR Lyrae star with $L = 50\,L_\odot$, $T_\text{eff} = 6500\unit{K}$ and $M = 0.7\,M_\odot$. The masses and temperatures are typical values chosen for the example, and the period uses the uniform-density estimate $\Pi\approx\sqrt{3\pi/2\gamma G\bar\rho}$ with $\gamma = 5/3$.

```python
import math
G, Msun, Rsun, Lsun, sigma = 6.674e-11, 1.989e30, 6.957e8, 3.828e26, 5.670e-8
for name, L, T, M in (("Cepheid", 5000, 5800, 5), ("RR Lyrae", 50, 6500, 0.7)):
    R = math.sqrt(L * Lsun / (4 * math.pi * sigma * T**4))
    rho = M * Msun / (4 / 3 * math.pi * R**3)
    P = math.sqrt(3 * math.pi / (2 * 5 / 3 * G * rho))
    print(f"{name}: R = {R/Rsun:.0f} Rsun, density = {rho:.3f} kg/m3, period = {P/86400:.1f} d")
```

```output
Cepheid: R = 70 Rsun, density = 0.021 kg/m3, period = 16.6 d
RR Lyrae: R = 6 Rsun, density = 5.694 kg/m3, period = 1.0 d
```

The Cepheid's period falls inside the observed range of $3$ to $50$ days. For the RR Lyrae star the crude model gives about a day, slightly longer than the observed periods, which are all below a day; the uniform-density model ignores the central concentration of real stars and overestimates periods. The ratio of the two periods, about $17$, depends mainly on the hundred-fold difference in luminosity, which makes the Cepheid twelve times larger in radius and nearly three hundred times less dense.

## Crossing the strip: a check from evolution

A star's position in the strip is temporary, so the strip should be crossed and recrossed as stars evolve. Guzik and colleagues follow a $5\,M_\odot$ model that crosses the strip first as it leaves the main sequence for the red giant branch, and then again, twice, during the blue loop of core helium burning, before it climbs the asymptotic giant branch. The period changes in the right sense: as the star moves redward it expands and its period grows, and as it moves blueward the period shrinks, so the rate of period change has opposite signs on successive crossings. Those authors note that period changes are fast on the first crossing and slower on the second, which makes measured period-change rates a test of where a given Cepheid is in its evolution.

## Common misconceptions

Being in the strip does not guarantee pulsation: Guzik and colleagues note that some 20 to 30 per cent of stars within the Cepheid strip are not observed to pulsate, one of the unexplained features of the subject. Nor is the strip a sequence along which stars evolve; it is a region of the diagram that evolutionary tracks of very different stars pass through. The edges are not sharp lines fixed for all stars, since they shift with mass, composition and the treatment of convection. Finally, not every pulsating star lies in this strip: the cool Mira variables lie far to the red of it, and hot beta Cephei stars, which Guzik and colleagues mention among stars whose pulsation depends on enhanced opacities, lie far to the blue.

## Place in the wiki

The strip is the region where the driving described on [stellar pulsation and the kappa mechanism](stellar-pulsation-and-the-kappa-mechanism.md) wins over damping, drawn on the [Hertzsprung-Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md). The horizontal-branch stars that become RR Lyrae variables are described on [horizontal branch and red clump](../evolved-stars/horizontal-branch-and-red-clump.md). The pulsators of the strip have their own pages, *Classical Cepheids* and *RR Lyrae stars*, and their use as distance indicators is the subject of *the period-luminosity relation*. The cooler pulsators outside the strip are treated on [Mira and long-period variables](mira-and-long-period-variables.md).
