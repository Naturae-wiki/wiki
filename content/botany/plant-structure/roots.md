---
id: botany/plant-structure/roots
title: "Roots"
summary: "The zones of a growing root, its internal layers, and how water and minerals enter through the endodermis."
prerequisites: [botany/plant-structure/plant-tissues]
tags: [botany, plant-anatomy, root, endodermis, casparian-strip, root-hairs]
aliases: [radice, apparato radicale, endoderma e banda del Caspary]
references:
  - title: "Biology 2e, Roots"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66598/index.cnxml"
    license: "CC-BY-4.0"
    note: "Tap and fibrous systems; root cap and three zones within about 1 cm of the tip; cortex, endodermis, pericycle and stele; modified roots."
  - title: "Casparian strip"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Casparian_strip"
    license: "CC-BY-SA-4.0"
    note: "Strip mainly of lignin, with suberin lamellae added later; blocks the apoplast between cortex and stele; also found in some stems and leaves."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A root has to do two things that seem to conflict. It must push a soft, growing tip through abrasive soil, and it must take in water and selected minerals from that soil without letting everything else in, or letting what it has gathered leak out. It manages both by separating the tasks along its length and across its width. Along the length, the tip grows and the older part absorbs. Across the width, the outer layers are open to the soil solution, and an inner layer, the **endodermis**, acts as a checkpoint.

The picture to keep in mind is a sponge wrapped around a sealed pipe. Soil water can soak into the walls of the outer root, but to reach the pipe it has to pass through a living cell.

## Root systems

The first root of a seedling, the **radicle**, comes from the embryo. In many eudicots and conifers it persists as a **taproot** with smaller **lateral roots**, as in a dandelion. In most monocots, including grasses, it is soon outnumbered by roots that arise from the stem, and the result is a **fibrous root system** of many roots of similar thickness. Roots that arise from an organ other than a root are called **adventitious**. Many plants combine these patterns, and depth depends on soil and water as well as on ancestry.

Roots also anchor the shoot and store reserves, and some are strongly modified: the swollen taproot of a carrot, the prop roots of a screwpine, the aerial roots of an epiphytic orchid.

## Along the root: the zones of the tip

Growth in length is confined to a short region, often about the last centimetre. From the tip upwards:

1. The **root cap** covers the meristem. Its outer cells are shed and replaced as the root advances, and they release a slimy mucilage that eases the passage. Cells in its centre contain dense starch grains that take part in sensing gravity.
2. The **zone of cell division** is the apical meristem. It adds cells to the cap on one side and to the root body on the other.
3. In the **zone of elongation** cells take up water and lengthen many times over. This pushes the tip forward.
4. In the **zone of maturation** cells finish differentiating, and the epidermis forms **root hairs**. The hairs appear only where lengthening has stopped; on a part still sliding through the soil they would be torn off.

The zones overlap, and different tissues mature at different distances from the tip. They are also places and not fixed groups of cells: as the tip advances, each cell is left behind by it and passes from one zone to the next.

![Panel A: a root tip seen lengthwise, with the cap, the meristem of short cells, the elongation zone where the cells lengthen, and the maturation zone with root hairs. Panel B: a row of cells from soil to xylem, simplified by leaving out the pericycle. The solid line is the symplastic route, from cell to cell. The dashed line is the apoplastic route, which runs in the walls until the Casparian strip blocks it, so that it must enter a cell.](../../../figures/botany/plant-structure/root-zones-and-entry-paths.svg)

## Worked example: how fast does a root grow?

Follow one file of cells. Let $N$ be the number of dividing cells in it, $T$ the cell-cycle time and $L$ the length a cell reaches at maturity. If the meristem keeps a steady size, the cells it gains by division must equal those it releases. A dividing population grows at the rate $\ln 2/T$ per cell, so the number released per unit time is

$$
P = \frac{N\ln 2}{T}.
$$

Each cell released eventually occupies a length $L$, so the tip advances at the speed

$$
v = P\,L = \frac{N\,L\ln 2}{T}.
$$

Take illustrative values for a thin root: $N = 40$, $T = 16\unit{h}$, $L = 150\unit{\mu m}$. Then $P = 40\times0.693/16 = 1.73$ cells per hour, and

$$
v = 1.73\times150\unit{\mu m/h} = 260\unit{\mu m/h} \approx 6.2\unit{mm/day}.
$$

*Dimensions:* cells per hour times length per cell is a speed. *Limiting case:* if cells kept the length of about $10\unit{\mu m}$ that they have in the meristem, the speed would be only $17\unit{\mu m/h}$, fifteen times less. Division supplies the cells, but most of the added length is water taken up by the vacuoles.

## Across the root: the layers

A cross-section through the maturation zone shows, from outside to inside:

- the **epidermis**, with its hairs, usually with little cuticle in the absorbing region;
- the **cortex**, a broad band of parenchyma with air spaces, which often stores starch;
- the **endodermis**, the innermost layer of the cortex, a single layer of closely fitted cells;
- the **pericycle**, the outermost layer of the central cylinder, or **stele**;
- the **xylem and phloem**. In most eudicots the xylem forms a star with phloem between its arms. In many monocots the strands form a ring around a pith.

In seed plants, lateral roots generally begin in the pericycle, deep inside, and break out through the cortex. A shoot branch, in contrast, usually grows from a bud at the surface. An internal origin lets the new root connect directly to the vascular tissue of the old one.

**How much do hairs add?** Consider $1\unit{mm}$ of a root of radius $0.15\unit{mm}$ bearing 50 hairs, each $0.4\unit{mm}$ long and $5\unit{\mu m}$ in radius (illustrative values). The bare surface is $2\pi(0.15)(1) = 0.94\unit{mm^2}$, and the hairs add $50\times2\pi(0.005)(0.4) = 0.63\unit{mm^2}$, a gain of 67%. The larger benefit is reach: root and hairs together span a cylinder of radius $0.55\unit{mm}$, whose cross-section is $(0.55/0.15)^2 \approx 13$ times that of the root alone. This matters most for ions such as phosphate, which move slowly through soil.

## The two routes and the Casparian strip

Water and dissolved ions can cross the cortex in two main ways.

- The **apoplast** is the connected space outside the plasma membranes, mostly cell walls. Moving in it crosses no membrane, so there is almost no selection.
- The **symplast** is the connected cytoplasm of neighbouring cells, joined by plasmodesmata. A substance enters it by crossing one plasma membrane, in a root hair or a cortical cell, and then passes from cell to cell.

Water can also cross cell after cell through their membranes, and in practice it switches between routes.

At the endodermis the apoplastic route is closed. Each endodermal cell has a band in the walls that touch its endodermal neighbours: the **Casparian strip**. It is made mainly of lignin, it fills the pores of the wall, and the plasma membrane is firmly attached to it. Water and ions in the wall can go no further between the cells. They must cross a plasma membrane, if they have not done so already, and so meet its [channels, carriers and pumps](../../physiology/cell-physiology/membrane-transport.md).

On the inner side the ions leave the symplast through transport proteins and enter the dead xylem conduits, which belong to the apoplast again. The strip now works in the other direction: ions accumulated in the stele cannot easily diffuse back through the walls.

## A check: roots can push

If the endodermis is a seal around a compartment into which ions are pumped, the stele should behave as an osmotic cell and take up water even without a pull from the leaves. Suppose the xylem sap holds $40\unit{mol/m^3}$ more dissolved particles than the soil solution. With an ideal barrier at $293\unit{K}$, the [osmotic pressure](../../thermodynamics/open-and-chemical-systems/osmotic-pressure.md) difference is

$$
\Delta\Pi = \Delta c\,RT = 40\times8.314\times293 = 9.7\times10^{4}\unit{Pa} \approx 0.1\unit{MPa},
$$

enough to support at most about $10\unit{m}$ of water when nothing flows. This **root pressure** is observed: sap oozes from the stump of many freshly cut plants, and on humid nights drops of liquid appear at leaf margins (**guttation**). It cannot explain the ascent of water in the tallest trees, and it is small or absent in many species. By day, water is mostly pulled through the root by evaporation from the leaves.

## Common mistakes and limits

- **"The endodermis lets in only what the plant needs."** It imposes a membrane crossing, and membranes are selective but imperfect. Arsenate, for example, enters through phosphate transporters.
- **"The strip blocks all water."** It blocks the path through the wall; water crosses the endodermal cells, largely through aquaporins.
- **"The seal is complete everywhere."** It is not yet formed near the tip, and it can be interrupted where a lateral root breaks through. Older endodermis often adds suberin over the whole cell surface, which reduces uptake. Many roots also form a second barrier of this kind, the exodermis, just beneath the epidermis.
- **"An endodermis exists only in roots."** Some stems and leaves have one too, for example in conifer needles.
- **"Roots absorb through hairs alone."** Other epidermal cells absorb too, and many plants rely heavily on symbiotic fungi.

## Connections

This page applies the three tissue systems of [Plant tissues](plant-tissues.md) to one organ, and uses [osmosis](../../physiology/cell-physiology/osmosis-and-cell-volume.md) to explain root pressure. *Plant mineral nutrition* takes up the ions themselves, their transporters and the partnerships with fungi and bacteria. *Water potential* gives the exact measure of the drive for water, *Transpiration and cohesion-tension* follows it up the xylem, and *Tropisms* explains how the root cap steers growth.
