---
id: geology/resources/hydrothermal-systems
title: "Hydrothermal systems and geothermal energy"
summary: "Circulation of hot water in the crust, hot springs and geysers, and how heat is extracted for geothermal power."
prerequisites: [geology/igneous-rocks-and-volcanism/origin-of-magma]
tags: [hydrothermal, geothermal-energy, geysers, hot-springs, black-smokers]
aliases: ["sistemi idrotermali", "energia geotermica", "circolazione idrotermale"]
references:
  - title: "Hydrothermal circulation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hydrothermal_circulation
    license: CC-BY-SA-4.0
    note: "Checked: heat sources, high-temperature and diffuse seafloor flow, other causes of deep flow, reinjection, sealing of cracks by minerals, millions of years of cooling."
  - title: "Hydrothermal vent"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hydrothermal_vent
    license: CC-BY-SA-4.0
    note: "Checked: vent temperatures 60 to 464 degrees, critical point of seawater, black and white smokers, 1979 discovery on the East Pacific Rise, anhydrite and sulfide chimneys."
  - title: "Geyser"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geyser
    license: CC-BY-SA-4.0
    note: "Checked: three conditions, eruption cycle, sinter, Yellowstone's share, Strokkur and Grand Geyser intervals, geysers lost to geothermal plants, 1896 and 2000 earthquakes."
  - title: "Magma"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked: average geothermal gradient of about 25 degrees Celsius per kilometre in the upper crust."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The crust is full of water, and almost everywhere it gets hotter with depth. In most places nothing much happens, because rock conducts heat slowly and the water hardly moves. In a few places, usually near recent [magma](../igneous-rocks-and-volcanism/origin-of-magma.md), the rock is hot at shallow depth and cracked enough for water to pass. Then the water starts to circulate, as in a pan on a stove: it sinks cold, touches hot rock, and rises. It brings heat and dissolved minerals with it. Where it reaches the surface we see hot springs, geysers and, on the sea floor, black smokers. Where a well taps it, we can use the heat.

## Three ingredients: heat, water, pathways

A **hydrothermal system** is a body of rock through which hot water circulates. It needs three things.

**Heat.** Cooling intrusions are the strongest source. Others are the still-warm basalt of young ocean floor, radioactive heat in granite, and simply depth, when a fault lets water go down several kilometres and come back.

**Water.** On land it is mostly *meteoric* water, that is rain and melted snow that has soaked in. Magma adds some of its own, as do sediments and minerals that lose water when heated. Beneath the sea floor it is mainly seawater.

**Pathways.** The rock must be [permeable](petroleum-reservoirs-and-traps.md), through pores or, more often, fractures. This condition is fragile. Hot water dissolves silica at depth and drops it where it cools or boils, so a system tends to seal its own cracks. Earthquakes can open them again.

## Why the water moves, and why it matters

Compare two columns of water at a pressure of $10\unit{MPa}$. At $10\unit{^\circ C}$ the density is $1004\unit{kg/m^3}$; at $250\unit{^\circ C}$ it is $806\unit{kg/m^3}$. Over a height of $2\unit{km}$ the cold column presses harder at its base by $\Delta\rho\,gh = 198\times9.81\times2000 = 3.9\unit{MPa}$. That difference drives the [convection](../../thermodynamics/temperature-and-heat/convection.md).

If all of it were spent pushing water up through hot rock of permeability $k$, Darcy's law would give a flow per unit area

$$
q = \frac{k\,\Delta\rho\,g}{\eta} ,
$$

where $\eta = 1.08\times10^{-4}\unit{Pa\,s}$ is the viscosity of water at $250\unit{^\circ C}$, twelve times smaller than at $10\unit{^\circ C}$. For $k = 10^{-14}\unit{m^2}$, $q = 1.8\times10^{-7}\unit{m/s}$, or $5.7\unit{m}$ per year.

This gentle seepage carries a great deal of heat. Each kilogram holds $\Delta h = 1.03\unit{MJ}$ more [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) than at $10\unit{^\circ C}$, so the heat flux is

$$
\rho_\text{hot}\,q\,\Delta h = 806\times1.8\times10^{-7}\times1.03\times10^{6} \approx 150\unit{W/m^2} .
$$

Conduction, with a conductivity of $2.5\unit{W/(m\,K)}$ and the average gradient of $25\unit{^\circ C/km}$, brings $2.5\times0.025 = 0.06\unit{W/m^2}$. Convection is over two thousand times stronger here. Because $q$ is proportional to $k$, the two become equal at $k \approx 4\times10^{-18}\unit{m^2}$: in rock much tighter than that, moving water no longer matters for heat. The estimate gives an upper limit, since part of the driving pressure is used on the way down and sideways.

Convection also changes the temperature profile. In the rising limb the water loses little heat, so temperature is nearly uniform with depth, and the whole change is squeezed into a thin conducting layer near the top.

## Boiling and geysers

Water at depth is under the weight of the water above, and pressure raises the [boiling point](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md). In a column that is just at boiling everywhere, the temperature is $100\unit{^\circ C}$ at the surface, $180\unit{^\circ C}$ at $100\unit{m}$ and $295\unit{^\circ C}$ at $1\unit{km}$. This **boiling curve** is roughly the hottest that liquid fresh water open to the surface can be. An ordinary geotherm stays far below it.

![Left: sketch, not to scale, of a system above an intrusion. Rain sinks at the sides, is heated and rises in the centre; a layer of clay made by the hot water itself keeps most of it below, and a fault feeds a hot spring. Right: boiling temperature of pure water against depth (solid), the average gradient of the upper crust (dashed) and an illustrative profile in a convecting field (dash-dotted), almost uniform below 0.6 km because hot water rises there](../../../figures/geology/resources/geothermal-boiling-curve.svg)

A **hot spring** is water that comes up freely and loses its heat steadily. A **geyser** has a narrow or constricted conduit, in which the water cannot overturn. The cycle runs as follows.

1. Groundwater refills the conduit and is heated from below. Under the weight of the column it stays liquid above $100\unit{^\circ C}$.
2. Deep water reaches its boiling point. Bubbles rise and push some water out of the vent.
3. The column is now lighter, so the pressure below falls. Water that was just below its boiling point is suddenly above it.
4. It flashes to steam, which throws out more water and lowers the pressure further.
5. When the remaining water has cooled, the eruption stops.

**How violent is step 4?** At a depth of $10\unit{m}$, water boils at $119\unit{^\circ C}$. If its pressure drops to one atmosphere, it must cool to $100\unit{^\circ C}$, and the heat released turns $3.6\%$ of its mass to steam. Steam at that pressure is so thin that the mixture takes up nearly $60$ times the original volume.

Strokkur in Iceland erupts every few minutes, Grand Geyser in Yellowstone every $8$ to $12$ hours. Geysers are rare, and Yellowstone has about half of the world's total. They need all the right conditions at once, including rock strong enough for the conduit to survive. The silica they deposit, *siliceous sinter*, lines the conduit and builds cones.

## Vents on the sea floor

At [mid-ocean ridges](../tectonics-and-mountain-building/mid-ocean-ridges-and-seafloor-spreading.md) seawater sinks through cracked basalt, is heated near magma and returns. Vents have been measured from $60$ to $464\unit{^\circ C}$. The great pressure keeps such water from boiling as it would on land; the hottest can pass the critical point of seawater, $407\unit{^\circ C}$ and $29.85\unit{MPa}$, beyond which liquid and vapour are no longer distinct. When the hot, metal-rich fluid meets water at about $2\unit{^\circ C}$, sulfides precipitate as black particles. These are the **black smokers**, first seen in 1979 on the East Pacific Rise. They are living examples of one of the [ore-forming processes](ore-deposits.md). Far from the ridges, slower and cooler circulation continues for millions of years.

## Taking the heat out

A geothermal power station drills into the reservoir. Where a well gives dry steam, it goes straight to a turbine. More often hot water is *flashed*: brought from $250$ to $150\unit{^\circ C}$ by lowering its pressure, it gives $21\%$ of its mass as steam. Cooler water, too poor in steam, heats a second fluid of low boiling point in a *binary* plant. The spent water is usually reinjected, which helps to keep up the pressure.

Efficiency is limited by the modest temperature. Between $250$ and $20\unit{^\circ C}$ the [Carnot limit](../../thermodynamics/second-law/carnot-theorem.md) is $1 - 293/523 = 44\%$, and real plants, whose source cools as it gives up heat, reach much less.

**Example: is it renewable?** Cool $1\unit{km^3}$ of rock and water, with a heat capacity of $2.5\times10^6\unit{J/(m^3\,K)}$, by $50\unit{K}$. It releases $1.25\times10^{17}\unit{J}$. Converted at $12\%$, an assumed value, this is $16\unit{MW}$ of electricity for $30$ years. Ordinary conduction through $1\unit{km^2}$ brings $62.5\unit{kW}$, and would need about $63\,000$ years to restore the heat. Convection refills a field faster, but most stations take heat out faster than it returns. A field can be used for a long time if extraction is moderate, but each block of rock is in practice mined.

## Common mistakes and limits

- **"The water comes from the magma."** Most is recycled rain or seawater. Magma supplies mainly heat, although its own fluids matter for ores.
- **"Hot means boiling."** Water at $250\unit{^\circ C}$ is liquid at $1\unit{km}$ depth.
- **"Geysers and power stations can share a field."** Often they cannot. Geysers at Wairakei in New Zealand, and at Beowawe and Steamboat Springs in Nevada, were lost when power stations drew off water and heat.
- **Treating systems as permanent.** Icelandic geysers have woken after earthquakes and fallen silent within years or decades.
- The boiling curve above assumes pure water at rest. Salt raises it, dissolved gas lowers it, and pressure in a flowing or sealed system is not that of a simple column.
