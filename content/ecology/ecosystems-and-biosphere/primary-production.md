---
id: ecology/ecosystems-and-biosphere/primary-production
title: "Primary production"
summary: "How much carbon plants and algae fix, how it is measured, and what limits it on land and in the sea."
prerequisites: [ecology/populations/scope-of-ecology]
tags: [primary-production, ecosystem-ecology, carbon, phytoplankton, limiting-nutrients]
aliases: [produzione primaria, produttività primaria netta, produttività primaria lorda]
references:
  - title: "Primary production"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Primary_production"
    license: "CC-BY-SA-4.0"
    note: "Global net production on land and in the sea, rates per square metre, terrestrial gross production, biomass share of marine producers, methods, iron-limited regions, critical depth."
  - title: "Biology 2e, Biogeography"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66411/index.cnxml"
    license: "CC-BY-4.0"
    note: "Net primary productivity as carbon fixed minus respiration, control by temperature and water, above-ground harvests that miss roots, upwelling and lake turnover."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Nearly every organism in an [ecosystem](../populations/scope-of-ecology.md) lives on organic matter that some other organism built from carbon dioxide. **Primary production** is the rate at which that building happens. Most of it is photosynthesis by plants, algae and cyanobacteria, the **primary producers**; a small part is done by microbes that use chemical energy instead of light, for example around hydrothermal vents. The picture to keep in mind is an income: carbon fixed per square metre per year. The producers spend part of it on their own respiration, and what is left is the budget of everything else that lives there.

## Gross and net production

**Gross primary production** (GPP) is all the carbon fixed per unit area and time. Producers also respire: they oxidise part of the new organic matter to run and repair their cells. If $R_\text{a}$ is this respiration of the producers (the autotrophs), **net primary production** is

$$
\mathrm{NPP} = \mathrm{GPP} - R_\text{a} .
$$

All three are rates, given here in grams of carbon per square metre per year. Subtracting the respiration of the consumers and decomposers too, $R_\text{h}$, gives **net ecosystem production**:

$$
\mathrm{NEP} = \mathrm{NPP} - R_\text{h} .
$$

NEP is positive when the ecosystem gains organic carbon and negative when it loses it, apart from carbon carried in or out as organic matter or burned in fires. A mature forest can therefore have a large NPP and an NEP near zero: it makes much new tissue each year, and about as much is decomposed.

Production must not be confused with **biomass** $B$, the carbon present at one moment, in $\mathrm{g/m^2}$. Production is a flow, biomass a stock. If $L$ is the rate at which producer tissue is eaten or shed as dead matter,

$$
\frac{\dd B}{\dd t} = \mathrm{NPP} - L ,
$$

so biomass stays constant when losses match production, however fast both are.

## How it is measured

No instrument reads NPP directly. Each method measures something related to it, and the difference matters.

**Harvest.** On land, one can measure the growth of biomass over a season and add the losses: $\mathrm{NPP} = \Delta B/\Delta t + L$. Roots are hard to dig out, and leaves eaten or shed between two harvests are easily missed, so simple harvests tend to underestimate.

**Light and dark bottles.** Water with its plankton is sealed in a clear bottle and in an opaque one. Oxygen rises or falls in the clear bottle by production minus respiration, and falls in the dark one by respiration alone. Suppose both start at $8.0\unit{mg/L}$ of $\mathrm{O_2}$ and after one day hold $8.9$ (light) and $7.6\unit{mg/L}$ (dark). Then

- net change in the light: $8.9 - 8.0 = 0.9\unit{mg/L}$ per day;
- respiration: $8.0 - 7.6 = 0.4\unit{mg/L}$ per day;
- gross production: $0.9 + 0.4 = 1.3\unit{mg/L}$ per day.

To convert to carbon, divide by the molar mass of oxygen, $1.3/32.0 = 0.0406\unit{mmol/L}$, and by the moles of $\mathrm{O_2}$ released per mole of carbon fixed, taken here as $1.2$. This gives $0.0339\unit{mmol/L}$, or $0.41\unit{mg/L}$ of carbon per day. Two cautions apply. The bottle also holds bacteria and small animals, so its respiration is that of the community, not $R_\text{a}$ alone. And the method assumes that respiration is equal in the light and in the dark.

**Radioactive carbon.** Adding $\mathrm{^{14}C}$ bicarbonate and counting the label in the cells is far more sensitive. Short incubations give a value close to gross production. In long ones part of the labelled carbon is respired again, and the result moves towards net production.

**Eddy covariance.** Instruments on a tower record the vertical wind and the $\mathrm{CO_2}$ concentration many times a second, which gives the net exchange between ecosystem and air. At night this is respiration; extrapolating it to daytime gives an estimate of GPP.

**Satellites.** The colour of the land and the sea reveals leaf cover and chlorophyll. A model turns these, with light and temperature, into production. This is how global maps are made, and their values depend on the model.

## The global budget

One widely used satellite-based estimate puts NPP at $56.4\unit{Pg}$ of carbon per year on land and $48.5\unit{Pg}$ in the ocean ($1\unit{Pg} = 10^{15}\unit{g}$, a billion tonnes). The total is $104.9\unit{Pg}$, with 54% on land and 46% at sea. Other methods give somewhat different figures.

The same estimate gives about $426\unit{g/m^2}$ per year for land without permanent ice and $140\unit{g/m^2}$ for the ocean. An average square metre of land is three times as productive; the ocean nearly catches up through its area. As a check, $56.4\times10^{15}/426 = 1.32\times10^{14}\unit{m^2}$ and $48.5\times10^{15}/140 = 3.46\times10^{14}\unit{m^2}$, close to the known areas of ice-free land and ocean.

Terrestrial GPP has been estimated at about $123\unit{Pg}$ per year. Comparing it with the NPP above, $56.4/123 = 0.46$: land plants respire roughly half of what they fix.

The stocks are strikingly different. Marine producers hold only about 0.2% of the biomass of all producers, yet do almost half of the production. The ratio of production to biomass is then about $(48.5/0.2)/(56.4/99.8) \approx 430$ times higher at sea. Much of a forest is long-lived wood; phytoplankton are single cells that divide within days and are eaten or die about as quickly.

## What limits production on land

Photosynthesis needs light, water, carbon dioxide, a suitable temperature and mineral nutrients. On land, climate explains much of the broad pattern. Leaves take in $\mathrm{CO_2}$ through pores, the stomata, and lose water vapour through the same pores. When water is short the stomata narrow and carbon uptake falls with water loss. Cold slows enzymes, freezes soil water and shortens the growing season. Production is therefore high in wet tropical forests and low in deserts and tundra.

Within a climate, soil nutrients matter, mostly nitrogen and phosphorus. A nutrient is **limiting** when adding it raises production. The test is an experiment, not a low concentration. Often adding nitrogen and phosphorus together has a larger effect than either alone, so the simple rule of one limiting factor at a time is an approximation.

## What limits production in the sea

Water is not scarce there; light and nutrients are, and they are found in different places. Light fades with depth $z$ approximately as

$$
I(z) = I_0\,e^{-kz},
$$

where $I_0$ is the light just below the surface and $k$ the attenuation coefficient, in $\mathrm{m^{-1}}$. Take gross production per volume as $P = P_\text{m} I/(I + K)$, which grows with light and then saturates, and respiration as a constant $R$. Production balances respiration at the **compensation depth**, where $P = R$:

$$
I_\text{c} = \frac{RK}{P_\text{m} - R}, \qquad z_\text{c} = \frac{1}{k}\ln\frac{I_0}{I_\text{c}} .
$$

With illustrative values $P_\text{m} = 40$ and $R = 4\unit{mg/(m^3\,d)}$ of carbon, $I_0 = 400$ and $K = 100\unit{\mu mol/(m^2\,s)}$, and $k = 0.10\unit{m^{-1}}$, one finds $I_\text{c} = 11.1\unit{\mu mol/(m^2\,s)}$ and $z_\text{c} = 36\unit{m}$.

Wind mixes the upper water, so a drifting cell visits all depths of the mixed layer. What counts is the total from the surface to its base $Z$. Since $\dd I = -kI\,\dd z$,

$$
\int_0^{Z} P\,\dd z = \frac{P_\text{m}}{k}\int_{I(Z)}^{I_0}\frac{\dd I}{I + K} = \frac{P_\text{m}}{k}\ln\frac{K + I_0}{K + I_0 e^{-kZ}} .
$$

This total levels off at $(40/0.10)\ln 5 = 644\unit{mg/(m^2\,d)}$, while respiration $RZ$ keeps growing. They are equal at the **critical depth**, here $644/4 = 161\unit{m}$. If mixing reaches deeper, the phytoplankton respire more than they fix.

![Two graphs with depth increasing downwards. Left: gross production falls with depth and crosses constant respiration at the compensation depth, 36 m; the shaded area above is the net gain. Right: totals from the surface to depth Z; gross production levels off while respiration grows in a straight line, and they meet at the critical depth, 161 m.](../../../figures/ecology/ecosystems-and-biosphere/light-and-critical-depth.svg)

Nutrients pull the other way. Dead cells and faeces sink out of the lit layer and release much of their nitrogen and phosphorus below it. Mixing and **upwelling** bring these back. Warm, stable, strongly layered waters therefore have plenty of light and little production, while upwelling coasts are among the richest waters. In parts of the Southern Ocean and the North Pacific nitrate remains unused at the surface because iron is scarce.

## Common mistakes and limits

- **"A large biomass means a large production."** Boreal forests hold much wood and grow slowly; plankton is the opposite case.
- **"NPP is the carbon an ecosystem stores."** Storage is closer to NEP, usually a small difference between large flows.
- **Mixing units.** Grams of carbon, of dry matter and of $\mathrm{CO_2}$ differ: $1\unit{g}$ of carbon corresponds to $3.67\unit{g}$ of $\mathrm{CO_2}$.
- **Trusting the critical depth too far.** The model takes constant light, uniform mixing and a fixed loss rate. Real losses include grazing, which varies, and blooms can begin before the mixed layer becomes shallow; what starts them is still debated.

## Connections

The page builds on the levels of organisation in [scope of ecology](../populations/scope-of-ecology.md). The chemistry of carbon fixation belongs to *photosynthesis*. What becomes of NPP is the next question: *energy flow in ecosystems* follows it through the consumers, *decomposition and nutrient cycling* follows dead matter back to mineral nutrients, *eutrophication* shows what an excess of nutrients does, and *terrestrial biomes* maps the control by temperature and rainfall.
