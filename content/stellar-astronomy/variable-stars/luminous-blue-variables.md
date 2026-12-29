---
id: stellar-astronomy/variable-stars/luminous-blue-variables
title: Luminous blue variables
summary: Very massive, unstable evolved stars such as Eta Carinae and S Doradus, their slow S Doradus excursions at constant luminosity, their rare giant eruptions, and their place near the Eddington and Humphreys-Davidson limits.
prerequisites: [stellar-astronomy/variable-stars/classification-of-variable-stars]
tags: [astrophysics, stars, variable-stars, massive-stars]
aliases: [variabili blu luminose, LBV, variabili S Doradus]
references:
  - title: "Wind-envelope interaction as the origin of the slow cyclic brightness variations of luminous blue variables"
    author: Grassitelli, Langer, Mackey et al.
    url: https://arxiv.org/abs/2012.00023
    license: CC-BY-4.0
    note: Checked the microvariability, S Dor amplitudes and timescales, the 30 to 10 kK temperature range, about a hundred known S Dor variables, and the masses ejected by Eta Car and P Cygni.
  - title: "The Effect of Rotation on Triggering S Doradus Instabilities in Luminous Blue Variables"
    author: Levesque, Lamers, de Koter
    url: https://arxiv.org/abs/2502.09504
    license: CC-BY-4.0
    note: Checked the hot and cool states, the S Dor strip coordinates, the iron opacity peak, the modified Eddington factor near 0.8 to 0.9 and the red supergiant ceiling near log L of 5.5.
  - title: "Eta Carinae left a curious ladder to climb"
    author: Gull, Hartman, Corcoran et al.
    url: https://arxiv.org/abs/2403.13954
    license: CC0-1.0
    note: Checked the Great Eruption of the 1840s, the Lesser Eruption of the 1890s, the Homunculus expansion speed, the 5.54-year binary and the primary mass near 100 solar masses.
  - title: "The Evolution of More Massive Stars, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59930/index.cnxml
    license: CC-BY-4.0
    note: Took the luminosity of Eta Carinae, about four million times the Sun's, used in the worked example.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

At the top of the Hertzsprung-Russell diagram, where stars shine with hundreds of thousands to millions of times the Sun's luminosity, a few very massive evolved stars behave erratically. Over years to decades they swell and cool, then shrink and heat again, while their total output barely changes. Occasionally one of them throws off up to several solar masses of gas in a giant outburst and yet survives. These are the **luminous blue variables** (LBVs), named after S Doradus in the Large Magellanic Cloud and represented in our Galaxy by Eta Carinae and P Cygni. The picture to keep in mind is a star so luminous that radiation pressure on its outer layers nearly balances gravity, so that small changes in the opacity of the envelope can make the outer layers puff up or blow away.

## Three kinds of variability

Grassitelli and colleagues separate the behaviour of LBVs by amplitude and timescale. **Microvariability** is a flicker of $0.1$ magnitude or less over days to weeks, comparable to the dynamical time of a blue supergiant and probably caused by waves in the envelope. The **S Doradus variations**, which define the class, are quasi-periodic changes of about $0.5$ to $2$ magnitudes over years to decades, matching the thermal timescale of the envelope. About a hundred stars are known to show them. **Giant eruptions** are brightenings of more than $1$ to $2$ magnitudes accompanied by huge mass loss; only two Galactic examples are well recorded, Eta Carinae, which ejected about $10$ solar masses, and P Cygni, about $0.1$ solar mass.

## S Doradus excursions at constant luminosity

In an S Dor cycle the star moves between a hot state and a cool state. Levesque, Lamers and de Koter (2025) describe the hot state as lying on a narrow band of the HR diagram, the S Dor instability strip, which runs from about $\log(L/L_\odot) = 6.2$, $\log T_\text{eff} = 4.5$ to $\log(L/L_\odot) = 5.4$, $\log T_\text{eff} = 4.1$. In the cool state the effective temperature falls to a narrow range of $7500$ to $9000\unit{K}$, while the luminosity stays nearly constant. The radius changes accordingly, by hundreds of solar radii.

Why does the visual brightness change if the luminosity does not? Because the bolometric correction depends on temperature. A star at $25\,000\unit{K}$ emits most of its light in the ultraviolet; the same luminosity from an $8000\unit{K}$ photosphere comes out in the visible. An S Dor maximum in the visual is therefore the cool state, not a moment of extra energy. At constant $L$, the Stefan-Boltzmann law gives $R \propto T_\text{eff}^{-2}$, so cooling from $25\,000$ to $8000\unit{K}$ means growing by a factor of $(25\,000/8000)^2 \approx 10$ in radius.

![Upper part of the HR diagram, temperature increasing to the left: the shaded diagonal band is the S Doradus strip where LBVs sit in their hot state, the vertical shaded band at 7500 to 9000 K is where they arrive in their cool state, the horizontal arrows show the S Dor excursions at nearly constant luminosity, and the dashed line marks the observed ceiling of red supergiant luminosities near log L of 5.5.](../../../figures/stellar-astronomy/variable-stars/lbv-hr-diagram.svg)

## Radiation pressure and the Eddington limit

Radiation carrying a flux $F = L/4\pi r^2$ through gas of opacity $\kappa$ (cross-section per unit mass) pushes each kilogram outwards with an acceleration $g_\text{rad} = \kappa F/c$. Gravity pulls inwards with $g_N = GM/r^2$. Their ratio,

$$
\Gamma = \frac{g_\text{rad}}{g_N} = \frac{\kappa L}{4\pi c G M},
$$

does not depend on $r$. When $\Gamma$ reaches one, no hydrostatic atmosphere is possible. The luminosity at which that happens is the Eddington luminosity, $L_\text{Edd} = 4\pi cGM/\kappa$.

The opacity is not a constant. Levesque and co-authors explain that as a massive star cools after the main sequence, bound-bound absorption by singly and doubly ionized metals, mainly iron, raises the atmospheric opacity to a peak around $10\,000$ to $15\,000\unit{K}$. Using that opacity in place of the electron-scattering value defines a modified Eddington factor, and the S Dor strip lies where it reaches about $0.8$ to $0.9$, so that the effective gravity is only a small fraction of the Newtonian value. That is the physical sense in which these stars are unstable: a cooler, more opaque envelope is closer to being unbound, and it can respond by expanding.

## The Humphreys-Davidson limit

Stars above about $\log(L/L_\odot) \approx 5.5$ are not found as red supergiants; Levesque and co-authors quote a recent survey of about 5000 cool supergiants in the Large Magellanic Cloud that found no red supergiants above this value. The boundary of the populated region of the upper HR diagram is called the Humphreys-Davidson limit, after the astronomers who mapped it, and in its hot part it runs close to the S Dor strip. The usual interpretation is that the most massive stars lose so much of their hydrogen envelope in the LBV phase, through winds, S Dor episodes or giant eruptions, that they turn back to the blue towards the Wolf-Rayet stage instead of becoming red supergiants. LBVs thus sit at the boundary they help to enforce.

## A worked example: Eta Carinae

OpenStax *Astronomy 2e* gives Eta Carinae a luminosity of about four million Suns, and Gull and colleagues (2024) give its primary a mass near $100\,M_\odot$. For fully ionized gas with hydrogen mass fraction $X = 0.7$, the electron-scattering opacity is $\kappa_e = 0.020(1+X)\unit{m^2/kg} = 0.034\unit{m^2/kg}$. Then

$$
L_\text{Edd} = \frac{4\pi\times2.998\times10^{8}\times6.674\times10^{-11}\times1.989\times10^{32}}{0.034}\unit{W} = 1.47\times10^{33}\unit{W},
$$

or $3.8\times10^6\,L_\odot$ with $L_\odot = 3.828\times10^{26}\unit{W}$. The ratio $\Gamma_e = L/L_\text{Edd} \approx 4.0/3.8 \approx 1.0$. With round numbers whose uncertainties are tens of per cent this means only that Eta Carinae is at or very near the classical limit, even before the extra iron opacity is counted.

Now the Great Eruption. Gull and colleagues record that the star brightened in the 1840s to rival Sirius, and that the bipolar Homunculus nebula, formed from the ejecta of this and the later Lesser Eruption, expands at about $650\unit{km/s}$. Taking $10\,M_\odot$ for the ejected mass, the kinetic energy is $\tfrac12 Mv^2 = 0.5\times1.989\times10^{31}\times(6.5\times10^5)^2 = 4.2\times10^{42}\unit{J}$. Dividing by the present luminosity, $1.53\times10^{33}\unit{W}$, gives $2.7\times10^{9}\unit{s}$, about $87$ years of the star's entire output. A brightening that lasted about a decade cannot have been powered by the star's normal luminosity alone, which is one reason the energy source of giant eruptions is still debated.

## Checks and misconceptions

The Eddington ratio passes simple checks: it is dimensionless ($\mathrm{m^2/kg}\cdot\mathrm{W}$ over $\mathrm{m/s}\cdot\mathrm{N\,m^2/kg^2}\cdot\mathrm{kg}$), and since $L$ rises steeply with $M$ on the main sequence while $L_\text{Edd}$ rises only linearly, $\Gamma$ grows with mass, which is why the instability appears only at the top of the diagram.

Several misreadings are common. An LBV is not always blue: in its cool state it looks like an A-type supergiant. Its visual brightening in an S Dor cycle is not an energy release but a shift of the same luminosity into the visible. Giant eruptions are not supernovae, since the star survives, and they are rare; Grassitelli and colleagues stress that there is no direct evidence that every massive star passes through one. Finally, Eta Carinae is not a single star but a binary with a $5.54$-year eccentric orbit, and some explanations of its eruptions invoke interaction or a merger in what was once a triple system; how LBVs fit into massive-star evolution remains an open question.

## Place in the wiki

This page fills in one family from [classification of variable stars](classification-of-variable-stars.md) and builds on the luminosity and temperature scales of the [Hertzsprung-Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md) and the radiation pressure of [stellar structure](../../astrophysics/stars/stellar-structure.md). The winds that strip massive stars are covered on the page on *stellar winds and mass loss*, the stripped stars that follow on *Wolf-Rayet stars*, the cool stars below the limit on *red supergiants*, and their deaths on [core-collapse supernovae](../evolved-stars/core-collapse-supernovae.md).
