---
id: geology/geomorphology/river-channel-patterns
title: "River channel patterns"
summary: "Straight, meandering, braided and anastomosing channels, meander migration, floodplains and river terraces."
prerequisites: [geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport, structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow]
tags: [geomorphology, rivers, meanders, floodplains]
aliases: ["morfologia fluviale", "meandri", "canali intrecciati"]
references:
  - title: "Meander"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Meander
    license: CC-BY-SA-4.0
    note: "Checked: sinuosity limit 1.5, geometric ratios, helicoidal flow, Einstein 1926, theories of origin, cut banks, point bars, cutoffs, oxbow lakes, incised meanders."
  - title: "Braided river"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Braided_river
    license: CC-BY-SA-4.0
    note: "Checked: definition, difference from anastomosing rivers, flume threshold slope, conditions for braiding, role of cohesive banks, examples."
  - title: "River channel migration"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/River_channel_migration
    license: CC-BY-SA-4.0
    note: "Checked: balance of bank erosion and point bar deposition, positive feedback, methods of measurement."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Seen from an aeroplane, some rivers swing across their plain in smooth loops, and others split into a tangle of shallow threads around banks of gravel. Neither shape is imposed from outside. A river that flows over its own sediment builds its own channel: the water shapes the bed and the banks, and their shape steers the water. The pattern that results depends mainly on how much sediment the river moves along its bed, how steep its valley is and how well its banks resist erosion.

## Four patterns

The first measure of a channel is its **sinuosity**, the length of the channel divided by the straight distance down the valley:

$$
P = \frac{L_\text{channel}}{L_\text{valley}} .
$$

It is a pure number, and it is 1 for a perfectly straight channel.

- **Straight**: one channel with $P$ close to 1. Even here the **thalweg**, the line of greatest depth, usually swings from side to side.
- **Meandering**: one channel with regular bends and, by convention, $P \ge 1.5$. Single channels with $P$ between 1 and 1.5 are called sinuous.
- **Braided**: several shallow channels that divide and rejoin around **braid bars** of sand or gravel. The bars are often temporary: floods cover them and move them.
- **Anastomosing**: several channels that divide and rejoin around pieces of *floodplain*, not bars. The channels are more permanent, and each may itself be straight, meandering or braided.

The patterns grade into one another, and a river can change pattern along its course or with time.

![Top: plan sketches of the four patterns; the dashed line is the thalweg, and the meander is drawn with the average proportions given in the text. Bottom left: section of a bend looking downstream, with the vertical scale and the tilt of the water surface exaggerated. Blue arrows show the cross-current, and the arrow in the bank shows the migration. Bottom right: a floodplain and two older, higher terraces, T1 being the oldest.](../../../figures/geology/geomorphology/channel-patterns-and-bend.svg)

## Why bends grow

In a bend of radius $R$, water moving at speed $V$ needs an inward acceleration $V^2/R$. The river provides it by piling up slightly against the outer bank. If the surface slopes across the channel by $\Delta z$ over the width $W$, the inward pressure force per unit mass is $g\,\Delta z/W$, and so

$$
\Delta z = \frac{V^2W}{gR} .
$$

This pressure difference acts almost equally at every depth. The water does not all move at the same speed, however. Near the bed, friction slows it. Where the speed is half the mean, only a quarter of the mean centripetal acceleration is needed, yet the full pressure force still acts. The slow bottom water is therefore pushed *inwards*, and faster surface water moves outwards to replace it. Together with the downstream motion this makes a corkscrew, the **helicoidal flow**. Stirred tea shows the same effect when the leaves gather in the middle of the cup.

The consequences follow step by step:

1. Fast surface water is carried to the outer bank and dives there. It scours a deep pool and undercuts the bank, which collapses. This is the **cut bank**.
2. The bottom current sweeps sand and gravel towards the inner side, where the flow is slow. A **point bar** grows, usually from sediment eroded at cut banks upstream.
3. The bend becomes sharper, which strengthens the cross-current. This is a positive feedback, and the loop grows.
4. In the end two loops nearly meet. During a flood the river breaks through the neck (a **cutoff**) and abandons the loop, which becomes an **oxbow lake** and slowly fills with fine mud.

Growth of loops and cutoffs balance, so the sinuosity does not increase for ever.

This explains why a bend grows, not why the first bend appears. Several ideas coexist and do not exclude one another: chance deflections by irregularities of the bed and banks, the adjustment of slope described below, and guidance by geological structures.

## Numbers for a meandering river

The size of meanders scales with the channel. On average the wavelength $\lambda$, measured down the valley, is about 11 channel widths (the usual range is 10 to 14) and 4.7 times the radius $R$ at the apex. The radius is then $11/4.7 = 2.3$ widths.

Take a river with $W = 100\unit{m}$, depth $h = 4.0\unit{m}$, valley slope $5\times10^{-4}$ and $P = 2$. The channel drops the same height over twice the length, so its slope is $S = 2.5\times10^{-4}$. With roughness $n = 0.03$, [Manning's equation](../../structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow.md) for a wide channel gives $V = h^{2/3}S^{1/2}/n = 1.33\unit{m/s}$ and a discharge $VhW = 531\unit{m^3/s}$. We expect $\lambda \approx 1.1\unit{km}$ and $R \approx 234\unit{m}$.

- **Tilt of the surface**: $\Delta z = 1.33^2 \times 100/(9.81 \times 234) = 0.077\unit{m}$. Eight centimetres in a hundred metres drive the whole process.
- **Meandering lowers the stress on the bed.** The [mean bed shear stress](../weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md) is $\rho ghS = 9.8\unit{Pa}$. The same discharge in a straight channel of the same width down the valley would run $3.25\unit{m}$ deep with $15.9\unit{Pa}$. By lengthening its course the river has cut the stress by 38%. In one view, a river lengthens until it can just carry the sediment it receives.
- **The Earth's rotation is not the cause.** In 1926 Albert Einstein described the cross-current and discussed whether the Coriolis force could favour one bank. At latitude $45^\circ$ the Coriolis acceleration is $1.4\times10^{-4}\unit{m/s^2}$, while $V^2/R = 7.5\times10^{-3}\unit{m/s^2}$, which is 55 times larger.

## What makes a river braid

What decides between meandering and braiding is not fully understood, but the favourable conditions are agreed: abundant sediment that moves along the bed, a steep slope, erodible banks and often a strongly varying discharge. A channel with weak banks widens and becomes shallow. A coarse bar then forms in mid-channel, splits the flow and turns it against both banks, which widens the channel further.

To meander, a river needs banks firm enough to keep it narrow and deep. Clay and roots provide this. In a small laboratory channel carrying $4.2\unit{L/s}$ over coarse sand, braiding appeared above a slope of $0.016$. This number should not be applied to real rivers: the critical slope falls as discharge increases and rises with grain size. Deposition on the valley floor favours braiding but is not essential, since the braided Rakaia and Waitaki rivers in New Zealand are not building up their beds. The Tagliamento in Italy is a well-known gravel-bed example, and the Brahmaputra a gigantic one.

## Migration, floodplains and terraces

While the outer bank retreats, the point bar advances at about the same rate, so the channel moves sideways with a nearly constant width. It leaves behind a sheet of sand that becomes finer upwards, from the coarse channel floor to the top of the bar. Floods add layers of silt and clay. The flat surface built in these ways is the **floodplain**. If a river migrates at $2\unit{m}$ per year (an illustrative rate), it takes at least 1500 years to rework a plain $3\unit{km}$ wide.

If the river then cuts down, the old floodplain is left above the reach of floods as a **terrace**. The cause may be a fall of [base level](river-profiles-and-base-level.md), uplift, or a change of climate that alters water and sediment supply. Higher terraces are normally older. Suppose that a terrace stands $20\unit{m}$ above the present floodplain and that it was abandoned $15\unit{ka}$ ago, according to [radiocarbon](../stratigraphy-and-dating/radiocarbon-dating.md) ages. The mean incision rate is then $1.3\unit{mm}$ per year. A river that keeps its loops while cutting into bedrock produces **incised meanders**, such as those of the Colorado Plateau.

Migration is measured by comparing old maps, aerial photographs and satellite images, by repeated surveys, and over short times with rods set in the bank. Older positions can be read from scars, curved ridges on point bars and oxbow lakes.

## Common mistakes and limits

- **"The inner bank erodes because the water takes the short way."** At the entrance of a bend the inner water can indeed be faster, but the main current then crosses to the outer bank, and erosion is concentrated there.
- **"Obstacles are needed to make meanders."** They may start a bend, but the feedback does the rest.
- **"Braided rivers are just rivers with little water."** The low-water threads are part of a wide channel shaped by floods.
- **Taking the ratios as laws.** They are averages with much scatter.

## Connections

Where a channel leaves its valley and spreads its load it builds [deltas and alluvial fans](deltas-and-alluvial-fans.md). Point bars and braid bars leave recognisable successions in the rock record, used to interpret [sedimentary environments](../weathering-and-sedimentary-rocks/sedimentary-environments-and-facies.md). The slope of the whole river, from source to mouth, is the subject of [river profiles and base level](river-profiles-and-base-level.md).
