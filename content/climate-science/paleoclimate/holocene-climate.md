---
id: climate-science/paleoclimate/holocene-climate
title: "Holocene climate"
summary: "Climate of the last 11,700 years: the early Holocene optimum, the green Sahara and the last two millennia."
prerequisites: [climate-science/paleoclimate/last-glacial-maximum-and-deglaciation]
tags: [paleoclimate, monsoon, orbital-forcing]
aliases: ["clima dell'Olocene", "optimum climatico olocenico", "Sahara verde"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Holocene climatic optimum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Holocene_climatic_optimum"
    license: "CC-BY-SA-4.0"
    note: "Dates, +0.7 °C 6500 years ago relative to the 19th century, regional anomalies, later cooling of 0.1 to 0.3 °C per millennium, tilt of 24 degrees and +40 W/m2 in summer."
  - title: "African humid period"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/African_humid_period"
    license: "CC-BY-SA-4.0"
    note: "Start and end, insolation about 8% higher, rainfall of 300 to 400 mm per year in the Sahara against 50 to 100 now, vegetation feedback, dispute on how abrupt the end was."
  - title: "Little Ice Age"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Little_Ice_Age"
    license: "CC-BY-SA-4.0"
    note: "IPCC statements: 1450-1850 at -0.03 (-0.30 to 0.06) °C relative to 1850-1900, no globally synchronous cold, Arctic orbital cooling of 0.02 °C per century."
---

The Holocene is the warm interval in which we live. It began 11,700 years ago, at the end of the cold spell called the Younger Dryas, and it contains almost the whole history of farming and cities. Compared with the ice age before it, its global temperature has been remarkably steady. Steady does not mean constant: summers in the north were once warmer than in recent centuries, lakes and grassland covered much of the Sahara, and glaciers advanced and retreated. Most of the slow part of these changes has a cause that can be calculated, the orbit of the Earth.

## The orbital setting

The formula for the daily mean sunlight at the top of the atmosphere is derived in [Milankovitch cycles](milankovitch-cycles.md). At latitude $\varphi$ on the June solstice, when the solar declination equals the tilt $\varepsilon$ of the axis,

$$
Q=\frac{S}{\pi}\left(\frac ar\right)^2\left(H_0\sin\varphi\sin\varepsilon+\cos\varphi\cos\varepsilon\sin H_0\right),
\qquad \cos H_0=-\tan\varphi\tan\varepsilon ,
$$

where $S=1361\unit{W/m^2}$ and $r/a$ is the distance from the Sun in units of the semi-major axis. Two things were different in the early Holocene. Between about 11,000 and 10,000 years ago the Earth passed closest to the Sun in June, and not in early January as now. The tilt was also larger, about $24^\circ$ around 9000 years ago against $23.44^\circ$ today.

**The effect of distance.** With eccentricity $e$, the distance is $a(1-e)$ at perihelion and $a(1+e)$ at aphelion. If June moves from aphelion to perihelion, its sunlight is multiplied by

$$
\left(\frac{1+e}{1-e}\right)^2=\left(\frac{1.0167}{0.9833}\right)^2\approx1.069,
$$

using the present $e=0.0167$ for both dates, which is an approximation. December loses in the inverse proportion, about 6%.

**With the tilt included**, the formula gives at $65^\circ$ N an increase from about $478$ to $520\unit{W/m^2}$, that is $+43\unit{W/m^2}$ or 9%. At $20^\circ$ N it rises from $455$ to $488\unit{W/m^2}$, or 7% (panel a). The source quotes about $+40\unit{W/m^2}$ for the northern summer and about 8%, in good agreement.

The annual mean over the globe was practically the same as now. The orbit changed the seasons and their distribution over latitude, not the total energy received. One should therefore expect strong regional and seasonal effects and a weak global one.

## The early to middle Holocene warmth

The **Holocene climatic optimum**, also called the Holocene thermal maximum, is placed roughly between 9500 and 5500 years ago. A reconstruction published in 2020 finds the warmest two centuries about 6500 years ago, with a global mean about 0.7 °C above that of the 19th century and 0.3 °C below that of 2011–2019. In its 2021 report the IPCC stated with medium confidence that the last decade was warmer than this period.

The regional pattern matters more than the mean. At 16 sites of the western Arctic with quantitative estimates, temperatures were $1.6\pm0.8$ °C higher than now. Around Svalbard they were higher by about 6 °C. At many tropical sites the change is small or absent.

The warmth came thousands of years after the peak of summer sunlight. The remaining ice sheet over eastern Canada kept its surroundings cold: north-western North America was warmest 11,000 to 9000 years ago, the north-east some 4000 years later. Afterwards the northern summer sunlight declined, and temperature fell by about 0.1 to 0.3 °C per millennium until about two centuries ago. The global figure is consistent with the lower value: $0.7\,^\circ\mathrm{C}$ in $6.3$ millennia is $0.11\,^\circ\mathrm{C}$ per millennium.

How warm the global annual mean really was remains debated. Many [proxies](paleoclimate-proxies.md) respond mainly to the warm season, and in the north it was the summer that the orbit made warmer. Reading such a record as an annual mean exaggerates the warmth.

## The green Sahara

From about 14,500 to 5500 years ago, with an interruption in the Younger Dryas, North Africa was far wetter than today. This is the **African humid period**. Pollen, former shorelines, lake sediments and rock paintings of savanna animals record it. Rainfall in the Sahara reached some 300 to 400 mm per year, where the central desert now receives at most 50 to 100 mm.

The primary cause is the stronger summer sunlight. Land heats faster than the ocean, a low-pressure area forms over North Africa, and moist air flows in from the Atlantic: this is the monsoon. More heating produces a stronger monsoon that reaches farther north. Climate models driven by the orbit alone generally give too little rain, so feedbacks from vegetation, soils, lakes and dust are needed as well.

A minimal model shows what vegetation can do. Let $P_b$ be the rainfall that the monsoon would give over bare desert, and let plants, being darker than sand and giving off water vapour, add up to $b$:

$$
P=P_b+b\,V(P),\qquad V=\frac{P-P_1}{P_2-P_1}\quad\text{for } P_1<P<P_2 ,
$$

where $V$ is the fraction of ground covered, equal to $0$ below $P_1$ and to $1$ above $P_2$. Insert $V$, call $g=b/(P_2-P_1)$ the gain, and solve for $P$:

$$
P=\frac{P_b-gP_1}{1-g}\qquad (g<1).
$$

A change of $P_b$ is thus multiplied by $1/(1-g)$. If $g>1$, partial cover is unstable. The desert exists as a steady state as long as $P_b<P_1$, and the green state as long as $P_b+b>P_2$; between $P_2-b$ and $P_1$ both are possible, and the transition is a jump.

**Example** (illustrative numbers). Let $P_1=100$ and $P_2=300$ mm per year. With $b=150$, $g=0.75$ and the amplification is 4: when $P_b$ slides from $150$ to $100$, the rainfall falls from $300$ to $100$ mm. With $b=240$, $g=1.2$, both states exist for $60<P_b<100$ mm, and a slow decline of sunlight ends in a collapse from $300$ to $60$ mm (panel b).

![(a) Computed daily mean insolation at the June solstice against latitude, for today's orbit and for perihelion in June with a tilt of 24 degrees. (b) Steady rainfall in the vegetation model against background rainfall, for $b=150$ (single state) and $b=240$ mm per year (two stable states, unstable one dashed)](../../../figures/climate-science/paleoclimate/holocene-insolation-and-green-sahara.svg)

Did the real Sahara jump? Dust in an ocean core off Mauritania indicates an end within a few centuries, around 5500 years ago. Many other places show a gradual drying, at different dates. The question is open.

## The last two millennia

For this period there are annually resolved archives such as [tree rings, corals and speleothems](tree-rings-corals-and-speleothems.md), and written records. The best known fluctuation is the **Little Ice Age**, conventionally from the 16th to the 19th century or, for some authors, from about 1300 to 1850, when many glaciers advanced and winters in Europe were often severe.

Its global size was small. According to the sixth IPCC report, the mean of 1450–1850 differed from that of 1850–1900 by $-0.03$ °C, with a range from $-0.30$ to $+0.06$ °C. Cold phases occurred at different times in different regions, and the same holds for the earlier medieval warmth. Orbital cooling continued in the background, at about 0.02 °C per century in the Arctic. Superimposed on it are the effects of [volcanic eruptions](../variability-and-natural-forcing/volcanic-eruptions-and-climate.md), of small [changes of the Sun](../variability-and-natural-forcing/solar-variability-and-climate.md) and of [internal variability](../variability-and-natural-forcing/internal-climate-variability.md); their relative weight is still studied.

The warming since then stands out. Adding the two differences given above, 2011–2019 was about $0.7+0.3=1.0$ °C warmer than the 19th century. This was reached in little more than a century, against a natural trend of about $-0.01$ to $-0.03$ °C per century.

## Common mistakes

- **"It was warmer 6000 years ago, so the present warming has the same cause."** The earlier warmth came from stronger summer sunlight in the north. The orbit now favours slow cooling.
- **Comparing one site with the globe.** An anomaly of several degrees in Svalbard corresponds to a fraction of a degree in the global mean.
- **Ignoring time resolution.** Records that average over centuries cannot show the peak of a single decade, so a decade and a two-century mean are not strictly comparable.
- **Calling the Holocene free of rapid events.** A cooling about 8200 years ago is recorded around the North Atlantic, with dry conditions in Africa, though it was a brief interruption compared with the [abrupt changes](abrupt-climate-change.md) of the ice age.
