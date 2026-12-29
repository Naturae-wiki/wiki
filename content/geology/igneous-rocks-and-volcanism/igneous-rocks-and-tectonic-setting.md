---
id: geology/igneous-rocks-and-volcanism/igneous-rocks-and-tectonic-setting
title: Igneous rocks and tectonic setting
summary: "Which magmas form at ridges, subduction zones, continental rifts and hotspots, and the geochemical signatures that tell them apart."
prerequisites: [geology/igneous-rocks-and-volcanism/classification-of-igneous-rocks, geophysics/solid-earth/plate-tectonics]
tags: [geology, petrology, plate-tectonics, geochemistry, partial-melting]
aliases: [magmatismo e ambienti geodinamici, serie magmatiche]
references:
  - title: Mid-ocean ridge
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mid-ocean_ridge
    license: CC-BY-SA-4.0
    note: "Checked decompression melting, MORB as tholeiitic and poor in incompatible elements, 2.7 km2 of new floor per year, 7 km crust and 19 km3 per year."
  - title: Calc-alkaline magma series
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Calc-alkaline_magma_series
    license: CC-BY-SA-4.0
    note: "Checked the tholeiitic and calc-alkaline trends, the AFM diagram, the role of magnetite and oxidation, and the link with volcanic arcs."
  - title: Magma
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked melting mechanisms, degrees of melting, water contents by setting, incompatible elements and the analyses plotted in the figure."
  - title: Hotspot (geology)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hotspot_(geology)
    license: CC-BY-SA-4.0
    note: "Checked the plume and plate hypotheses, the ongoing debate, and basaltic versus rhyolitic volcanism above hotspots."
  - title: Igneous rock
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Igneous_rock
    license: CC-BY-SA-4.0
    note: "Checked the shares of extrusive rock by setting: 73 percent divergent, 15 percent convergent, 12 percent hotspot."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Volcanoes are not scattered at random. Most follow plate boundaries, and the lavas of the mid-Atlantic, the Andes, East Africa and Hawaii differ in ways that a chemist can recognise from a sample. The reason is that the mantle is normally solid, and each tectonic setting has its own way of making it melt: by lifting it, by wetting it, or by supplying extra heat. The way of melting, the amount of melting and what is added to the source leave marks in the rock. This is useful for the past as well. The plates of a billion years ago have gone, but their basalts and granites remain, and their chemistry helps to say in which setting they formed.

## Three signals to look for

**The degree of melting.** Let $F$ be the fraction of the source that melts. An element with partition coefficient $D = C_\text{solid}/C_\text{melt}$ is shared between melt and residue. If the melt stays in equilibrium with the residue until it is extracted, conservation of mass gives

$$
C_0 = F\,C + (1 - F)\,D\,C \quad\Rightarrow\quad \frac{C}{C_0} = \frac{1}{D + F(1 - D)},
$$

where $C_0$ is the concentration in the source and $C$ that in the melt. An **incompatible** element ($D \ll 1$; potassium, rubidium, barium, the light rare earths) enters the first drops of melt. At $D = 0.01$ it is enriched 25 times for $F = 3\%$ but only 8 times for $F = 12\%$. Small degrees of melting thus give magmas rich in alkalis. Check the limits: at $F = 1$ the melt has the composition of the source, and for $F \to 0$ the enrichment tends to $1/D$.

**The source.** Mantle that has already lost melt is **depleted** in incompatible elements. Mantle that has received fluids, melts or recycled crust is **enriched**.

**The path of crystallisation.** Two series of subalkaline rocks are distinguished. In both, the early silicate crystals are rich in magnesium and poor in iron. In the **tholeiitic** series nothing else removes iron at first, so it rises in the melt before it falls. In the **calc-alkaline** series the magma is more oxidised and usually water-rich. The iron oxide magnetite crystallises early, and iron builds up little or not at all. The **AFM diagram**, a triangle with total alkalis, iron oxides and magnesia at its corners, separates the two paths. Rocks with more alkalis for the same silica belong to the **alkaline** series.

![Left: enrichment of an element in the melt against the degree of melting, for three partition coefficients; grey bands mark the melting degrees quoted for highly alkaline magmas and alkali basalt. Right: AFM diagram with four example analyses, numbered, and sketched paths of the tholeiitic (solid) and calc-alkaline (dashed) series; the paths are schematic](../../../figures/geology/igneous-rocks-and-volcanism/melting-degree-and-afm-diagram.svg)

## Mid-ocean ridges

Where plates part, hot mantle rises to fill the gap. A rising parcel cools by only about $0.3\unit{^\circ C}$ per kilometre, while its melting temperature falls by 3 to $4\unit{^\circ C}$ per kilometre, so it crosses the solidus and begins to melt. This is [decompression melting](origin-of-magma.md). Estimates of $F$ for oceanic magmas range from 3 to 15%.

The product is **mid-ocean ridge basalt** (MORB): tholeiitic, nearly dry (0.1 to 0.2% water by mass) and poor in incompatible elements. Since melting concentrates such elements in the liquid, a melt that is still poor in them must come from a depleted source. Below the lavas the same magma crystallises as gabbro.

**A budget.** Ridges make about $2.7\unit{km^2}$ of sea floor a year. With a crust $7\unit{km}$ thick, that is $19\unit{km^3}$ of igneous rock a year. If $F$ averages 10%, a crust of $7\unit{km}$ needs the melt from a column of mantle about $70\unit{km}$ high. Divergent boundaries supply about 73% of extrusive rock, convergent ones 15% and hotspots 12%. Most of the 73% is out of sight, under water.

## Subduction zones

Here a cold plate sinks, so neither heating nor decompression is the obvious cause. The slab carries water in its minerals. As it goes down, metamorphism releases the water into the hot mantle above. At about $100\unit{km}$ depth peridotite with excess water starts to melt near $800\unit{^\circ C}$, against about $1500\unit{^\circ C}$ when dry. This is flux melting. How much the slab itself melts, and how its material reaches the volcanoes, is still debated.

Arcs erupt basalt, andesite, dacite and rhyolite, commonly calc-alkaline, and their plutons are diorite, granodiorite and granite. The basalts carry 2 to 4% water, one reason why arc volcanoes are often explosive. The chemical mark is selective. Large, weakly charged ions such as potassium, rubidium and barium, which travel easily in watery fluids, are enriched. Niobium and tantalum, which do not, stay low. On a plot of many elements they form a notch, the *negative Nb-Ta anomaly*.

**How wet is the source?** Treat water as perfectly incompatible, $D \approx 0$, so that $C_0 = FC$. A ridge basalt with 0.15% water and $F = 10\%$ needs a source with 0.015%. An arc basalt with 3% water and $F = 15\%$ needs 0.45%, thirty times more. The degrees of melting are assumed, but no plausible choice removes the contrast. Something has added water, and the slab is the evident supplier.

## Continental rifts and hotspots

**Rifts.** When a continent stretches slowly, the thick lithosphere stops the rising mantle at depth and little of it melts. Small $F$ and enriched sources give **alkaline** magmas: alkali basalt, basanite, nephelinite, trachyte. Basalts and rhyolites often occur together with few intermediate rocks, partly because hot basalt melts the crust. Ol Doinyo Lengai, in the Tanzanian part of the East African rift, is the only active volcano known to erupt carbonatite, a lava of carbonates. If stretching continues, melting increases and the basalts approach MORB.

**Hotspots.** Hawaii is thousands of kilometres from the nearest plate boundary; Iceland lies on one but makes unusually much magma. **Ocean island basalts** can be tholeiitic or alkaline, and are in general richer in incompatible elements than MORB, so they sample another part of the mantle. In the leading hypothesis, plumes of hot rock rise from great depth. A rival view holds that stretching of the plate lets melt escape from shallow, not especially hot mantle. The question is not settled; see [hotspots and large igneous provinces](hotspots-and-large-igneous-provinces.md). Under a continent, as at Yellowstone, the basalt melts the crust and produces rhyolite.

## Summary and use

| Setting | Main cause of melting | Typical rocks | Signature |
|---|---|---|---|
| ridge | decompression | MORB, gabbro | dry, depleted |
| subduction zone | added water | andesite, granodiorite | wet, oxidised, low Nb and Ta |
| continental rift | decompression, small $F$ | alkali basalt, trachyte, rhyolite | alkaline, enriched |
| hotspot | excess heat or extension (debated) | ocean island basalt | enriched, no Nb-Ta notch |

To study an old lava, geologists first reject altered samples. They then use elements that weathering and metamorphism hardly move, such as titanium, zirconium, niobium and the rare earths, and compare them with modern rocks of known setting. The ratio of two elements with equally small $D$ is most useful, because melting and crystallisation hardly change it: it is inherited from the source.

## Common mistakes and limits

- **"Friction on the slab melts it and feeds the arc."** The slab is the coldest object at that depth; the mantle wedge above it does most of the melting.
- **Equating rock and setting.** Andesite also occurs in Iceland, and tholeiites occur at ridges, on hotspots and in arcs. Signatures are statistical.
- **Forgetting the crust.** A basalt that has [assimilated](magmatic-differentiation.md) continental crust takes on low niobium and can imitate an arc.
- **Confusing the setting of the melting with that of the source.** Mantle modified by an old subduction zone can melt much later in a rift.

## Connections

The settings are described in [mid-ocean ridges and seafloor spreading](../tectonics-and-mountain-building/mid-ocean-ridges-and-seafloor-spreading.md), [volcanic arcs and back-arc basins](../tectonics-and-mountain-building/volcanic-arcs-and-back-arc-basins.md) and [continental rifting](../tectonics-and-mountain-building/continental-rifting.md). They build on [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md) and use the names from the [classification of igneous rocks](classification-of-igneous-rocks.md).
