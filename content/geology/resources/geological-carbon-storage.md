---
id: geology/resources/geological-carbon-storage
title: "Geological carbon storage"
summary: "Injecting carbon dioxide into deep saline aquifers and depleted fields: trapping mechanisms, capacity and leakage risk."
prerequisites: [geology/resources/petroleum-reservoirs-and-traps, environmental-chemistry/water-and-carbon/carbon-cycle]
tags: [carbon-storage, carbon-dioxide, saline-aquifers, climate, trapping]
aliases: ["stoccaggio geologico del carbonio", "stoccaggio geologico della CO2", "confinamento geologico dell'anidride carbonica"]
references:
  - title: "Carbon capture and storage"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Carbon_capture_and_storage
    license: CC-BY-SA-4.0
    note: "Checked: 800 m depth, four trapping mechanisms, capacity of 8,000 to 55,000 Gt, 80 percent used for oil recovery, IPCC retention statement, Gorgon, earthquakes, groundwater risk."
  - title: "Carbon sequestration"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Carbon_sequestration
    license: CC-BY-SA-4.0
    note: "Checked: storage density 600 to 800 kg per cubic metre, permeability of sandstone and shale, structural trapping as main mechanism, carbonation reactions, basalt test plant in Iceland."
  - title: "Sleipner gas field"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sleipner_gas_field
    license: CC-BY-SA-4.0
    note: "Checked: start in 1996, about 1 Mt per year, over 13 Mt by 2011, over-reporting in 2017-2019, Utsira sandstone size and depth, seismic and gravity monitoring, carbon tax."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For millions of years, layers of salt and shale have kept oil, methane and even natural carbon dioxide underground. Geological carbon storage uses the same arrangement on purpose. Carbon dioxide is separated from the gases of a factory or a gas field, compressed until it is nearly as dense as a liquid, and pumped into porous rock, typically about a kilometre down, below a rock that will not let it through. The aim is to keep the carbon out of the fast part of the [carbon cycle](../../environmental-chemistry/water-and-carbon/carbon-cycle.md) for thousands of years. The geological questions are whether it fits, whether it stays, and how we would know.

## Where to put it, and why so deep

Two kinds of site are used most.

- **Deep saline aquifers** are porous rocks, usually sandstone, filled with water too salty to drink. They are widespread and have the largest potential capacity, but are often poorly explored.
- **Depleted oil and gas fields** have a proven seal and are well mapped, but are crossed by many old wells. Much carbon dioxide is also injected into oil fields that are still producing, to push out more oil. This *enhanced oil recovery* takes about $80\%$ of the captured gas; about $20\%$ goes to dedicated storage.

In both, the rock must have enough [porosity and permeability](petroleum-reservoirs-and-traps.md) to accept the fluid, and a **caprock** above. Good sandstones have permeabilities up to about $1$ darcy; shale caprocks $10^{-5}$ to $10^{-9}$ darcy.

Depth matters because of density. Carbon dioxide has its critical point at $31.0\unit{^\circ C}$ and $7.38\unit{MPa}$. Above both values it is **supercritical**: it fills the space like a gas but can be as dense as a liquid (see [phase diagrams](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md)). Take water pressure for brine of $1020\unit{kg/m^3}$, a surface temperature of $10\unit{^\circ C}$ and a gradient of $25\unit{^\circ C/km}$. The pressure reaches $7.38\unit{MPa}$ at $727\unit{m}$ and the temperature reaches $31\unit{^\circ C}$ at $840\unit{m}$. This is the origin of the usual rule of at least $800\unit{m}$. At $1\unit{km}$ the density is $717\unit{kg/m^3}$, against $1.9\unit{kg/m^3}$ in air at $15\unit{^\circ C}$: a volume about $380$ times smaller. Below that depth the gain is slight, because the heating nearly cancels the effect of extra pressure.

![Left: density of carbon dioxide against depth for hydrostatic pressure and 25 degrees Celsius per kilometre (solid) and density of brine (dashed); it condenses near 650 m, and is supercritical in the shaded zone. Right: sketch, not to scale, of a storage site: 1 plume held under the seal, 2 droplets left in the pores, 3 brine with dissolved carbon dioxide, which sinks, and 4 carbonate minerals; the dashed line is a fault, a possible leakage path](../../../figures/geology/resources/carbon-dioxide-storage.svg)

## Four ways of being trapped

Dense as it is, the injected fluid is still lighter than brine and rises. Four mechanisms hold it, and their shares change with time.

1. **Structural trapping.** The plume collects beneath the caprock, as oil does. It acts from the start and is the main mechanism, but the fluid is mobile, and would move if a path opened.
2. **Residual trapping.** As the plume moves on, water flows back into the pores and cuts off small droplets, which [capillary forces](../../fluid-dynamics/fluid-statics/capillarity.md) hold in place.
3. **Solubility trapping.** Carbon dioxide dissolves in the brine, at a few per cent by mass. The brine becomes slightly *denser*, so it sinks instead of rising. This takes centuries or longer, because dissolution is limited by how fast fresh brine reaches the plume.
4. **Mineral trapping.** Dissolved carbon dioxide is an acid. It attacks silicates, releases calcium, magnesium and iron, and carbonates precipitate. In simplified form, for the magnesium mineral forsterite,

$$
\mathrm{Mg_2SiO_4 + 2\,CO_2 \rightarrow 2\,MgCO_3 + SiO_2} .
$$

From the molar masses, one tonne of carbon dioxide needs $1.6$ tonnes of forsterite. In ordinary sandstones this is extremely slow. In basalt, rich in the right metals, tests that inject carbon dioxide dissolved in water have made solid carbonate, though so far on a small scale.

The general trend is favourable: the fluid passes from a mobile form to forms that are harder to release.

**Will the caprock hold?** The excess pressure at the top of a plume of height $h$ is $\Delta\rho\,g\,h$. With $\Delta\rho = 1020 - 717 = 303\unit{kg/m^3}$ and $h = 50\unit{m}$ it is $0.15\unit{MPa}$. A shale with throats of $50\unit{nm}$ and an interfacial tension of $0.03\unit{N/m}$ resists $2\gamma/r = 1.2\unit{MPa}$, eight times more. An intact caprock is therefore not usually the weak point. Gaps in it are.

## How much fits?

The mass that a formation can store is estimated as

$$
M = A\,h\,\phi\,\rho\,E ,
$$

with $A$ its area, $h$ its thickness, $\phi$ its porosity, $\rho$ the density of carbon dioxide at depth and $E$ the **storage efficiency**, the fraction of pore space that is actually filled. $E$ is small, often a few per cent, because the plume runs along the top of the layer and bypasses most of it, and because displaced brine must go somewhere without raising the pressure too far.

**Example.** For $A = 100\unit{km^2}$, $h = 100\unit{m}$, $\phi = 0.20$ and $\rho = 700\unit{kg/m^3}$, the pores could hold $1.4\unit{Gt}$. With $E = 2\%$, $M = 28\unit{Mt}$. A project injecting $1\unit{Mt}$ a year could run for $28$ years.

World capacity is estimated at $8000$ to $55\,000\unit{Gt}$, of which a smaller part will be practical. Even the lower figure equals $200$ years of emissions at a round $40\unit{Gt}$ per year. Pore space is thus unlikely to be the first limit. Cost, suitable sites and the rate of injection are: the plants working in 2024 captured about one thousandth of global greenhouse gas emissions.

## Leakage and how it is watched

Three paths matter most: old or badly sealed **wells**, **faults** that cross the caprock, and **fractures** opened by injecting too fast. The last sets an operating limit: the pressure must stay below that at which the rock [fails](../structural-geology/rock-failure-criteria.md). Too much pressure can also set off small earthquakes. A slow leak returns carbon dioxide to the air, and can acidify groundwater or push brine into it. A fast one is dangerous locally, since the gas is heavier than air.

How little leakage is little enough? If a fraction $\lambda$ of the stored mass escapes each year, the fraction left after a time $t$ is $e^{-\lambda t}$. The Intergovernmental Panel on Climate Change judged it likely that well-managed sites keep over $99\%$ for more than $1000$ years, which means $\lambda$ below $1.0\times10^{-5}$ per year. At $0.1\%$ per year, only $37\%$ would remain after $1000$ years. These long-term figures rest mainly on models, because injection for storage is only decades old.

The oldest large project built only for storage is **Sleipner**, in the Norwegian North Sea. The gas field there contains up to $9\%$ carbon dioxide, which must be removed before sale, and a tax on emissions made burial worthwhile. Since 1996 up to about $1\unit{Mt}$ a year has gone into the Utsira sandstone, roughly $1\unit{km}$ below the sea floor. Repeated [seismic](../../geophysics/solid-earth/seismic-waves.md) surveys show the plume, because carbon dioxide in the pores slows the waves, and repeated [gravity](../../geophysics/solid-earth/gravimetry.md) measurements detect the missing mass. No leak had been found in the published surveys to 2007. The project also shows the need for independent checks: the operator later admitted that faulty equipment had led it to overstate the amounts for 2017 to 2019.

## Common mistakes and limits

- **"It is pumped into a cavern."** It fills pores between grains.
- **"It turns to stone at once."** Outside reactive rocks such as basalt, most stays fluid or dissolved for a very long time.
- **Quoting pore volume as capacity.** Without $E$ and the pressure limit, the estimate can be tens of times too large.
- **Assuming that success at one site carries over.** At Gorgon, in Australia, trouble with underground water kept two thirds of the captured gas from being injected in one year.
- Storage is not capture. Whether a project helps the climate depends also on how much is captured, on the energy used, and on the oil produced with it, a subject of real dispute.
