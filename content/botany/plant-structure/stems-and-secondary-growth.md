---
id: botany/plant-structure/stems-and-secondary-growth
title: "Stems and secondary growth"
summary: "The arrangement of vascular bundles, the cambia that thicken a stem into wood and bark, and what tree rings record."
prerequisites: [botany/plant-structure/plant-tissues]
tags: [stem, vascular-cambium, wood, bark, tree-rings]
aliases: ["Fusto e crescita secondaria", "Accrescimento secondario del fusto", "Struttura secondaria del fusto"]
references:
  - title: "Biology 2e, Stems"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66597/index.cnxml
    license: CC-BY-4.0
    note: "Checked nodes, bundle arrangement, products of the two cambia, periderm, lenticels, early and late wood, modified stems."
  - title: "Dendrochronology"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Dendrochronology
    license: CC-BY-SA-4.0
    note: "Checked causes of rings, false and missing rings, cross-dating, the 12,460-year European chronology, radiocarbon use."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A stem holds leaves up and connects them to the roots. It grows in two different ways. At its tips it gets longer, and in many plants the older parts also get thicker. The two processes happen in different places, with different meristems, and the second one is what makes a tree. The picture to keep in mind is a thin living cylinder, the vascular cambium, that lies between wood and bark: it deposits wood on its inner side and phloem on its outer side, and is carried outwards by the wood it has made.

## The primary stem

Leaves are attached at **nodes**, and the stretches between them are **internodes**. A bud in the angle between leaf and stem can grow into a branch or a flower. The **apical meristem** at the tip produces new cells, and most of the lengthening comes from the elongation of these cells just below it. This is **primary growth**, and it builds the three [tissue systems](plant-tissues.md): epidermis outside, ground tissue filling the interior, and vascular bundles running through it.

In a bundle, the xylem usually lies towards the centre of the stem and the phloem towards the outside. The bundles are arranged in two common patterns.

- **In a ring**, in most eudicots and in conifers. The ground tissue inside the ring is the **pith**, that outside is the **cortex**.
- **Scattered** through the ground tissue, in most monocots, such as maize. There is no clear boundary between pith and cortex.

The difference matters for what follows. In a ring, each bundle keeps a strip of dividing cells between its xylem and phloem, and neighbouring strips can join. The bundles of monocots generally have no such strip, so most monocots cannot thicken in this way.

## The vascular cambium makes wood and phloem

**Secondary growth** is growth in thickness from lateral meristems. It proceeds in steps.

1. The strips of meristem inside the bundles become active, and cells of the ground tissue between the bundles begin to divide too. Together they form a closed cylinder, the **vascular cambium**.
2. A cambial cell divides with the new wall parallel to the stem surface. One daughter remains cambium. The other differentiates: into **secondary xylem** if it lies on the inner side, into **secondary phloem** if on the outer side.
3. Usually many more cells are produced inwards than outwards. The xylem cells thicken their walls with lignin, and the conducting ones die. They stay where they are, and this accumulated secondary xylem is **wood**.
4. Each new layer of wood pushes the cambium outwards, so its circumference must grow. Some cambial cells therefore divide with the new wall in the radial direction, which adds cells around the circle.
5. Some cambial cells produce **rays**, strips of mostly living cells that run radially and carry and store material between the phloem and the wood.

Step 4 can be put in numbers. If a cambial cell is $25\unit{\mu m}$ wide around the circle, a cambium of radius $1\unit{cm}$ has $2\pi \times 10^4/25 \approx 2500$ cells on its circumference. At $20\unit{cm}$ it needs about $50\,000$. That is a factor of 20, only $\log_2 20 \approx 4.3$ doublings, spread over the life of the tree.

In many trees the older, inner wood stops conducting, its living cells die, and it fills with resins and other substances. This is **heartwood**; the outer, conducting part is **sapwood**. A tree with a hollow trunk can therefore live, as long as enough sapwood and the tissues outside it survive.

## The cork cambium makes the outer bark

The epidermis cannot keep up with a widening stem for long, and in most woody plants it splits and is replaced. A second lateral meristem, the **cork cambium**, arises in the cortex or, later, in the phloem. It makes **cork** outwards: cells with walls impregnated with suberin, a waxy, water-repellent substance, which are dead when mature. Inwards it can make a little living tissue, the phelloderm. The three layers together are the **periderm**. Openings filled with loose cells, the **lenticels**, let oxygen through to the living tissues beneath.

In a woody stem, **bark** means everything outside the vascular cambium. It has a living inner part, which includes the phloem that carries sugar, and an outer part of cork and dead tissues. Wood accumulates year after year, but old phloem is crushed and pushed outwards, and the outermost bark often flakes off. This is why a trunk is mostly wood.

Removing a complete ring of bark down to the wood cuts the phloem while the xylem still carries water. The leaves may stay green for a time, but the roots no longer receive sugar, and most trees treated in this way eventually die.

## Why rings appear, and why they get narrower

Where the seasons differ strongly, the cambium works for part of the year. The first wood of the season, **early wood**, has wide cells with thin walls; **late wood** has narrower cells with thicker walls and is denser. Then growth stops. The sharp line between the last late wood and the next early wood marks the end of a **growth ring**.

A ring's width depends on the tree's size as well as on the year. Suppose a tree adds the same cross-sectional area of wood $\Delta A$ every year around a core of radius $r_0$. After $n$ years

$$\pi r_n^2 = \pi r_0^2 + n\,\Delta A \quad\Rightarrow\quad r_n = \sqrt{r_0^2 + \frac{n\,\Delta A}{\pi}}.$$

The width of ring $n$ is $w_n = r_n - r_{n-1}$. Since $\Delta A = \pi(r_n^2 - r_{n-1}^2) = \pi (r_n + r_{n-1})\,w_n$,

$$w_n = \frac{\Delta A}{\pi (r_n + r_{n-1})} \approx \frac{\Delta A}{2\pi r_n}\quad\text{when } w_n \ll r_n.$$

The same amount of wood spread around a longer circumference makes a thinner layer.

**Worked example.** Take $r_0 = 1.0\unit{cm}$ and $\Delta A = 6.0\unit{cm^2}$ per year. After one year $r_1 = \sqrt{1 + 6/\pi} = 1.71\unit{cm}$, so the first ring is $7.1\unit{mm}$ wide. After 50 years $r_{50} = 9.82\unit{cm}$, and ring 50 is only $0.98\unit{mm}$ wide. The tree has not weakened: it has produced the same area of wood every year. As a check, the approximation gives $6.0/(2\pi \times 9.82) = 0.097\unit{cm}$, in agreement.

![On the left, a computed cross-section of a 12-year stem: rings of wood around a core, then the cambium, the phloem and the cork. On the right, the widths of the same rings. Each year adds 6 square centimetres of wood, except year 8, which adds 3. The dashed line, for equal areas every year, falls from 7.1 millimetres to about 2: the general narrowing is geometry, and only the drop below the line in year 8 records a poor year.](../../../figures/botany/plant-structure/tree-rings-constant-area.svg)

## What tree rings record

To read the past from rings, one first removes the trend due to age and size, and then looks at the departures from it. A narrow ring may reflect drought, a cold summer, defoliation by insects or shading by neighbours; which of these limits growth depends on the species and the place. In a dry region ring width follows rainfall more closely, near the cold tree line it follows summer temperature.

Counting rings on one tree is not enough for a safe date. A drought in midsummer followed by rain can produce a second, *false* ring in one year, and in a very poor year a ring may be *missing* on part of the trunk. **Cross-dating** solves this. Trees of one region share the same sequence of wide and narrow rings, so samples are aligned by their pattern. Overlapping living trees, old beams and buried trunks extends the series far beyond the life of one tree: a central European chronology of oak and pine covers about 12 460 years. Wood dated in this way also serves to calibrate radiocarbon dating.

In climates without a marked cold or dry season, many trees have faint rings or none that are annual.

## Common mistakes and limits

- **"A trunk carries its branches upwards as it grows."** Lengthening occurs near the tips. A nail in a trunk stays at the same height, and wood grows around it.
- **"Bark is dead cork."** Its inner part contains the living phloem.
- **"Wood is dead."** The conducting cells are, but sapwood contains living cells in its rays.
- **"Every thick stem has a vascular cambium."** Palms are monocots: they thicken mainly near the tip and by enlargement of existing cells, and make no wood of the kind described here. Dragon trees (*Dracaena*) have a different cambium, which produces whole new bundles.
- **"Underground means root."** Rhizomes and potato tubers are stems, as their nodes and buds show.
- Constant area is a model, not a law. Young trees often add more area each year as their crowns grow, and real rings are seldom perfect circles.

## Connections

The cells named here, such as tracheids, vessel elements and sieve tubes, are introduced in [plant tissues](plant-tissues.md), and their lignified walls build on the [plant cell wall](plant-cell-wall-and-vacuole.md). In *Leaves* the same bundles continue as veins. *Transpiration and cohesion-tension* explains how water rises through the sapwood, and *Phloem transport* how sugar moves in the inner bark. *Roots* of many woody plants thicken by the same two cambia.
