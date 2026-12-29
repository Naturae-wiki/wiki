---
id: climate-science/variability-and-natural-forcing/enso-teleconnections
title: "ENSO teleconnections"
summary: "How El Nino and La Nina affect rainfall and temperature worldwide through atmospheric bridges, and seasonal prediction."
prerequisites: [oceanography/circulation/el-nino-and-la-nina, climate-science/variability-and-natural-forcing/internal-climate-variability]
tags: [enso, teleconnections, rossby-waves, seasonal-prediction]
aliases: [teleconnessioni di ENSO, teleconnessioni, ponte atmosferico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "El Niño–Southern Oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/El_Ni%C3%B1o%E2%80%93Southern_Oscillation"
    license: "CC-BY-SA-4.0"
    note: "Regional impacts, effect on tropical cyclones, Nino 3.4 threshold of 0.5 C and the 2026 relative index, IPCC AR6 statements on ENSO rainfall variability."
  - title: "Teleconnection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Teleconnection"
    license: "CC-BY-SA-4.0"
    note: "Definition, Walker's correlations, Rossby wave theory and its limits, zonally symmetric mechanism, Indian monsoon link, use in prediction."
  - title: "Pacific decadal oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pacific_decadal_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Atmospheric bridge: deep convection, Rossby waves, pattern set up within 2 to 6 weeks, stronger in boreal winter, deeper Aleutian Low."
---
When the central and eastern tropical Pacific warms by a degree or two, Indonesia tends to be dry, the coast of Peru is flooded, and winter storms in North America take a different track. Water did not carry the message, since ocean currents are far too slow. The atmosphere did. A warm patch of ocean moves the great tropical rain areas, the rain heats the air in a new place, and the disturbance travels round the globe as a wave.

A **teleconnection** is a statistical link between climate anomalies thousands of kilometres apart. Those of the El Niño–Southern Oscillation (ENSO) are the most useful ones, because sea temperature in the tropical Pacific changes slowly and can be forecast. Its phases are described in [El Niño and La Niña](../../oceanography/circulation/el-nino-and-la-nina.md).

## The first link: rain moves with the warm water

Over the warmest tropical water the air is moist and rises in deep clouds. In a normal year this happens mainly over the western Pacific, where the air ascends, and it sinks over the cooler east. This east–west overturning is the *Walker circulation*. In El Niño the warm water and the rain shift eastward, and the Walker circulation weakens. Air then sinks more, or rises less, over Indonesia and northern Australia, which become drier. In La Niña the opposite occurs.

Condensation releases heat in the middle of the atmosphere, and this is what drives the remote response. Extra rain of rate $P$ (mass per unit area and time) heats the column by $Q = L_vP$, with $L_v\approx2.5\times10^6\ \mathrm{J/kg}$. As an illustration, 5 mm of additional rain per day is $5\ \mathrm{kg/m^2}$ per day, so

$$
Q = \frac{2.5\times10^6\times5}{86\,400}\ \mathrm{W/m^2} \approx 145\ \mathrm{W/m^2}.
$$

This is far larger than the direct change in surface heat radiation above water one or two kelvins warmer, about $6\ \mathrm{W/m^2}$ per kelvin. Moving the rain matters more than warming the surface.

## The bridge: stationary Rossby waves

The heated column pushes air outward aloft. The flow spreading into the subtropics disturbs the vorticity of the air there and excites [Rossby waves](../../meteorology/winds/atmospheric-rossby-waves.md). To produce a lasting anomaly the pattern must stand still over the source. Let us find which waves can.

Assume a barotropic (depth-independent) flow, a uniform westerly wind $U$, small disturbances, no friction, and a Coriolis parameter that grows northward at the constant rate $\beta$. A wave with eastward wavenumber $k$ and northward wavenumber $l$ has angular frequency

$$
\omega = Uk - \frac{\beta k}{k^2+l^2}.
$$

It is stationary if $\omega = 0$, which for $k\ne0$ requires

$$
k^2+l^2 = K_s^2 = \frac{\beta}{U}.
$$

Easterly winds, $U<0$, admit no stationary wave. In this model the bridge therefore needs westerlies. Those of the subtropics are stronger and reach closer to the equator in winter, which helps to explain why the northern extratropical response is clearest in the northern winter.

The energy moves at the group velocity. Differentiate $\omega$ and then set $k^2+l^2=K_s^2$ and $\beta = UK_s^2$:

$$
c_{gx} = \frac{\partial\omega}{\partial k} = U + \frac{\beta(k^2-l^2)}{K_s^4} = \frac{2Uk^2}{K_s^2},\qquad
c_{gy} = \frac{\partial\omega}{\partial l} = \frac{2\beta kl}{K_s^4} = \frac{2Ukl}{K_s^2}.
$$

The crests stand still, but the energy travels at speed $2Uk/K_s$, always with an eastward component. The response therefore appears poleward and *east* of the heating, as a chain of alternating highs and lows. In the North Pacific and North America this chain is the *Pacific–North American pattern*.

**Numbers.** At 45° latitude $\beta = 1.62\times10^{-11}\ \mathrm{m^{-1}s^{-1}}$. With $U = 20\ \mathrm{m/s}$, $K_s = 9.0\times10^{-7}\ \mathrm{m^{-1}}$, a wavelength of about 7000 km. The latitude circle there is 28 300 km long, so about four waves would fit. These are the planetary scales seen on weather maps, which supports the choice of model.

On the sphere the waves are also refracted. For a wind in solid-body rotation, $u = U_0\cos\varphi$ at latitude $\varphi$, the rays are great circles. A wave with $m$ crests around the globe turns back at the latitude where $\cos\varphi = m/(aK_0)$, with $a$ the Earth's radius and $K_0$ the stationary wavenumber at the equator. For $U_0 = 15\ \mathrm{m/s}$, $aK_0\approx8.0$, so $m=4$ turns at 60° and $m=6$ at 41°. Long waves reach the polar regions, short ones remain at lower latitudes.

![Computed paths of stationary Rossby waves leaving an equatorial source, for an idealised wind in solid-body rotation with 15 m/s at the equator; $m$ is the number of waves around the globe.](../../../figures/climate-science/variability-and-natural-forcing/stationary-rossby-rays.svg)

Integrating the group velocity along the $m=4$ path gives about 8 days from the equator to 60°. The full pattern is established in roughly 2 to 6 weeks. This is longer than the travel time of a single ray, since the heating must build up and the waves must settle into a steady pattern. Both times are very short compared with the many months of an El Niño.

The model is idealised. Real equatorial winds are partly easterly, and the actual patterns depend less on the exact position of the heating than this theory predicts. More realistic calculations use linear waves on a three-dimensional, seasonally varying flow. A second mechanism acts all around a latitude belt: tropical warming shifts the jets, and storms reinforce the shift.

## What changes, and where

The following tendencies are observed averages over many events. Any one event can depart from them.

| Region | During El Niño |
|---|---|
| Indonesia, northern and eastern Australia | drier |
| Coasts of Ecuador and northern Peru | warm, very wet |
| Southern Africa, summer rainfall areas | drier |
| US Gulf Coast, October to March | wetter |
| Much of Canada, winter and spring | milder |
| Atlantic | fewer hurricanes, because of stronger wind shear |

La Niña brings mostly the opposite, though not a perfect mirror image. In the North Pacific, El Niño deepens the winter low near the Aleutians. The altered winds cool the central North Pacific and warm the water along the American coast. The atmosphere has thus carried the anomaly from the tropics to a distant part of the ocean, and this is why the process is called the **atmospheric bridge**. It feeds [Pacific decadal variability](pacific-decadal-variability.md).

In Europe the signal is weak and disputed, because other influences such as the [North Atlantic Oscillation](north-atlantic-oscillation.md) often outweigh it. Teleconnections also drift. The link between strong El Niños and a weak Indian monsoon, noticed in Gilbert Walker's time, weakened in the 1980s and 1990s for reasons still debated. For the future, the IPCC assessed in 2021 that rainfall variability related to ENSO will very likely increase in the long term.

## Seasonal prediction

Single storms cannot be forecast months ahead. A shift in the odds can. Let $z$ be the ENSO index and $y$ the seasonal rainfall at some place, both standardised to mean 0 and variance 1. If they are jointly Gaussian with correlation $r$, then

$$
y = rz + \sqrt{1-r^2}\;\varepsilon,
$$

with $\varepsilon$ independent standard Gaussian noise. ENSO explains the fraction $r^2$ of the variance. Given $z$, the rainfall has mean $rz$ and standard deviation $\sqrt{1-r^2}$.

**Worked example.** Take $r = 0.4$ and a strong event with $z = 1.5$. The expected rainfall anomaly is $0.6$ and the standard deviation $0.92$. Without a forecast, "wet", "normal" and "dry" each have probability one third, with limits at $\pm0.431$. With the forecast,

$$
P(\text{wet}) = 1-\Phi\!\left(\frac{0.431-0.6}{0.917}\right) \approx 0.57,\qquad
P(\text{dry}) = \Phi\!\left(\frac{-0.431-0.6}{0.917}\right)\approx 0.13,
$$

where $\Phi$ is the cumulative Gaussian. The three probabilities, 57, 30 and 13 percent, add to 100. ENSO explains only 16 percent of the variance here, yet a wet season has become more than four times as likely as a dry one. Setting $r=0$ gives back one third each.

In practice, centres run ensembles of coupled ocean–atmosphere models and count the outcomes. They also watch the *Niño 3.4* region, where a sea-surface anomaly of 0.5 °C has long been the usual US threshold. Since 2026 the US agency NOAA has compared the region with the rest of the tropics instead of a fixed 30-year base.

## Common mistakes

- **"El Niño caused this flood."** ENSO changes probabilities. A single event also depends on weather that is unrelated to it.
- **Ignoring the season.** The same El Niño acts differently in different seasons, so an annual average can hide the effect.
- **Correlating many regions and keeping the best.** With enough maps, some correlations look significant by chance. A mechanism and independent data are needed.
- **Assuming that all El Niños are alike.** Events centred near the date line and events near South America heat different places and have different remote effects.
