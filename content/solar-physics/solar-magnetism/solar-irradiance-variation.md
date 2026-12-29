---
id: solar-physics/solar-magnetism/solar-irradiance-variation
title: Variation of the total and spectral solar irradiance
summary: How the Sun's output changes over the cycle by about 0.1 percent, the role of spots and faculae, and the larger ultraviolet changes.
prerequisites: [solar-physics/solar-magnetism/active-regions-and-faculae, solar-physics/solar-magnetism/solar-cycle]
tags: [solar-physics, solar-irradiance, solar-cycle, faculae, climate]
aliases: [variazioni dell'irradianza solare, costante solare, irradianza solare totale]
references:
  - title: "Solar irradiance measurements"
    author: G. Kopp, Living Reviews in Solar Physics 22, 1 (2025)
    url: https://doi.org/10.1007/s41116-025-00040-5
    license: CC-BY-4.0
    note: Checked 1361 W/m2 and its history, cycle amplitudes, the dimming of October 2003, flares, spots and faculae, spectral changes, composites, trends and climate response.
  - title: "Astronomy 2e, section The Solar Cycle"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Checked spot temperatures, the average length of the cycle and the solar rotation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For a long time the power that sunlight brings to the Earth was called the *solar constant*. The name is almost right. Outside the atmosphere, at the mean distance of the Earth, a surface facing the Sun receives about $1361\unit{W/m^2}$, and this number changes by only about one part in a thousand between the quiet and the active years of the solar cycle. Such a change cannot be seen by eye, and it could not be measured reliably from the ground. Its sign is a surprise: the Sun is slightly *brighter* when it has more dark spots. The reason is that spots do not come alone. The faculae that surround them differ less from the normal surface, but they cover much more area and live longer, and over months they win.

## What is measured

The **total solar irradiance** (TSI) is the power per unit area at one astronomical unit from the Sun, summed over all wavelengths. The **spectral solar irradiance** (SSI) is the same quantity per unit wavelength. Both are reduced to a fixed distance. The real distance of the Earth changes during the year, and with an orbital eccentricity of $0.0167$ the sunlight received varies by the factor $(1.0167/0.9833)^2 = 1.069$. This yearly change of 7 percent is far larger than the solar one, but it has nothing to do with the Sun.

Satellites have measured the TSI without interruption since 1978. The instrument is a blackened cavity behind an opening of known area. A shutter lets sunlight in and out, and an electric heater keeps the cavity at the same temperature. The electric power that must be removed when the shutter opens equals the power of the sunlight.

Knowing the absolute value is harder than seeing changes. Until the early 2000s instruments agreed on about $1366\unit{W/m^2}$. A new design, which placed the defining aperture in front so that stray light could not enter, gave $1361$. Years of laboratory tests showed that the lower value was right. The drop of 0.35 percent in the accepted number was an error corrected, not a change of the Sun.

## Dimming by spots

Consider a spot group that covers a fraction $A$ of the visible hemisphere. Let $\mu$ be the cosine of its angular distance from the centre of the disc. Seen in projection, its share of the disc's area is $2A\mu$, because the hemisphere has twice the area of the disc. The disc is not uniformly bright. In a simple description of limb darkening, the intensity at $\mu$ divided by the mean over the disc is $(3\mu+2)/4$. If the spot emits less than its surroundings by the fraction $C$, the irradiance $S$ changes by

$$
\frac{\Delta S}{S} = -2A\mu\,\frac{3\mu+2}{4}\,C = -\frac{\mu(3\mu+2)}{2}\,A\,C .
$$

An umbra at $3800\unit{K}$ in a photosphere at $5800\unit{K}$ has $C = 1-(3800/5800)^4 = 0.82$. Most of a spot is the much brighter penumbra, however, so we take $C\approx0.3$ for a whole spot. At the centre of the disc the factor in front is $2.5$; at $60^\circ$ from it, only $0.875$.

Faculae behave in the opposite way. Their excess brightness is small at the centre and grows towards the limb, where the hot walls of the flux tubes come into view. An active region carried across the disc by rotation can therefore brighten the Sun, dim it, and brighten it again.

![Change of the total irradiance while one active region crosses the disc, computed with the formula of the text. Dashed: spots covering 500 millionths of the hemisphere, which dim most at the centre. Dotted: faculae with 14 times that area, with an assumed excess that grows from 1 percent at the centre to 9 percent at the limb. Solid: the sum, with two bright shoulders and a dip. Averaged over the rotation, the faculae win slightly.](../../../figures/solar-physics/solar-magnetism/irradiance-disc-passage.svg)

## Worked example: from a spot group to a cycle

**One group.** With $A = 500\times10^{-6}$ and $C = 0.3$, at the disc centre $\Delta S/S = -2.5\times5\times10^{-4}\times0.3 = -3.75\times10^{-4}$, that is $-0.51\unit{W/m^2}$.

**The record.** In late October 2003 large groups lowered the TSI by 0.34 percent, or $4.6\unit{W/m^2}$, the largest short-term decrease in the satellite record. Without faculae, and with all spots at the centre, this would need $A = 0.0034/(2.5\times0.3) = 4.5\times10^{-3}$, or $4500$ millionths of the hemisphere.

**The cycle.** For spots spread evenly over the hemisphere, the average of $\mu(3\mu+2)/2$ over the area is $\int_0^1\mu(3\mu+2)/2\,\mathrm d\mu = 1$, so the mean dimming is simply $AC$. Suppose that near maximum spots cover $0.2$ percent of the hemisphere (an illustrative value). They remove $0.06$ percent of the light. The observed Sun is brighter than at minimum by about $0.08$ percent. The bright features must then add $0.14$ percent, more than twice what the spots take away.

**As a temperature.** Since $S\propto T^4$, a rise of $0.08$ percent corresponds to $\Delta T = \tfrac14\times0.0008\times5772\unit{K} = 1.2\unit{K}$ in the effective temperature. In watts it is $1.1\unit{W/m^2}$.

## The record since 1978

In one widely used combination of the satellite data, the differences between minimum and maximum are 0.082, 0.077, 0.096 and 0.063 percent for cycles 21 to 24. On other time scales the Sun varies as follows.

| time scale | typical change of TSI | cause |
|---|---|---|
| minutes | 0.01 percent | convection and oscillations |
| minutes to an hour | 0.028 percent in one very large flare | flares |
| days | about 0.1 percent, at most 0.34 | passage of spots |
| 11 years | 0.06 to 0.1 percent | faculae minus spots |

A model with only two ingredients, a measure of spots and a measure of faculae, reproduces about 92 percent of the variations recorded by one of the best instruments. This is strong evidence that surface magnetism is the main cause on scales from days to the cycle.

Where does the energy blocked by a spot go? It does not all reappear in a bright ring around the spot. The usual explanation is that it is stored in the convection zone, whose heat content is so large that it could supply the Sun's luminosity for about $10^5$ years. Over a cycle its temperature hardly responds. Spots and faculae thus change how easily heat escapes at the surface, not how much the core produces.

Whether there is also a slow trend is not known. Different ways of joining the instruments give different trends between minima, a sign that instrumental drifts have not been fully removed.

## Larger changes in the ultraviolet

The change is not the same at all wavelengths. Suppose first that the Sun is a black body whose temperature rises slightly. With $x = hc/\lambda kT$, the Planck function is proportional to $1/(e^x-1)$, and since $\mathrm dx/x = -\mathrm dT/T$,

$$
\frac{\Delta B_\lambda}{B_\lambda} = \frac{x}{1-e^{-x}}\,\frac{\Delta T}{T} = \frac{x}{4(1-e^{-x})}\,\frac{\Delta S}{S} .
$$

At short wavelengths $e^{-x}$ is negligible and the factor is $x/4$. For $T = 5772\unit{K}$ this is $623\unit{nm}/\lambda$. A change of $0.08$ percent in the total becomes $0.10$ percent at $500\unit{nm}$, and $0.17$ percent at $300\unit{nm}$.

![Relative change at each wavelength divided by the relative change of the total, for a black body at 5772 kelvin that becomes slightly hotter. Squares: approximate values observed as the Sun rotates, nearly 2 at 400 nanometres and 1 at 650 nanometres. Below 400 nanometres the real Sun no longer follows this curve.](../../../figures/solar-physics/solar-magnetism/irradiance-spectral-sensitivity.svg)

Between $400$ and $1000\unit{nm}$ this describes the observed changes during solar rotation fairly well. Further into the ultraviolet the real Sun varies much more. That light comes from higher layers, the upper photosphere and the chromosphere, where magnetic regions are much hotter than their surroundings and spots hardly count. Below $300\unit{nm}$ variations reach tens of percent at some wavelengths; below $120\unit{nm}$ the output changes by a factor of about two, and the most energetic X-rays by ten or more. These bands carry little energy. The range from $200$ to $400\unit{nm}$ holds about 8 percent of the total, yet by one estimate the light below $400\unit{nm}$ supplies about half of the variation over the cycle. The share is uncertain, because detectors in space lose sensitivity by amounts similar to the signal.

## What it means for the Earth

Spread over the globe, a change of $1.1\unit{W/m^2}$ is divided by 4, and about 30 percent is reflected. The Earth absorbs only $1.1\times0.7/4 = 0.19\unit{W/m^2}$ more at maximum than at minimum. The global mean surface temperature follows the cycle by about $0.1\unit{K}$. A change that goes up and down every 11 years cannot produce a steady warming, and the satellite record shows no established upward trend in the TSI. The ultraviolet acts higher up: it is absorbed by ozone in the stratosphere, and at still shorter wavelengths it heats the thermosphere, whose temperature can rise by some $500\unit{K}$ at solar maximum.

## Common misconceptions

**"More spots, less light."** True for days, false for the cycle. The balance depends on the time scale.

**"The Sun's fusion follows the cycle."** The variation arises at the surface. Changes in the core would take far longer than a cycle to emerge as light.

**"A 0.1 percent change is the same at every colour."** It is larger in the ultraviolet and smaller in the near infrared, where some data even suggest a change opposite to the cycle.

## Connections

The two opposing ingredients are described in [sunspots](sunspots.md) and [active regions and faculae](active-regions-and-faculae.md), and their rhythm in the [solar cycle](solar-cycle.md). How sunlight sets the temperature of a planet is the subject of [the Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md). Before 1978 the irradiance must be reconstructed from spots and isotopes, as discussed in [grand minima and long-term solar activity](grand-minima-and-long-term-solar-activity.md).
