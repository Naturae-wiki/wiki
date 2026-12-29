---
id: meteorology/weather-systems/extratropical-cyclones
title: "Extratropical cyclones"
summary: "The Norwegian cyclone model, the life cycle of mid-latitude lows and their coupling to upper-level troughs and jets."
prerequisites: [meteorology/weather-systems/fronts, meteorology/general-circulation/jet-streams]
tags: [meteorology, cyclones, cyclogenesis, fronts, jet-stream]
aliases: ["cicloni extratropicali", "depressioni delle medie latitudini", "modello norvegese dei cicloni"]
references:
  - title: "Extratropical cyclone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Extratropical_cyclone
    license: CC-BY-SA-4.0
    note: "Checked: latitudes, favourable jet-streak quadrants, tilt with height, Shapiro-Keyser model and warm seclusion, 1987 storm, October 2022 and Braer record pressures."
  - title: "Norwegian cyclone model"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Norwegian_cyclone_model
    license: CC-BY-SA-4.0
    note: "Checked: Bergen School and Jacob Bjerknes, the stages from wave to occlusion, warm conveyor belt (1969), doubts about the cold conveyor belt."
  - title: "Explosive cyclogenesis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Explosive_cyclogenesis
    license: CC-BY-SA-4.0
    note: "Checked: Sanders and Gyakum's 1980 criterion with its latitude factor, the yearly averages of 45 and 26 cases, and the preferred regions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On a weather map of the middle latitudes the eye is caught by large swirls of cloud, a thousand kilometres or more across, that march eastwards one after another. Each has low pressure at its centre and brings a familiar sequence: high cloud, steady rain, a mild interval, a sharp shower line, then cooler, brighter air. These are **extratropical cyclones**, also called mid-latitude cyclones, depressions or simply lows. Most form between about 30° and 60° of latitude.

They draw their energy from the contrast between cold and warm air, not mainly from a warm sea as [tropical cyclones](tropical-cyclones.md) do. A deepening low is therefore a structure in depth: a wave on a surface [front](fronts.md), joined to a trough in the [jet stream](../general-circulation/jet-streams.md) above. This page describes its life and how the two levels work together. Why such waves grow at all is explained in [baroclinic instability](baroclinic-instability.md).

## The Norwegian model of the life cycle

During and just after the First World War, Jacob Bjerknes and colleagues of the Bergen School used a dense network of surface stations in Norway to describe how lows develop. The description (for the northern hemisphere) has four stages.

1. **Polar front.** Cold and warm air lie side by side along a nearly stationary front, with winds in opposite directions relative to it.
2. **Wave.** An upper-level disturbance approaches. Pressure falls at one point of the front, and air begins to turn counterclockwise around it. West of the low, cold air advances towards the equator behind a **cold front**. East of it, warm air advances towards the pole behind a **warm front**.
3. **Mature cyclone.** The low deepens and the fronts sharpen. Between them, on the equatorward side, lies the **warm sector**. Rain falls in a broad band ahead of the warm front and in a narrower one along the cold front.
4. **Occlusion.** The cold front catches up with the warm front near the centre, and the warm air is lifted off the ground. The low becomes a deep vortex of cold air, cut off from the temperature contrast that fed it, and fills over the next days.

In the southern hemisphere the map is reflected north to south, and the rotation is clockwise.

![Sketch of the four stages of the Norwegian model, seen from above, northern hemisphere, north at the top. Triangles mark cold fronts and half-discs warm fronts, both on the side towards which the front moves; an occluded front carries both on one side, a stationary front on opposite sides. Thin lines are isobars and L marks the lowest pressure](../../../figures/meteorology/weather-systems/norwegian-cyclone-life-cycle.svg)

The model was built from surface observations. Later work added the third dimension. Warm, moist air flows from the warm sector up over the warm front in a stream called the **warm conveyor belt**, which makes much of the cloud and rain. A second description, the **Shapiro-Keyser model** of 1990, fits many oceanic storms better. There the cold front breaks away near the centre and moves at right angles to the warm front, and warm air may end up enclosed in the core, a **warm seclusion**. The two models are types, and real lows range between them.

## Why the pressure falls

Surface pressure is the weight of the air above a unit area (see [atmospheric pressure](../atmosphere/atmospheric-pressure-and-its-measurement.md)). For it to fall, more air must leave the column than enters it. Near the ground, friction makes the wind spiral *into* the low, which by itself would fill it. So there must be stronger outflow aloft.

**A budget.** Suppose that in the upper troposphere, through a layer with a pressure thickness of $300\unit{hPa}$, the horizontal wind has a divergence $\delta = 1\times10^{-5}\unit{s^{-1}}$, a typical value near a strong trough. The mass per unit area of the layer is $\Delta p/g = 3060\unit{kg/m^2}$. The outflow per unit area is

$$
F = \frac{\Delta p}{g}\,\delta = 0.031\unit{kg/(m^2\,s)}.
$$

Acting alone, this would lower the surface pressure by $gF = 0.30\unit{Pa/s}$, or $11\unit{hPa}$ per hour. A real low that loses $1\unit{hPa}$ per hour for a day already counts as explosive. Even then, inflow at low levels replaces roughly nine tenths of the air removed aloft. The deepening is the small difference between two large flows.

The replacement air must rise through the middle troposphere. Where the density is $0.7\unit{kg/m^3}$, the vertical speed is about $F/\rho = 4.4\unit{cm/s}$. That sounds slow, but in 12 hours it lifts air by $1.9\unit{km}$, enough to cool it to saturation and to form widespread layers of cloud.

The convergence near the ground also spins the air up, like a skater pulling in the arms. By the [vorticity equation](../winds/vorticity-and-divergence-in-weather.md), the absolute vorticity $f + \zeta$ of converging air grows as $\dd(f + \zeta)/\dd t = -\delta(f + \zeta)$. With $\delta = -1\times10^{-5}\unit{s^{-1}}$ it is multiplied by $e^{0.86} = 2.4$ in a day. Air that starts with $\zeta = 0$ at 45° ends with $\zeta = 1.4f = 1.4\times10^{-4}\unit{s^{-1}}$, a vigorous cyclone.

## The coupling to troughs and jets

**Where the divergence comes from.** In a trough the air curves cyclonically and moves slower than the geostrophic wind. In a ridge it moves faster (see [gradient wind](../winds/gradient-and-cyclostrophic-wind.md)). If the height contours are evenly spaced, air therefore speeds up between a trough and the next ridge downstream, and it diverges there. A **jet streak**, a local maximum of wind along the jet, adds divergence at its right entrance and left exit (northern hemisphere, looking downstream). A surface front below either region is a favoured place for a new low.

**Why the low tilts.** Cold air lies to the west of the surface low. A cold column is shorter: by the [hypsometric equation](../atmosphere/hypsometric-equation.md), if the layer between $1000$ and $500\unit{hPa}$ is $20\unit{K}$ colder, its thickness is less by $(R_d/g)\ln 2\times20\unit{K} = 410\unit{m}$. The $500\unit{hPa}$ surface is thus lowest over the cold air, and the upper trough stands *west* of the surface low. This keeps the divergence, which lies east of the trough, above the low.

**Feedback.** The circulation of the surface low carries cold air under the trough and warm air under the ridge downstream. The trough deepens, the ridge builds, the divergence increases and the low deepens further. Latent heat released in the rising air helps.

**The end.** At last the upper trough catches up and stands directly over the surface low. The outflow aloft no longer lies above the centre, the inflow due to friction wins, and the low fills.

## Explosive deepening

Sanders and Gyakum in 1980 called a cyclone a "bomb" if its central pressure falls in 24 hours by at least

$$
\Delta p_\text{c} = 24\unit{hPa}\times\frac{\sin\varphi}{\sin 60^\circ},
$$

with $\varphi$ the latitude. The factor $\sin\varphi$ makes the limit correspond to a similar gain in geostrophic wind everywhere. It is $24\unit{hPa}$ at 60°, $19.6$ at 45° and $11.7$ at 25°. On average about 45 such storms occur each year in the northern hemisphere and 26 in the southern. In the north they are most frequent in winter over or just north of the Gulf Stream and the Kuroshio, where cold continental air meets warm water.

The Great Storm of October 1987 over England and France reached $953\unit{hPa}$. The Braer Storm of January 1993 holds the North Atlantic record, about $914\unit{hPa}$. The lowest value on record for the class, about $900\unit{hPa}$, was estimated by analysis for a Southern Ocean storm in October 2022.

## How they are observed

Satellite images show the *comma* of cloud: the head wraps around the low and the tail lies along the cold front. [Surface maps](../observation-and-forecasting/weather-maps-and-analysis.md) give the isobars, and charts at $500$ and $300\unit{hPa}$ give the troughs and jets. Forecasters compare the levels: a low that still tilts westwards with height can go on deepening, a vertically stacked one is usually past its peak.

## Common mistakes and limits

- **"Warm air rises, so pressure falls."** Ascent alone removes no mass from a column. Net divergence does.
- **Taking the fronts as the cause of the low.** Fronts and low grow together from the same temperature contrast, and the trough aloft usually starts the process.
- **Expecting every low to occlude like the textbook.** Many never occlude, and oceanic storms often follow the Shapiro-Keyser path.
- **Mixing up the two kinds of cyclone.** A tropical cyclone has a warm core, no fronts and its strongest wind at low levels. The classic extratropical low is cold-cored and its winds strengthen upwards. Mixed cases exist, and tropical cyclones often turn into extratropical ones.

## Connections

The page builds on [air masses](air-masses.md), [fronts](fronts.md) and [jet streams](../general-circulation/jet-streams.md). [Baroclinic instability](baroclinic-instability.md) explains the size and growth rate of these systems, and [anticyclones and blocking](anticyclones-and-blocking.md) describes what lies between them and what can halt them. By moving warm air polewards and cold air equatorwards, cyclones carry much of the [poleward energy transport](../general-circulation/poleward-energy-transport.md) of middle latitudes.
