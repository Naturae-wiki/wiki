---
id: climate-science/carbon-ocean-and-cryosphere/ice-sheet-mass-balance
title: "Ice sheet mass balance"
summary: "Accumulation, surface melt and ice discharge of Greenland and Antarctica, and measurement by gravimetry, altimetry and velocity."
prerequisites: [climate-science/carbon-ocean-and-cryosphere/glaciers-in-a-changing-climate]
tags: [climate, cryosphere, ice-sheets, greenland, antarctica, satellite-gravimetry]
aliases: [bilancio di massa delle calotte glaciali, calotta groenlandese, calotta antartica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Greenland ice sheet"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Greenland_ice_sheet"
    license: "CC-BY-SA-4.0"
    note: "Area, volume, 7.4 m equivalent; budget terms of the 2001 IPCC report; balance by decade 1970s-2018; 3902 Gt lost 1992-2018; 266 Gt/yr since 2002; Kangerlussuaq speeds."
  - title: "Antarctic ice sheet"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antarctic_ice_sheet"
    license: "CC-BY-SA-4.0"
    note: "Area and volume; IMBIE loss of 2720 +- 1390 Gt in 1992-2017, West Antarctica and Peninsula terms; the 12 Gt/yr estimate for 2012-2016; projected 11 cm by 2100."
  - title: "Ice stream"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice_stream"
    license: "CC-BY-SA-4.0"
    note: "Share of the mass leaving through ice streams: about 90% in Antarctica and 50% in Greenland; typical widths, thickness and speeds."
---

An ice sheet earns ice as snow and spends it in two ways: by melting, and by pushing ice into the sea. Its **mass balance** is income minus spending in a year. The two flows are both very large and almost equal, and the balance is the small difference between them, which is what changes sea level. Weighing something of the size of a continent to within a tiny fraction of its mass each year sounds impossible. It is now done in three independent ways, and comparing them is the best guarantee that the answer is right.

## The terms of the budget

The ideas are those used for [mountain glaciers](glaciers-in-a-changing-climate.md), with one more important term. Let $M$ be the mass of *grounded* ice, the ice resting on the bed. Then

$$
\frac{\dd M}{\dd t}=\underbrace{P-R}_{\text{surface mass balance}}-\,D-K ,
$$

all in gigatonnes per year ($1\unit{Gt}=10^{12}\unit{kg}$). $P$ is accumulation, that is, snowfall minus sublimation and drifting; $R$ is **runoff**, the meltwater that reaches the sea; $D$ is **discharge**, the ice that crosses the grounding line or the calving front; $K$ is melting at the bed. Meltwater that sinks into the snow and freezes again is not runoff, so melting and loss are different quantities.

Ice that is already floating displaces its own weight of water, so its melting hardly changes sea level. This is why the budget is closed at the grounding line, not at the front of the ice shelves.

To convert mass to sea level, divide by the ocean area, $3.62\times10^{14}\unit{m^2}$: one millimetre of water has a mass of $3.62\times10^{14}\unit{kg}$, so

$$
362\unit{Gt}\ \longleftrightarrow\ 1\unit{mm}.
$$

## Two ice sheets, two regimes

| | Greenland | Antarctica |
|---|---|---|
| Area ($10^6\unit{km^2}$) | $1.7$ | $14$ |
| Ice volume ($10^6\unit{km^3}$) | $2.9$ | $26.5$ |
| Main loss | melting and discharge, similar shares | discharge, mostly (about $90\,\%$ of all loss) by ice streams |

**Greenland** reaches latitudes where summer air is above freezing along the whole margin. The assessment published by the IPCC in 2001 gave, for the period then observed, accumulation $520\pm26$, runoff $297\pm32$, bottom melting $32\pm3$ and iceberg production $235\pm33\unit{Gt}$ per year. The balance is

$$
520-297-32-235=-44\unit{Gt/yr}.
$$

If the four errors are independent, they add in quadrature, $\sqrt{26^2+32^2+3^2+33^2}=53$. The result, $-44\pm53$, is compatible with zero, though the large terms were known to between $5$ and $14\,\%$. This is the basic difficulty of the subject.

**Antarctica** is so cold that surface runoff is small. Snow falls, flows outwards for a long time and leaves mostly through fast ice streams into floating shelves. There warming acts on both sides of the budget. Warmer air carries more moisture and brings more snow to the interior, whereas warmer sea water thins the shelves from below and lets the [ice streams accelerate](ice-sheet-dynamics.md).

![(a) Terms of the Greenland mass budget as given in the 2001 IPCC assessment, with their uncertainties. (b) Average net balance of the Greenland ice sheet by period, 1970s to 2018, from published estimates](../../../figures/climate-science/carbon-ocean-and-cryosphere/greenland-mass-budget.svg)

## Three ways of measuring

**Gravimetry.** The two GRACE satellites (from 2002) and their successors GRACE-FO follow each other on the same orbit. A concentration of mass attracts first the leading satellite and then the other, and the change of their distance reveals it. Repeating the map every month gives the change of mass directly, with no need to know a density. The resolution is poor, hundreds of kilometres, and the satellites also feel the rock. Ever since the last glaciation the mantle has been flowing back under the ice sheets. A mean uplift of only $1\unit{mm}$ per year under Antarctica, filled by rock of density $3300\unit{kg/m^3}$, is a mass gain of

$$
14\times10^{12}\unit{m^2}\times10^{-3}\unit{m/yr}\times3300\unit{kg/m^3}=4.6\times10^{13}\unit{kg/yr}=46\unit{Gt/yr},
$$

comparable to the balance itself. It must be removed with a model of the rebound. The method is a time-dependent form of [gravimetry](../../geophysics/solid-earth/gravimetry.md).

**Altimetry.** Radar or laser pulses give the height of the surface, and repeated passes give its change $\Delta h$. The mass follows as $\Delta M=\rho\,\Delta h\,S$ over the area $S$. The same uplift of $1\unit{mm}$ per year taken for ice would count as only $13\unit{Gt}$ per year. The weak point here is the density $\rho$. If the surface falls because old ice is flowing away, $\rho=917\unit{kg/m^3}$. If it falls because recent snow has become compact, no mass has been lost at all.

**Velocity, or input minus output.** Satellite radar tracks the motion of the ice, and airborne radar measures its thickness $H$. The discharge through a gate of width $w$ is $D=\rho Hvw$, with $v$ the speed averaged over depth. Accumulation and runoff come from a regional climate model checked against snow pits. This method alone shows *why* mass changes, but it subtracts two large numbers.

## Worked example

*One glacier.* Kangerlussuaq Glacier in south-east Greenland is about $7\unit{km}$ wide and $1\unit{km}$ thick. It moved at 5-6 km per year in 1988-1995 and at $14\unit{km}$ per year in 2005. If the whole section moves at that speed,

$$
D=917\times10^3\times1.4\times10^4\times7\times10^3=9.0\times10^{13}\unit{kg/yr}=90\unit{Gt/yr},
$$

against about $35\unit{Gt}$ per year at the earlier speed. These are upper estimates, because ice is thinner and slower near the sides. Even so, one outlet can change the balance of the whole island by tens of gigatonnes within a decade.

*The whole sheet.* GRACE data give Greenland a mean loss of $266\unit{Gt}$ per year since 2002. This is $266/362=0.73\unit{mm}$ of sea level per year. If all of it were ice, the mean lowering would be $266\times10^{12}/(917\times1.71\times10^{12})=0.17\unit{m}$ per year. In reality the interior changes little and the coast thins by metres.

*Check against the size.* The mass is $2.9\times10^6\unit{km^3}\times0.917\unit{Gt/km^3}=2.7\times10^6\unit{Gt}$. At a constant $266\unit{Gt}$ per year it would last ten thousand years. This is a scale, not a forecast: the rate depends on the climate, and as the surface sinks into warmer air melting increases, a positive feedback between height and mass balance.

## What has been observed

For Greenland the published averages are a gain of $47\unit{Gt}$ per year in the 1970s, then losses of about $51$ (1980-1990), $41$ (1990-2000), $187$ (2000-2010) and $286\unit{Gt}$ per year (2010-2018). From 1992 to 2018 it lost about $3900\unit{Gt}$, or $10.8\unit{mm}$ of sea level. Single years vary widely with the summer weather; 2019 had an estimated loss of $586\unit{Gt}$. Glacier discharge explains between a half and two thirds of the loss since the 1980s, and surface processes the rest.

For Antarctica a 2018 intercomparison of all methods found a loss of $2720\pm1390\unit{Gt}$ in 1992-2017, that is $109\pm56\unit{Gt}$ per year or $7.6\unit{mm}$ in total. The loss is concentrated in West Antarctica, where it rose from $53\pm29$ to $159\pm26\unit{Gt}$ per year between 1992 and the last five years of the study. East Antarctica is close to balance or gaining, and its sign has been debated. An analysis of 2021 found only $12\unit{Gt}$ per year of net loss for 2012-2016, because it assigned a larger gain to the East. That losses in the West are large and growing is well established; the total for the continent is less certain.

## Common mistakes

- **Taking melt area for mass loss.** In July 2012 melting touched $97\,\%$ of Greenland's surface, but a wet surface is not a loss: part of the water can freeze again in the snow.
- **Taking more snowfall as proof of growth.** It is one term; discharge can grow more.
- **Mixing sea ice, ice shelves and ice sheets.** Sea ice is frozen sea water a few metres thick. The extent of sea ice says nothing direct about the mass of grounded ice.
- **Extrapolating a short record.** A decade of weather can hide or exaggerate the trend.

These losses enter the budget of [sea level rise](sea-level-rise.md).
