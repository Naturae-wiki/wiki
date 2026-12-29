---
id: meteorology/weather-systems/mesoscale-convective-systems
title: "Squall lines and mesoscale convective systems"
summary: "Organised lines and clusters of storms, bow echoes and derechos, and the heavy rain they bring."
prerequisites: [meteorology/weather-systems/thunderstorms]
tags: [meteorology, squall-line, mesoscale, derecho, cold-pool]
aliases: ["linea di groppo", "sistema convettivo a mesoscala", "linea di temporali"]
references:
  - title: "Mesoscale convective system"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mesoscale_convective_system
    license: CC-BY-SA-4.0
    note: "Checked: definition and 100 km scale, favourable shear, precipitable water, share of Great Plains rain, European lifetime and size."
  - title: "Squall line"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Squall_line
    license: CC-BY-SA-4.0
    note: "Checked: position along or ahead of cold fronts, mesohigh, wake low, shelf cloud, bow echo and line echo wave pattern."
  - title: "Mesoscale convective complex"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mesoscale_convective_complex
    license: CC-BY-SA-4.0
    note: "Checked: cloud-top area and temperature criteria, nocturnal life cycle, three-layer structure, Johnstown flood of July 1977."
  - title: "Derecho"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Derecho
    license: CC-BY-SA-4.0
    note: "Checked: origin of the word, 2025 criteria, serial and progressive types, shear values, August 2020 winds and damage."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A single [thunderstorm](thunderstorms.md) cell lives for less than an hour. Its own rain cools the air beneath it and cuts off its supply of warmth. Put many cells side by side, though, and the same cold air can become an engine. The cold outflows merge into one broad pool that pushes forward like a shallow wave of dense fluid. It lifts fresh warm air along its whole front edge, so new cells are born as old ones die. The group can go on for many hours and travel hundreds of kilometres. Such a group is a **mesoscale convective system**.

## Names and sizes

A **mesoscale convective system** (MCS) is a complex of thunderstorms organised on a scale larger than its individual cells but smaller than an [extratropical cyclone](extratropical-cyclones.md). It is of order $100\unit{km}$ or more across in at least one direction, and normally lasts several hours or more. Within this broad family:

- A **squall line** is an MCS whose storms form a line, often along or ahead of a [cold front](fronts.md). It is also called a *quasi-linear convective system*.
- A **bow echo** is a part of a line that bulges forwards, seen as a bow shape on radar. The strongest winds are usually near the front of the bulge.
- A **mesoscale convective complex** (MCC) is a large, nearly round system defined from infrared satellite images. In the original definition its cloud top must cover at least $100\,000\unit{km^2}$ at $-32\unit{^\circ C}$ or colder, and $50\,000\unit{km^2}$ at $-52\unit{^\circ C}$ or colder, for six hours or longer. At its largest its short axis must be at least 0.7 of its long axis. The first area is that of a circle $357\unit{km}$ across.
- A **derecho** is not a shape but a windstorm: a long swath of damaging straight-line winds produced by a fast-moving MCS.

## Anatomy of a squall line

Follow the air through a mature line that moves to the right, as in the figure.

1. Warm, moist air ahead of the line meets the **gust front**, the leading edge of the cold air, and is forced up. A low, smooth *shelf cloud* often marks this lifting.
2. It rises steeply in the **convective line**, a band of tall cells with the heaviest rain, hail and gusts.
3. Much of the air then flows rearwards at high levels, carrying small ice particles. They fall slowly and form the **stratiform region**, a wide area of lighter, steadier rain.
4. Rain and melting ice cool the air below. This cooled air sinks and builds the **cold pool**. Drier air from behind may join it as a descending **rear inflow**.

The barometer shows the same structure. Pressure jumps up as the gust front arrives and stays high beneath the rain: the **mesohigh**. Behind the rain, sinking air that is no longer cooled by evaporation warms, and a **wake low** may appear.

![Sketch of a section across a mature squall line moving to the right. Top: warm inflow (solid arrows) rises over the cold pool and feeds the convective line and the stratiform region behind it, while the dashed arrow is the rear inflow. Heights are strongly stretched. Bottom: the matching surface pressure, with illustrative values](../../../figures/meteorology/weather-systems/squall-line-section.svg)

## The cold pool as an engine

Take a cold pool of depth $h$, cooler than its surroundings by $\Delta T$ at absolute temperature $T$. At equal pressure it is denser by $\Delta\rho \approx \rho\,\Delta T/T$. From hydrostatic balance the extra pressure at the ground is

$$
\Delta p = g h\,\Delta\rho = \rho g h\,\frac{\Delta T}{T}.
$$

Now move along with the gust front at speed $c$. The warm air ahead seems to approach at $c$ and comes to rest where it meets the nose of the cold air. [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) says its pressure there rises by $\frac12\rho c^2$. For a steady front this must match the excess under the cold air, so

$$
\tfrac12\rho c^2 = \Delta p \quad\Rightarrow\quad c = \sqrt{2gh\,\frac{\Delta T}{T}} .
$$

With $h = 1.5\unit{km}$, $\Delta T = 5\unit{K}$, $T = 300\unit{K}$ and $\rho = 1.1\unit{kg/m^3}$, the pressure rise is $270\unit{Pa}$, or $2.7\unit{hPa}$, and $c = 22\unit{m/s}$. *Dimensional check:* $gh$ is a speed squared and $\Delta T/T$ a pure number. Without cooling there is no front and $c = 0$. Friction and mixing make real gust fronts somewhat slower than this ideal limit.

**Why wind shear matters.** Left alone, a cold pool runs out from under its storms, and the lifted air tips backwards over it. Vertical wind shear, the change of wind with height, can prevent this. Shear whose wind increases with height in the direction of travel gives the inflow a sense of rotation opposite to that produced by the cold pool's edge. When the two roughly cancel, air rises almost upright. In a widely used theory, balance is reached when $c$ is about equal to the change of wind $\Delta u$ across the depth of the pool. How strictly real lines obey this rule is still debated. Organised storms do favour shear, commonly above about $13\unit{m/s}$ over the lowest $6\unit{km}$. Cool-season derechos often have about $20\unit{m/s}$ over the lowest $5\unit{km}$.

**Why long-lived systems start to spin.** The time scale for the Earth's rotation to act is $1/f$, where $f$ is the Coriolis parameter. At $40^\circ$ latitude it is about $3$ hours. A single cell is gone by then, but an MCS is not. Air converging at middle levels, warmed by condensation above the cold pool, gradually gains cyclonic rotation. The resulting **mesoscale convective vortex** can outlive the storms and start new ones the next day.

## Bow echoes and derechos

If the rear inflow strengthens and reaches the ground behind part of a line, it pushes that part forward and a bow forms. Downdraughts carry fast air from aloft to the surface, so their wind adds to the motion of the system.

*Derecho* is Spanish for "straight", in contrast to the turning winds of a tornado. Gustavus Hinrichs introduced the word in 1888 for a storm that crossed Iowa in 1877. The definition has changed several times. Under the criteria adopted in the United States and Canada in 2025, the swath must be at least $400\unit{km}$ long, with gusts of at least $26\unit{m/s}$ ($58\unit{mph}$) reported along it. There must also be at least three well-separated reports of $33.5\unit{m/s}$ or more. A system moving at $20\unit{m/s}$ needs about $5.6$ hours to cover $400\unit{km}$.

*Progressive* derechos are single bows, often running along a stationary front in summer. *Serial* derechos are embedded in long lines linked to a deep low. In August 2020 one crossing the Midwest of the United States gave a measured gust of $56\unit{m/s}$ ($126\unit{mph}$). The pressure of wind on a wall scales as $\frac12\rho v^2$, so that gust pressed about 4.7 times harder than one at the $58\unit{mph}$ threshold.

## Rain: slow is worse than strong

An MCS can drop more water than the air above one place holds, because it gathers vapour from a wide area. Let the inflow have depth $d$, density $\rho$, water vapour mass fraction $q$ and speed $U$ relative to the line. Each metre of line then takes in vapour at a rate $F = \rho d q U$. If a fraction $\varepsilon$ falls as rain while the line moves over the ground at speed $C$, the depth of water left at a point is

$$
P = \frac{\varepsilon F}{C},
$$

in $\unit{kg/m^2}$, which equals millimetres. Take $\rho = 1.1\unit{kg/m^3}$, $d = 1.5\unit{km}$, $q = 0.014$ and $U = 15\unit{m/s}$, which give $F = 350\unit{kg/(m\,s)}$, and an illustrative $\varepsilon = 0.5$:

| Speed of the line $C$ | Rain at a point |
|---|---|
| $20\unit{m/s}$ | $9\unit{mm}$ |
| $5\unit{m/s}$ | $35\unit{mm}$ |
| $2\unit{m/s}$ | $87\unit{mm}$ |

Fast lines bring wind, while slow ones bring floods. The worst case is **training**, when new cells keep forming upstream and pass over the same place one after another. In July 1977 an MCC that had been tracked for 96 hours dropped up to about $300\unit{mm}$ on Johnstown, Pennsylvania, with disastrous flooding.

MCSs bring roughly 30 to 70% of the warm-season rain of the Great Plains. European systems are often smaller. They reach about $9000\unit{km^2}$ on average, live about $5.5$ hours, and often start near mountains in the afternoon.

## Observation, limits and common mistakes

[Radar](../observation-and-forecasting/weather-radar.md) shows the line, the bow and the stratiform rain. Infrared [satellite](../observation-and-forecasting/weather-satellites.md) images show the cold cloud shield, and surface stations the jump in wind and pressure and the fall in temperature.

- **"A squall line is a cold front."** The terms were once synonyms. A line often runs ahead of a front, and its cold air is made by its own rain.
- **"Straight-line winds are weaker than tornadoes."** The strongest derecho gusts exceed those of most tornadoes and cover a far larger area.
- **Taking the numbers above as forecasts.** The formulas assume steady flow, a uniform cold pool and a fixed efficiency.

## Connections

The cells themselves belong to [thunderstorms](thunderstorms.md), and rotating ones to [supercells and tornadoes](supercells-and-tornadoes.md). Weak tornadoes can also form in small vortices along a squall line. Over warm oceans, vortices left by an MCS sometimes grow into [tropical cyclones](tropical-cyclones.md).
