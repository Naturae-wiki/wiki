---
id: geology/geomorphology/periglacial-processes-and-permafrost
title: "Periglacial processes and permafrost"
summary: "Frozen ground, the active layer, frost heave, patterned ground, pingos and solifluction in cold climates."
prerequisites: [geology/weathering-and-sedimentary-rocks/mechanical-weathering]
tags: [geomorphology, permafrost, frost-heave, cold-regions]
aliases: ["permafrost", "morfologia periglaciale", "processi periglaciali"]
references:
  - title: "Permafrost"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Permafrost
    license: CC-BY-SA-4.0
    note: "Checked: definition, extent, zones, active-layer thicknesses, base depths, calculated growth times at Prudhoe Bay, ground ice, sizes of palsas and pingos, risks."
  - title: "Periglaciation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Periglaciation
    license: CC-BY-SA-4.0
    note: "Checked: meaning and origin of the term (1909), share of land area, blockfields, solifluction lobes, other landforms."
  - title: "Frost heaving"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Frost_heaving
    license: CC-BY-SA-4.0
    note: "Checked: Taber's experiments, 9% limit, ice lenses, premelted films, frost-susceptible soils, growth of pingos."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In the coldest lands a summer visitor walks on wet, soft moss, and a spade stops half a metre down on ground as hard as concrete. Below that depth the soil has not thawed for centuries or millennia. Only a thin skin wakes up each summer. In that skin, water freezes and thaws every year, and because freezing water moves, swells and pushes, the skin heaves, cracks, sorts its stones into circles and creeps downhill. These are **periglacial processes**: those in which freezing and thawing of the ground shape the landscape. The word was introduced in 1909 by the Polish geologist Walery Łoziński for the margins of former glaciers, but no glacier is needed. Today at least about a quarter of the Earth's land surface counts as periglacial, although the limits are not sharply defined.

## Permafrost and the active layer

**Permafrost** is ground (soil, sediment or rock) that stays at or below $0\unit{^\circ C}$ for at least two years in a row. The definition is about temperature, not ice: dry bedrock can be permafrost. Permafrost underlies about 11% of the global land surface. It is *continuous* where it underlies 90 to 100% of the area, *discontinuous* between 50 and 90%, and *sporadic* or *isolated* below that. Continuous permafrost forms where the mean annual temperature of the soil surface is below about $-5\unit{^\circ C}$. Between $-5$ and $0\unit{^\circ C}$ permafrost survives in favoured spots, such as shaded slopes. Snow matters too, because a thick winter cover insulates the ground and keeps it warmer.

The **active layer** is the ground above it, which thaws in summer and freezes in winter. Its mean thickness in the Northern Hemisphere is about $1.45\unit{m}$, but it is less than $0.5\unit{m}$ on average in parts of Siberia, Alaska and Greenland.

**Why is it so thin?** Suppose first that heat simply [diffuses](../../differential-equations/partial-differential-equations/heat-equation.md) into the ground, with diffusivity $\alpha$, from a surface whose temperature varies by $\pm A$ about a mean $T_m$ with a period $P$ of one year. The swing dies out with depth $z$ as

$$
A(z) = A\,e^{-z/d}, \qquad d = \sqrt{\frac{\alpha P}{\pi}} .
$$

With $\alpha = 1.2\times10^{-6}\unit{m^2/s}$, $d = 3.5\unit{m}$. If $T_m = -8\unit{^\circ C}$ and $A = 15\unit{^\circ C}$, the warmest moment of the year reaches $0\unit{^\circ C}$ at $z = d\ln(15/8) = 2.2\unit{m}$. At $10\unit{m}$ the swing is below $\pm1\unit{^\circ C}$.

Real active layers are usually thinner, because thawing also consumes [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md). Let $L_v$ be the heat needed to thaw a cubic metre of ground, $k$ the conductivity of thawed soil and $\theta(t)$ the surface temperature above $0\unit{^\circ C}$. If the heat conducted through the thawed layer, of thickness $X$, all goes into melting, then $L_v\,\dd X/\dd t = k\theta/X$, and

$$
X = \sqrt{\frac{2kI}{L_v}}, \qquad I = \int\theta\,\dd t .
$$

This is **Stefan's formula**. The thaw index $I$ is the sum of positive temperatures over the season. For $I = 600$ degree-days ($5.2\times10^7\unit{K\,s}$), $k = 1.2\unit{W/(m\,K)}$ and $0.4\unit{m^3}$ of ice (expressed as water) per cubic metre, $L_v = 1.34\times10^8\unit{J/m^3}$ and $X = 0.97\unit{m}$. Doubling the summer warmth multiplies $X$ by $\sqrt2$, not by 2.

![Left: warmest and coldest temperature of the year at each depth for the example in the text, with conduction only; latent heat would make the active layer thinner. The dot marks the base of the active layer. Right: calculated growth of permafrost at Prudhoe Bay, Alaska (points), and the square-root law through the first point (dashed). Both scales are logarithmic.](../../../figures/geology/geomorphology/permafrost-temperature-and-growth.svg)

## How deep and how old

Heat from the Earth's interior sets the lower limit. Temperature rises with depth by a gradient $G$, commonly $25$ to $30\unit{^\circ C/km}$ away from plate boundaries, so in a steady state the base lies at $Z = -T_m/G$, with $T_m$ in degrees Celsius. For $T_m = -8\unit{^\circ C}$ this is $270$ to $320\unit{m}$.

The deepest known permafrost, $1493\unit{m}$ in northern Siberia, would need $T_m = -37\unit{^\circ C}$ at the lower gradient. The surface there is not that cold on average. The gradient must be lower, as it is in rock that conducts well, and the ground also keeps a memory of colder glacial climates.

That memory is long because growth is slow. Freezing at the base releases latent heat, which must escape through all the frozen ground above, so at first the depth grows as $\sqrt t$, as in Stefan's formula. Calculated depths for Prudhoe Bay in Alaska are $4.44\unit{m}$ after one year, $80\unit{m}$ after 350 years and $219\unit{m}$ after 3500. The square-root law predicts $83\unit{m}$ and $263\unit{m}$. Later the heat from below takes over: $688\unit{m}$ needs 775,000 years, although the square-root law would allow almost $4\unit{km}$. Thick permafrost is a relic of the [Quaternary](../earth-history/quaternary-period.md) ice ages.

## Frost heave

Water expands by about 9% when it freezes, and this is often given as the reason why frozen ground rises. It cannot be the main one. If soil with 40% of water-filled pores freezes to a depth of $1\unit{m}$, the rise is at most $0.4 \times 0.09 \times 1\unit{m} = 3.6\unit{cm}$. Observed heaves can reach $30\unit{cm}$ or more. By 1930 Stephen Taber had shown that soil also heaves when it is soaked with benzene, which *contracts* on freezing.

The real cause is water drawn from below. It proceeds in steps:

1. In fine pores and in films a few molecules thick around the grains, water stays liquid slightly below $0\unit{^\circ C}$.
2. This cold liquid is at lower pressure than ordinary water, so it sucks water up from the unfrozen soil.
3. The water freezes on to a growing **ice lens**, a layer of clean ice parallel to the surface.
4. The lens lifts everything above it. Thermodynamics allows an ice pressure of about $\rho_iL_f/T_0 = 1.1\unit{MPa}$ per degree below freezing. At $-0.1\unit{^\circ C}$ this can carry nearly $6\unit{m}$ of soil.

Three things are needed: cold, a supply of water and a **frost-susceptible** soil. Silt is the worst. Clean sand and gravel have pores too wide for suction, and dense clay lets water through too slowly. The rate is limited by heat loss: if $20\unit{W/m^2}$ escape upwards and all of it freezes imported water, the lens thickens by $5.6\unit{mm}$ a day.

## Landforms of frozen ground

- **Patterned ground.** Repeated heaving moves stones up and sideways, away from the fine soil. Circles, nets and polygons form on flat ground, and stripes on slopes.
- **Ice-wedge polygons.** In very cold winters frozen ground contracts and cracks. With a contraction of about $5\times10^{-5}$ per degree, a polygon $20\unit{m}$ wide cooled by $20\unit{^\circ C}$ shrinks by $2\unit{cm}$. Spring meltwater fills the crack and freezes. The crack reopens in later winters, and over centuries a wedge of ice grows downwards.
- **Palsas and pingos.** Both are mounds with a core of ice. Palsas are peat mounds up to a few metres high. **Pingos** are hills $3$ to $70\unit{m}$ high and $30$ to $1000\unit{m}$ across, raised over centuries by groundwater that wells up and freezes below the surface.
- **Solifluction lobes.** In summer the meltwater cannot drain through the frozen ground below, so the active layer becomes waterlogged and creeps down even moderate slopes. Its pore pressure is high, which lowers the strength as explained under [mass wasting](mass-wasting.md).
- **Blockfields.** Spreads of large angular blocks, traditionally attributed to [frost weathering](../weathering-and-sedimentary-rocks/mechanical-weathering.md).
- **Thermokarst.** Where ice-rich ground thaws, the surface sinks into hollows, lakes and slumps. The name refers to the look of karst; no rock is dissolved.

## Observing change, and what is at stake

Boreholes with strings of thermometers record permafrost temperature. The thickness of the active layer is measured at the end of summer, when thaw is deepest. Its northern average grew from about $1.27\unit{m}$ in 2000 to $1.45\unit{m}$ in 2018. Beyond the present permafrost, relict landforms show how far it once reached: at the last glacial maximum it covered ice-free Europe as far south as Hungary.

Frozen soil stores plant remains that have not decayed. As it thaws, microbes turn part of this carbon into carbon dioxide and methane, which adds to warming. How much and how fast is uncertain, but the emissions are expected to stay well below those from human activity. Buildings, roads and pipelines lose their footing when ice-rich ground thaws, sometimes because of the building's own heat.

## Common mistakes and limits

- **"Permafrost is permanent."** Two years are enough for the name, and it can thaw.
- **"Periglacial means next to a glacier."** It refers to frost action.
- **Taking air temperature for ground temperature.** Snow, vegetation and water can make them differ by several degrees.
- **Trusting the formulas too far.** They assume uniform ground and conduction only. Flowing water carries heat as well.

## Connections

The annual temperature wave and Stefan's formula are cases of [heat transfer](../../thermodynamics/temperature-and-heat/heat-transfer.md). Where snow survives the summer instead, [glaciers](glacier-formation-and-flow.md) form, and they leave [landforms of their own](glacial-landforms.md). In engineering, frost heave and thaw affect every [foundation](../../structural-engineering/geotechnical-and-hydraulic-engineering/bearing-capacity-of-foundations.md) in cold regions.
