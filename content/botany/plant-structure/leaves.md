---
id: botany/plant-structure/leaves
title: "Leaves"
summary: "How the layers of a leaf serve light capture and gas exchange, and how leaves adapt to dry, shaded and wet places."
prerequisites: [botany/plant-structure/plant-tissues]
tags: [leaf, mesophyll, gas-exchange, plant-anatomy, adaptation]
aliases: ["Foglia", "Anatomia fogliare", "Mesofillo"]
references:
  - title: "Biology 2e, Leaves"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66599/index.cnxml
    license: CC-BY-4.0
    note: "Checked leaf parts, venation, tissue layers, trichomes, needles, spines, floating and trapping leaves."
  - title: "Leaf"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Leaf
    license: CC-BY-SA-4.0
    note: "Checked palisade layers in sun and shade leaves, stomatal density and side, roles of major and minor veins."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A leaf has to do two things that pull its shape in different directions. To intercept light it helps to be broad and thin. To take in carbon dioxide it must expose a large wet surface to air, and a wet surface exposed to air loses water. The picture to keep in mind is a flat, waterproof envelope with adjustable holes, filled with a green sponge: the envelope limits water loss, the holes admit gas, and the inside of the sponge offers far more absorbing surface than the outside of the leaf.

## The parts of a leaf

A typical leaf has a flat blade, the **lamina**, often joined to the stem by a stalk, the **petiole**. A leaf without a petiole is called sessile. The place on the stem where a leaf is attached is a node, and in flowering plants a bud usually sits in the angle above it. That bud is the best guide to what counts as one leaf: a **compound leaf** has a blade divided into separate leaflets, but the bud is at the base of the whole leaf and not at the base of each leaflet.

The veins are the vascular bundles of the leaf. In most eudicots they form a branching net, while in most monocots, such as grasses, the main veins run side by side along the blade, linked by small cross-veins. The few large veins mainly carry material over long distances and stiffen the blade. The many fine ones are where exchange happens: water leaves the xylem there, and sugar is loaded into the phloem.

## From the upper surface to the lower

A cut across the blade of a common type of eudicot leaf shows the three [tissue systems](plant-tissues.md) in layers.

1. **Upper epidermis.** Usually one layer of flat, transparent cells, with a waxy **cuticle** on the outside. Light passes through; water and gases cross the cuticle only very slowly.
2. **Palisade mesophyll.** One or more layers of tall cells, set upright and packed with chloroplasts. They look tightly packed in a section, but narrow air channels run between them.
3. **Spongy mesophyll.** Irregular cells touching at a few points, with large connected air spaces. These cells also photosynthesise.
4. **Veins.** They run through the mesophyll, with the xylem generally towards the upper side and the phloem towards the lower. A sheath of cells surrounds each bundle.
5. **Lower epidermis.** Again a cutinised layer, interrupted by **stomata**, pores each bordered by two guard cells. In many species, trees above all, most or all of the stomata are on this side.

The upper side is called *adaxial* and the lower *abaxial*, because they face towards and away from the stem axis in the bud.

![On the left, a schematic section of a leaf 240 micrometres thick, drawn to scale: cuticle, upper epidermis, tall palisade cells, rounded spongy cells with air spaces, a vein with xylem above phloem, and a stoma through which carbon dioxide enters. On the right, at the same depths, the computed share of light still unabsorbed, if the mesophyll takes up 90% of the red light (solid) and 75% of the green (dashed) in one pass. More than half of the red light is absorbed in the palisade layer, while green light reaches deeper.](../../../figures/botany/plant-structure/leaf-cross-section-and-light.svg)

## Light: why the palisade is on top

As a first model, treat the mesophyll as a uniform absorber. If each thin slice removes the same fraction of the light that reaches it, the intensity at depth $z$ is

$$I(z) = I_0\, e^{-kz},$$

where $I_0$ is the intensity entering the mesophyll and $k$ is the absorption coefficient, in inverse metres. Suppose a mesophyll $200\unit{\mu m}$ thick absorbs 90% of the red light. Then $e^{-kL} = 0.10$, so $k = \ln(10)/L = 0.0115\unit{\mu m^{-1}}$. At the bottom of a palisade layer $80\unit{\mu m}$ deep the fraction left is $e^{-0.0115 \times 80} = 0.40$: the palisade has taken 60% of the red light in 40% of the thickness.

Chlorophyll absorbs green light more weakly, so more of it reaches the lower cells. With 75% absorbed overall, 57% is left below the palisade. This is why "leaves do not use green light" is wrong: they reflect and transmit more of it than of red or blue, but commonly absorb most of it.

Real leaves depart from this model. The upright palisade cells guide part of the light downwards, and the many boundaries between cells and air in the spongy layer scatter it. Scattered light follows a longer path and has more chances to be absorbed.

## Gas: a worked estimate of what air spaces do

Take a leaf in good light that fixes $A = 15\unit{\mu mol}$ of $\mathrm{CO_2}$ per square metre per second. The gas must diffuse from the stomata through a mesophyll of thickness $L = 200\unit{\mu m}$. For diffusion through a layer, the concentration difference needed is

$$\Delta c = \frac{A\,L}{D},$$

with $D$ the diffusion coefficient. As an upper estimate, let all the gas cross the full thickness.

**Through air spaces.** In air, $D \approx 1.6\times10^{-5}\unit{m^2/s}$. If air fills 30% of the cross-section and the winding of the path lowers the flux by a further factor of 1.5, the effective value is $D \times 0.3/1.5 = 3.2\times10^{-6}\unit{m^2/s}$, and

$$\Delta c = \frac{15\times10^{-6}\times 2.0\times10^{-4}}{3.2\times10^{-6}} = 9.4\times10^{-4}\unit{mol/m^3}.$$

Outside air with 420 parts per million of $\mathrm{CO_2}$ at 25 °C contains about $0.0172\unit{mol/m^3}$. The drop is some 5% of that, a small cost.

**Through a leaf without air spaces.** In water, $D \approx 1.9\times10^{-9}\unit{m^2/s}$. The same flux would need $\Delta c = 1.6\unit{mol/m^3}$, whereas water in equilibrium with outside air holds only about $0.014\unit{mol/m^3}$. The requirement is about 110 times what is available. A solid leaf of this thickness could not work at this rate.

**The last micrometre.** The gas must still dissolve in the wet cell walls and reach the chloroplasts through liquid. For $1\unit{\mu m}$ of water over an area equal to that of the leaf, $\Delta c = 0.0079\unit{mol/m^3}$, 55% of the supply. The way out is more surface. Model the palisade as upright cylinders of radius $r = 10\unit{\mu m}$ and height $h = 80\unit{\mu m}$, one per square of side $p = 22\unit{\mu m}$. The side area of the cells per unit of leaf area is

$$S = \frac{2\pi r h}{p^2} = \frac{2\pi \times 10 \times 80}{22^2} \approx 10.$$

If all that surface were used, the flux through each patch of wall would fall tenfold, and the drop from 55% to about 5% of the supply. The check is that the assumed cells still leave air between them: they fill $\pi r^2/p^2 = 65\%$ of the area, leaving 35% for gas.

The same wet surface evaporates water into the air spaces, and the vapour leaves by the stomata. Water loss is therefore not a flaw that could be sealed off separately: the open path for carbon dioxide is also a path for vapour.

## Leaves in shade, in dry places and in water

Differences between leaves can arise in two ways: inherited differences between species, shaped by natural selection, and adjustments of a single plant while a leaf develops. One tree can show the second kind.

- **Sun and shade.** Leaves that develop in full sun are typically smaller and thicker, with a deeper palisade, often in several layers. Shade leaves are broader and thinner, commonly with one palisade layer. The light model explains the trend. In dim light, deep cells would receive too little to repay their own respiration, so extra thickness costs more than it returns; in strong light those cells gain, and the added cell surface helps to supply carbon dioxide.
- **Dry places.** Plants of dry habitats, or *xerophytes*, often have a thick cuticle, a small leaf area, and stomata sunk in pits or covered by hairs, which hold a layer of still, moist air over the pore. Many conifer needles combine several of these traits, which also matter where soil water is frozen. In most cacti the leaves are reduced to spines and the green stem photosynthesises.
- **Wet places.** Floating leaves, as in water lilies, carry their stomata on the upper side, the one in contact with air, and have large air spaces that keep them afloat. Submerged leaves usually have a very thin cuticle and few or no working stomata, and many are thin or finely divided: with diffusion in water so slow, a short path matters even more.

Other leaves are modified beyond recognition: some tendrils, the scales of buds and of an onion bulb, and the traps of carnivorous plants, which supply nitrogen in poor soils.

## Common mistakes and limits

- **"All leaves have a palisade above and a sponge below."** Many grasses have a nearly uniform mesophyll, and leaves that hang vertically, as in many adult *Eucalyptus*, can have palisade tissue on both sides.
- **"Stomata are on the lower side."** This is frequent, not general: many herbs and grasses have them on both.
- **"The spongy layer only exchanges gas."** It photosynthesises too, with the light the palisade leaves.
- **"Spines and thorns are the same."** Cactus spines are modified leaves; thorns, as in hawthorn, are modified branches.
- The numbers above are orders of magnitude. The estimate leaves out the resistance of the stomata and of the still air at the surface, which are often larger than that of the air spaces, and the resistance of walls and membranes.

## Connections

This page builds on [plant tissues](plant-tissues.md) and on the turgor of the [plant cell wall and vacuole](plant-cell-wall-and-vacuole.md), which keeps a thin blade flat: a wilted leaf is one that has lost it. How guard cells adjust the pores is the subject of *Stomata*, and the pull that evaporation exerts on the water in the xylem is that of *Transpiration and cohesion-tension*. *Phloem transport* follows the sugar out of the leaf.
