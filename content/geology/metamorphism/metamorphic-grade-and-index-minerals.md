---
id: geology/metamorphism/metamorphic-grade-and-index-minerals
title: "Metamorphic grade and index minerals"
summary: "Barrovian zones from chlorite to sillimanite, isograds, and the aluminosilicate triple point as a pressure-temperature marker."
prerequisites: [geology/metamorphism/metamorphic-rock-classification]
tags: [metamorphism, index-minerals, isograds, barrovian-zones, aluminosilicates]
aliases: ["grado metamorfico", "minerali indice", "isograde metamorfiche"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Index mineral"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Index_mineral
    license: CC-BY-SA-4.0
    note: "Checked: Barrow's zones of 1912 and the minerals listed for each zone in metamorphosed mudrock."
  - title: "Metamorphic zone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphic_zone
    license: CC-BY-SA-4.0
    note: "Checked: definitions of isograd and zone, effect of rock composition, Barrovian and Buchan sequences and their settings."
  - title: "Metamorphic series"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphic_series
    license: CC-BY-SA-4.0
    note: "Checked: Buchan series at lower pressure than the Barrovian, by about 1 kbar; difference between a series and a zone."
  - title: "Metamorphism"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphism
    license: CC-BY-SA-4.0
    note: "Checked: aluminosilicate changes at 190 and 800 degrees C at 1 atm, direct kyanite-sillimanite change above about 4 kbar, retrograde changes, muscovite breakdown."
  - title: "Geothermobarometry"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geothermobarometry
    license: CC-BY-SA-4.0
    note: "Checked: garnet-biotite thermometer, GASP barometer, assumption of equilibrium."
---

Walk across a mountain belt that erosion has cut down to its roots, and the rocks change under your feet even where they all began as the same mud. First there is slate with green chlorite. Some kilometres on, brown biotite appears, then garnets, then blue kyanite. Nothing about the original mud has changed. What changes is how hot and how deep each rock once was. The minerals act as thermometers and pressure gauges that stopped when the rock cooled, and **metamorphic grade** is the first, rough way of reading them.

## Grade, index minerals, zones, isograds

**Metamorphic grade** is an informal measure of the intensity of metamorphism, mainly of its temperature. Low, medium and high grade have no exact limits. In the [classification](metamorphic-rock-classification.md) of rocks made from mudstone, slate and phyllite are low grade, schist medium and gneiss high.

An **index mineral** is one whose appearance marks a certain grade in rocks of a certain composition. On a map:

- an **isograd** is a line joining the places where an index mineral first appears (or finally disappears) as grade increases;
- a **metamorphic zone** is the band between two such lines, named after its index mineral.

An isograd is the trace on the ground of a tilted or curved surface inside the crust, just as a [geological map](../field-methods/geological-maps.md) shows the trace of a bed. It marks a chemical reaction, not a layer of rock, and it can cut across the bedding.

## Barrow's zones

George Barrow mapped such zones in the Scottish Highlands and described them in papers of 1893 and 1912. In metamorphosed mudrock, or **pelite**, the sequence of increasing grade is

chlorite → biotite → garnet → staurolite → kyanite → sillimanite.

![Minerals found in metamorphosed mudrock in each Barrovian zone. Bars show where a mineral is part of the typical assemblage; the interrupted bar means that staurolite may or may not be present in the kyanite zone. Plagioclase, also present, is left out. The widths of the zones have no meaning](../../../figures/geology/metamorphism/barrovian-zone-minerals.svg)

A zone is defined by the mineral that *arrives*. Biotite is still abundant in the sillimanite zone, so finding biotite shows that the biotite isograd has been crossed, not that the rock is in the biotite zone. The highest-grade index mineral present is the one to use.

**Why minerals change.** At given temperature and pressure the stable minerals are those that together have the lowest [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md). Heating favours products of high entropy. Water set free as a fluid has a large entropy, so most reactions with rising temperature, called **prograde**, release the water held in clay, chlorite and mica. An example at high grade is the breakdown of muscovite with quartz:

$$
\mathrm{KAl_2(AlSi_3O_{10})(OH)_2 + SiO_2 \rightarrow Al_2SiO_5 + KAlSi_3O_8 + H_2O}.
$$

The products are sillimanite, potassium feldspar and water. Once the water has escaped, the reaction can hardly run backwards. This is a main reason why high-grade minerals survive the slow return to the surface. Where water gets in again along cracks, **retrograde** changes occur, such as garnet altering to chlorite.

## The aluminosilicates: one formula, three minerals

Kyanite, andalusite and sillimanite all have the formula $\mathrm{Al_2SiO_5}$ but different crystal structures. No other element and no water takes part in their changes, so they form a one-component [phase diagram](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md): three fields, three lines, one triple point.

Kyanite is the densest and is favoured by pressure. Andalusite is the least dense and exists only at low pressure. Sillimanite has the highest entropy and is favoured by heat. The slope of each boundary follows from the [Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md), $\dd p/\dd T = \Delta S/\Delta V$. Rounded values are:

| Change | $\Delta S$ in $\mathrm{J/(mol\,K)}$ | $\Delta V$ in $\mathrm{cm^3/mol}$ | Slope in $\mathrm{MPa/K}$ |
|---|---|---|---|
| kyanite → andalusite | $9.0$ | $+7.44$ | $+1.21$ |
| andalusite → sillimanite | $2.9$ | $-1.63$ | $-1.78$ |
| kyanite → sillimanite | $11.9$ | $+5.81$ | $+2.05$ |

The third row is the sum of the first two, as it must be. At atmospheric pressure the first two changes occur near $190$ and $800\unit{^\circ C}$. If the slopes are constant, the lines are $p = 1.21\,(T - 190)$ and $p = 1.78\,(800 - T)$, with $p$ in $\mathrm{MPa}$ and $T$ in $\mathrm{^\circ C}$. They meet at

$$
T = \frac{1.78\times800 + 1.21\times190}{1.78 + 1.21} \approx 553\unit{^\circ C}, \qquad p \approx 440\unit{MPa}.
$$

This agrees with the usual statement that above about $400\unit{MPa}$ kyanite changes directly to sillimanite. Laboratory determinations of the triple point differ by some tens of degrees and tens of megapascals, because the energy differences are tiny and the reactions slow. Treat it as roughly $500$ to $550\unit{^\circ C}$ and $400\unit{MPa}$.

![Stability fields of the aluminosilicates computed from the slopes in the table, with depth for a crust of density 2800 kilograms per cubic metre. A gradient of 40 °C/km (dot-dashed) crosses the andalusite field; one of 30 °C/km (dashed) goes from kyanite straight to sillimanite](../../../figures/geology/metamorphism/aluminosilicate-stability-fields.svg)

## Worked example: which gradient makes andalusite?

Under rock of density $2800\unit{kg/m^3}$ the pressure grows by $\rho g = 27.5\unit{MPa}$ per kilometre. The triple point at $440\unit{MPa}$ corresponds to a depth of $440/27.5 = 16\unit{km}$. With a surface at $10\unit{^\circ C}$, the average gradient down to that point is $(553 - 10)/16 \approx 34\unit{^\circ C/km}$.

This number separates two kinds of metamorphic belt.

- **Cooler than about $34\unit{^\circ C/km}$.** The path passes below the triple point in the diagram, from kyanite to sillimanite. At $30\unit{^\circ C/km}$ the change comes at $p = 544\unit{MPa}$, a depth of $20\unit{km}$ and $604\unit{^\circ C}$. This is the **Barrovian** pattern, typical of [continental collision](../tectonics-and-mountain-building/continental-collision.md), where the crust is thickened.
- **Hotter.** At $40\unit{^\circ C/km}$ andalusite becomes stable at $10\unit{km}$ and $426\unit{^\circ C}$, and sillimanite replaces it at $14\unit{km}$ and $580\unit{^\circ C}$. This is the **Buchan** pattern of north-east Scotland: biotite, cordierite, andalusite, sillimanite. It occurs where the crust is thin or heated by magma.

The two sequences lie side by side in Scotland, so one mountain belt can record more than one gradient.

**Check.** $\Delta S/\Delta V$ has units $\mathrm{J/(m^3\,K) = Pa/K}$. A steeper gradient means less pressure at a given temperature, which favours the less dense andalusite, as found.

These "gradients" join the points where different rocks were hottest. Those rocks reached their peaks at different times, so the line is not a true geotherm of any one moment. The page on [P-T-t paths](pressure-temperature-time-paths.md) takes up this point.

## Common mistakes and limits

- **Forgetting composition.** Several index minerals of the Barrow series grow only in aluminium-rich rocks such as pelite. A quartzite between two garnet schists has no garnet, yet was just as hot. The absence of a mineral proves little until the composition is known.
- **Taking an isograd as an isotherm.** The temperature of a reaction also depends on pressure, on the iron and magnesium content of the minerals and on the composition of the fluid.
- **Expecting instant reaction.** Kyanite and andalusite can persist outside their fields for millions of years. All three in one rock may record a history, not conditions at the triple point.
- **Equating grade with depth.** Beside an intrusion the grade can be high within a kilometre or so of the surface.
- **Relying on one mineral.** Better estimates use element exchange between minerals in contact, such as iron and magnesium between garnet and biotite for temperature, and pressure-sensitive assemblages such as garnet, aluminosilicate, quartz and plagioclase. These too assume equilibrium.

## Connections

Grade orders rocks along a single line and works best for one composition. [Metamorphic facies](metamorphic-facies.md) replace the line by an area in pressure and temperature and apply to all compositions. The structures of the minerals are described under [silicate structures](../minerals/silicate-mineral-structures.md).
