---
id: geology/minerals/clay-minerals
title: "Clay minerals"
summary: "Sheet silicates such as kaolinite, illite and smectite: layer structures, swelling, cation exchange and their origin by weathering."
prerequisites: [geology/minerals/silicate-mineral-structures]
tags: [clay, sheet-silicates, cation-exchange, weathering, soil]
aliases: ["minerali argillosi", "minerali delle argille", "fillosilicati argillosi"]
references:
  - title: "Clay mineral"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Clay_mineral
    license: CC-BY-SA-4.0
    note: "Checked: 1:1 and 2:1 layers, groups, layer spacings and exchange capacities (table; its spacings are in angstroms, not nanometres), detection on Mars."
  - title: "Smectite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Smectite
    license: CC-BY-SA-4.0
    note: "Checked: substitutions and layer charge, sodium against calcium swelling, collapse with potassium, origin from basalt and volcanic glass, bentonite uses."
  - title: "Cation-exchange capacity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cation-exchange_capacity
    license: CC-BY-SA-4.0
    note: "Checked: definition and units, permanent and pH-dependent charge, measurement by displacement, mean values for US soil orders."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Wet clay can be shaped by hand, some clay soils crack open in summer and heave in winter, and a clayey soil keeps potassium and calcium that rain would wash out of sand. All three facts have one root. Clay minerals are stacks of silicate layers about a nanometre thick, the crystals are tiny, and most of the layers carry a small negative electric charge. Water and dissolved ions therefore meet an enormous, charged surface. What differs from one clay mineral to another is how firmly the layers are held together, and this decides whether water can get between them.

## Two kinds of sheet, two kinds of layer

Clay minerals are hydrous sheet silicates, mostly aluminium-bearing, and their individual crystals are typically smaller than about $4\unit{\mu m}$. The word *clay* is also used for a grain size and for a plastic, fine-grained material. A clay in that sense may contain fine quartz, calcite or feldspar as well.

The structure is built from two sheets:

- In the **tetrahedral sheet** (T) each silicon sits among four oxygens and shares three of them with its neighbours, as in every [sheet silicate](silicate-mineral-structures.md). The free fourth oxygens all point to the same side.
- In the **octahedral sheet** (O) a small cation, usually $\mathrm{Al^{3+}}$ or $\mathrm{Mg^{2+}}$, sits among six oxygens or hydroxyl groups.

The free oxygens of the T sheet also belong to the O sheet, so the two are joined by strong bonds into one **layer**. One T and one O make a **1:1 layer**; an O sheet between two T sheets makes a **2:1 layer**. The distance from one layer to the same point of the next is the **basal spacing** $d$.

![Left: stacks of layers in four clay minerals, with vertical distances to scale; triangles are tetrahedral sheets, bars are octahedral sheets, and the numbers are basal spacings in nanometres. In smectite, cations (filled) and water (open) lie between the layers, and the spacing changes with humidity. Right: typical cation-exchange capacities. Horizontal sizes and positions of ions are schematic](../../../figures/geology/minerals/clay-layer-structures.svg)

| Mineral | Layer | What joins the layers | $d$ ($\mathrm{nm}$) |
|---|---|---|---|
| Kaolinite, $\mathrm{Al_2Si_2O_5(OH)_4}$ | 1:1, neutral | hydrogen bonds | 0.7 |
| Illite | 2:1, charged | potassium ions without water | 1.0 |
| Smectite (montmorillonite and others) | 2:1, weakly charged | hydrated $\mathrm{Na^+}$, $\mathrm{Ca^{2+}}$ | 1.0 to 1.8 |
| Vermiculite | 2:1, charged | hydrated $\mathrm{Mg^{2+}}$ | 1.0 to 1.4 |
| Chlorite | 2:1, charged | a positive octahedral sheet | 1.4 |

In many natural clays, layers of different kinds are stacked in one crystal. Mixed-layer illite-smectite is a common example.

## Where the charge comes from

A layer with $\mathrm{Si^{4+}}$ in every tetrahedron and $\mathrm{Al^{3+}}$ in the right number of octahedra is neutral. When the crystal grows, an ion of similar size but lower charge may take one of these places: $\mathrm{Al^{3+}}$ for $\mathrm{Si^{4+}}$, or $\mathrm{Mg^{2+}}$ for $\mathrm{Al^{3+}}$. Each such [substitution](solid-solution-in-minerals.md) leaves one unit of negative charge that the layer cannot cancel by itself. This is a **permanent charge**, fixed when the crystal formed and independent of the surrounding water. Cations between the layers balance it.

A second contribution comes from the broken edges of the crystals, where hydroxyl groups lose $\mathrm{H^+}$. This part is a **variable charge** and becomes more negative as the pH rises. In kaolinite, whose layers are almost neutral, it is the main source.

Interlayer cations that keep their shell of water molecules are held only by electrostatic attraction, so others can replace them. The amount of replaceable positive charge per mass is the **cation-exchange capacity** (CEC), measured in $\mathrm{cmol_c/kg}$, centimoles of *charge* per kilogram. A capacity of $10\unit{cmol_c/kg}$ can hold $10\unit{cmol}$ of $\mathrm{Na^+}$ per kilogram but only $5\unit{cmol}$ of $\mathrm{Ca^{2+}}$.

**Example: predicting a CEC.** Take a sodium montmorillonite with one third of a charge per formula unit, $\mathrm{Na_{0.33}(Al_{1.67}Mg_{0.33})Si_4O_{10}(OH)_2}$. Its molar mass is $367\unit{g/mol}$, so

$$
\mathrm{CEC} = \frac{0.33\unit{mol}}{0.367\unit{kg}} = 0.90\unit{mol/kg} = 90\unit{cmol_c/kg} .
$$

The typical measured value for smectite is about $85$. The formula of the crystal explains the behaviour of the soil.

The same calculation for the mica muscovite, $\mathrm{KAl_2(AlSi_3O_{10})(OH)_2}$, gives $251\unit{cmol_c/kg}$, far more than mica or illite can exchange. More charge does not mean more exchange. Potassium holds little water and fits closely between two layers. The strong charge then clamps the layers shut, and most of the ions inside illite are out of reach. That is why its CEC is only about $25$.

## Swelling, step by step

1. In dry smectite the layers touch, with cations between them, and $d$ is close to $1.0\unit{nm}$.
2. Water molecules enter because they are attracted to the cations. The layer charge is low, so the attraction pulling the layers together is too weak to keep them out.
3. One, two or more sheets of water form and $d$ grows in steps. The solid gets thicker while its layers stay intact.
4. The process reverses on drying. The clay shrinks and cracks.

The interlayer cation controls how far this goes. Sodium smectite swells much more than calcium smectite, and potassium tends to collapse the layers.

**How much water is that?** The layer of the formula above covers an area of about $0.234\unit{nm^2}$ per formula unit (half a cell of $0.52\times0.90\unit{nm}$). One kilogram contains $1000/367 = 2.72\unit{mol}$ of formula units, so the total area of the layers is

$$
A = 2.72\times6.02\times10^{23}\times0.234\times10^{-18} = 3.8\times10^5\unit{m^2} .
$$

Counting both faces, that is about $770\unit{m^2}$ for each gram. If $d$ grows from $1.0$ to $1.8\unit{nm}$, the added volume is $3.8\times10^5\times0.8\times10^{-9} = 3.1\times10^{-4}\unit{m^3}$, about $0.3\unit{kg}$ of water per kilogram of clay, taking the ordinary density of water. The crystal becomes $80\%$ thicker. A real soil heaves less, because it is only partly smectite and has pores that absorb some of the change.

## Origin by weathering

Clay minerals need water to form. Feldspars and dark silicates crystallised at high temperature and are out of equilibrium at the surface. Water made slightly acid by dissolved carbon dioxide attacks them. For potassium feldspar the overall reaction can be written

$$
\mathrm{2\,KAlSi_3O_8 + 2\,CO_2 + 11\,H_2O \rightarrow Al_2Si_2O_5(OH)_4 + 4\,H_4SiO_4 + 2\,K^+ + 2\,HCO_3^-} .
$$

Potassium and two thirds of the silicon leave in solution; aluminium, which is nearly insoluble at ordinary pH, stays behind as kaolinite. With molar masses of $278.3$ and $258.2\unit{g/mol}$, $100\unit{kg}$ of feldspar leave $46\unit{kg}$ of kaolinite.

The product depends on how thoroughly the water flushes the rock. Strong leaching removes most cations and much silica and favours kaolinite. Where silica, magnesium and calcium remain available, as in weathering basalt or volcanic ash, smectite can form. *Bentonite*, a smectite-rich rock, comes largely from altered volcanic ash. Hydrothermal water also makes clays, and during deep burial smectite turns gradually into illite by taking up potassium.

## How clay minerals are identified

The crystals are too small for ordinary optical study, so the standard tool is X-ray diffraction. By [Bragg's law](../../condensed-matter-physics/crystal-structure/bragg-and-laue-diffraction.md), $2d\sin\theta=\lambda$. With $\lambda = 0.154\unit{nm}$, spacings of $0.7$, $1.0$ and $1.4\unit{nm}$ give first peaks at $2\theta = 12.6^\circ$, $8.8^\circ$ and $6.3^\circ$. Smectite is recognised by a test: after exposure to ethylene glycol vapour its peak moves to a larger spacing, while those of illite and kaolinite stay where they were. Infrared spectra taken from orbit, and X-ray diffraction on board the Curiosity rover, reveal clays on Mars, evidence that rock and water reacted there.

## Common mistakes and limits

- **"Clay is a mineral."** It is a family of minerals, a material and a size class. Say which one is meant.
- **"All clays swell."** Kaolinite and illite hardly do. The hazard comes mainly from smectites.
- **"Clay particles are glued by their negative charge."** Like charges repel. Cations between the layers hold them together.
- **Treating a CEC as a constant.** It depends on pH and method. Organic matter also exchanges cations: averages for soils of the United States run from $3.5\unit{cmol_c/kg}$ in strongly leached Ultisols to $128$ in organic Histosols.
- **Using ideal formulas as analyses.** Real clays vary in composition, even within one crystal.

## Connections

The layers are those of [silicate mineral structures](silicate-mineral-structures.md), and illite is close to the micas described under [ferromagnesian silicates](ferromagnesian-silicates.md). Their production is part of [chemical weathering](../weathering-and-sedimentary-rocks/chemical-weathering.md); their exchangeable ions matter for [soil formation](../weathering-and-sedimentary-rocks/soil-formation-and-soil-profiles.md). Buried clay becomes the main ingredient of [shale](../weathering-and-sedimentary-rocks/clastic-sedimentary-rocks.md). For engineers, the slow squeezing of water out of clay is the subject of [consolidation](../../structural-engineering/geotechnical-and-hydraulic-engineering/consolidation-of-clay.md).
