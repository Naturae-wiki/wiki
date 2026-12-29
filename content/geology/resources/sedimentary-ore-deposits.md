---
id: geology/resources/sedimentary-ore-deposits
title: "Placer and sedimentary ore deposits"
summary: "Gold and tin placers, banded iron ores, bauxite and laterites, and other ores made by surface processes."
prerequisites: [geology/resources/ore-deposits, geology/weathering-and-sedimentary-rocks/chemical-weathering]
tags: [ore-deposits, placer, bauxite, laterite, iron-ore]
aliases: ["giacimenti alluvionali (placer)", "giacimenti sedimentari", "bauxiti e lateriti"]
references:
  - title: "Placer deposit"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Placer_deposit
    license: CC-BY-SA-4.0
    note: "Checked: requirements of density, hardness and stability, types of placer, trap sites, minerals mined, Witwatersrand output of over 1.5 billion ounces."
  - title: "Laterite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Laterite
    license: CC-BY-SA-4.0
    note: "Checked: formation by leaching, wet and dry seasons, low relief, bauxite composition of 45-60 per cent alumina, nickel laterites with 70 per cent of land-based nickel, dispute over the name."
  - title: "Bauxite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bauxite
    license: CC-BY-SA-4.0
    note: "Checked: minerals, density of 2.7 g/cm3, discovery by Berthier in 1821, lateritic and karst bauxites, drainage, main producers, depth of 1-20 m, gallium."
  - title: "Banded iron formation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Banded_iron_formation
    license: CC-BY-SA-4.0
    note: "Checked: typical 30 per cent iron, share of world reserves, weathered hematite and goethite ores, start of mining of the unenriched rock by 1956."
  - title: "Ore genesis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ore_genesis
    license: CC-BY-SA-4.0
    note: "Checked: surficial processes, channel iron deposits of the Pilbara, mineral sands, sedimentary exhalative lead and zinc, phosphorites, uranium in carbon-bearing sediments."
  - title: "Evaporite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Evaporite
    license: CC-BY-SA-4.0
    note: "Checked: order of precipitation from sea water, with gypsum at about 20 per cent and halite at 10 per cent of the original water."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A gold miner with a pan swirls gravel in water until the light grains wash over the rim and a few yellow specks stay behind. Rivers and beaches do the same work on a larger scale. Rain does something similar with chemistry: over long times it dissolves most of a rock and leaves the least soluble elements at the surface. Both are ways of making ore without magma or hot water. The surface concentrates metals in three ways: by **sorting** grains, by **leaving a residue** after leaching, and by **precipitating** minerals from water.

The general idea of an [ore deposit](ore-deposits.md) applies here too. An element must be enriched far above its average content in rocks, enough to repay mining. Deposits made at the surface have an advantage: many are shallow and easily broken.

## Placers: sorting by density

A **placer** is a concentration of heavy, resistant minerals made by moving water, waves or wind. Three properties are needed:

- **density** clearly above that of quartz, $2650\unit{kg/m^3}$, the most common grain in sand;
- **chemical stability**, so that the mineral survives [weathering](../weathering-and-sedimentary-rocks/chemical-weathering.md);
- **toughness**, so that it is not ground to dust. Diamond and zircon are hard. Gold is soft, but it bends instead of breaking.

Typical placer minerals are native gold, platinum metals, cassiterite ($\mathrm{SnO_2}$, the main tin ore), ilmenite and rutile (titanium), zircon, monazite (rare earths and thorium) and diamond. They are often found in *black sand*, darkened by magnetite and ilmenite.

**Why density sorts so well.** A grain settles at the speed where its weight in water equals the drag. For small grains the drag follows [Stokes' law](../../fluid-dynamics/viscous-fluids/stokes-flow.md) and the speed is proportional to $(\rho_s - \rho_w)D^2$, where $\rho_s$ and $\rho_w$ are the densities of grain and water and $D$ is the diameter. For large grains in turbulent flow it is proportional to $\sqrt{(\rho_s - \rho_w)D}$. A quartz grain ($q$) and a heavy grain ($h$) that settle together therefore satisfy

$$
\frac{D_q}{D_h} = \left(\frac{\rho_h - \rho_w}{\rho_q - \rho_w}\right)^{n},\qquad n = \tfrac12\ \text{(small)},\quad n = 1\ \text{(large)}.
$$

For pure gold, $\rho = 19\,300\unit{kg/m^3}$, the ratio is $\sqrt{18\,300/1650} = 3.3$ for fine grains and $11$ for coarse ones. For cassiterite, about $7000\unit{kg/m^3}$, it is $1.9$ and $3.6$. With a formula valid between the two limits, gold of $1.0\unit{mm}$ settles with quartz pebbles of $10\unit{mm}$.

![Left: calculated settling speed of spheres in water at 20 degrees Celsius. Points joined by a line settle at the same speed: quartz of 0.2 mm, cassiterite of 0.10 mm and gold of 0.056 mm. Right: sketch of a bauxite profile on granite; bars show illustrative alumina contents, not measurements, and depths are not to scale.](../../../figures/geology/resources/placer-settling-and-bauxite-profile.svg)

Settling alone would only put small heavy grains among larger light ones. The enrichment comes afterwards, by **winnowing**. The current picks up the exposed quartz again, while the small gold grains are hidden between the pebbles. Repeated many times, this leaves the heavy minerals behind. They collect where the flow slows or where the bed has traps: the inside of bends, the foot of a waterfall, behind boulders, in cracks of the bedrock.

Placers are named after their setting: *eluvial* on a slope near the source, *alluvial* in rivers, *beach*, and *aeolian* where wind removes the light grains. Following gold grains upstream is an old way to find the vein they came from.

**Paleoplacers** are ancient placers turned to rock. The Witwatersrand in South Africa, the largest gold deposit known, has produced over $1.5$ billion ounces, or about $47\,000$ tonnes. It lies in Archean river gravels and is usually read as a placer. Some geologists have argued that hot fluids brought in the gold later, and a common compromise is a placer whose gold was partly moved by such fluids. Precambrian paleoplacers also contain uranium minerals that would not survive today's oxygen-rich rivers, one of the arguments for an early atmosphere [without oxygen](../../evolutionary-biology/history-of-life/great-oxidation-event.md).

## Laterite and bauxite: what the rain leaves

In a warm, wet climate water attacks silicates and carries away sodium, potassium, calcium and magnesium, then part of the silica. Iron(III) and aluminium are almost insoluble in nearly neutral water and stay. The iron-rich or aluminium-rich product is **laterite**. The word is used for a soil, a rock and a whole weathering profile, and some specialists would prefer to abandon it. Alternating wet and dry seasons favour it, and so does gentle relief, which protects the profile from erosion.

Where drainage is very good, even clay breaks down. Kaolinite loses its silica and leaves gibbsite:

$$
\mathrm{Al_2Si_2O_5(OH)_4 + 5\,H_2O \rightarrow 2\,Al(OH)_3 + 2\,H_4SiO_4}.
$$

The alumina content rises from $39.5\%$ in kaolinite to $65.4\%$ in gibbsite. The rock formed is **bauxite**, a mixture of aluminium hydroxides (gibbsite, boehmite, diaspore), iron oxides and some clay, with typically $45$ to $60\%$ $\mathrm{Al_2O_3}$. It is the world's main source of aluminium and of gallium. Pierre Berthier discovered it in 1821 near Les Baux in Provence. *Lateritic* bauxites lie on silicate rocks, mostly in the tropics; *karst* bauxites lie on limestone. Bauxite outside the tropics records an older, warmer climate or a continent that has moved.

**A residue budget.** Assume that no aluminium is lost. If granite with $15\%$ alumina becomes bauxite with $50\%$, the mass ratio is $50/15 = 3.3$: each tonne of bauxite is what remains of $3.3$ tonnes of granite, and $70\%$ of the rock has been dissolved. With densities of $2650$ and $2700\unit{kg/m^3}$, one metre of bauxite needs

$$
\frac{0.50\times2700}{0.15\times2650} = 3.4\unit{m}
$$

of granite. If the weathering front descends $10\unit{m}$ per million years, an assumed value, a layer of $10\unit{m}$ takes about $3.4$ million years. If some aluminium escapes, more is needed. Bauxite requires long stability as well as rain.

The metal depends on the parent rock. Over peridotite, which is rich in olivine, the residue is a **nickel laterite**, as in New Caledonia. Laterites hold about $70\%$ of the nickel resources on land.

## Iron ores and other precipitates

[Banded iron formations](../earth-history/banded-iron-formations.md) hold more than $60\%$ of the world's iron reserves. They were precipitated from Precambrian sea water, with typically $30\%$ iron. Much of the ore mined first was richer, because water had later removed silica and oxidised magnetite. If all the iron is hematite, it makes up $0.30/0.699 = 43\%$ of the mass, the rest being quartz. Removing all the quartz would raise the grade from $30\%$ to $70\%$ iron, the limit for pure hematite. Hematite takes up only $27\%$ of the original volume, so the ore must either collapse or become very porous. Since the 1950s unenriched rock has also been mined on a large scale: it is ground, and magnets separate the magnetite. In Western Australia, rivers have reworked iron-rich grains into *channel iron deposits*, which combine all three processes.

Other ores of the surface:

- **Evaporites**: gypsum forms when sea water is reduced to about $20\%$ of its volume, halite at about $10\%$, potassium salts later (see [evaporites](../weathering-and-sedimentary-rocks/chemical-and-organic-sedimentary-rocks.md)).
- **Phosphorite**, the source of phosphate fertiliser, on marine shelves.
- **Uranium** in sandstone and other sediments, precipitated where groundwater meets organic matter.
- **Sedimentary exhalative** lead and zinc, from metal-bearing brines released on the sea floor. These are borderline, because the fluid is hydrothermal.

## Common mistakes and limits

- **"Heavy minerals sink because they weigh more."** Density matters, not weight. A large quartz pebble outweighs a gold flake.
- **The settling formula.** Natural gold is usually flat and alloyed with silver, so it settles more slowly than a sphere of pure gold.
- **"Laterite is just red soil."** Colour only shows iron oxide; the term implies strong leaching.
- **"Leaching adds aluminium."** It raises the percentage by removing the rest.
- **Reserves are not geology alone.** What counts as ore changes with price and technology.

## Connections

Placers depend on [erosion and sediment transport](../weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md) and on the shape of [river channels](../geomorphology/river-channel-patterns.md). Laterites are an extreme case of [soil formation](../weathering-and-sedimentary-rocks/soil-formation-and-soil-profiles.md). The metal is won by the methods in [extraction of metals](../../inorganic-chemistry/solid-state-chemistry/extraction-of-metals.md).
