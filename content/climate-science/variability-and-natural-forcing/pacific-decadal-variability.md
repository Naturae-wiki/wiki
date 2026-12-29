---
id: climate-science/variability-and-natural-forcing/pacific-decadal-variability
title: "Pacific decadal variability"
summary: "The Pacific Decadal Oscillation and Interdecadal Pacific Oscillation, their origins and influence on global temperature."
prerequisites: [climate-science/variability-and-natural-forcing/internal-climate-variability, oceanography/circulation/el-nino-and-la-nina]
tags: [pdo, ipo, decadal-variability, ocean-rossby-waves]
aliases: [variabilità decennale del Pacifico, oscillazione pacifica decennale, oscillazione interdecennale del Pacifico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pacific decadal oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pacific_decadal_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Index definition, regime shifts, mechanisms (atmospheric bridge, re-emergence, noise, Rossby waves at 2.5 cm/s), impacts, predictability."
  - title: "Interdecadal Pacific oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Interdecadal_Pacific_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Extent over both hemispheres, relation to the PDO and to ENSO, possible origin as residual of ENSO activity."
  - title: "Instrumental temperature record"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Instrumental_temperature_record"
    license: "CC-BY-SA-4.0"
    note: "Trend of 0.18 to 0.20 C per decade in 1980-2020, little change in 1940-1975, slower warming in 1998-2012, ENSO effect of 0.1 to 0.2 C."
---
El Niño comes and goes within a year or two. The Pacific also has slower moods. For periods of a decade or more the central North Pacific tends to be cooler than normal and the waters off North America warmer, and then the pattern reverses. Fisheries, rainfall and even the pace of global warming respond to these changes. The pattern was named in 1997 by Steven Hare, who was studying the production of salmon.

There is probably no slow clock hidden in the ocean. Most of this variability can be explained as the sum of several processes that have no common period: El Niño passed on to the north, random weather stored by the ocean, and slow adjustment of the currents.

## Two indices, one family

The **Pacific Decadal Oscillation** (PDO) index is built in three steps. Take monthly sea-surface temperature anomalies in the Pacific north of 20° N. Subtract the global mean anomaly, so that global warming does not dominate. Then find the leading empirical orthogonal function, the pattern that explains the most variance, as described in [internal climate variability](internal-climate-variability.md). The index is the standardised time series of that pattern, so its unit is one standard deviation.

In the **positive** or warm phase the eastern rim of the basin is warm and the western and central North Pacific is cool. In the negative phase the signs are reversed.

The **Interdecadal Pacific Oscillation** (IPO) covers the whole basin, from about 50° S to 50° N, and is defined with fluctuations faster than a decade filtered out. Its pattern resembles a wide El Niño. The two indices follow each other closely on decadal scales, and many authors treat them as views of the same phenomenon.

During the twentieth century the PDO changed sign around 1925 (to warm), 1946 (to cool) and 1977 (to warm). A return towards cool conditions followed 1998, and a warm shift came in 2014. Such changes are often called *regime shifts*, although a random series with memory also shows abrupt changes. Only a few phases fit in the instrumental record. Tree-ring reconstructions go back further and do not show a steady cycle over the whole of the last millennium.

## Origin 1: El Niño and weather, remembered by the ocean

During El Niño the atmosphere carries a signal north, as explained in [ENSO teleconnections](enso-teleconnections.md). The winter low near the Aleutians deepens, stronger cold winds cool the central North Pacific, and southerly winds warm the American coast. This is the positive PDO pattern. Weather that has nothing to do with El Niño also changes the Aleutian low and adds random forcing.

The ocean smooths both. Let $P$ be the index, $N(t)$ an ENSO index, $\xi(t)$ weather noise, $\alpha$ a coupling constant and $\tau$ the memory of the upper ocean. The simplest linear model is

$$
\frac{\dd P}{\dd t} = -\frac{P}{\tau} + \alpha N(t) + \xi(t) .
$$

For an ENSO signal $N = N_0e^{i\omega t}$, the solution without noise is $P = \alpha N_0e^{i\omega t}/(i\omega+1/\tau)$. Its amplitude is

$$
|P| = \frac{\alpha\tau N_0}{\sqrt{1+(\omega\tau)^2}} .
$$

Take $\tau = 2$ years as an example. For a period of 4 years, $\omega\tau = \pi$ and the amplitude is $0.30$ of its slow limit $\alpha\tau N_0$. For a period of 30 years, $\omega\tau = 0.42$ and it is $0.92$. The ocean passes slow variations about three times more effectively than fast ones. In the limits $\omega\to0$ and $\omega\to\infty$ the factor tends to 1 and to 0, as a memory should. The PDO is thus partly a "reddened" El Niño, and no separate oscillator is needed.

The memory itself is helped by **re-emergence**. In winter the North Pacific mixed layer is typically 100–200 m deep. In summer a thin warm layer forms on top and seals the winter anomaly below, out of contact with the air. The next autumn, mixing deepens again and the anomaly returns to the surface.

## Origin 2: slow waves in the ocean

Wind changes over the open Pacific also displace the thermocline, the boundary between warm upper water and cold deep water. The displacement travels west as long oceanic Rossby waves. Let $h$ be the anomaly of the upper-layer thickness, $x$ the distance eastward and $c$ the westward wave speed. For long waves, with friction neglected,

$$
\frac{\partial h}{\partial t} - c\,\frac{\partial h}{\partial x} = F(x,t),
$$

where $F$ is the pumping by the curl of the wind stress, in m/s. Near the latitude of the Kuroshio Extension, east of Japan, $c\approx2.5\ \mathrm{cm/s}$. The crossing times are therefore

$$
\frac{4.0\times10^6\ \mathrm m}{0.025\ \mathrm{m/s}} = 1.6\times10^8\ \mathrm s \approx 5\ \text{years},
\qquad
\frac{8.0\times10^6\ \mathrm m}{0.025\ \mathrm{m/s}} \approx 10\ \text{years}
$$

for anomalies starting in the central and in the eastern Pacific. This is a natural source of delays of a decade.

A delay alone does not make a cycle. Follow a wave: along the path $x = x_0 - ct$ the left side is the total derivative $\dd h/\dd t$, so $h$ accumulates $F$. With no signal entering from the east at $x=L$, the value at the western side $x=0$ is

$$
h(0,t) = \frac1c\int_0^L F\!\left(x,\,t-\frac xc\right)\dd x .
$$

For $F = F_0\,g(x)\,e^{i\omega t}$ the amplitude is

$$
|H| = \frac{F_0}{c}\left|\int_0^L g(x)\,e^{-i\omega x/c}\,\dd x\right| .
$$

If the wind pattern is uniform, $g=1$, then $|H| = (F_0L/c)\,|\sin s/s|$ with $s = \omega L/2c$. The response is largest and flat for slow forcing, so white noise in the wind yields red noise in the ocean, with no decadal peak. If the wind has the shape of one full wave, $g = \sin(2\pi x/L)$, slow forcing cancels between the two halves of the basin. The response is then greatest near the crossing time.

![Computed amplitude of the thermocline response at the western side of a 5000 km wide region with wave speed 2.5 cm/s. Uniform wind forcing favours long periods; forcing with one full wave across the region favours periods near the crossing time.](../../../figures/climate-science/variability-and-natural-forcing/rossby-basin-response.svg)

When these waves arrive in the west they shift the Kuroshio Extension and change the sea temperature there. Studies that reconstruct the index find that, on decadal scales, El Niño, random forcing and changes in the gyre circulation contribute in roughly equal parts. These shares are model-based estimates.

## Influence on regional climate and global temperature

A positive PDO favours warm winters from the Pacific Northwest to Alaska, cooler ones in the south-eastern United States, more winter rain in the south-western United States and Mexico, and less over Australia. These are statistical tendencies. The IPO also changes how strongly El Niño affects rainfall in Australia and elsewhere.

The effect on global temperature works like that of El Niño, over a longer time. In the negative phase the trade winds are stronger, more cold water rises in the eastern tropical Pacific, and more heat is stored below the surface. The atmosphere then warms less than it otherwise would, although the planet continues to gain heat. The positive phase does the reverse.

**Worked example.** Let the forced warming be $0.19$ °C per decade, the middle of the 0.18–0.20 °C range observed for 1980–2020. Suppose that internal variability lowers global temperature steadily from $+0.1$ °C to $-0.1$ °C over 14 years. Limits of this size are typical of strong El Niño and La Niña years. The internal trend is $-0.2/1.4 = -0.14$ °C per decade, and the net trend

$$
0.19 - 0.14 = 0.05\ \text{°C per decade}.
$$

Warming almost pauses, without any change in the forcing. Over 50 years the same swing contributes at most $0.2/5 = 0.04$ °C per decade, a fifth of the forced trend. This is the reason why trends over 10 to 15 years are poor guides to long-term change.

The slower warming of 1998–2012 fits this picture. La Niña-like conditions contributed, together with other factors, and in later datasets the slowdown is smaller than it first appeared. It ended after 2012. The little change between about 1940 and 1975 overlaps with a cool PDO phase too, but cooling by [aerosols](../climate-system-and-forcing/aerosols-and-climate.md) acted in the same period. A coincidence in time cannot separate the two.

## Prediction and common mistakes

Statistical forecasts of the PDO have skill for about four seasons, mostly inherited from El Niño and from the global trend. Predicting the next change of phase years ahead remains an open problem.

- **Treating the PDO as a cause independent of El Niño.** El Niño tends to lead it. Counting both as separate drivers of the same rainfall anomaly counts part of the effect twice.
- **Calling it a cycle with a fixed period.** The record is short and the intervals irregular.
- **Explaining century-long warming by the PDO.** The index has the global mean removed, it changes sign, and it mostly moves heat about. It cannot account for a sustained gain of heat by the whole ocean, which is measured in [ocean heat uptake](../carbon-ocean-and-cryosphere/ocean-heat-uptake.md).
