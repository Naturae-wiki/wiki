---
id: climate-science/mitigation-physics/carbon-dioxide-removal
title: "Carbon dioxide removal"
summary: "The physics and carbon accounting of afforestation, enhanced weathering, direct air capture and ocean-based removal, and their limits."
prerequisites: [climate-science/carbon-ocean-and-cryosphere/airborne-fraction-and-carbon-sinks, climate-science/mitigation-physics/remaining-carbon-budget]
tags: [climate, carbon-removal, enhanced-weathering, direct-air-capture, alkalinity]
aliases: [rimozione dell'anidride carbonica, rimozione del biossido di carbonio, emissioni negative]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Carbon dioxide removal"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_removal"
    license: "CC-BY-SA-4.0"
    note: "IPCC definition, about 2 Gt per year in 2023, potential up to 10 Gt per year (2019 report), forest area per Mt, permanence, ocean methods and their estimates."
  - title: "Enhanced weathering"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Enhanced_weathering"
    license: "CC-BY-SA-4.0"
    note: "Dissolution reactions of forsterite and calcite, net carbon balance after carbonate precipitation, factors limiting the rate, ocean variants."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Concentration above 422 ppm in 2024."
---
If a bath is too full, there are two things to do: close the tap, and open the drain. Reducing emissions is the first. **Carbon dioxide removal** (CDR) is the second: taking the gas out of the air by a deliberate human activity and storing it for a long time in rocks, on land, in the ocean or in products. The natural uptake by forests and seas that would happen anyway does not count. The difficulty is to show that the removal is additional, and that the carbon does not come back.

## The accounting

Let $R$ be the carbon dioxide taken from the air by an activity, $E_\text{proc}$ all the emissions caused by the activity itself (energy, transport, materials, changes in land use), and $L$ the gas that later leaks from the store. The net removal is

$$
R_\text{net}=R-E_\text{proc}-L .
$$

A method with $R_\text{net}<0$ makes things worse, however much gas it captures.

Capturing carbon dioxide from the chimney of a power plant burning fossil fuel is *not* removal: it prevents an emission. The same equipment gives a removal if the fuel is biomass, whose carbon came from the air, and if the captured gas is stored. This is called *bioenergy with carbon capture and storage*.

**The air responds.** Removing a tonne does not lower the content of the air by a tonne for ever. The ocean and the land, which had absorbed part of the past emissions, now absorb less or give some back. Removal is, to a first approximation, an emission with the opposite sign, and the [airborne fraction](../carbon-ocean-and-cryosphere/airborne-fraction-and-carbon-sinks.md) applies to it as well. Take the illustrative rule used for [committed warming](committed-warming.md), in which a share $0.40$ of a pulse disappears with a time constant of $20$ years, $0.35$ with $300$ years, and $0.25$ stays. The reduction still present after $t$ years is, for each tonne removed,

$$
r(t)=0.25+0.35\,e^{-t/300}+0.40\,e^{-t/20},
$$

which gives $0.83$ after $10$ years, $0.58$ after $50$ and $0.50$ after $100$ (panel a). The symmetry between emission and removal is not exact in detailed models, but for moderate amounts it is a good guide.

**Leakage.** If the tonne is released after 40 years, the final effect on the air is nearly zero. For some decades it is even positive, because the sinks had taken up less in the meantime: in the same model $+0.39$ tonnes just after the release, and $+0.17$ twenty years later. Temporary storage delays warming, without changing the cumulative emissions that set the [remaining carbon budget](remaining-carbon-budget.md).

![(a) Change of carbon dioxide in the air after removing one tonne at time zero, stored permanently (blue) or released after 40 years (red), with the illustrative response of the text. (b) Minimum work to separate one tonne of carbon dioxide at 25 °C against its mole fraction in the source gas; the dots mark air at 420 ppm and a gas with 10 per cent.](../../../figures/climate-science/mitigation-physics/removal-response-and-minimum-work.svg)

## Forests

A growing forest turns carbon dioxide into wood and soil matter by photosynthesis. When it matures, after about 20 to 100 years depending on the species, decay balances growth: the store is full and the removal stops.

**Area.** One comparison gives $3100$–$4650\unit{km^2}$ of trees to remove $1\unit{Mt}$ of $\mathrm{CO_2}$ a year, or $2.2$–$3.2$ tonnes per hectare per year. Removing $1\unit{Gt}$ a year would thus take a thousand times more, $3.1$–$4.6$ million square kilometres, the area of a subcontinent, and only while the trees are growing.

Two physical effects complicate the balance. Fire, drought, disease or felling can return the carbon in a short time. And forests are darker than grass or snow-covered ground, so they absorb more sunlight. At high latitudes this warming can offset much of the benefit of the carbon, while in the humid tropics evaporation and clouds tend to add to the cooling.

## Enhanced weathering and ocean alkalinity

Rain, slightly acid because of dissolved carbon dioxide, attacks silicate rocks. This is the process that regulates climate in the [long-term carbon cycle](../paleoclimate/long-term-carbon-cycle.md). The reaction is slow, and it occurs only at the surface of the grains. Grinding the rock increases the surface: a mass $M$ of spheres of radius $a$ and density $\rho$ has a total area $3M/(\rho a)$, so grains ten times smaller react up to ten times faster. Grinding, however, costs energy, which enters $E_\text{proc}$.

For forsterite, the magnesium mineral of olivine,

$$
\mathrm{Mg_2SiO_4+4\,CO_2+4\,H_2O\to2\,Mg^{2+}+4\,HCO_3^-+H_4SiO_4}.
$$

One mole, $140.7\unit{g}$, takes up four moles of $\mathrm{CO_2}$, $176.0\unit{g}$. The maximum is therefore $176.0/140.7=1.25$ tonnes of gas per tonne of rock. Two effects lower it.

First, the dissolved ions carry **alkalinity**, the excess of positive charge that is balanced mainly by bicarbonate and carbonate. Neglecting the other ions, alkalinity and dissolved inorganic carbon are

$$
\mathcal A=[\mathrm{HCO_3^-}]+2[\mathrm{CO_3^{2-}}],\qquad
\mathcal C=[\mathrm{CO_2}]+[\mathrm{HCO_3^-}]+[\mathrm{CO_3^{2-}}].
$$

Call $h$ and $c$ the concentrations of bicarbonate and carbonate. For water in equilibrium with air of fixed composition, $[\mathrm{CO_2}]$ is constant, and the equilibrium $\mathrm{CO_2+CO_3^{2-}+H_2O\rightleftharpoons2\,HCO_3^-}$ requires $c\propto h^2$, hence $\dd c=2(c/h)\,\dd h$. With $q=c/h$,

$$
\frac{\dd\mathcal C}{\dd\mathcal A}=\frac{1+2q}{1+4q}.
$$

For $q\approx0.1$, a value of the order found in surface sea water, the ratio is $1.2/1.4=0.86$. Each unit of added alkalinity stores somewhat less than one molecule of $\mathrm{CO_2}$, because part of the bicarbonate becomes carbonate. The realistic maximum for forsterite is then about $1.07\unit{t/t}$. Removing $1\unit{Gt}$ a year requires nearly a billion tonnes of rock a year, fully dissolved.

Second, if the ions later precipitate as carbonate, half of the carbon is released again: $\mathrm{Ca^{2+}+2\,HCO_3^-\to CaCO_3+CO_2+H_2O}$. For silicates a net storage remains. For limestone, dissolved and then precipitated, the net result is zero.

The same chemistry works in the sea, by adding ground minerals or hydroxides (*ocean alkalinity enhancement*). The source gives a potential of $0.1$ to $1\unit{Gt}$ of $\mathrm{CO_2}$ a year, and calls it uncertain. *Ocean fertilisation*, which feeds plankton with nutrients, stores carbon for only $10$ to $100$ years according to the same source, since most of the sinking matter is decomposed at depth.

## Direct air capture

Machines can bind carbon dioxide from the air to a liquid or a solid and release it, concentrated, by heating or by lowering the pressure. Thermodynamics sets a minimum work. To bring one mole of an ideal gas at temperature $T$ from the partial pressure $xp$ to the pressure $p$, reversibly,

$$
w_\text{min}=RT\ln\frac1x .
$$

This holds when only a small fraction of the gas is taken from each volume of air, so that $x$ stays constant.

**Example.** For air with $x=4.2\times10^{-4}$, the level of the mid-2020s, at $298\unit{K}$,

$$
w_\text{min}=8.314\times298.15\times\ln(2381)=19.3\unit{kJ/mol},
$$

that is $438\unit{MJ}$ or $122\unit{kWh}$ per tonne. For a flue gas with $x=0.10$ it is $36\unit{kWh}$, 3.4 times less. Dilution by a factor of 240 costs only a factor of 3.4 in *minimum* work, because of the logarithm. The practical burden of dilution lies elsewhere: a tonne of the gas is contained in $1/(44.0\times10^{-6}\times4.2\times10^{-4})=5.4\times10^7$ moles of air, about $1.3$ million cubic metres at 25 °C, which must be blown through the machine. Real plants need more energy than the minimum.

At the limit, $10\unit{Gt}$ a year would need $1200\unit{TWh}$, a continuous $139\unit{GW}$. If this energy came from burning coal without capture, with an assumed emission of $0.9$ tonnes per MWh of electricity, $E_\text{proc}$ would be $0.122\times0.9=0.11$ tonnes for each tonne captured. A plant that used five times the minimum would already lose more than half of the gain. The advantage of the method is that the gas, injected into suitable rock, can stay there for thousands of years or more, and that it needs little land.

## How much, and how certain

In 2023 removals were estimated at about $2\unit{Gt}$ of $\mathrm{CO_2}$ a year, almost all from planting and restoring forests, equivalent to about 4 % of the greenhouse gases emitted per year. A report of 2019 judged that up to $10\unit{Gt}$ a year might be reached safely and economically with the technologies then known, if deployed worldwide. Such figures are potentials, not forecasts, and those of different methods cannot simply be added, because they compete for land, energy and storage.

Measurement is part of the problem. Gas injected into a well can be metered. Carbon in soils, or alkalinity dispersed in a sea, must be inferred from small changes against a large and variable background, with models.

## Common mistakes

- **Counting gross instead of net removal**, or a prevented emission as a removal.
- **Treating all tonnes as equal.** A tonne in a forest and one in a rock have different expected lifetimes.
- **Expecting an immediate climate recovery.** Removal lowers the temperature roughly in proportion to the net amount removed, but sea level and ice respond over centuries.

## Where it leads

Removal is needed in principle wherever some emissions remain and the net total must be zero, and to come back after exceeding a budget. It acts on the cause of the forcing, unlike [solar radiation modification](solar-radiation-modification.md), which acts on sunlight.
