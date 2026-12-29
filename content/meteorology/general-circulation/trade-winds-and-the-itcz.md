---
id: meteorology/general-circulation/trade-winds-and-the-itcz
title: "Trade winds and the intertropical convergence zone"
summary: "The easterly trades, the ITCZ and its seasonal migration, and the Walker circulation over the Pacific."
prerequisites: [meteorology/general-circulation/three-cell-circulation]
tags: [trade-winds, itcz, walker-circulation, tropical-meteorology, el-nino]
aliases: ["alisei", "zona di convergenza intertropicale", "circolazione di Walker"]
references:
  - title: "Trade winds"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Trade_winds
    license: CC-BY-SA-4.0
    note: "Checked: directions in the two hemispheres, stronger in winter, trade wind inversion and cumulus below about 4 km, exception of the northern Indian Ocean, Urdaneta's voyage of 1565."
  - title: "Intertropical Convergence Zone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Intertropical_Convergence_Zone
    license: CC-BY-SA-4.0
    note: "Checked: larger migration over land, south-east trades turning south-westerly north of the equator, double ITCZ, rain belt decoupled over continents, doldrums, Sahel drought, projections."
  - title: "Walker circulation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Walker_circulation
    license: CC-BY-SA-4.0
    note: "Checked: pressure contrast, Bjerknes 1969 and his feedback, sea level 60 cm higher in the west, weakening in El Nino, disagreement on long-term trends."
  - title: "Hadley cell"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hadley_cell
    license: CC-BY-SA-4.0
    note: "Checked: mean ascent slightly north of the equator, southward energy transport of about 0.1 PW at the equator, ascent in about 1 percent of the tropical area, 13 S to 31 N in boreal summer."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sailing ship leaving the Canary Islands for the Caribbean has the wind behind it for weeks: steady, from the north-east, seldom a storm. If it turns south instead, the wind dies. The sea is glassy, the air is heavy, and black clouds pour rain on a ship that cannot move. The first region is that of the **trade winds**. The second, where the trades of the two hemispheres meet and the air rises, is the **intertropical convergence zone** (ITCZ), called the *doldrums* by sailors. Together they form the lower half of the [Hadley circulation](three-cell-circulation.md).

## The trade winds

Trade winds are the easterly surface winds between the subtropical highs, near $30^\circ$, and the low pressure near the equator. They blow from the north-east in the northern hemisphere and from the south-east in the southern, and are stronger in winter. Extensive trades are found over all tropical oceans except the northern Indian Ocean, where the [monsoon](monsoons.md) replaces them for part of the year.

Three forces set their direction: the pressure force towards the equatorial low, the Coriolis force, and friction with the sea. Take $x$ eastward and $y$ northward, and model friction as a drag $-k\vec v$, as in [surface winds and friction](../winds/surface-winds-and-friction.md). For a steady wind $(u, v)$ and a pressure force per unit mass $G$ directed along $y$,

$$
0 = fv - ku, \qquad 0 = G - fu - kv .
$$

The first equation gives $u = fv/k$ at once, and then the second gives $v = Gk/(k^2 + f^2)$. The wind goes towards low pressure, but it is turned from the pressure force by an angle whose tangent is $|f|/k$. In the northern trades $f > 0$ and $v < 0$, so $u < 0$: the wind is easterly. In the southern trades both signs change, and $u$ is negative again. With $k = 2\times10^{-5}\unit{s^{-1}}$ the angle is $52^\circ$ at $10^\circ$ of latitude, $32^\circ$ at $5^\circ$ and zero on the equator.

The trades are also shallow. Air sinking in the subtropics is warm and dry, and it lies like a lid on the cooler, moist air that touches the sea. This **trade wind inversion**, a layer where temperature rises with height, stops small cumulus clouds from growing beyond about $4\unit{km}$. Below it the air picks up water vapour for days. The trades are thus dry-weather winds that collect the water for the rain that falls elsewhere.

![Left: wind directions from the balance of pressure force, Coriolis force and drag in the text, with the lowest pressure placed at 8 degrees north. South-easterly trades become south-westerly after crossing the equator. Right: sketch of an east-west section along the equatorial Pacific, not to scale. In normal years warm water and rain are in the west and the thermocline (dashed) is tilted; in El Niño years the trades weaken, the tilt decreases and the rain moves east](../../../figures/meteorology/general-circulation/trade-wind-turning-and-walker-cell.svg)

## The ITCZ and its seasonal journey

On satellite images the ITCZ is a broken band of thunderstorm clouds around the globe. The rising motion occurs in tall storm clouds that fill only about one per cent of the tropical area, while the average surface wind in the zone is weak.

**It follows the warmth, with a delay.** The zone shifts towards the summer hemisphere, roughly along the *thermal equator*, the line of highest surface temperature. Over the oceans, which warm slowly, the shift is small. Over land it is much larger. A place near the equator can meet the rain belt twice a year and have two rainy seasons. A place near its poleward limit has one, with a long dry season.

**It is not centred on the equator.** Averaged over the year, the ITCZ lies slightly to the north. One way to see why uses energy. The upper branch of a Hadley cell carries more energy than the lower branch brings back, so each cell exports energy away from its rising branch. The southern hemisphere receives energy from the northern one through the atmosphere, about $0.1\unit{PW}$ in the mean. If rising air lies north of the equator, the cell that straddles the equator does just this. A warmer northern hemisphere therefore goes with an ITCZ in the north. The Sahel droughts of the 1980s may have been linked to a southward shift, when aerosols cooled the northern hemisphere.

**Crossing the equator turns the wind.** When the zone lies at $8^\circ$ north, the south-east trades cross the equator. The Coriolis parameter changes sign, and the same northward flow is now turned to the right: it becomes a south-west wind, as in the figure. Over West Africa and southern Asia this is the start of the summer monsoon flow.

## Worked example: rain from converging trades

Suppose that on each side the trades blow towards the ITCZ at $v = 1.5\unit{m/s}$ (the north-south component only) in a layer $h = 1.5\unit{km}$ deep, with density $1.15\unit{kg/m^3}$ and $q = 16\unit{g}$ of vapour per kilogram of air. The belt is $W = 600\unit{km}$ wide. These are round, typical numbers, not measurements of one place.

The vapour arriving from one side, per metre of belt, is $\rho qvh = 1.15\times0.016\times1.5\times1500 = 41\unit{kg/(m\,s)}$. If all the vapour from both sides falls as rain,

$$
P = \frac{2\rho qvh}{W} = \frac{2\times41.4}{6\times10^5} = 1.4\times10^{-4}\unit{kg/(m^2\,s)} \approx 12\unit{mm/day},
$$

because $1\unit{kg/m^2}$ of water is a layer $1\unit{mm}$ deep. Condensation releases $1.4\times10^{-4}\times2.5\times10^6 = 345\unit{W/m^2}$, more than the $240\unit{W/m^2}$ of sunlight that the Earth absorbs on average. The belt is heated mainly by water evaporated over a far wider area.

The rising speed follows from the same flow: $w = 2vh/W = 7.5\unit{mm/s}$, or $0.65\unit{km/day}$, on average over the belt. If the ascent takes place in $1\%$ of the area, it is $0.75\unit{m/s}$ there.

## The Walker circulation

Along the equator the Pacific has a second loop, oriented east-west. Surface water is warm near Indonesia and cool near South America. Air rises over the warm west, flows east aloft, sinks over the cool east and returns as easterly trades. In 1969 Jacob Bjerknes named this the **Walker circulation**, after Gilbert Walker, who had discovered the seesaw of pressure between the Indian and Pacific oceans called the *Southern Oscillation*.

The temperature contrast that drives the winds is itself produced by them. Easterlies push warm water west and draw up cold water in the east by [upwelling](../../oceanography/circulation/upwelling.md). This cools the east, raises the pressure there and strengthens the easterlies. The loop is a positive feedback, the **Bjerknes feedback**.

It leaves a mark on the sea surface, which stands about $0.6\unit{m}$ higher in the west. Can the wind support that? On the equator there is no Coriolis force, so the wind stress $\tau$ must balance the pressure force of the slope over the warm layer. With a layer $D = 150\unit{m}$ deep across $L = 15{,}000\unit{km}$,

$$
\tau = \rho_w gD\,\frac{\Delta\eta}{L} = 1025\times9.81\times150\times\frac{0.6}{1.5\times10^7} = 0.06\unit{Pa}.
$$

A wind of $6\unit{m/s}$ exerts $\rho C_dU^2 = 1.2\times0.0013\times36 = 0.056\unit{Pa}$, where $C_d$ is the drag coefficient of the sea. The two agree. Below the warm layer the water is only about $5\unit{kg/m^3}$ denser, so to cancel the slope there the thermocline must tilt the other way, $1025/5 \approx 200$ times more: some $120\unit{m}$ deeper in the west.

When the trades weaken, the feedback runs in reverse. Warm water spreads east, the rain follows it, and the winds weaken further. This is [El Niño](../../oceanography/circulation/el-nino-and-la-nina.md). A stronger than normal Walker circulation belongs to La Niña.

## Common mistakes and limits

- **"The ITCZ is always where the rain is."** Over the oceans, largely yes. Over continents the rain belt and the line of converging winds can be far apart, because mountains, jets and soil moisture matter too.
- **"It is one unbroken line."** The band has gaps, and at times a *double ITCZ* appears, one on each side of the equator.
- **"The Sun overhead means rain overhead."** The zone lags the Sun, and over the oceans it moves far less.
- **The drag law is crude.** The friction coefficient used above varies with height and wind speed, and it is chosen, not derived.

What warming does to these systems is only partly settled. Observations suggest that the Pacific ITCZ has narrowed and intensified since 1979, but models disagree on how its position will shift. Studies of the long-term trend of the Walker circulation also disagree: one, from 2006, found a slowdown since the nineteenth century, and another, from 2011, found no change between 1871 and 2008.

The ITCZ also supplies rotating winds and moist air from which [tropical cyclones](../weather-systems/tropical-cyclones.md) can grow. The wider effects of its Pacific swings are described in [ENSO teleconnections](../../climate-science/variability-and-natural-forcing/enso-teleconnections.md).
