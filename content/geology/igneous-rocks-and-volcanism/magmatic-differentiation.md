---
id: geology/igneous-rocks-and-volcanism/magmatic-differentiation
title: Magmatic differentiation
summary: "How one parent magma yields many rock types by fractional crystallisation, assimilation of wall rock and magma mixing."
prerequisites: [geology/igneous-rocks-and-volcanism/bowens-reaction-series]
tags: [geology, petrology, fractional-crystallisation, geochemistry, magma-mixing]
aliases: [differenziazione magmatica, cristallizzazione frazionata]
references:
  - title: Igneous differentiation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Igneous_differentiation
    license: CC-BY-SA-4.0
    note: "Checked primary, primitive and parental melts, cumulates, assimilation, replenishment and mixing, and the use of trace elements and isotopes."
  - title: Fractional crystallization (geology)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fractional_crystallization_(geology)
    license: CC-BY-SA-4.0
    note: "Checked the definition, crystal removal, enrichment of incompatible elements and the role of water, pressure and oxygen fugacity."
  - title: Rayleigh fractionation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rayleigh_fractionation
    license: CC-BY-SA-4.0
    note: "Checked the power law and its assumptions: continuous removal and a constant fractionation factor."
  - title: Magma
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked the oxide analyses, liquidus temperatures of gabbro and granite, Bowen's 1915 settling experiments and incompatible elements."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A single volcano may erupt dark basalt, grey andesite and pale rhyolite. It is not necessary to melt a different source for each. When a magma cools, the crystals that form do not have the composition of the liquid. If crystals and liquid are then separated, both are different from the original magma. Repeat this and one parent can give a whole family of rocks. Freezing salt water does something similar: the ice is nearly pure, and the remaining brine grows saltier. **Magmatic differentiation** is the general name for the processes that change the bulk composition of a magma. Crystallisation is the main one, but magmas also digest the rocks around them and mix with each other.

## Some definitions

- A **primary magma** is the liquid as it left its melted source. If it came from the mantle and is still nearly unchanged it is called **primitive**. Such magmas rarely reach the surface unaltered.
- A **parental magma** is one from which a set of related rocks can be derived. It need not be primary.
- A **magma series** is the sequence of compositions, usually with increasing silica, produced from a parent. The path followed by the liquid is its **liquid line of descent**.
- A **cumulate** is a rock made of crystals that collected out of a magma. Its composition is that of the crystals and not that of any liquid.

## Fractional crystallisation

[Bowen's reaction series](bowens-reaction-series.md) gives the order in which minerals appear. If the crystals stay in contact with the melt and react with it, the process is **equilibrium crystallisation**, and the final rock has the composition of the starting magma. If they are removed, it is **fractional crystallisation**. Olivine, the first mineral in many basalts, is rich in magnesium and poorer in silica than the melt. Taking it out therefore lowers the magnesium and raises the silica of what remains. Later pyroxene, plagioclase and iron oxides take calcium, aluminium and iron. A gabbroic magma that starts to crystallise near $1200\unit{^\circ C}$ can leave a small residue of granitic melt that stays liquid down to about $700\unit{^\circ C}$.

In 1915 Norman L. Bowen showed by experiment that olivine and pyroxene crystals sink through silicate melt. How fast? The [Stokes](../../fluid-dynamics/viscous-fluids/stokes-flow.md) speed of a sphere of radius $a$ is

$$
v = \frac{2\,\Delta\rho\,g\,a^2}{9\,\eta} .
$$

For an olivine with $a = 1\unit{mm}$, $\Delta\rho = 600\unit{kg/m^3}$ and basalt of viscosity $\eta = 50\unit{Pa\,s}$, $v = 2.6\times10^{-5}\unit{m/s}$, about $2\unit{m}$ per day. In a hot rhyolite with $\eta = 10^5\unit{Pa\,s}$ it is only $0.4\unit{m}$ per *year*, before counting any yield stress. Gravity settling is thus efficient mainly in basic magmas. Crystals can also be left behind on the walls and floor, or the liquid can be squeezed out of a crystal mush.

## Trace elements: the Rayleigh law

Elements present at the level of parts per million do not form minerals of their own; they are shared between crystals and melt. The **partition coefficient** is $D = C_\text{solid}/C_\text{melt}$, averaged over the minerals that are forming. If $D > 1$ the element is **compatible** (nickel in olivine). If $D \ll 1$ it is **incompatible**: potassium, rubidium and barium are examples in most basalts.

Let the melt have mass $M$ and contain a mass $m = CM$ of the element. Removing a mass $\dd M < 0$ as crystals changes $m$ by $\dd m = DC\,\dd M$. Since $\dd m = C\,\dd M + M\,\dd C$,

$$
M\,\dd C = (D - 1)\,C\,\dd M \quad\Rightarrow\quad \frac{\dd C}{C} = (D-1)\frac{\dd M}{M} .
$$

With constant $D$, and $F$ the fraction of melt remaining, integration from $F = 1$ gives

$$
\frac{C}{C_0} = F^{\,D-1} .
$$

This is the **Rayleigh fractionation law**, the same as for the isotopes of water in rain clouds. Check: at $D = 1$ nothing changes. At $D = 0$, $C = C_0/F$: all the element stays in a shrinking liquid. With half the magma crystallised, an element with $D = 0$ has doubled, while one with $D = 5$ has fallen to $0.5^4 = 6\%$ of its initial value.

![Left: concentration in the remaining melt for four partition coefficients, from the Rayleigh law. Right: the same process for one incompatible (D = 0) and one compatible element (D = 5); crystallisation follows the solid curve, labelled with the percentage crystallised, while mixing the parent with the melt left after 80 percent crystallisation gives the dashed straight line](../../../figures/geology/igneous-rocks-and-volcanism/fractionation-and-mixing-trends.svg)

## Example: can this basalt give this rhyolite?

Take two published analyses, used here only as an exercise, since they are not from the same volcano. A tholeiitic basalt has 53.8% $\mathrm{SiO_2}$, 4.1% $\mathrm{MgO}$ and 1.5% $\mathrm{K_2O}$; a rhyolite has 73.2%, 0.4% and 4.1%. If potassium stayed entirely in the melt,

$$
F = \frac{C_0}{C} = \frac{1.5}{4.1} = 0.37 .
$$

At most about 37% of the basalt could become rhyolite; any potassium entering the crystals makes the yield smaller. What must the removed solid look like? By conservation of mass, for each oxide $C_\text{solid} = (C_0 - FC)/(1 - F)$. This gives 42.6% $\mathrm{SiO_2}$, 6.2% $\mathrm{MgO}$, 13.8% $\mathrm{Al_2O_3}$, 11.7% $\mathrm{CaO}$ and about 17% iron oxides. That is a possible mixture of plagioclase, pyroxene, olivine and iron-titanium oxides, so the hypothesis survives this test. A negative oxide would have ruled it out.

The answer also raises a field question: for every tonne of rhyolite there should be at least $0.63/0.37 = 1.7$ tonnes of dense cumulate at depth.

## Open systems: assimilation, replenishment and mixing

**Assimilation.** Hot magma can melt and absorb its walls. The heat must come from somewhere, and most of it comes from crystallisation. With round values assumed for silicate rocks, a specific heat of $1200\unit{J/(kg\,K)}$ and a latent heat of $3\times10^5\unit{J/kg}$ for crust and $4\times10^5\unit{J/kg}$ for basalt, warming $1\unit{kg}$ of crust by $600\unit{K}$ and melting it takes about $1.0\times10^6\unit{J}$. Dividing by the heat released per kilogram of basalt crystallised, some $2.5\unit{kg}$ of crystals must form for each kilogram digested, if the magma does not cool. Assimilation therefore goes together with crystallisation, and warm crust is easier to assimilate than cold.

**Replenishment.** Fresh hot magma enters a chamber, resets the liquid line of descent and can redissolve crystals. Zoned crystals with corroded inner surfaces record it.

**Mixing.** Two magmas combine. If a fraction $x$ comes from B, every element obeys

$$
C_\text{mix} = (1-x)\,C_\text{A} + x\,C_\text{B},
$$

so mixtures of two end members lie on a straight line in a plot of one element against another. **Test:** to make an andesite with 60.0% $\mathrm{SiO_2}$ from the two magmas above needs $x = 0.32$. This predicts 2.3% $\mathrm{K_2O}$ and 2.9% $\mathrm{MgO}$; a typical andesite has 0.9% and 3.9%. That andesite is not a mixture of these two, although mixing of other end members is considered one of the main ways to make intermediate rocks.

## Reading the evidence

Several lines are combined, since one plot rarely decides.

- **Fields and textures:** layered intrusions with cumulates at the base; dark blobs of basalt enclosed in granite, which suggest magmas that met and mingled.
- **Element plots:** curved trends suggest crystallisation, straight ones mixing.
- **Isotopes:** crystals and melt take practically the same proportions of heavy radiogenic isotopes, so crystallisation leaves $\mathrm{^{87}Sr/^{86}Sr}$ unchanged. If the ratio changes with silica, material from another source has been added.

## Common mistakes and limits

- **"More silica means it is more differentiated from mantle magma."** Melting the crust also makes granite directly.
- **Reading a cumulate as a liquid.** A rock of pure olivine does not prove that a melt of that composition existed.
- **Using one $D$ for ever.** It changes with minerals, temperature and melt composition, so the law is applied in steps.
- **Assuming a big tank of liquid.** Much magma may be stored in crystal-rich mush, where the liquid moves through the crystals.

## Connections

The products are named in the [classification of igneous rocks](classification-of-igneous-rocks.md), and different series characterise different [tectonic settings](igneous-rocks-and-tectonic-setting.md). Falling temperature and rising silica increase [viscosity](magma-properties-and-viscosity.md). The final water-rich residues feed pegmatites and [hydrothermal systems](../resources/hydrothermal-systems.md).
