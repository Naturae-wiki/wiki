---
id: geology/igneous-rocks-and-volcanism/bowens-reaction-series
title: "Bowen's reaction series"
summary: "The order in which minerals crystallise from a cooling basaltic magma, continuous and discontinuous branches, and its limits."
prerequisites: [geology/igneous-rocks-and-volcanism/origin-of-magma, geology/minerals/solid-solution-in-minerals]
tags: [igneous-petrology, crystallisation, magma, plagioclase, olivine]
aliases: ["serie di Bowen", "serie di reazione di Bowen"]
references:
  - title: "Bowen's reaction series"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bowen%27s_reaction_series
    license: CC-BY-SA-4.0
    note: "Checked: order of minerals in both branches, 1200 to 600 °C range, method of the experiments, link with weathering stability."
  - title: "Magma"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked: melting point of anorthite, Bowen's 1915 settling experiments, viscosity and density of basaltic magma, granitic residual melts."
  - title: "Plagioclase"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Plagioclase
    license: CC-BY-SA-4.0
    note: "Checked: zoning, slow diffusion, effect of water on the plagioclase liquidus, plagioclase as an unreliable thermometer."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Water freezes at one temperature. A magma does not: it is a mixture, and it solidifies over hundreds of degrees, one mineral after another. The order is not random. In a cooling basalt olivine and calcium-rich plagioclase come early, while quartz, if there is any, comes last. More surprising, crystals already formed do not simply sit and wait. They react with the liquid that is left and turn into something else. Norman L. Bowen worked out this order in the early 1900s. He melted powdered rock, held it at a chosen temperature, and looked at which minerals had grown. Repeating this at lower and lower temperatures gave the sequence that now bears his name.

## The two branches

**Bowen's reaction series** is the idealised order in which the common silicate minerals crystallise from a cooling basaltic magma whose early crystals are progressively removed. It has two branches, which run side by side from about $1200\unit{^\circ C}$ to about $600\unit{^\circ C}$.

- The **discontinuous branch** contains the iron-magnesium silicates: olivine, pyroxene, amphibole, biotite. Each has a different crystal structure, so the change from one to the next is a jump. The silicon-oxygen tetrahedra become more and more linked: isolated in olivine, then [single chains, double chains and sheets](../minerals/silicate-mineral-structures.md).
- The **continuous branch** is plagioclase. Its structure stays the same while its composition slides from calcium-rich (anorthite, $\mathrm{CaAl_2Si_2O_8}$) to sodium-rich (albite, $\mathrm{NaAlSi_3O_8}$). It is a [solid solution](../minerals/solid-solution-in-minerals.md).

The two meet at the bottom, where potassium feldspar, muscovite and quartz crystallise from the last liquid. These three are listed in order of appearance. They do not form by reaction with one another as the minerals above them do, so strictly this end is a sequence and not a reaction series.

![Left: scheme of the series, with temperature falling downwards; the vertical positions are not to scale. Right: melting loop of plagioclase, calculated for ideal solutions, against mole per cent of anorthite. Circles are liquids and squares the crystals in equilibrium with them, for a melt with 50 per cent anorthite (dotted line): first crystals at 1454 °C, an intermediate stage at 1400 °C, last liquid at 1283 °C.](../../../figures/geology/igneous-rocks-and-volcanism/bowen-series-and-plagioclase-loop.svg)

## Why crystals react

**Discontinuous reaction.** Olivine is poor in silica. As it crystallises, the remaining liquid grows richer in silica, until olivine is no longer stable beside it. For the magnesium end-members the reaction is

$$
\mathrm{Mg_2SiO_4\,(olivine) + SiO_2\,(in\ melt) \rightarrow 2\,MgSiO_3\,(pyroxene)} .
$$

The molar masses are $140.7$ and $60.1\unit{g/mol}$, so $1\unit{g}$ of silica from the melt converts $2.34\unit{g}$ of olivine. Now the outcome depends on contact. If the crystals stay in the liquid, they may be consumed entirely. If they sink, or if a rim of pyroxene seals them off, the silica that would have been used stays in the melt. The melt then ends richer in silica than it would have been otherwise. In thin sections, rims of pyroxene around rounded olivine show the reaction stopped halfway.

**Continuous reaction.** At any temperature within the loop on the right of the figure, crystals are richer in calcium than the liquid. On slow cooling both must shift towards sodium. The crystal can do this only by exchanging $\mathrm{Ca + Al}$ for $\mathrm{Na + Si}$ throughout its volume. Diffusion of this kind is very slow in the solid, because aluminium and silicon sit in the framework itself.

## A worked example: plagioclase

Treat liquid and crystals as ideal mixtures. As shown for [solid solutions](../../physical-chemistry/mixtures-and-interfaces/solid-liquid-phase-diagrams.md), for each component $i$

$$
\ln\frac{x_i^\text{l}}{x_i^\text{s}} = -\frac{\Delta_\text{fus}H_i}{R}\left(\frac1T - \frac1{T_i}\right),
$$

where $x_i^\text{l}$ and $x_i^\text{s}$ are mole fractions in liquid and solid, $T_i$ is the melting point, $\Delta_\text{fus}H_i$ the enthalpy of fusion and $R = 8.314\unit{J/(mol\,K)}$. Take $1553\unit{^\circ C}$ and $133\unit{kJ/mol}$ for anorthite, $1118\unit{^\circ C}$ and $62.8\unit{kJ/mol}$ for albite. Because the fractions in each phase add to one, both compositions follow at every temperature.

**Equilibrium crystallisation.** Cool a melt with $50\%$ anorthite (An50).

1. At $1454\unit{^\circ C}$ the first crystals appear. They are An83.
2. At $1400\unit{^\circ C}$ the liquid is An33 and all crystals have become An73. The [lever rule](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md) gives the solid fraction $(50 - 32.8)/(73.1 - 32.8) = 0.43$.
3. At $1283\unit{^\circ C}$ the last drop, An11, disappears. The solid is An50, as it must be: nothing has left the system.

**Fractional crystallisation.** Suppose instead that each crystal is isolated as soon as it forms. If a small amount $\dd n$ of solid leaves $n$ moles of liquid, the balance of anorthite gives

$$
\frac{\dd n}{n} = \frac{\dd x^\text{l}}{x^\text{s} - x^\text{l}} .
$$

Integrating along the loop, $37\%$ of the liquid is *still there* at $1283\unit{^\circ C}$, where equilibrium cooling had finished. About $30\%$ remains at $1200\unit{^\circ C}$, with only $4\%$ anorthite, and the last liquid approaches pure albite. The same melt has produced crystals from An83 to nearly An0. This is the central lesson: *separating crystals from liquid extends the range of compositions a single magma can yield*. It is the starting point of [magmatic differentiation](magmatic-differentiation.md).

## Evidence in rocks

- **Zoned crystals.** Many plagioclase crystals have calcium-rich cores and sodium-rich rims, visible under the [polarising microscope](../minerals/optical-mineralogy.md). They are fractional crystallisation in miniature: the core was cut off from the liquid by its own rim.
- **Settling.** In 1915 Bowen reported that olivine and pyroxene crystals sank through his cooling melts. For a natural estimate, use [Stokes' law](../../fluid-dynamics/viscous-fluids/stokes-flow.md), $v = 2\,\Delta\rho\,g\,r^2/(9\eta)$. With $r = 1\unit{mm}$, a density excess $\Delta\rho = 600\unit{kg/m^3}$ and basalt viscosities $\eta = 10$ to $100\unit{Pa\,s}$, a crystal sinks about $11$ to $1\unit{m}$ per day. That is fast compared with the cooling of a large magma chamber, although convection can keep crystals suspended.
- **Mineral partners.** Olivine occurs with calcic plagioclase, and quartz with potassium feldspar, because neighbours in the series grow from the same liquid. Magnesium-rich olivine and quartz are not expected together at equilibrium, since they would react to pyroxene.
- **Weathering.** At the Earth's surface olivine decays quickly and quartz hardly at all. The order of resistance, the *Goldich series*, runs roughly parallel to Bowen's: the minerals formed at the highest temperatures are furthest from the conditions in which they now find themselves. See [chemical weathering](../weathering-and-sedimentary-rocks/chemical-weathering.md).

## Limits and common mistakes

- **Water changes the order.** Amphibole and biotite contain hydroxyl, so a dry magma cannot make them. Dissolved water also lowers the crystallisation temperature of plagioclase much more than that of the mafic minerals, so plagioclase can appear late. Pressure and oxygen matter as well.
- **Not every magma ends with quartz.** A melt poor in silica and rich in alkalis can finish with feldspathoids such as nepheline.
- **Plagioclase is not a thermometer by itself.** The calculation above is for pure plagioclase. In basalt, other components dilute the melt, and plagioclase of the same composition crystallises well over a hundred degrees lower.
- **The series is not a recipe for all granite.** A gabbroic magma can leave a granitic residue, but only a small one. Large granite bodies need other sources too, notably [melting of the crust](origin-of-magma.md).
- **"Early minerals are finished before later ones start."** The intervals overlap: the two branches run at the same time, and in many basalts plagioclase and pyroxene grow together.

## Connections

The series explains why [igneous rocks are classified](classification-of-igneous-rocks.md) along a line from peridotite to granite, and why silica-rich magmas are cooler and [more viscous](magma-properties-and-viscosity.md). Run upwards, it gives a first idea of melting: a heated rock tends to lose the minerals at the bottom of the scheme first. The minerals themselves are treated under [feldspars and quartz](../minerals/feldspars-and-quartz.md) and [ferromagnesian silicates](../minerals/ferromagnesian-silicates.md).
