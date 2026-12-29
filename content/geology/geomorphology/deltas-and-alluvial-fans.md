---
id: geology/geomorphology/deltas-and-alluvial-fans
title: Deltas and alluvial fans
summary: "Where rivers drop their load: fan building at mountain fronts, river-, wave- and tide-dominated deltas."
prerequisites: [geology/geomorphology/river-channel-patterns]
tags: [geomorphology, rivers, deltas, alluvial-fans, sedimentation]
aliases: [delta e conoidi alluvionali, delta fluviale, conoide alluvionale]
references:
  - title: River delta
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/River_delta
    license: CC-BY-SA-4.0
    note: Checked flow expansion, avulsion, mouth bars, river, wave and tide control, density regimes, Gilbert deltas, the seven Mississippi channels in 5000 years and the effect of dams.
  - title: Alluvial fan
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Alluvial_fan
    license: CC-BY-SA-4.0
    note: Checked fan slopes and sizes, debris-flow and stream-flow fans, nodal avulsion, the area and sediment supply of the Kosi megafan, and the August 2008 flood.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A river carries sediment only as long as its flow is strong enough. At two places on its way the strength fails suddenly. One is the mountain front, where a stream confined between rock walls bursts out onto an open plain. The other is the river mouth, where the current meets standing water. In both the load is dropped, and in both the channel, choked by its own deposit, keeps jumping sideways to a lower path. Sweeping from side to side about a fixed point, it lays down a deposit shaped like a fan. On land this is an **alluvial fan**; at a shore it is a **delta**, named after the triangular Greek letter Δ that the Nile's resembles.

## Why the load is dropped

The force that moves grains is the shear stress on the bed, $\tau = \rho ghS$, with $\rho$ the density of water, $h$ the flow depth and $S$ the slope. A grain of diameter $d$ and density $\rho_s$ starts to move when $\tau$ exceeds about $0.045(\rho_s - \rho)gd$, the [Shields criterion](../weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md).

Take a flood $1\unit{m}$ deep in a canyon with $S = 0.05$. Then $\tau = 490\unit{Pa}$, enough to move boulders of about $0.67\unit{m}$. At the canyon mouth the same discharge spreads over ten times the width. By [Manning's equation](../../structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow.md) the discharge per unit width varies as $h^{5/3}S^{1/2}$, so at the same slope the depth falls by a factor $10^{3/5} = 4.0$. The stress falls equally, and only stones up to about $0.17\unit{m}$ still move. Nothing about the slope has changed: **widening alone** has stranded the boulders. Water soaking into the gravel and a gentler gradient farther out weaken the flow further. (The Shields number needed is somewhat higher on steep beds, so the sizes are approximate, but their ratio is not much affected.)

At a river mouth the slope of the water surface almost vanishes as well. The jet spreads and slows, sand settles first and mud farther out.

## Alluvial fans

A fan is a sector of a low cone with its **apex** at the canyon mouth. Its profile is usually concave, steepest near the apex, and its slope lies between about 1.5° and 25°. The coarsest and worst-sorted sediment is near the apex. Neighbouring fans along a mountain front may merge into an apron, a **bajada**.

Two processes build fans, in proportions that depend on climate, tectonics and source rock:

- **Debris flows** are slurries resembling wet concrete. They have a yield strength, so they can come to rest on a slope, leaving unsorted lobes with boulders in mud. They need plenty of fine sediment and make steep fans.
- **Stream flow** comes as floods spreading in sheets or as shallow braided channels. It leaves better-sorted, layered gravel and sand, and gentler fans that can become enormous.

At any time only part of a fan is active. The channel fills until a flood breaks out near the apex and takes a steeper route, a **nodal avulsion**. This makes fans dangerous to live on: the next flood need not follow the last channel. In August 2008 the Kosi River broke through its embankment and returned to an old course across the middle of its fan, making over a million people homeless.

**How long does a fan take?** Approximate it by a cone sector of radius $R = 5\unit{km}$, angle $\theta = \pi/2$ and slope 5°. Its apex height is $H = R\tan5° = 437\unit{m}$. The volume of a full cone is $\frac13\pi R^2H$, so the sector holds

$$
V = \frac{\theta}{2\pi}\cdot\frac{\pi R^2H}{3} = \frac{\theta R^2H}{6} = 2.9\times10^9\unit{m^3}.
$$

A catchment of $50\unit{km^2}$ lowered by $0.2\unit{mm}$ a year supplies $10^4\unit{m^3}$ a year. If the fan traps everything, it needs about 290,000 years. Loss of fine sediment lengthens the time and pore space shortens it. Fans are thus archives of climate and uplift over many thousands of years. Where a basin keeps sinking along a fault, their gravels may exceed $5\unit{km}$ in thickness.

The Kosi fan shows the opposite case. The river brings about $10^8\unit{m^3}$ of sediment a year onto some $15\,000\unit{km^2}$. Spread evenly, that would be $6.7\unit{mm}$ a year; in practice part of it travels on towards the Ganges.

## How deltas grow

As a delta builds outwards, the river becomes longer for the same drop, so its slope and bed stress decrease. Sediment then settles in the channel, the bed rises, and eventually a flood breaks the bank and finds a shorter way to the sea. Suppose a channel drops $5\unit{m}$ over its last $100\unit{km}$, and a new path would be $40\unit{km}$ long. The new slope is 2.5 times steeper, and the river may switch. This **avulsion** abandons one lobe and starts another. The Mississippi has had seven main channels in the last 5000 years, one every 700 years or so. Channels also split around **mouth bars**, sand banks dropped where the jet slows. Both processes produce the branching **distributaries** of a delta.

How far sediment travels depends on density. River water is usually lighter than sea water and floats out as a plume, dropping mud over a wide, very gently sloping area. To sink instead, it must be made heavier by sediment. A concentration $C$ of grains raises the density by $C(1 - \rho/\rho_s)$. To make up a difference of $25\unit{kg/m^3}$ from the sea requires $C = 25/0.623 = 40\unit{kg/m^3}$, a very muddy flood. In a freshwater lake there is no such difference to overcome, and river water mixes quickly.

That is where the simplest structure forms, the **Gilbert delta**, described by Grove Karl Gilbert from ancient Lake Bonneville in 1885. Coarse grains avalanche down the front in steep **foreset** beds. Fine grains settle beyond as thin **bottomset** beds. The river extends its bed over the top as nearly flat **topset** beds. The level where topsets meet foresets records the old lake level.

![Top: section of a Gilbert delta advancing into a lake, with vertical scale exaggerated. Bottom: plan sketches of the three end members. A river-dominated delta grows fingers, waves smooth the front and move sand sideways (arrows), and tides shape bars along their back-and-forth flow. Idealised, not real deltas](../../../figures/geology/geomorphology/delta-types-and-gilbert-section.svg)

## River, wave or tide

The outline of a marine delta reflects which agent handles the sediment.

- **River-dominated.** Where waves and tides are weak, distributaries push out fingers between shallow bays. The modern Mississippi "bird's foot" is the usual example.
- **Wave-dominated.** Waves spread sand along the shore by [longshore drift](coastal-landforms.md), giving a smooth front with beach ridges and few mouths.
- **Tide-dominated.** Strong ebb and flood currents widen the channels and shape sand into bars lying along the flow, as in the Ganges delta.

These are end members of a continuous range, and most deltas are mixtures. Where tides or waves remove sediment as fast as it arrives, or a drowned valley is still filling, the river ends in an [estuary](../../oceanography/coasts-and-sea-ice/estuaries.md) instead.

**A delta must keep up.** Fresh mud compacts and the crust sags under the load, so delta plains sink. If a plain of $10\,000\unit{km^2}$ sinks relative to the sea by $5\unit{mm}$ a year, holding its level takes $5\times10^7\unit{m^3}$ of sediment a year, about 75 million tonnes at $1.5\unit{t/m^3}$. Dams hold back this supply, embankments keep floods off the plain, and pumping of water, oil and gas speeds the sinking. This is why many deltas are now losing land; the Nile and Colorado deltas are among the most strongly affected.

## Common mistakes

- **"The river drops its load because it reaches flat ground."** Slope matters, but spreading can be enough, as the canyon example shows.
- **"Every river has a delta."** Supply must exceed what waves, tides and subsidence remove.
- **Confusing fans with deltas.** A fan forms on land, a delta in standing water. A fan that builds straight into a lake or sea is a *fan delta*.
- **Expecting a triangle.** Many deltas are not triangular.

## Connections

The braided and meandering channels on fans and deltas are described in [river channel patterns](river-channel-patterns.md), and lake or sea level acts as [base level](river-profiles-and-base-level.md). Fans are typical of [deserts](deserts-and-dunes.md), while buried deltas are among the [sedimentary environments](../weathering-and-sedimentary-rocks/sedimentary-environments-and-facies.md) that hold coal, oil and gas. Fans and deltas photographed on Mars are strong evidence of past flowing water.
