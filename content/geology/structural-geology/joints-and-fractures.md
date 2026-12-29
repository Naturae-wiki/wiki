---
id: geology/structural-geology/joints-and-fractures
title: "Joints and fractures"
summary: "Opening-mode fractures, joint sets, veins, plumose structure, and the stress conditions in which joints form."
prerequisites: [geology/structural-geology/rock-failure-criteria]
tags: [structural-geology, joints, fractures, veins, columnar-jointing]
aliases: ["diaclasi", "giunti e fratture", "fessurazione colonnare"]
references:
  - title: "Joint (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Joint_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: definition, sets and systems, orientation relative to principal stresses, types by origin, veins and dykes, slickensides, spacing and bed thickness at Lilstock."
  - title: "Fracture (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Fracture_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: modes I to III, hydraulic fracturing, origin, mirror, mist and hackle zones, ladder pattern, stress intensity factor."
  - title: "Columnar jointing"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Columnar_jointing
    license: CC-BY-SA-4.0
    note: "Checked: column sizes and side numbers, change from T-junctions to hexagons, Péclet number of basalt about 0.35, Giant's Causeway age and number of columns."
  - title: "Exfoliation joint"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Exfoliation_joint
    license: CC-BY-SA-4.0
    note: "Checked: surface-parallel sheets, spacing increasing with depth, maximum depth about 100 m, Gilbert 1904 and objections to simple unloading."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at almost any cliff or quarry and the rock is cut by straight cracks. Many run parallel to one another at regular distances, so that the face looks like masonry. On most of them nothing has slid: a pebble cut by the crack still matches across it. The two sides have only moved apart, often by less than a millimetre. Such a crack is a **joint**. Joints are among the most widespread structures in the upper crust. They guide water, ore, roots, frost and quarrymen, and they decide where a cliff will fall.

## What counts as a joint

A **fracture** is any surface along which rock has lost cohesion. [Fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md) distinguishes three modes by how the walls move:

- **mode I**, opening: apart, at right angles to the crack;
- **mode II**, sliding: along the crack, perpendicular to its front;
- **mode III**, tearing: along the crack, parallel to its front.

A **joint** is a natural fracture without visible or measurable movement parallel to its surface, in the ideal case a mode I crack. A fracture with such movement is a [fault](faults.md). The words "visible or measurable" matter, since the answer can change with the scale of observation.

A joint filled by precipitated minerals, often quartz or calcite, is a **vein**. One filled by solidified magma is a **dyke**.

Joints seldom come alone. A **joint set** is a family of parallel, regularly spaced joints, and two or more sets that cross make a **joint system**. Sets at nearly $90^\circ$ are *orthogonal*. Sets that meet at about $30^\circ$ to $60^\circ$ are called *conjugate*, and some of these are really small shear fractures. Joints too irregular to group are *nonsystematic*. Orientations are measured as [strike and dip](orientation-of-planes-and-lines.md) and plotted on a rose diagram or a [stereographic net](stereographic-projection.md).

## The stress needed to open a crack

A joint opens in the direction of least resistance. It therefore grows perpendicular to the least principal stress $\sigma_3$ and contains the directions of $\sigma_1$ and $\sigma_2$. Old joints are fossil compasses for stress.

Compression is taken as positive here. According to the [Griffith criterion](rock-failure-criteria.md), pure opening occurs when the effective stress $\sigma_3' = \sigma_3 - p$ falls to $-T_0$, with $T_0$ the tensile strength and $p$ the fluid pressure, provided that $\sigma_1' \le 3T_0$. This proviso limits the depth. With vertical $\sigma_1$, rock density $2700\unit{kg/m^3}$ and $T_0 = 10\unit{MPa}$:

- in dry rock, $\rho gz \le 30\unit{MPa}$ gives $z \le 1.1\unit{km}$;
- with water at hydrostatic pressure, $(\rho - \rho_w)gz \le 30\unit{MPa}$ gives $z \le 1.8\unit{km}$.

Deeper down, a rock pulled sideways fails in shear before it opens, unless the fluid pressure is high. At high pressure joints and veins can form at any depth where the rock is brittle: the fluid wedges the crack open, although all the total stresses are compressive. This natural *hydraulic fracturing* needs $p > \sigma_3$.

**How much more?** Consider a crack of half-length $a$ filled with fluid. Its stress intensity is $K_I = (p - \sigma_3)\sqrt{\pi a}$, and it grows when this reaches the toughness $K_c$. For a typical rock value of $1\unit{MPa\,m^{1/2}}$,

$$
p - \sigma_3 = \frac{K_c}{\sqrt{\pi a}},
$$

which is $5.6\unit{MPa}$ for $a = 1\unit{cm}$, $1.8\unit{MPa}$ for $10\unit{cm}$ and $0.56\unit{MPa}$ for $1\unit{m}$. Long cracks grow more easily than short ones. A few flaws win and become long joints, until the fluid pressure drops because the crack has opened.

![Left: sketch of two joint sets on a bed. The solid set formed first, by stretching in the direction of the arrows; the dashed joints came later and stop at the first. Centre: sketch of plumose structure, with a smooth zone (dotted circle) round the origin, barbs that diverge in the direction of growth, and short hackle cracks at the edges. Right: excess of fluid pressure over the least stress needed to extend a crack, computed for a toughness of 1 MPa times the square root of a metre](../../../figures/geology/structural-geology/joint-sets-plume-and-growth.svg)

## Reading a joint surface

A fresh joint face often carries a delicate feather pattern, the **plumose structure**. Near the *origin*, usually a flaw, the surface is smooth (the *mirror* zone). It becomes slightly rough (*mist*) and then coarse (*hackle*). Fine ridges called *barbs* curve away from a central axis. The barbs open in the direction in which the crack travelled, so the pattern leads back to the origin.

Plumes are evidence of opening. **Slickensides**, polished surfaces with parallel grooves, are evidence of sliding.

Relative age comes from the way joints meet. A crack cannot easily cross an open one, because an open crack transmits no tension. A younger joint therefore tends to *stop at* an older one, forming a T-junction. A ladder pattern, with long rails and short rungs, records two episodes. The second set is often at right angles to the first, because the first has already relieved the stress across it.

Spacing follows from the same relief. Near an open joint the bed is unloaded over a distance that grows with its thickness, so thicker beds of the same rock tend to have wider spacing. Limestone beds at Lilstock in Somerset show this clearly.

## Where the tension comes from

- **Tectonics.** Stretching, or the outer side of a bent layer in a [fold](folds.md), often helped by fluid pressure.
- **Burial.** Loading of sediments whose water cannot escape raises $p$ (*hydraulic joints*).
- **Uplift and cooling.** Rock that cools by $\Delta T$ but cannot shrink sideways loses compressive stress $E\alpha\Delta T/(1 - \nu)$. For $E = 50\unit{GPa}$, $\alpha = 8\times10^{-6}\unit{K^{-1}}$ and $\nu = 0.25$, cooling by $30\unit{K}$ removes $16\unit{MPa}$, which is more than the tensile strength of many rocks. Whether the rock then cracks depends on how much compression there was to lose, and on the fluid pressure.
- **Exposure.** *Exfoliation joints* split massive rock, often granite, into curved sheets parallel to the land surface. They are centimetres apart near the surface and metres apart below, and are known to about $100\unit{m}$ depth. Gilbert suggested in 1904 that the rock expands when erosion unloads it. However, sheets also occur in rocks that were never deeply buried, and mostly where compression parallel to the surface is high. Their origin is not settled.
- **Cooling lava.** *Columnar joints* divide lava flows, ash-flow tuffs and shallow [intrusions](../igneous-rocks-and-volcanism/igneous-intrusions.md) into prisms a few centimetres to $3\unit{m}$ wide. Six sides are commonest, but three to eight occur. The first cracks at the surface meet in T-junctions. As they advance inwards the pattern rearranges towards hexagons.

**A speed from a width.** Experiments and field data show that the crack front advances at a speed $v$ for which the ratio $\mathrm{Pe} = Lv/D$ is nearly fixed, about $0.35$ for basalt. Here $L$ is the column width and $D$ the thermal diffusivity. With $D = 7\times10^{-7}\unit{m^2/s}$ and $L = 0.5\unit{m}$,

$$
v = \frac{0.35 \times 7\times10^{-7}}{0.5} = 4.9\times10^{-7}\unit{m/s} \approx 4\unit{cm/day}.
$$

Five metres of columns take about four months. Narrow columns mean fast cooling. The Giant's Causeway in Northern Ireland has more than $40\,000$ columns, about $60\unit{Ma}$ old.

## Why small cracks matter

Take parallel joints with opening $b = 0.1\unit{mm}$, one per metre ($S = 1\unit{m}$). They make up a fraction $b/S = 10^{-4}$ of the rock. Yet [viscous flow between plates](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md) gives a permeability along them of

$$
k = \frac{b^3}{12S} = 8\times10^{-14}\unit{m^2}.
$$

This is comparable with a moderately permeable sandstone, in a rock that may otherwise be almost tight. Doubling the opening multiplies $k$ by eight. Joints thus control flow in many aquifers, reservoirs and [hydrothermal systems](../resources/hydrothermal-systems.md).

## Common mistakes and limits

- **"Joints need tension in the rock."** They need an effective tension at the crack. The total stresses may all be compressive.
- **Calling every crack a joint.** Look for offset markers and slickensides first.
- **"Parallel joints formed together."** Joints in one outcrop may differ greatly in age and origin, and authors often disagree about a given set.
- **Measuring only a cliff.** Joints parallel to the face are rarely seen, so their number is underestimated.
- **Taking numbers as exact.** Toughness and tensile strength vary between rocks, and slow chemical attack at the tip can let cracks grow below $K_c$.

## Connections

Joints are the opening branch of [rock failure](rock-failure-criteria.md); the shear branch leads to [faults](faults.md). They prepare rock for [mechanical weathering](../weathering-and-sedimentary-rocks/mechanical-weathering.md), guide water into [karst](../geomorphology/karst-and-caves.md) and bound the blocks that move in [mass wasting](../geomorphology/mass-wasting.md).
