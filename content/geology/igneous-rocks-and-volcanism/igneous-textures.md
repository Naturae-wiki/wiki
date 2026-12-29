---
id: geology/igneous-rocks-and-volcanism/igneous-textures
title: Igneous textures
summary: "Phaneritic, aphanitic, porphyritic, glassy and vesicular textures and what they record about cooling rate and degassing."
prerequisites: [geology/igneous-rocks-and-volcanism/origin-of-magma]
tags: [geology, petrology, igneous-rocks, crystallisation, cooling]
aliases: [tessiture delle rocce ignee, strutture delle rocce magmatiche]
references:
  - title: Igneous textures
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Igneous_textures
    license: CC-BY-SA-4.0
    note: "Checked the main texture types, their definitions, example rocks and the cooling histories usually assigned to them."
  - title: Texture (geology)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Texture_(geology)
    license: CC-BY-SA-4.0
    note: "Checked vesicular and pegmatitic textures, crystal shapes, resorbed margins, spinifex growth and the role of nucleation rate."
  - title: Porphyritic
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Porphyritic
    license: CC-BY-SA-4.0
    note: "Checked phenocrysts and groundmass, two-stage cooling, the 2 mm size and the occurrence in both intrusive and extrusive rocks."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Break a piece of granite and you see pink, white and black crystals a few millimetres across. Break a piece of rhyolite, which can have the same chemical composition, and you see an even, pale surface with perhaps a few crystals in it. The difference lies in history and not in ingredients. The granite had thousands of years to crystallise, the rhyolite perhaps days. The **texture** of an igneous rock is the size, shape and arrangement of its crystals, glass and holes. It is a record of how the magma cooled and how it lost its gas, and it can be read with a hand lens.

## The main textures

- **Phaneritic:** the crystals can be told apart with the naked eye. Typical of intrusive rocks such as granite, diorite and gabbro.
- **Aphanitic:** crystals are present but too small to see without a microscope. Typical of lavas such as basalt, andesite and rhyolite.
- **Porphyritic:** two clearly different sizes. Large **phenocrysts**, often $2\unit{mm}$ or more, sit in a finer **groundmass**. The groundmass can be glassy, aphanitic or even phaneritic, so both lavas and granites can be porphyritic.
- **Glassy:** few or no crystals. The melt became rigid with the disorder of a liquid. Obsidian is the usual example.
- **Vesicular:** full of rounded holes, the **vesicles**, left by gas bubbles. Pumice and scoria are strongly vesicular.

Two more names complete the usual list. **Pegmatitic** rocks have very large crystals, from centimetres to metres. **Pyroclastic** rocks are made of fragments thrown out by explosive eruptions, and are treated with [pyroclastic deposits](pyroclastic-deposits.md).

These words describe one rock from different sides, so they combine: a lava can be a vesicular porphyritic basalt with a glassy groundmass.

![Sketches of the five textures, as in a small field of view; not to a common scale. White rectangles are phenocrysts, white circles are vesicles, and the lines in the glass suggest flow banding](../../../figures/geology/igneous-rocks-and-volcanism/igneous-texture-sketches.svg)

## Why crystal size depends on cooling

A crystal needs two steps. First a **nucleus**, a cluster of atoms large enough to survive, must form by chance. Then it grows by adding atoms from the melt. The first step needs **supercooling**: the melt must be below the temperature at which the mineral would be in equilibrium with it. The reason is the energy cost of the new surface, worked out for metals in [phase transformation kinetics](../../materials-engineering/microstructure-and-metals/phase-transformation-kinetics.md).

Both rates are zero at equilibrium, rise with supercooling, and fall again when the melt is so cold and viscous that atoms can hardly move. In general the growth rate peaks at a smaller supercooling than the nucleation rate. This gives three regimes.

1. **Slow cooling.** The melt stays just below equilibrium. Few nuclei form and they grow easily: large crystals.
2. **Fast cooling.** The melt reaches strong supercooling before much has crystallised. Nuclei appear everywhere and compete for space: small crystals.
3. **Quenching.** The melt passes through both peaks before anything can happen and freezes to glass. This is easier for silica-rich melts, because their [viscosity](magma-properties-and-viscosity.md) is high.

**An estimate of grain size.** Let $G$ be the growth speed, in $\mathrm{m/s}$, and $J$ the number of nuclei formed per unit volume and time, in $\mathrm{m^{-3}\,s^{-1}}$, both taken as constant. When crystals of size $d$ fill the rock, each occupies about $d^3$ and has grown for a time of about $d/G$. In that volume and time about one nucleus must have formed:

$$
J\,d^3\,\frac dG \approx 1 \quad\Rightarrow\quad d \approx \left(\frac GJ\right)^{1/4} .
$$

The units check: $G/J$ is in $\mathrm{m^4}$. The fourth root says that the size changes slowly. To make grains 100 times finer at the same $G$, the nucleation rate must rise $10^8$ times. That is possible, because nucleation depends extremely steeply on supercooling.

## How long does cooling take?

Rock conducts heat badly. A body of thickness $L$ surrounded by cold rock cools in a time of order

$$
t \approx \frac{(L/2)^2}{\kappa},
$$

where $\kappa \approx 10^{-6}\unit{m^2/s}$ is the thermal diffusivity of rock (written $D$ on the page about the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md)).

- A dike $1\unit{m}$ thick: $2.5\times10^5\unit{s}$, about 3 days.
- A pluton $2\unit{km}$ thick: $10^{12}\unit{s}$, about 30,000 years.

Thickness enters squared, so a body 2000 times thicker takes four million times longer. A crystal of $5\unit{mm}$ in the pluton needs an average growth of only $5\times10^{-15}\unit{m/s}$, about ten atomic diameters per week. A crystal of $0.1\unit{mm}$ in the dike must have grown at least at $4\times10^{-10}\unit{m/s}$, almost $10^5$ times faster. These are lower limits, because growth need not last for the whole cooling time. They also ignore the latent heat and the heat carried by circulating groundwater, which act in opposite directions.

![Left: schematic growth and nucleation rates against supercooling; the scales are arbitrary. Right: order-of-magnitude time for a sheet of magma to cool by conduction, for a thermal diffusivity of one square millimetre per second](../../../figures/geology/igneous-rocks-and-volcanism/crystal-size-and-cooling-time.svg)

**Evidence in the field.** Many dikes have a **chilled margin**: a fine-grained or glassy border a few centimetres wide against the cold wall, and coarser rock towards the centre. The composition is nearly the same across the dike, so it is the cooling rate that changed.

## Two stages, and shapes

The usual reading of a porphyritic lava is a two-stage history. Phenocrysts grew slowly at depth; then the magma rose or erupted and the rest crystallised quickly. Cooling is not the only possible cause of the second stage. When a wet magma rises, it loses water, the crystallisation temperature goes up, and the melt finds itself supercooled without having cooled.

Shapes give more detail. A crystal with its own faces is **euhedral**: it grew freely in liquid, so it is usually early. One without faces is **anhedral**: it filled the space that was left, like most quartz in granite. Rounded or embayed phenocrysts were partly dissolved, for example when hotter magma arrived. Skeletal and needle-like crystals, such as the olivine blades of the *spinifex* texture in komatiites, are usually read as a sign of growth at strong supercooling.

## Holes: the record of gas

Dissolved water comes out as bubbles when the pressure falls. How much space can it take? Consider $1\unit{kg}$ of rhyolite melt with only 0.5% of water by mass, at $850\unit{^\circ C}$ and $10^5\unit{Pa}$. By the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) steam then has a density of

$$
\rho_g = \frac{pM}{RT} = \frac{10^5\times0.018}{8.314\times1123} = 0.19\unit{kg/m^3} .
$$

The $5\unit{g}$ of steam would fill $0.026\unit{m^3}$, against $0.00044\unit{m^3}$ for the melt: 98% of the volume. Real pumice contains less gas than this, because bubbles connect and leak, or the foam breaks into ash. A glass of density $2250\unit{kg/m^3}$ floats on water once its closed vesicles exceed 56% of the volume, which is why much pumice floats.

A lava that has lost its gas before freezing is dense, so vesicles say how much gas was trapped and not how much there was. In a flow they are often concentrated near the top. Vesicles later filled by minerals are called **amygdales**.

## Common mistakes

- **"Large crystals always mean slow cooling."** Pegmatites are the counterexample: their size is attributed largely to abundant water and other fluxes, which hinder nucleation and speed up diffusion. Some pegmatite sheets are thin and cooled quickly.
- **"Fine-grained means volcanic."** Thin dikes and sills are intrusive and often aphanitic, and the centre of a thick lava flow can be fairly coarse.
- **Taking glass for a type of composition.** Basalt also gives glass where water quenches it.
- **Confusing texture with rock name.** Granite and rhyolite share a composition; texture separates them.

## Connections

Texture and composition together give the [classification of igneous rocks](classification-of-igneous-rocks.md). The shapes of the bodies that cool slowly are described in [igneous intrusions](igneous-intrusions.md). Phenocrysts that sink or are left behind change the composition of the melt, as explained in [magmatic differentiation](magmatic-differentiation.md).
