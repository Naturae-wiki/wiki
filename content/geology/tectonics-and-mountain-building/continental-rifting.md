---
id: geology/tectonics-and-mountain-building/continental-rifting
title: "Continental rifting"
summary: "How continents break apart: rift valleys, half-grabens, volcanism, and the path from rift to passive margin, as in East Africa."
prerequisites: [geophysics/solid-earth/plate-tectonics, geology/structural-geology/faults]
tags: [rifting, half-graben, passive-margin, east-african-rift, decompression-melting]
aliases: ["rifting continentale", "fosse tettoniche continentali", "margini passivi"]
references:
  - title: "Rift"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Rift
    license: CC-BY-SA-4.0
    note: "Checked: half-graben segments and their lengths, accommodation zones, rift stages, active and passive rifting, magma-rich and magma-poor margins, failed rifts."
  - title: "East African Rift"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/East_African_Rift
    license: CC-BY-SA-4.0
    note: "Checked: onset 22-25 million years ago, 8-9 mm per year, the two branches, flood basalts about 30 Ma, focal depths, debate on plumes."
  - title: "Passive margin"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Passive_margin
    license: CC-BY-SA-4.0
    note: "Checked: stages of formation, transitional crust, volcanic and non-volcanic margins, seismic velocities, examples, sediment-starved Red Sea."
  - title: "Seafloor spreading"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Seafloor_spreading
    license: CC-BY-SA-4.0
    note: "Checked: three rift arms and the failed arm, evaporites in a young sea, the 2005 fissure in Afar."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pull a bar of cold toffee and it cracks; pull a warm one and it thins in the middle. A continent under tension does both. Its cold upper crust breaks along faults, while the hot rock below flows and thins. The surface sinks into a long, narrow trough, a **rift**. If the pull goes on long enough, the continent parts, sea water enters, and new ocean floor forms in the gap. If the pull stops, a buried scar remains. East Africa shows the process under way, the two sides of the Atlantic its result.

## The parts of a rift

A **continental rift** is a long zone in which the whole [lithosphere](../../geophysics/solid-earth/plate-tectonics.md), crust and rigid upper mantle, is being stretched. The amount is measured by the **stretching factor** $\beta$, the original thickness of the crust divided by its present thickness. If rock keeps its volume and moves only in the plane of the section, $\beta$ is also the present width of the zone divided by its original width.

The stretching near the surface is taken up by [normal faults](../structural-geology/faults.md). A block that drops between two faults facing each other is a **graben**. More often one side dominates: a large *border fault* bounds a **half-graben**, whose floor is tilted towards the fault. The rift is then lopsided. The deepest lake water and the thickest sediments lie against the border fault, and the rock beyond the fault rises as a *flank* or *shoulder*.

A rift is divided along its length into segments. Under thick, cold lithosphere, as at Lake Baikal, segments exceed 80 km; where the lithosphere is warm and thin they may be shorter than 30 km. The border fault can switch sides from one segment to the next, across a complicated **accommodation zone**.

![(a) Sketch of a half-graben, vertical scale exaggerated: the hanging wall drops and tilts towards the border fault, and lake and sediments collect in the wedge. (b) Sketch of a passive margin, vertical scale exaggerated: thinned, faulted continental crust under post-rift sediments passes into oceanic crust. (c) Melt produced when lithosphere 125 km thick is stretched by β, computed with the simple melting model quoted in the text, for two mantle temperatures](../../../figures/geology/tectonics-and-mountain-building/half-graben-passive-margin-and-melt.svg)

**Reading the stretch from tilted blocks.** Suppose a row of parallel faults starts with dip $\theta_0$, and slip tilts the blocks between them, like books toppling on a shelf, by an angle $\varphi$. The faults now dip at $\theta_0 - \varphi$. The distance between neighbouring faults, measured at right angles to them, does not change, so their horizontal spacing grows as $1/\sin(\text{dip})$ and

$$
\beta = \frac{\sin\theta_0}{\sin(\theta_0 - \varphi)} .
$$

Faults that started at $60°$, with beds now tilted by $15°$, give $\beta = 0.866/0.707 = 1.22$: the upper crust is 22% wider. Without tilting, $\varphi = 0$ and $\beta = 1$, as it should be.

## From first faults to a new ocean

1. **Beginning.** Many short, unconnected normal faults open isolated basins. Rivers drain inwards.
2. **Growth.** Some faults lengthen and join, and slip concentrates on them. The basins merge and the flanks rise.
3. **Thinning at depth.** The base of the crust and the base of the lithosphere both rise beneath the rift. Hot mantle comes closer to the surface, heat flow increases, and melting may begin.
4. **Break-up.** The crust is stretched to its limit and basalt fills the gap. The sea may flood in and dry out several times, leaving thick salt. From now on extension takes place at a [mid-ocean ridge](mid-ocean-ridges-and-seafloor-spreading.md).
5. **Passive margin.** The two edges of the continent move away from the ridge. They cool, sink and are buried by sediments.

A **passive margin** is thus the old edge of the rift, now inside a plate: continent and ocean floor are welded together. Between them lies *transitional crust*, stretched and often cut by intrusions. "Passive" means only that no plate boundary runs there. Subsidence and sedimentation continue for a very long time, as explained under [sedimentary basins](sedimentary-basins.md).

Rifts often begin as three arms meeting at a point. Commonly two open into an ocean and the third stops, becoming a **failed rift** or *aulacogen*. The Niger follows such an arm.

## Why some rifts have many volcanoes

Stretching does not heat the mantle. It lets the mantle rise, and rising rock melts because the pressure on it drops ([decompression melting](../igneous-rocks-and-volcanism/origin-of-magma.md)). The page on magma finds that mantle of potential temperature $T_p$ starts to melt at a depth $z_m = (T_p - 1150)/3.1$ in kilometres, with $T_p$ in $\mathrm{^\circ C}$, and that the melt fraction then grows by $\gamma = 0.0034$ per kilometre of ascent.

Let lithosphere of thickness $a$ be stretched quickly by $\beta$, so that hot mantle rises to the depth $a/\beta$. Adding up the melt between $a/\beta$ and $z_m$ gives a layer of thickness

$$
h_\text{melt} = \tfrac12\gamma\left(z_m - \frac a\beta\right)^2, \qquad \beta > \frac{a}{z_m},
$$

and nothing for smaller $\beta$. Take $a = 125\unit{km}$. Ordinary mantle at $1350\unit{^\circ C}$ has $z_m = 65\unit{km}$ and gives no melt until $\beta \approx 1.9$. At $\beta = 5$ it gives about $2.7\unit{km}$. Mantle $100$ degrees hotter has $z_m = 97\unit{km}$. It begins to melt at $\beta = 1.3$, and gives $8.8\unit{km}$ at $\beta = 5$.

This is one explanation for two kinds of margin. **Volcanic** (magma-rich) margins, such as those of East Greenland and mid-Norway, carry huge piles of basalt and a dense, seismically fast lower crust. **Non-volcanic** (magma-poor) margins, such as those of Iberia and Newfoundland, have very little, and faults have even drawn mantle rock up to the sea floor. The model ignores slow stretching, which lets the rising mantle cool and reduces the melt further. It also ignores easily melted parts of the lithosphere, which can give a little [alkaline magma](../igneous-rocks-and-volcanism/igneous-rocks-and-tectonic-setting.md) early on.

## East Africa: a rift in progress

The East African Rift began 22 to 25 million years ago. It runs south from Afar, in Ethiopia, where it meets the Red Sea and the Gulf of Aden, and is splitting the African plate into the Nubian and Somali plates at 8 to 9 mm per year. The eastern branch crosses Ethiopia and Kenya and is rich in volcanic rock. The western branch, with Lake Tanganyika and Lake Malawi, has very little. Between them stands the thick, old Tanzania craton.

**How long to break a continent?** Take, as an illustration, a zone originally $50\unit{km}$ wide that takes up all the motion, $8.5\unit{mm/yr} = 8.5\unit{km}$ per million years. Doubling its width ($\beta = 2$) needs $50/8.5 = 6$ million years. Thinning $35\unit{km}$ of crust to the $7\unit{km}$ typical of ocean crust ($\beta = 5$) needs $4 \times 50 = 200\unit{km}$ of opening, or $24$ million years. The rift has lasted that long without splitting the continent, so the real opening must have been slower in the past, or spread over a wider zone or both branches.

**What pulls?** In *passive* rifting, forces from distant plate boundaries stretch the plate and the mantle only responds. In *active* rifting, hot rising mantle lifts and stretches the plate. For East Africa, seismic images and the chemistry of lavas suggest one or more plumes, and great flood basalts erupted about 30 Ma. How deep the plumes come from, and how much of the work they do, is still debated.

## How we observe it

- **Satellite positioning** gives the opening rate directly.
- **Earthquakes** show normal faulting parallel to the rift. Beneath the axis they reach depths of only 12 to 15 km; farther out they can be deeper than 30 km. Hot rock flows instead of breaking, so this maps the heat.
- **Sudden events.** In September 2005 a fissure 60 km long opened in Afar by as much as 8 m. At $8.5\unit{mm/yr}$ that is more than 900 years of motion, although Afar, where Arabia also moves away, opens faster.
- **Seismic profiles and drilling** reveal buried rifts. Rift basins hold much of the world's oil, because their lake and sea muds make good source rocks.

## Common mistakes and limits

- **"Magma pushes the continent apart."** Dykes help weak plates to split, but many rifts stretch far with little magma.
- **"Every rift becomes an ocean."** Many fail, such as the Oslo Graben and the Midcontinent Rift of North America.
- **"High coastal mountains are old rift shoulders."** For the Scandinavian mountains and the Western Ghats this has been disputed: their uplift may be much younger than break-up.
- **One value of $\beta$.** The mantle part of the lithosphere can thin more, or elsewhere, than the crust.

## Connections

The page applies [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md) and [faults](../structural-geology/faults.md) to continents. It continues at [mid-ocean ridges](mid-ocean-ridges-and-seafloor-spreading.md) and in the [supercontinent cycle](supercontinent-cycle.md). The sinking of the thinned plate follows from [isostasy](isostasy.md), and the break-up of Pangaea is told in [the Mesozoic era](../earth-history/mesozoic-era.md).
