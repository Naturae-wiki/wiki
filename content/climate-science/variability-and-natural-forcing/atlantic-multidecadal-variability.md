---
id: climate-science/variability-and-natural-forcing/atlantic-multidecadal-variability
title: "Atlantic multidecadal variability"
summary: "Slow changes in North Atlantic sea-surface temperature, their link to the overturning circulation, and debates over their cause."
prerequisites: [climate-science/variability-and-natural-forcing/internal-climate-variability, oceanography/circulation/atlantic-meridional-overturning-circulation]
tags: [amv, amo, north-atlantic, decadal-variability]
aliases: [variabilità multidecennale atlantica, oscillazione multidecennale atlantica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Atlantic multidecadal oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atlantic_multidecadal_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Warm and cool phases, index definitions, mechanisms, climate impacts, hurricanes, criticism by Mann and others (2014, 2021)."
  - title: "Sea surface temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_surface_temperature"
    license: "CC-BY-SA-4.0"
    note: "Mechanisms controlling the Atlantic variability poorly understood: atmosphere, ocean circulation or human drivers."
---
Average the surface temperature of the North Atlantic over a year, remove the long-term warming, and something remains: a slow swing, with several warm decades followed by several cool ones. In the instrumental record the basin was relatively warm from about 1930 to 1965 and again after 1995, and relatively cool from about 1900 to 1930 and from 1965 to 1995. Rainfall in the Sahel and the number of strong Atlantic hurricanes varied with it.

What drives this swing is one of the open questions of climate science. It may come from the ocean circulation, from random weather, or from changing pollution and volcanic eruptions. The name reflects the doubt. The older term *Atlantic Multidecadal Oscillation* (AMO) suggests a cycle. The newer **Atlantic multidecadal variability** (AMV) only states that the temperature varies.

## Defining the index

Let $T_\text{NA}(t)$ be the sea-surface temperature anomaly averaged over the North Atlantic, in kelvin, usually from the equator to about 60° N. The index is this series minus an estimate of the forced change, often smoothed over about ten years:

$$
I(t) = T_\text{NA}(t) - \widehat{T}_\text{f}(t).
$$

Everything depends on $\widehat T_\text{f}$. The common choices are

- a straight line fitted to $T_\text{NA}$ itself;
- the global mean sea-surface temperature;
- the part of $T_\text{NA}$ proportional to global mean temperature, found by regression;
- the common signal of many climate models, or a statistical pattern that maximises the ratio of signal to noise.

These choices do not agree. With the straight line, the warm phase at the end of the twentieth century looks about as strong as the one near 1950, and half of the warm anomaly appears internal. The other methods assign a larger share to external forcing.

## Why detrending can create an oscillation

The straight line has a problem that can be worked out exactly. Suppose there is no internal variability at all, and the forced warming accelerates as $T_\text{f} = A s^2$. Here $s = t/T_0$ runs from 0 to 1 over a record of length $T_0$, and $A$ is the total warming. Fit a line $\alpha s+\gamma$ by least squares, treating the data as continuous. The residual must be orthogonal to 1 and to $s$:

$$
\int_0^1(As^2-\alpha s-\gamma)\,\dd s = \frac A3-\frac\alpha2-\gamma = 0,
$$

$$
\int_0^1 s\,(As^2-\alpha s-\gamma)\,\dd s = \frac A4-\frac\alpha3-\frac\gamma2 = 0 .
$$

Half of the first equation subtracted from the second gives $A/12 = \alpha/12$, so $\alpha = A$ and $\gamma = -A/6$. The residual is

$$
r(s) = A\left(s^2-s+\tfrac16\right),
$$

equal to $+A/6$ at both ends and $-A/12$ in the middle.

**Worked example.** Take $A = 1.0\ \mathrm K$ over 150 years, an illustrative value. The false index starts at $+0.17\ \mathrm K$, falls to $-0.08\ \mathrm K$ in year 75 and climbs back to $+0.17\ \mathrm K$. It crosses zero where $s = \tfrac12\pm\tfrac1{\sqrt{12}}$, in years 32 and 118. A smooth warming has turned into a warm phase, a cool phase of 87 years and a second warm phase. As a check, the mean of $r$ is $A(\tfrac13-\tfrac12+\tfrac16) = 0$, and for a truly linear warming the residual would vanish.

![Computed example: a smooth, accelerating forced warming with its straight-line fit (left), and the residual (right), which looks like slow variability although none was put in.](../../../figures/climate-science/variability-and-natural-forcing/detrending-artefact.svg)

This artefact is not the whole story, since the observed series also has a warm phase in the middle of the century. The real forced signal is less smooth, however. It includes volcanic eruptions and aerosols, and these can leak into the index in the same way.

## The candidate mechanisms

**The overturning circulation.** The [Atlantic meridional overturning circulation](../../oceanography/circulation/atlantic-meridional-overturning-circulation.md) carries warm surface water north and returns cold water at depth. If it strengthens for some decades, more heat converges in the North Atlantic. We can estimate how large the change must be.

Model the North Atlantic between 0° and 60° N as a sector 50° of longitude wide on a sphere of radius $a = 6.37\times10^6\ \mathrm m$. Its area is

$$
S = a^2\,\Delta\lambda\,\sin60° = (6.37\times10^6)^2\times0.873\times0.866\ \mathrm{m^2} \approx 3.1\times10^{13}\ \mathrm{m^2}.
$$

Warming its upper 500 m by $0.2\ \mathrm K$ takes

$$
E = \rho c_p\,h\,S\,\Delta T = 1025\times3990\times500\times3.1\times10^{13}\times0.2\ \mathrm J \approx 1.3\times10^{22}\ \mathrm J.
$$

Spread over ten years, $3.16\times10^8\ \mathrm s$, this is $4\times10^{13}\ \mathrm W$, or 0.04 PW. The circulation carries about 1 PW, as estimated in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md). A change of some 4 percent, if none of the extra heat escaped, would be enough. This is consistent with climate models, in which AMV-like swings go with small changes in the circulation. In reality the warmer surface loses part of the heat to the air, so the change needed is larger. The estimate shows that the mechanism is possible, not that it operated. Direct ocean observations are too short to link the past phases to measured changes of the flow.

**Atmospheric noise.** Random weather integrated by the ocean gives red noise, with long swings and no preferred period, as shown in [internal climate variability](internal-climate-variability.md). Shifts of the [North Atlantic Oscillation](north-atlantic-oscillation.md) change the heat loss of the subpolar ocean. In the tropical Atlantic, changes in winds, clouds and dust appear to be the main cause of the slow variations.

**External forcing.** Sulfate particles from industry and from volcanoes reflect sunlight and brighten clouds. Their amount over the Atlantic has changed from decade to decade, so they can cool and warm the basin in turn. How strongly they do so depends on [aerosol–cloud interactions](../climate-system-and-forcing/aerosol-cloud-interactions.md), which are uncertain.

These explanations do not exclude each other. The present disagreement is about their shares.

## The evidence and the debate

A quasi-period of about 70 years is often quoted. The instrumental record covers about 150 years, hence only two such cycles. Two cycles cannot establish a period, since red noise easily produces two irregular swings.

Longer records come from tree rings and other proxies. In one reconstruction of 424 years, the most frequent interval between changes of sign was 10 to 20 years, and about 70 percent of the intervals lasted 20 years or less. That does not look like a regular clock.

In 2014 Mann and co-workers tested the usual methods on cases where the true internal variability was known, and found that they exaggerate its amplitude and shift its phase. In 2021 they argued that the multidecadal rhythm of the last millennium was driven by volcanic eruptions and other forcings, and that models show no internal oscillation distinguishable from red noise. Mann, who had coined the name AMO, concluded that such an oscillation does not exist. Other groups still attribute a substantial part to the ocean circulation. What can be said with confidence is that North Atlantic temperature has varied on multidecadal scales. Its origin, and its character as an oscillation, are not settled.

## Effects and common mistakes

Warm phases tend to go with more summer rain in the Sahel and India, more frequent drought in parts of the United States, including the 1930s and 1950s, and more severe Atlantic hurricanes. Climate models reproduce several of these links when the Atlantic is warmed artificially. Such experiments show what a warm Atlantic does, not why it became warm. Aerosols that cool the Atlantic can also affect the rainfall directly, so a correlation with the index does not separate the two.

- **Subtracting the AMV index from global temperature to find the "human part".** If the index contains forced warming, this removes part of the signal sought.
- **Extrapolating the next phase.** No reliable way of predicting the change of phase has been demonstrated.
- **Equating the index with the overturning circulation.** One is a surface temperature, the other a volume transport.
- **Overlooking the pattern.** Around 2015 the subpolar Atlantic was cool while the subtropics were warm. A single basin average hides this contrast.
