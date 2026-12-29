---
id: hydrology/surface-water/reservoirs
title: "Reservoirs and their operation"
summary: "Storage-yield analysis, the Rippl diagram, reservoir sedimentation and the effects of dams on rivers."
prerequisites: [hydrology/surface-water/lakes, hydrology/surface-water/flood-routing]
tags: [hydrology, reservoirs, dams, water-resources]
aliases: [serbatoi artificiali, bacini di regolazione, diagramma di Rippl]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Reservoir"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reservoir"
    license: "CC-BY-SA-4.0"
    note: "Uses, dead, live and surcharge storage, compensation water, pre-release, residence time, emissions, triggered seismicity, large dams in 2005."
  - title: "Aswan Dam"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Aswan_Dam"
    license: "CC-BY-SA-4.0"
    note: "Storage zones of Lake Nasser, sediment load of 134 Mt a year, filling time of dead storage, bed lowering, coast erosion, resettlement."
  - title: "Three Gorges Dam"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Three_Gorges_Dam"
    license: "CC-BY-SA-4.0"
    note: "Capacity, seasonal levels of 145 and 175 m, flood storage, flood of August 2009, number of people displaced."
---

Rivers deliver water when it rains or when snow melts, and people want it every day. A reservoir bridges the gap: it keeps the surplus of the wet season for the dry one. The basic question of its design is simple to state. How large must it be to guarantee a given supply from a given river? The answer comes from the running total of inflow minus demand. The same dam may also be asked to stop floods, turn turbines and keep a river alive, and these tasks compete for the same space. Meanwhile the river slowly fills it with mud.

## The parts of a reservoir

A reservoir is an artificial [lake](lakes.md) with a controlled outlet. Its volume is divided by level:

- **dead storage** lies below the lowest outlet and cannot be drained by gravity; it gives sediment room to settle;
- **live** (active) **storage** can be filled and released at will;
- **flood storage** is kept empty to receive high flows;
- **surcharge** is the volume above the spillway crest, occupied only while the spillway is running.

Lake Nasser, behind the Aswan High Dam, has $162\unit{km^3}$: $31$ dead, $90$ live, and $41$ for high floods. In 2005 the international register listed 33,105 dams at least $15\unit{m}$ high.

## How much storage for how much yield?

Let $I_t$ be the inflow volume in month $t$ and $d$ the constant volume to be supplied each month, the **yield**. Assume at first that evaporation and seepage are negligible and that the future will resemble the record. Let $k_t$ be the *deficit*, the volume missing from a full reservoir at the end of month $t$. In each month it grows by $d - I_t$, but it cannot fall below zero, because a full reservoir spills:

$$
k_t = \max\,(0,\ k_{t-1} + d - I_t) .
$$

Starting full, the reservoir never runs dry if its live capacity is at least the largest deficit reached:

$$
K = \max_t k_t .
$$

This is the *sequent peak* method. The time from the last full state to the worst deficit is the **critical period**. No choice of storage can raise $d$ above the mean inflow in the long run, since water cannot be created.

The older graphical version is the **Rippl diagram** or mass curve. Plot the cumulative inflow $M(t) = \sum_{s\le t} I_s$. Its slope is the inflow rate. From a point where the reservoir is full, draw a line of slope $d$. Where the line lies above the curve, demand has exceeded supply, and the vertical distance between them is the deficit $k_t$. The largest distance is $K$. The next crossing marks the refilling.

**Example.** A snow-fed river brings, from April to March, these monthly volumes in millions of cubic metres:

| Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Jan | Feb | Mar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 90 | 80 | 40 | 20 | 10 | 10 | 20 | 30 | 30 | 30 | 60 |

The mean is $40$ a month. For a yield $d = 35$ ($13.3\unit{m^3/s}$) the reservoir is full at the end of July. The deficits then grow by $15, 25, 25, 15, 5, 5, 5$ and reach $K = 95$ million $\mathrm{m^3}$ at the end of February. Refilling is complete during the following June.

![Rippl diagram for the example, two identical years. The dashed line of constant demand starts from the curve when the reservoir is full, at the end of July. The vertical bar, 95 million cubic metres, is the storage needed](../../../figures/hydrology/surface-water/reservoir-rippl-mass-curve.svg)

Repeating the calculation gives the **storage-yield curve**: $K = 60$ for $d = 30$, $95$ for $35$, and $130$ for $40$. Each extra unit of monthly yield costs as many units of storage as there are months in the critical period, here seven. As $d$ approaches the mean flow of a river that varies from year to year, the critical period stretches over several years and the storage required rises steeply. That does not appear here, because the two years are identical.

## Reliability

The method guarantees the yield only against the droughts in the record. A worse one will come at some time, as the reasoning of [flood frequency analysis](flood-frequency-analysis.md) suggests for the other end of the distribution. Designers therefore generate many synthetic flow sequences with the statistics of the river, simulate the reservoir with each, and state the yield with a **reliability**, for example a supply met in $98\,\%$ of years. Dependence between years matters, since several dry years in a row are what empties a large reservoir ([droughts](droughts.md)).

A simulation can also include what was neglected above:

$$
S_{t+1} = S_t + I_t - R_t - e_t\,A(S_t) - W_t, \qquad 0 \le S_t \le K ,
$$

with $S$ the stored volume, $R$ the release, $e$ the net evaporation depth, $A$ the surface area and $W$ the spill.

## Operating rules

Water supply wants a full reservoir and flood control wants an empty one. Operators follow **rule curves**, target levels that depend on the season. The Three Gorges reservoir on the Yangtze ($39.3\unit{km^3}$) is drawn down from $175$ to $145\unit{m}$ above sea level before the flood season, which frees $22\unit{km^3}$. In August 2009 it held back $4.27\unit{km^3}$ of one flood while its level rose from $145.13$ to $152.88\unit{m}$. The implied mean surface area is $4.27\unit{km^3}/7.75\unit{m} = 550\unit{km^2}$, reasonable beside the $1045\unit{km^2}$ quoted for the full lake.

How a given inflow hydrograph is reduced is a problem of [flood routing](flood-routing.md). With a reliable forecast, operators can also release water before the storm.

In dry times it may be better to cut deliveries slightly and early than to supply everything until the reservoir is empty. This is called *hedging*. It is justified when one large shortage does more harm than several small ones.

## Sedimentation

Where a river enters still water, its velocity falls and its load settles, coarse grains first in a delta at the upstream end and fine ones nearer the dam. The **trap efficiency** $\eta$ is the fraction of the incoming [sediment load](../water-quality/sediment-load-of-rivers.md) that stays. It increases with the residence time and is close to one in large reservoirs. If $L$ is the load in mass per year and $\rho_b$ the bulk density of the deposit, the yearly loss of volume is

$$
\frac{\dd V_s}{\dd t} = \frac{\eta L}{\rho_b} .
$$

**Example.** The Nile brings about $134$ million tonnes a year to Lake Nasser. Take $\eta = 1$ and assume $\rho_b = 1.2\unit{t/m^3}$, plausible for deposits of silt and clay. The loss is $0.11\unit{km^3}$ a year, and the $31\unit{km^3}$ of dead storage would last $31/0.112 \approx 280$ years. A published estimate is $300$ to $500$ years, for sediment spread evenly over the lake. Our figure assumes instead that all of it goes into the dead zone. In fact it accumulates much faster in the upper reaches, where it already takes up live storage. A small reservoir on a muddy river may last only decades.

Possible remedies are flushing at low level, routing muddy floods through or around the lake, dredging, and reducing erosion upstream.

## What a dam does to the river

- **Flow.** Floods are lower and dry-season flows often higher. Many operators must release a minimum *compensation flow*.
- **Sediment.** The clear water released can still erode, and is no longer supplied from above. Below Aswan, experts had predicted that the bed would sink by $2$ to $10\unit{m}$; the measured drop was $0.3$ to $0.7\unit{m}$. The loss of sediment has also increased erosion along the coast of the Nile delta.
- **Temperature and oxygen.** Deep outlets release water from the hypolimnion, cold in summer and sometimes poor in oxygen.
- **Barriers.** Migrating fish are cut off from their spawning grounds.
- **Gases.** Flooded vegetation decays and releases carbon dioxide and methane. Emissions differ widely between sites, with the highest rates in the tropics.
- **People.** Aswan displaced more than $100\,000$ people, and Three Gorges between $1.13$ and $1.4$ million.

Filling a deep reservoir has also been linked to earthquakes, in the few places where faults were already close to failure.

## Common mistakes

- **Equating capacity with yield.** Yield depends on the inflow and its variability as well.
- **Using mean monthly flows in a Rippl diagram.** Averaging removes the dry years that determine the storage.
- **Ignoring evaporation** in a hot climate, where it can be a sizeable part of the budget.
