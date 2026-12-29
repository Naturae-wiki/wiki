---
id: climate-science/variability-and-natural-forcing/north-atlantic-oscillation
title: "North Atlantic Oscillation and annular modes"
summary: "The seesaw between Icelandic low and Azores high, the northern and southern annular modes, and their effect on winter weather."
prerequisites: [climate-science/variability-and-natural-forcing/internal-climate-variability, meteorology/general-circulation/jet-streams]
tags: [nao, annular-modes, jet-stream, winter-weather]
aliases: [oscillazione nord-atlantica, oscillazione artica, modi anulari]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "North Atlantic oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/North_Atlantic_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Station and EOF definitions, effects of the two phases, inverse barometer effect, winters 2009-10 and 2015-16 in Europe."
  - title: "Arctic oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Arctic_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Definition of the index as first EOF of 1000 hPa height from 20 to 90 N, ring structure, no particular periodicity, relation to the NAO."
  - title: "Southern Annular Mode"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Southern_Annular_Mode"
    license: "CC-BY-SA-4.0"
    note: "Definition from pressure at 40 S and 65 S, duration of events, effects on Australia, recent positive trend and its attribution."
  - title: "Climate variability and change"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_variability_and_change"
    license: "CC-BY-SA-4.0"
    note: "Annular modes explain 20-30% of variability in their hemispheres on scales of weeks to months; NAO as a regional index of the northern mode."
---
Two pressure systems dominate the average weather map of the North Atlantic: a low near Iceland and a high near the Azores. Westerly winds blow between them, carrying mild and moist ocean air to Europe. Their strengths tend to vary together and in opposite directions. When the low is deeper than usual, the high is often stronger, and the westerlies speed up. When both are weak, the westerlies falter and cold air can reach Europe from the north and east. This seesaw is the **North Atlantic Oscillation** (NAO).

Despite the name, it is not a regular oscillation. It is a recurrent pattern of [internal variability](internal-climate-variability.md) that lives mostly in the atmosphere and is strongest from November to April. Seen on a hemispheric scale it is closely related to a ring-shaped pattern, the northern annular mode, which has a counterpart around Antarctica.

## Measuring the seesaw

The oldest kind of index uses two stations. Take the seasonal mean sea-level pressure at a southern station S (Lisbon, Gibraltar or Ponta Delgada in the Azores) and at a northern one N in Iceland (Stykkishólmur or Reykjavík). Subtract the long-term mean $\overline p$, divide by the standard deviation $\sigma$, and take the difference:

$$
I_\text{NAO} = \frac{p_\text{S}-\overline{p}_\text{S}}{\sigma_\text{S}} - \frac{p_\text{N}-\overline{p}_\text{N}}{\sigma_\text{N}} .
$$

The index is a pure number. The division by $\sigma$ prevents the Icelandic station, where pressure varies more, from dominating. For example, a winter with the southern station one standard deviation above normal and the northern one 1.5 below has $I_\text{NAO} = 1-(-1.5) = 2.5$. Positive values (NAO+) mean a larger pressure contrast than usual.

Its advantage is length. The Gibraltar–Iceland series starts in the 1820s. Its weakness is that the centres of the pattern move, while stations do not. The second kind of index uses the whole pressure field and takes its leading empirical orthogonal function, the pattern that explains the most variance. The two kinds agree closely.

## From pressure to wind

Why does a pressure contrast matter for temperature and rain? Because at these latitudes wind and pressure are locked together. Away from the surface friction layer, the pressure force and the Coriolis force nearly cancel. This is [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md). For the west-to-east component,

$$
u_g = -\frac{1}{\rho f}\,\frac{\partial p}{\partial y},\qquad f = 2\Omega\sin\varphi,
$$

with $\rho$ the air density, $y$ the northward distance, $\Omega = 7.29\times10^{-5}\ \mathrm{rad/s}$ and $\varphi$ the latitude. Integrating between the two centres, with $\rho$ and $f$ held at a middle value, gives the mean westerly wind

$$
\overline{u}_g \approx \frac{p_\text{S}-p_\text{N}}{\rho f L},
$$

where $L$ is the distance between them.

**Worked example.** Let the centres be at 38° N and 65° N, so $L = 3.0\times10^6\ \mathrm m$. At the middle latitude, 51.5° N, $f = 1.14\times10^{-4}\ \mathrm{s^{-1}}$. Take $\rho = 1.25\ \mathrm{kg/m^3}$. Suppose the winter-mean difference is 30 hPa in a strongly positive season and 12 hPa in a strongly negative one (illustrative values). Then

$$
\overline{u}_+ = \frac{3000}{1.25\times1.14\times10^{-4}\times3.0\times10^6} \approx 7.0\ \mathrm{m/s},\qquad
\overline{u}_- \approx 2.8\ \mathrm{m/s}.
$$

The extra 4.2 m/s carries air about 1800 km further in five days. That is a large part of the Atlantic's width, so it decides whether the air over Europe has come from the ocean or not. As a check, equal pressures would give no mean westerly wind. The surface wind is somewhat weaker than this because of friction.

![Schematic pressure profiles between the Azores and Iceland for the two phases, with contrasts of 30 and 12 hPa, and the geostrophic westerly wind computed from them.](../../../figures/climate-science/variability-and-natural-forcing/nao-pressure-and-wind.svg)

## Effects on winter weather

- **NAO+.** Strong westerlies and storms are steered towards northern Europe, where winters are mild and wet. Southern Europe and the Mediterranean are drier. The eastern United States tends to be milder.
- **NAO−.** The westerlies weaken. Northern Europe tends to be cold and dry, while storms track further south and bring rain to southern Europe and North Africa. Cold outbreaks and snowstorms are more frequent in the north-eastern United States.

The winter of 2009–10 is a clear case. The NAO was exceptionally negative, and the United Kingdom had its coldest winter for about 30 years. At the same time north-western Atlantic regions were mild, and Canada had its warmest winter on record up to then. The NAO largely moves heat and cold about, so a cold Europe does not imply a cold hemisphere. In 2015–16, by contrast, a mostly positive NAO went with a mild and wet winter in north-western Europe.

The sea surface responds too. Where air pressure falls, the sea rises. In equilibrium the weight of the extra water balances the missing weight of air, $\rho_w g\,\Delta\eta = -\Delta p$. For $\Delta p = -1\ \mathrm{hPa}$,

$$
\Delta\eta = \frac{100}{1025\times9.81}\ \mathrm m \approx 1.0\ \mathrm{cm}.
$$

This **inverse barometer effect** has to be removed before tide-gauge trends are read as changes of ocean volume.

## Annular modes: the hemispheric view

Take the first empirical orthogonal function of sea-level pressure, or of the height of the 1000 hPa surface, over the whole hemisphere poleward of 20°. In both hemispheres the result is a ring. Pressure over the polar cap varies in opposition to pressure in a belt at middle latitudes, centred near 37–45° N in the north. These are the **northern annular mode** (NAM, also called *Arctic Oscillation*) and the **southern annular mode** (SAM, or *Antarctic Oscillation*). On scales of weeks to months they account for about 20 to 30 percent of the variability in their hemispheres.

In the south, where few continents interrupt the flow, the ring is nearly circular. The SAM is often defined simply as the difference between the zonal-mean pressures at 40° S and 65° S. In the north, land and mountains distort the ring. Whether the NAO is a regional expression of the NAM, or the NAM a statistical extension of the NAO, is still debated.

What keeps such an anomaly going? The [jet stream](../../meteorology/general-circulation/jet-streams.md) interacts with storms. Average the eastward momentum equation around a latitude circle and over the depth of the atmosphere, where the mean northward flow vanishes. Writing $u'$ and $v'$ for the departures from the zonal mean,

$$
\frac{\partial[u]}{\partial t} = -\frac{\partial[u'v']}{\partial y} - \frac{[u]}{\tau},
$$

where square brackets denote the average and friction is represented, as a simplification, by a damping time $\tau$. In a steady state $[u] = -\tau\,\partial[u'v']/\partial y$: the westerlies are strongest where storms bring momentum together. For instance, if the momentum flux changes by $10\ \mathrm{m^2/s^2}$ over 2000 km, the acceleration is $5\times10^{-6}\ \mathrm{m/s^2}$. With an assumed $\tau = 7$ days it sustains a wind change of $3\ \mathrm{m/s}$, comparable with the example above. When the jet shifts, the storms shift with it and tend to feed it in its new position. This positive feedback, supported by observations and models, lengthens the life of the anomalies. Individual SAM events typically last ten days to two weeks.

## Trends, prediction and common mistakes

In the recent decades covered by satellite records, the SAM has tended towards its positive phase, with westerlies stronger and closer to Antarctica. The trend is attributed to stratospheric ozone depletion and to increasing greenhouse gases. A forced change can thus project on a pattern of internal variability. One reconstruction from ice cores and tree rings, published in 2014, found the recent state to be the most positive of the last 1000 years.

Day-to-day NAO changes are lost to chaos after a couple of weeks. The winter mean has some predictability from slower components, such as the state of the stratosphere and [El Niño](enso-teleconnections.md), and seasonal forecasts show useful but limited skill.

- **Treating the index as a forecast.** It describes the pressure pattern and is not an independent cause of it.
- **Applying winter rules to summer.** The pattern and its effects change with the season.
- **Looking for a cycle.** The indices show no particular period.
- **Confusing the NAO with [Atlantic multidecadal variability](atlantic-multidecadal-variability.md).** The first is a pressure pattern that changes within weeks, the second a slow change of sea temperature.
