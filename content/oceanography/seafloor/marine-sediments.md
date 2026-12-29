---
id: oceanography/seafloor/marine-sediments
title: "Marine sediments"
summary: "Lithogenous, biogenous, hydrogenous and cosmogenous sediments, their distribution, accumulation rates and cores."
prerequisites: [oceanography/seafloor/ocean-basins, geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport]
tags: [oceanography, marine-sediments, pelagic-clay, sedimentation-rate, sediment-cores]
aliases: [sedimenti marini, sedimenti oceanici, sedimenti pelagici]
references:
  - title: "Marine sediment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_sediment"
    license: "CC-BY-SA-4.0"
    note: "Four origins, 30% rule for oozes, accumulation rates, thickness against distance from ridges, shares of the sea floor, sinking times of tests and pellets, cosmic dust, nodules."
  - title: "Marine isotope stages"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_isotope_stages"
    license: "CC-BY-SA-4.0"
    note: "Alternating warm and cold periods read from oxygen isotopes in deep-sea cores; even stages are cold and rich in oxygen-18."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Everything solid that enters the ocean and does not dissolve ends up on the bottom: mud from rivers, dust from deserts, shells of plankton, crystals grown from the water itself, even dust from space. Layer upon layer, these **marine sediments** cover most of the sea floor. Mainly near the crests of the mid-ocean ridges, where the crust is very young, is bare volcanic rock common.

What lies on the bottom at a given place is the outcome of a competition. Each source delivers at its own rate, some material dissolves on the way or after arrival, and the fastest supply hides the others. The type of sediment therefore tells us which supply wins, and not which supply is present.

## Four origins

Sediments are classified by where the particles come from.

- **Lithogenous** (or terrigenous): fragments of older rocks, brought by rivers, wind, ice, waves and volcanic eruptions. Quartz, feldspar and clay minerals dominate. Rivers are thought to supply about $90\%$ of it. The processes are those of [erosion and sediment transport](../../geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md).
- **Biogenous**: hard parts of organisms, mostly microscopic shells, called *tests*. They are made of calcium carbonate (foraminifera, coccolithophores) or of opal, a hydrated silica (diatoms, radiolarians). A fine sediment with at least $30\%$ of such remains is an **ooze**.
- **Hydrogenous**: minerals precipitated from seawater, such as manganese nodules, evaporites, some phosphates and carbonates, and the metal sulfides of [hydrothermal vents](hydrothermal-vents.md).
- **Cosmogenous**: microscopic spherules of silicate or of iron and nickel, and debris of meteorite impacts.

A second classification, by grain size, describes the energy of the environment: strong currents and waves leave gravel and sand, while clay, finer than $0.004\unit{mm}$, settles only in quiet water or after a very long journey.

## Where each type wins

Near the continents the supply from land is so large that it dilutes everything else. Coastal water is often very productive, yet its sediment rarely reaches the $30\%$ needed for an ooze. Sediment is thickest here, more than $10\unit{km}$ in places, because the supply is large and the crust beneath a passive margin is old. Some of it later slides off the slope as a turbidity current and reaches the abyssal plain, where it forms graded beds called turbidites.

In the open ocean three materials share the bottom.

- **Calcareous ooze** dominates about $48\%$ of the sea floor. It is found on ridges and plateaus in warm and temperate regions, above the depth at which carbonate dissolves as fast as it arrives. This limit is the subject of the page on [oozes and the carbonate compensation depth](biogenous-oozes-and-carbonate-compensation.md).
- **Abyssal clay** dominates about $38\%$, for example in the central North Pacific: too far from land for sand, too deep for carbonate, too unproductive for silica.
- **Siliceous ooze** dominates about $15\%$, under fertile water: the equatorial Pacific, the Southern Ocean, the far North Pacific.

The three figures are rounded and add up to $101\%$; coastal sediments are not listed separately, so they should be read as estimates. Hydrogenous and cosmogenous grains fall or grow in many places but dominate over very small areas.

![Left: typical accumulation rates, on a logarithmic scale. The value for terrigenous sediment refers to coarse particles near land and is exceeded near large rivers. Right: approximate share of the sea floor dominated by each deep-sea type. Data from the source.](../../../figures/oceanography/seafloor/sediment-rates-and-cover.svg)

## How fast sediment accumulates

The **accumulation rate** $s$ is the thickness deposited per unit time, usually given in $\mathrm{mm/kyr}$ (millimetres per thousand years), numerically equal to metres per million years. Typical values are $1000$ or more for coarse material from land, about $10$ for oozes, about $1$ for deep-sea clay. A manganese nodule grows by a few millimetres in a million years, some $10^{-3}\unit{mm/kyr}$, so nodules survive at the surface only where hardly anything else is deposited.

Cosmic dust can be estimated. Between $5$ and $300$ tonnes a day reach the Earth's surface. Spread over $4\pi R^2 = 5.1\times10^{14}\unit{m^2}$, with a density of $3000\unit{kg/m^3}$, the upper value gives

$$
\frac{3\times10^5\times365\unit{kg/yr}}{5.1\times10^{14}\unit{m^2}\times3000\unit{kg/m^3}} \approx 7\times10^{-11}\unit{m/yr} = 7\times10^{-5}\unit{mm/kyr} .
$$

Even in the slowest clay it is only of the order of one part in ten thousand by volume.

**Thickness against distance from the ridge.** Let the plate move away from the ridge at constant speed $u$, and let sediment arrive at a constant rate $s$, without erosion or compaction. The crust at distance $x$ has age $t = x/u$, so the thickness is

$$
h(x) = \int_0^t s\,\dd t' = s\,\frac{x}{u}, \qquad\text{hence}\qquad s = u\,\frac{h}{x} .
$$

Observed thickness grows by about $100$ to $200\unit{m}$ for each $1000\unit{km}$, and $u$ is typically $20$ to $40\unit{km/Myr}$. The rate lies between $20\times0.1 = 2$ and $40\times0.2 = 8\unit{m/Myr}$, that is $2$ to $8\unit{mm/kyr}$.

*Check.* This falls between clay ($1$) and ooze ($10$), as it should for crust that first collects ooze on the shallow ridge and later clay in deep water. The estimate is a lower bound for the original deposit, because sediment is compacted: water is squeezed out as it is buried. If $\varphi$ is the porosity and $\rho_s$ the grain density, the quantity that compaction does not change is the mass accumulation rate, $s(1-\varphi)\rho_s$, in $\mathrm{kg\,m^{-2}\,yr^{-1}}$.

## How particles reach the bottom

A small sphere sinks at the speed at which its weight in water is balanced by viscous drag. From [Stokes' law](../../fluid-dynamics/viscous-fluids/stokes-flow.md), $6\pi\mu r w = \tfrac43\pi r^3\,\Delta\rho\,g$, so with the diameter $d = 2r$

$$
w = \frac{\Delta\rho\,g\,d^2}{18\,\mu} .
$$

Here $\Delta\rho$ is the excess density of the grain and $\mu$ the viscosity. For a mineral grain of $2\unit{\mu m}$, with $\Delta\rho = 1620\unit{kg/m^3}$ and $\mu = 1.5\times10^{-3}\unit{Pa\,s}$ for cold water, $w = 2.4\times10^{-6}\unit{m/s}$. It needs about $54$ years to fall $4000\unit{m}$. In a current of $1\unit{cm/s}$ it would drift about $17\,000\unit{km}$ in that time. This is one reason why clay is found all over the ocean.

Tests of plankton, too, would take $10$ to $50$ years one by one. Yet the sediment below matches the plankton above. The explanation is packaging: about $99\%$ of the tests are eaten and expelled in faecal pellets, which reach the bottom in $10$ to $15$ days. In $15$ days the same current moves them by only $13\unit{km}$.

## Reading a core

Sediment is sampled by dropping or pressing a tube into the bottom, or by drilling from a ship when hundreds of metres are needed. If layers are undisturbed, depth in the core is time.

*Example.* A core $10\unit{m}$ long covers $10\unit{m}/(10\unit{mm/kyr}) = 1$ million years in ooze, but $10$ million years in clay. The price of a long record is resolution. Burrowing animals mix the top of the sediment. If the mixed layer is $10\unit{cm}$ thick, events in the ooze are smeared over $100/10 = 10$ thousand years, and in the clay over $100$ thousand. For fine detail one looks for places with rapid accumulation.

The rate is never assumed in real work; ages come from [radiocarbon](../../geology/stratigraphy-and-dating/radiocarbon-dating.md) in young layers, [magnetic reversals](../../geology/stratigraphy-and-dating/magnetostratigraphy.md), fossils and volcanic ash. The ratio of oxygen-18 to oxygen-16 in foraminifera provides both a climate signal and a way to match cores. When ice sheets grow they store water poor in $^{18}\mathrm{O}$, and the ocean and the shells grown in it become richer in it. The resulting sequence of cold and warm *marine isotope stages* is one of the main lines of evidence for the timing of the ice ages. The signal mixes ice volume with the temperature of the water, so separating the two requires another proxy.

## Common mistakes

- **Reading a sediment map as a map of supply.** Clay falls everywhere; it is dominant only where the rest is missing.
- **Expecting very old sediment in the ocean.** The sea floor and its cover are carried into subduction zones, so the older record survives mainly on continents.
- **Treating depth in a core as proportional to age.** Rates change, layers can be missing, and a single turbidity current can deposit as much as normally arrives in thousands of years.

The shape of the basins that collect these deposits is described in [ocean basins](ocean-basins.md).
