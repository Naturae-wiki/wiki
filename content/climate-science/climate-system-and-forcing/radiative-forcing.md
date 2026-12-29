---
id: climate-science/climate-system-and-forcing/radiative-forcing
title: "Radiative forcing"
summary: "Definition of forcing, instantaneous and effective forcing, the logarithmic dependence on carbon dioxide, and forcing estimates."
prerequisites: [climate-science/climate-system-and-forcing/emission-height-and-the-greenhouse-effect]
tags: [climate, radiation, greenhouse-gases, forcing]
aliases: [forzante radiativo, forcing radiativo efficace]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Radiative forcing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiative_forcing"
    license: "CC-BY-SA-4.0"
    note: "Definitions of instantaneous, adjusted and effective forcing; 5.35 ln(C/C0); 278 ppm in 1750; decadal table; 2.72 W/m2 in 2019; solar cycle of +-0.05 %."
  - title: "Greenhouse gas"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Greenhouse_gas"
    license: "CC-BY-SA-4.0"
    note: "Table of concentrations in 1750 and 2019 (CO2 278 and 410 ppm) and forcings of 2.16, 0.54 and 0.21 W/m2 for CO2, CH4 and N2O."
---

Many things can disturb the climate: a gas added to the air, a brighter Sun, a veil of volcanic haze, a forest turned into fields. To compare them we need one number for each, in the same unit. Radiative forcing is that number. It answers the question: if this change were made while the surface was not allowed to warm or cool, by how much would the planet's energy budget go out of balance?

A positive forcing means that the planet gains more energy than it loses, and so begins to warm. A negative one means that it begins to cool. The forcing is the push. How far the temperature moves in response is a separate question.

## Definition

Let $N$ be the net downward flux of radiation at the top of the atmosphere, averaged over the globe and over the year, in $\mathrm{W/m^2}$:

$$
N=\frac S4(1-\alpha)-F_\text{out},
$$

with $S$ the solar constant, $\alpha$ the planetary albedo and $F_\text{out}$ the outgoing infrared (see [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md)). In a steady climate $N=0$. The **radiative forcing** $\Delta F$ of an external agent is the change of $N$ that it causes before the surface temperature responds. "External" means that the agent is imposed on the climate system. Water vapour that increases because the air has warmed is not a forcing but a [feedback](../feedbacks-and-sensitivity/climate-feedbacks.md).

The phrase "before the surface responds" can be made precise in three ways.

- **Instantaneous forcing.** Nothing is allowed to change except the agent.
- **Stratospherically adjusted forcing.** The temperature of the stratosphere is allowed to reach a new balance, which takes months. The troposphere is held fixed.
- **Effective radiative forcing (ERF).** Stratosphere, troposphere and clouds all make their rapid adjustments. The response to surface warming is excluded.

The adjustments matter because they come from the agent itself, not from the warming. Added carbon dioxide, for instance, cools the stratosphere, which then emits less to space. The ERF predicts the final warming better than the other two, and it is the quantity used in recent assessments. It has to be computed with a climate model in which surface or sea temperatures are fixed, so its uncertainty includes that of simulated clouds.

## Why carbon dioxide acts logarithmically

As explained in [emission height and the greenhouse effect](emission-height-and-the-greenhouse-effect.md), where the air is opaque space sees only the cold upper layers. Carbon dioxide absorbs most strongly near the wavenumber $\nu_0=667\unit{cm^{-1}}$ (a wavelength of $15$ micrometres). The absorption falls off on both sides, roughly as an exponential when individual lines are smoothed out:

$$
\kappa(\nu)=\kappa_0\,e^{-|\nu-\nu_0|/l}.
$$

Here $l$ is the distance in wavenumber over which absorption falls by a factor $e$. Let $u$ be the mass of gas above a unit area, proportional to the concentration $C$. Treat the atmosphere as opaque where $\kappa u>1$ and transparent elsewhere. The edge of the opaque band is where $\kappa u=1$, so its half-width is

$$
\Delta\nu=l\,\ln(\kappa_0u).
$$

If $C_0$ becomes $C$, each of the two edges moves outwards by $l\ln(C/C_0)$. In the newly opaque strip, the emission of the warm surface at $T_s$ is replaced by that of the cold upper troposphere at $T_c$. With $\pi B_\nu(T)$ the flux of a black body per unit wavenumber, the outgoing infrared falls by

$$
\Delta F=a\,\ln\frac C{C_0},\qquad a=2l\left[\pi B_{\nu_0}(T_s)-\pi B_{\nu_0}(T_c)\right].
$$

Each doubling widens the band by the same amount, and so adds the same forcing. The centre of the band is indeed saturated, but the edges are not. The result rests on the exponential shape, on fixed temperatures, and on ignoring the overlap with clouds and water vapour. Line-by-line calculations support a logarithm over the range that matters here, and are fitted by

$$
\Delta F=5.35\,\ln\frac{C}{C_0}\unit{W/m^2}.
$$

**Check of the coefficient.** At $667\unit{cm^{-1}}$ the Planck flux is $0.41$ at $288\unit{K}$ and $0.14\unit{W\,m^{-2}}$ per $\mathrm{cm^{-1}}$ at $220\unit{K}$. A coefficient of $5.35$ then requires $l\approx5.35/(2\times0.27)\approx10\unit{cm^{-1}}$. The opaque band widens by about $7\unit{cm^{-1}}$ on each side per doubling, a small step for a band more than a hundred wide.

Other gases follow other laws. Trace gases that are still weak absorbers, such as the chlorofluorocarbons, act in proportion to their amount. Methane and nitrous oxide are in between, and their forcing grows roughly as a square root.

![Left: forcing of carbon dioxide relative to 278 ppm from the logarithmic formula, with dots at 410 ppm and at doubling. Right: effective radiative forcings from 1750 to 2019 assessed by the IPCC in 2021, with their very likely ranges; aerosols, which are negative, are included in the total but have no bar of their own](../../../figures/climate-science/climate-system-and-forcing/co2-forcing-and-components.svg)

## Worked examples

**Carbon dioxide since 1750.** The concentration was $278\unit{ppm}$ in 1750 and $410\unit{ppm}$ in 2019. The formula gives $\Delta F=5.35\ln(410/278)=2.08\unit{W/m^2}$. The assessed effective forcing is $2.16$, with a very likely range of $1.90$ to $2.41$. For a doubling the formula gives $3.71\unit{W/m^2}$, while the assessed effective value is $3.93\pm0.47$.

**One decade.** From 2009 to 2019 the concentration rose from $386.5$ by $23.6\unit{ppm}$, which gives $5.35\ln(410.1/386.5)=0.32\unit{W/m^2}$. Between 1979 and 1989 a rise of $16\unit{ppm}$ gave $0.25$. An extra part per million counted for less in the later decade, but more of them were added.

**The Sun.** Over an eleven-year cycle the solar constant changes by about $0.1\,\%$, or $1.4\unit{W/m^2}$ (see [solar variability](../variability-and-natural-forcing/solar-variability-and-climate.md)). The factor $1/4$ and the absorbed fraction $0.70$ turn this into $1.36\times0.70/4=0.24\unit{W/m^2}$ between minimum and maximum. It goes up and down, and averages out over longer periods.

## Estimates since 1750

Forcing cannot be read from one instrument. It is computed from measured changes in composition, with radiation codes tested in the laboratory and against spectra. Satellites and ground stations provide a partial check: after removing the effect of temperature, vapour and clouds, the satellite record implies a rise of $0.53\pm0.11\unit{W/m^2}$ from 2003 to 2018.

The [Sixth Assessment Report](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-7/) of the IPCC (2021) gives a total human-caused ERF of $2.72\unit{W/m^2}$ in 2019 relative to 1750, with a very likely range of $1.96$ to $3.48$. The well-mixed gases contribute $3.32$, ozone $0.47$. [Aerosols](aerosols-and-climate.md) act in the opposite direction, and most of the uncertainty of the total is theirs.

Over the Earth's surface, $5.1\times10^{14}\unit{m^2}$, a forcing of $2.72\unit{W/m^2}$ amounts to $1.4\times10^{15}\unit{W}$. This is not the present rate of heating. The surface has already warmed and emits more, so the remaining imbalance is smaller, about $0.9\unit{W/m^2}$ over 2005-2019.

## Common mistakes

- **Taking forcing as a yearly input.** It is relative to a reference date. Forcing "in 2019" compares the atmosphere of 2019 with that of 1750.
- **Confusing forcing with imbalance.** The imbalance is what remains after the climate has partly responded.
- **Saying that the effect of carbon dioxide is saturated.** A logarithm slows down but has no ceiling.
- **Adding percentages of the greenhouse effect.** Bands overlap, so the shares of single gases depend on the order in which they are removed. Forcings are small changes and add much better, though not exactly.

## Where it leads

Forcing divided by the size of the feedback parameter gives the equilibrium warming, the subject of [climate feedbacks](../feedbacks-and-sensitivity/climate-feedbacks.md). Integrated over time after an emission, it gives the [global warming potential](global-warming-potential.md). Paths of future forcing define the [emission scenarios](../observed-and-projected-change/emission-scenarios.md).
