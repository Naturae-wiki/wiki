---
id: climate-science/paleoclimate/abrupt-climate-change
title: "Abrupt climate change"
summary: "Dansgaard-Oeschger events, Heinrich events and the Younger Dryas, and the role of the Atlantic overturning circulation."
prerequisites: [climate-science/paleoclimate/ice-cores, oceanography/circulation/atlantic-meridional-overturning-circulation]
tags: [paleoclimate, ocean-circulation, tipping-points]
aliases: ["cambiamenti climatici bruschi", "eventi di Dansgaard-Oeschger", "Dryas recente"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Dansgaard–Oeschger event"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dansgaard%E2%80%93Oeschger_event"
    license: "CC-BY-SA-4.0"
    note: "25 events in the last glacial, warming of 5 to 8 °C in Greenland in 30 to 40 years, polar see-saw, the disputed 1470 year period, proposed causes."
  - title: "Heinrich event"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Heinrich_event"
    license: "CC-BY-SA-4.0"
    note: "Ice-rafted layers and their sources, H4 flux 0.29 Sv for 250 years, 2.3 million cubic km, sea level 2 ± 1 m, binge-purge model, 0.15 Sv model sensitivity."
  - title: "Younger Dryas"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Younger_Dryas"
    license: "CC-BY-SA-4.0"
    note: "Dates 12,900 to 11,700 years ago, regional and global cooling, evidence for a weaker overturning, meltwater routes, status of the impact hypothesis."
---

During the last ice age the climate around the North Atlantic did not drift smoothly from one state to another. It jumped. Greenland warmed by many degrees within a human lifetime, cooled again over centuries, and then jumped once more, about 25 times in all. No external cause of matching speed and size is known: the orbit of the Earth, for example, varies over tens of thousands of years. The size of the jumps must therefore come mostly from inside the climate system, whatever triggered them, and the leading explanation is that the Atlantic Ocean has more than one way of circulating and can switch between them.

A climate change is called **abrupt** when it is much faster than the forcing that drives it, typically because an internal threshold has been crossed. The word describes the speed of the response compared with that of its cause, and not a fixed number of years.

## Three kinds of event

**Dansgaard-Oeschger (D-O) events** are the jumps to warmth recorded by [ice cores](ice-cores.md) from Greenland. A rise of about 5 °C in 30 to 40 years was common, and the last one, which ended the Younger Dryas described below, reached some 8 °C in 40 years. A slower cooling followed each of them. The cold intervals are called *stadials* and the milder ones *interstadials*. In Antarctica the same period shows smaller and more gradual changes, roughly in antiphase.

**Heinrich events** are recorded in [marine sediment cores](marine-sediment-cores.md) of the North Atlantic, as layers rich in rock fragments between 0.18 and 3 mm in size. Currents cannot carry the larger grains to the open ocean, so they must have dropped from melting icebergs. The composition of most layers points to the Hudson Strait and hence to the Laurentide ice sheet over North America. Two of the six classic layers, H3 and H6, carry fewer fragments and may have a mainly European source. Heinrich events fall within some of the cold stadials, not all.

**The Younger Dryas**, from about 12,900 to 11,700 years ago, interrupted the [last deglaciation](last-glacial-maximum-and-deglaciation.md). Annual temperatures fell by up to about 10 °C in Greenland, 2 to 6 °C in Europe and around 3 °C in North America, while the Southern Hemisphere warmed. The global mean cooled by only about 0.6 °C. The end was a warming completed in some 50 years.

This contrast between large regional changes and a small global one is a clue. It is what one expects if heat is moved from one place to another, instead of being gained or lost by the planet as a whole.

## Why the Atlantic can switch

The [Atlantic overturning circulation](../../oceanography/circulation/atlantic-meridional-overturning-circulation.md) carries warm, salty surface water north, where it cools, sinks and returns at depth. Cooling makes the northern water denser and drives the flow; rain, rivers and melting ice make it fresher and lighter, and oppose the flow. A two-box model, proposed by Henry Stommel, shows what follows.

Let a warm tropical box and a cold polar box exchange water at a rate $q$, through a surface current and an equal return flow at depth. Let $\Delta T>0$ and $\Delta S>0$ be the excess temperature and salinity of the tropical box. Assume that

- $q$ is proportional to the density difference, $q=k(\alpha\Delta T-\beta\Delta S)$, where $\alpha$ and $\beta$ are the coefficients of thermal expansion and of haline contraction and $k$ is a constant;
- $\Delta T$ is held fixed by the atmosphere;
- the atmosphere, or melting ice, transfers a freshwater flux $F$ into the polar box, equivalent to removing salt from it at the rate $FS_0$, with $S_0$ a reference salinity.

In a steady state the salt imported by the circulation replaces the salt lost by dilution:

$$
q\,\Delta S=F S_0 \qquad (q>0).
$$

Call $q_0=k\alpha\Delta T$ the flow without freshwater. Inserting $\Delta S=FS_0/q$ into the law for $q$ and multiplying by $q$,

$$
q^2-q_0q+k\beta S_0F=0
\quad\Longrightarrow\quad
q=\frac{q_0}{2}\left(1\pm\sqrt{1-\frac{F}{F_c}}\right),
\qquad
F_c=\frac{q_0^2}{4k\beta S_0}=\frac{q_0}{4}\,\frac{\alpha\Delta T}{\beta S_0}.
$$

The upper sign gives the strong, stable circulation; the lower one is unstable. They merge at $F=F_c$, where the flow is still $q_0/2$, and beyond it no northward-sinking state exists. The reason is the **salt feedback**: a weaker flow brings less salt north, which makes the northern water lighter and weakens the flow further. For $q<0$, with sinking driven by salt in the tropics, the salt balance is $|q|\Delta S=FS_0$ and gives $|q|^2+q_0|q|=k\beta S_0F$, which has a solution for every $F>0$. For $0<F<F_c$ there are therefore two stable circulations, and which one occurs depends on the past (panel a).

![(a) Steady states of the two-box model for $q_0=15$ Sv, with the threshold at 0.40 Sv: stable states solid, unstable dashed. (b) Schematic see-saw: a square-wave northern temperature (blue) and the response of a southern heat reservoir with a time constant of 1000 years (red)](../../../figures/climate-science/paleoclimate/overturning-box-model-and-seesaw.svg)

## The two hemispheres in antiphase

A strong overturning takes heat from the South Atlantic to the North. When it stops, the north cools quickly and the south accumulates the heat. Because the Southern Ocean is a large reservoir, its temperature anomaly $T_S$ approaches its new equilibrium value $\theta$ slowly. The simplest description is

$$
\frac{\dd T_S}{\dd t}=\frac{\theta-T_S}{\tau}
\quad\Longrightarrow\quad
T_S(t)=\theta+\left[T_S(0)-\theta\right]e^{-t/\tau},
$$

where $\theta$ is positive during a northern cold phase and negative during a warm one, and $\tau$ is of the order of a thousand years. A square wave in the north becomes a rounded sawtooth in the south (panel b), much like the smooth changes seen in Antarctica. This is the **bipolar see-saw**. For example, with $\theta=2\,^\circ\mathrm{C}$ and $\tau=1000$ years (illustrative values), a stadial as long as the Younger Dryas, 1200 years and starting from no anomaly, warms the south by $2(1-e^{-1.2})\approx1.4\,^\circ\mathrm{C}$.

## Worked example: was there enough fresh water?

Take $\alpha=1.5\times10^{-4}\unit{K^{-1}}$, $\Delta T=20\unit{K}$, $\beta=8\times10^{-4}$ per unit of salinity in g/kg, $S_0=35$ and $q_0=15$ Sv, all round numbers, with 1 Sv equal to $10^6\unit{m^3/s}$. Then $\alpha\Delta T=0.0030$, $\beta S_0=0.028$ and

$$
F_c=\frac{15}{4}\times\frac{0.0030}{0.028}\approx0.40\ \text{Sv}.
$$

For Heinrich event 4, a model study estimated a flux of $0.29\pm0.05$ Sv for $250\pm150$ years: comparable with the threshold, though below it. Detailed models respond to less, and changes of 0.15 Sv have been enough in some of them. The box model gives the order of magnitude and no more.

The volume is $0.29\times10^6\times250\times3.16\times10^7\approx2.3\times10^{15}\unit{m^3}$, or 2.3 million cubic kilometres, as the source states. Spread over an ocean of $3.6\times10^{14}\unit{m^2}$, it would raise sea level by $6.4\unit{m}$ if all of it came from ice on land. The quoted sea-level rise is only $2\pm1\unit{m}$. The low end of the flux and duration, $0.24$ Sv for 100 years, gives $2.1\unit{m}$. The estimates are thus compatible only within their wide uncertainties, or if snow accumulated elsewhere at the same time.

## What is established and what is not

*Well established:* the speed and size of the Greenland warmings, seen in several cores; the iceberg origin of the Heinrich layers; a strong reduction of the overturning during the Younger Dryas, supported by sediment data and models.

*Debated:*

- **The trigger of D-O events.** Proposals include fresh water, sea ice, changes of ice-sheet height and of carbon dioxide. Some models switch by themselves only when ice volume and carbon dioxide are intermediate.
- **Their rhythm.** A period of 1470 years was reported from one core. With the improved dating of a later core, the intervals are consistent with random timing.
- **Heinrich events.** An ice sheet may grow until its base thaws and it surges, or it may be destabilised by the ocean at its margin.
- **The start of the Younger Dryas.** A flood from glacial Lake Agassiz was first thought to have followed the Saint Lawrence; later work favours the Mackenzie River. In models one flood does not suffice to keep the circulation weak for over a thousand years. A large volcanic eruption is another candidate for the trigger. An impact from space has also been proposed, and most experts reject it.

## Common mistakes and connections

- **Reading Greenland as the world.** Local changes of 10 °C went with global ones below 1 °C.
- **Thinking that Heinrich events are the cold periods.** They are discharges of icebergs that happened within some of them.
- **Carrying the ice-age behaviour over to today.** The large ice sheets of North America and northern Europe, which supplied the fresh water, are gone. Whether the present circulation has a similar threshold is a separate question, treated under [climate tipping points](../observed-and-projected-change/climate-tipping-points.md).

After the Younger Dryas such large jumps ceased, and the comparatively steady [Holocene climate](holocene-climate.md) began. The [glacial-interglacial cycles](glacial-interglacial-cycles.md) provide the slow background on which these events took place.
