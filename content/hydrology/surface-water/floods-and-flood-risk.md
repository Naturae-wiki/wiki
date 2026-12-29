---
id: hydrology/surface-water/floods-and-flood-risk
title: "Floods and flood risk"
summary: "River, flash, coastal and urban floods, floodplain mapping, flood defences and the components of flood risk."
prerequisites: [hydrology/surface-water/flood-frequency-analysis]
tags: [hydrology, floods, risk, natural-hazards]
aliases: [alluvioni, rischio idraulico, rischio di alluvione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Flood"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Flood"
    license: "CC-BY-SA-4.0"
    note: "Types and causes, controls on magnitude, 25 mm/h rule for ponding, defences, reach models, benefits, Banqiao 1975, climate change."
  - title: "Storm surge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Storm_surge"
    license: "CC-BY-SA-4.0"
    note: "Pressure effect of about 10 mm per hPa, wind setup, role of shelf width and depth."
---

A flood is water standing where the land is usually dry. A river that leaves its channel on an empty plain does little harm, and often some good. The same water in a town is a disaster. This is why hydrologists separate two questions: how often does the water reach a given place, and what does it find there? The first is about the flood. The second is about people and buildings. Flood *risk* needs both, and it can grow even if the river does not change.

## Kinds of flood

**River (fluvial) floods** occur when the discharge exceeds what the channel can carry. In large basins they follow days or weeks of rain, or snowmelt, and rise slowly. The most important upstream control on their size is the area of the basin. For basins smaller than about $80\unit{km^2}$ rainfall intensity comes second, and for larger ones the slope of the main channel does.

**Flash floods** rise quickly, with little or no warning, usually after intense rain on a small basin or on ground that is already wet. The relevant time is the *time of concentration*, which water needs to arrive from the most distant point of the basin: minutes for a car park, days for a large river. Rain lasting about that long produces the most dangerous peak.

**Urban (pluvial) floods** come from rain that the drains cannot remove, and may be far from any river. Paved surfaces absorb almost nothing. When rain of intensity $i$ falls on an area $A$ for longer than the time of concentration, the outflow settles to a steady value that carries away the fraction $C$ that does not infiltrate:

$$
Q = C\,i\,A .
$$

This is the *rational method*. A rule of thumb used by forecasters in the United States is that about $25\unit{mm}$ in an hour starts significant ponding. On $2\unit{km^2}$ this intensity gives $12.5\unit{m^3/s}$ if $C = 0.9$ (paved), and $2.8\unit{m^3/s}$ if $C = 0.2$, a plausible value for open ground.

**Coastal floods** come from [storm surges](../../oceanography/waves-and-tides/storm-surges.md) on top of high tides, with waves, and occasionally from [tsunamis](../../oceanography/waves-and-tides/tsunamis.md). Low air pressure lets the sea rise: in equilibrium $\rho g\,\Delta\eta = -\Delta p$, so $\Delta\eta = 100\unit{Pa}/(1025\times9.81\unit{N/m^3}) = 1.0\unit{cm}$ for every hectopascal lost. The wind usually does more. A steady onshore stress $\tau$ on water of depth $h$ is balanced by a slope of the surface, $\rho gh\,\dd\eta/\dd x = \tau$. The rise is therefore largest over wide, shallow shelves.

Other causes include ice jams, high groundwater and the failure of dams and levees. The Banqiao Dam failure in China in 1975 is listed with some $230\,000$ deaths, more than half of them from the diseases that followed; estimates of such totals are very uncertain.

## From a discharge to a map

A flood map answers the question: which land is under water, and how deep, in the flood of return period $T$? It is made in three steps. [Flood frequency analysis](flood-frequency-analysis.md) gives the discharge $Q_T$. A hydraulic model converts discharge into water level along the river. The level is then compared with a digital model of the terrain. One-dimensional models follow the level along the channel; two-dimensional ones also compute the flow over the floodplain.

The heart of the second step can be shown with Manning's formula for steady, uniform flow. For a wide section the mean velocity is $h^{2/3}S^{1/2}/n$, where $h$ is the depth in metres, $S$ the slope and $n$ a roughness coefficient. Multiplying by width $b$ and depth, and treating channel and floodplain as parallel streams,

$$
Q = \sqrt S\left[\frac{b_c\,h^{5/3}}{n_c} + \frac{b_p\,(h - h_b)^{5/3}}{n_p}\right], \qquad h > h_b ,
$$

with $h_b$ the depth at which the banks overflow.

**Example.** Take $S = 5\times10^{-4}$, a channel $60\unit{m}$ wide and $4\unit{m}$ deep with $n_c = 0.035$, and a floodplain $400\unit{m}$ wide with $n_p = 0.08$, because grass and hedges slow the water. The full channel carries $386\unit{m^3/s}$. In a flood of $620\unit{m^3/s}$ the equation gives $h = 4.86\unit{m}$: the plain lies under $0.86\unit{m}$ of water. If levees on both banks now confine the flow to the channel, the same discharge needs $h = 5.31\unit{m}$. The town behind the levees is dry, but the river is $0.46\unit{m}$ higher, and the volume that the plain used to store is passed on downstream. The numbers are illustrative; the direction of the effect is general, all else being equal.

Maps carry the errors of $Q_T$, of the roughness and of the terrain. The sharp line on the map is really a band.

## Risk and its components

Three ingredients are usually distinguished:

- **hazard**: the probability of flooding, with its depth, speed and duration;
- **exposure**: the people and property in the area reached;
- **vulnerability**: the fraction lost when water of a given depth arrives, which depends on construction, warning and preparation.

If $D(p)$ is the loss caused by the flood with annual exceedance probability $p$, floods with probability between $p$ and $p + \dd p$ occur on average in a fraction $\dd p$ of the years. The **expected annual damage** is

$$
\text{EAD} = \int_0^1 D(p)\,\dd p .
$$

**Example.** An invented town has these losses, with no damage below the 10-year flood:

| return period (years) | $p$ | loss (million euro) |
|---|---|---|
| 10 | 0.1 | 0 |
| 25 | 0.04 | 20 |
| 50 | 0.02 | 45 |
| 100 | 0.01 | 80 |
| 500 | 0.002 | 150 |
| 1000 | 0.001 | 170 |

The trapezium rule gives $0.60 + 0.65 + 0.63 + 0.92 + 0.16 = 2.96$ million euro a year. Assuming that the loss stays at $170$ for rarer floods adds $0.17$, for a total of $3.1$. As a check, the average must lie between zero and the 10-year probability times the largest loss, $17$ million. The 100-year flood alone is not "the" risk: about 40% of the total comes from rarer events.

![Loss against annual probability of exceedance for the invented town of the example. The area under the curve is the expected annual damage. A levee built for the 100-year flood removes the part to the right of 0.01 and leaves the part to the left](../../../figures/hydrology/surface-water/flood-loss-probability-curve.svg)

## Defences and what they leave behind

*Structural* measures act on the hazard. Levees and walls keep water out, storage [reservoirs](reservoirs.md) and detention basins cut the peak, and sea walls and barriers protect coasts. In cities, permeable paving and small storage reduce $C$ and slow the runoff. *Non-structural* measures act on exposure and vulnerability: land-use rules, raised buildings, forecasts and warnings, evacuation plans, insurance.

In the example, a levee that holds up to the 100-year flood removes the damage for $p > 0.01$ and leaves $0.92 + 0.16 + 0.17 = 1.25$ million euro a year of **residual risk**. If the feeling of safety then attracts building until the exposed value is $2.5$ times larger, the expected damage is back at $3.1$ million, now concentrated in rare catastrophes. This is known as the *levee effect*. How strongly it acts in practice varies from place to place.

Floods also have benefits. They recharge groundwater, fertilise floodplains and maintain their ecosystems, so removing every flood has costs of its own.

## Changing risk

Losses change for several reasons at once: more buildings, better warnings, altered channels, a changing climate. Heavy rainfall is expected to intensify as the climate warms, and sea-level rise lifts the base on which surges act (see [extreme events in a warming climate](../../climate-science/observed-and-projected-change/extreme-events-in-a-warming-climate.md)). The effect on river floods is less uniform. Drier soils and smaller snowpacks reduce floods in some regions, while heavier rain increases them in others.

## Common mistakes

- **Using "risk" for probability alone.** An uninhabited floodplain has high hazard and little risk.
- **Treating the edge of the mapped zone as the edge of danger.** The 100-year line is a convention, and larger floods cross it.
- **Reading a growing loss as a growing flood.** Exposure must be accounted for first.
