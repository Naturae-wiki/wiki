---
id: climate-science/carbon-ocean-and-cryosphere/permafrost-carbon
title: "Permafrost and climate"
summary: "Carbon stored in frozen soils, thaw and its release of carbon dioxide and methane, and the permafrost carbon feedback."
prerequisites: [geology/geomorphology/periglacial-processes-and-permafrost, climate-science/carbon-ocean-and-cryosphere/global-carbon-budget]
tags: [permafrost, carbon-cycle, methane, climate-feedback]
aliases: [carbonio del permafrost, disgelo del permafrost, retroazione permafrost-carbonio]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Permafrost carbon cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Permafrost_carbon_cycle"
    license: "CC-BY-SA-4.0"
    note: "Carbon stocks, 25% volume loss per degree, observed warming, conflicting net flux estimates, CO2 and CH4 shares, abrupt thaw, IPCC range 14-175 Gt CO2-eq per degree, 0.09 degrees at 2 degrees."
  - title: "Permafrost"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Permafrost"
    license: "CC-BY-SA-4.0"
    note: "Definition, area, active layer thickness, geothermal gradient and base depth, 1035 Gt of carbon in the upper 3 m, expected loss of 5-15%, GWP of methane."
  - title: "Transient climate response to cumulative carbon emissions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Transient_climate_response_to_cumulative_carbon_emissions"
    license: "CC-BY-SA-4.0"
    note: "Likely range of the IPCC Sixth Assessment Report, 1.0-2.3 degrees per 1000 Gt of carbon."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "3380 Gt of carbon dioxide in the atmosphere in 2026 (432 ppm)."
---

A dead plant in a warm, damp soil is eaten by microbes within years. In a frozen soil it can last for millennia. Over a long cold history the ground of Siberia, Alaska and Canada has therefore piled up roots, moss and peat that never finished decaying. When the ground thaws, the microbes go back to work, and part of the carbon returns to the air as carbon dioxide and methane. Those gases warm the climate further, which thaws more ground. The loop is real, but its strength is often misjudged in both directions: the store is huge, while the fraction that escapes in a given century is small. This page estimates both.

## The frozen store

**Permafrost** is ground that stays at or below $0\,^\circ\mathrm{C}$ for at least two consecutive years. It underlies about 18 million $\mathrm{km^2}$. Above it lies the **active layer**, which thaws each summer; its average thickness in the Northern Hemisphere is about 1.45 m (2018 estimate), but under 0.5 m in the coldest regions. How the ground freezes and which landforms result is the subject of [periglacial processes and permafrost](../../geology/geomorphology/periglacial-processes-and-permafrost.md).

Carbon enters the frozen zone in two main ways. Where dust, silt or peat accumulates, the surface rises and the permafrost table rises with it, sealing the older soil below. This formed the thick, carbon-rich silts called *yedoma* during the last glacial period. Elsewhere, repeated freezing and thawing churns the soil (**cryoturbation**) and carries surface litter down until it freezes in.

The soils of the northern permafrost region hold an estimated 1460 to 1600 Gt of organic carbon ($1\unit{Gt}=10^{12}\unit{kg}$), of which about 1035 Gt lie in the upper 3 m. For comparison, the atmosphere in 2026 contains 3380 Gt of $\mathrm{CO_2}$, that is $3380\times12/44\approx922\unit{Gt}$ of carbon. The soil store is thus 1.6 to 1.7 times the atmospheric one. Part of it lies in the active layer or in unfrozen patches, so "permafrost-region carbon" is not all frozen today.

## Why thaw is slow at depth and fast in places

Heat must be conducted down from the surface, and ice must be melted. Take 10 m of ground with 40% ice by volume. With ice density $917\unit{kg/m^3}$ and latent heat $3.34\times10^5\unit{J/kg}$, melting it takes

$$
10\times0.40\times917\times3.34\times10^5\approx1.2\times10^9\unit{J/m^2}.
$$

If a steady extra flux of $1\unit{W/m^2}$ reaches the ice (an assumed, generous value), this needs $1.2\times10^9\unit{s}$, about 39 years. Several hundred metres of permafrost would need millennia, so what matters for the coming century is the top few metres. In that layer the volume of permafrost is expected to shrink by about 25% per degree of global warming.

Ice-rich ground does not always wait for conduction. Where it loses its ice it collapses, forming ponds (**thermokarst**) or slumping hillsides, and metres of soil can be exposed within days. This **abrupt thaw** affects a limited area, but one modelling study put its additional release at 60 to 100 Gt of carbon by 2300 under a very high emission scenario. Many large-scale models have represented gradual thaw alone.

Warming of the frozen ground itself is observed: up to $3\,^\circ\mathrm{C}$ in parts of northern Alaska from the early 1980s to the mid-2000s, and up to $2\,^\circ\mathrm{C}$ in parts of the Russian European North from 1970 to 2020. Such numbers come from thermometers lowered into boreholes, and the active layer is measured by probing at the end of summer.

## From thawed soil to gas

Once thawed, a decomposable carbon pool $C$ can be described, in the simplest model, by first-order decay with a rate that grows with temperature:

$$
\frac{\dd C}{\dd t}=-k(T)\,C,\qquad k(T)=k_0\,Q_{10}^{(T-T_0)/10}.
$$

At constant temperature the released fraction is $1-e^{-kt}$. Suppose the turnover time is 100 years at $5\,^\circ\mathrm{C}$ and $Q_{10}=2$ (illustrative values). After 80 years a soil at $5\,^\circ\mathrm{C}$ has lost $1-e^{-0.8}=55\%$ of this pool, and one at $0\,^\circ\mathrm{C}$ 43% (panel b). Real soils contain several pools, some far more resistant, and waterlogging, scarce nutrients and binding to iron minerals slow decay.

Oxygen decides the product. In drained soil, respiration gives $\mathrm{CO_2}$. In waterlogged soil, decay is slower, and part of the carbon leaves as $\mathrm{CH_4}$. A 2015 review found that oxygen-free sites had released 75 to 85% less carbon, with methane equal to 3 to 7% of the $\mathrm{CO_2}$ by weight of carbon. That small share still matters. One kilogram of carbon makes $16/12\unit{kg}$ of $\mathrm{CH_4}$ or $44/12\unit{kg}$ of $\mathrm{CO_2}$. With a 100-year [global warming potential](../climate-system-and-forcing/global-warming-potential.md) of 28, the ratio of their effects is

$$
\frac{28\times16/12}{44/12}\approx10.2
$$

per unit of carbon. A 5% methane share therefore adds about half as much warming effect as the $\mathrm{CO_2}$ it accompanies, or a third of the total. How much methane thawed ground will produce over decades is still debated.

Plants act in the opposite direction, because a warmer, deeper soil lets them grow more. The present net balance is consequently disputed. The 2019 Arctic Report Card gave a net release of 0.3 to 0.6 Gt of carbon per year; a 2022 study based on atmospheric observations from 1980 to 2017 found that permafrost regions had been gaining carbon.

## The feedback, quantified

Global warming is roughly proportional to cumulative emissions: $\Delta T=\lambda E$, where $\lambda$ here is the transient climate response to cumulative emissions, not a feedback parameter. The likely range assessed by the IPCC in 2021 is 1.0 to $2.3\,^\circ\mathrm{C}$ per 1000 Gt of carbon, or 0.27 to $0.63\,^\circ\mathrm{C}$ per 1000 Gt of $\mathrm{CO_2}$; take the midpoint, $\lambda=0.45\,^\circ\mathrm{C}$ per 1000 Gt.

Assume that thawing ground adds emissions in proportion to the warming, $E_\text{p}=\gamma\,\Delta T$, without delay, and that its $\mathrm{CO_2}$-equivalent emissions act like $\mathrm{CO_2}$. If $E$ denotes the human emissions, then

$$
\Delta T=\lambda\,(E+\gamma\,\Delta T)
\quad\Longrightarrow\quad
\Delta T=\frac{\lambda E}{1-\lambda\gamma}.
$$

The product $g=\lambda\gamma$ is the gain of the [feedback](../feedbacks-and-sensitivity/climate-feedbacks.md). The same IPCC report estimates $\gamma$ at 14 to 175 Gt of $\mathrm{CO_2}$-equivalent per degree, so

$$
g=0.45\times10^{-3}\times(14\ \text{to}\ 175)\approx0.006\ \text{to}\ 0.08 .
$$

**Worked example.** Let human emissions alone cause $\lambda E=2.0\,^\circ\mathrm{C}$. The feedback adds $2.0\,g/(1-g)$, between 0.01 and $0.17\,^\circ\mathrm{C}$. A published estimate at $2\,^\circ\mathrm{C}$ of warming is $0.09\,^\circ\mathrm{C}$, with a range of 0.04 to $0.16\,^\circ\mathrm{C}$ by 2100, without abrupt thaw: the same order, inside our band. Because $g$ is far below 1, the loop amplifies warming by at most about a tenth and does not run away.

**Check against the store.** At $2\,^\circ\mathrm{C}$, compounding a 25% loss per degree thaws $1-0.75^2=44\%$ of the permafrost in the upper 3 m (50% if the losses simply add). If the carbon is spread evenly, this means exposing roughly 450 Gt of it, or 1660 Gt of $\mathrm{CO_2}$. The emission range above, 28 to 350 Gt for two degrees, is 2 to 21% of that. Thawed does not mean released.

![(a) Extra warming from the permafrost feedback against the warming due to human emissions, for the lowest and highest IPCC values of $\gamma$ and $\lambda=0.45$ degrees per 1000 Gt; the point is the published estimate at 2 degrees. (b) Fraction of a decomposable carbon pool released after thaw at three soil temperatures, from the first-order model in the text with a 100-year turnover time at 5 degrees.](../../../figures/climate-science/carbon-ocean-and-cryosphere/permafrost-feedback-and-decay.svg)

## Common mistakes and links

- **Treating the whole stock as a bomb.** Some 5 to 15% of permafrost carbon is expected to be lost over decades to centuries even under a very high emission scenario.
- **Calling it negligible because it is slow.** Release goes on after human emissions stop, and refreezing the ground would take centuries. It also uses up part of the [remaining carbon budget](../mitigation-physics/remaining-carbon-budget.md).
- **Mixing units.** A tonne of carbon is 3.67 tonnes of $\mathrm{CO_2}$, and $\mathrm{CO_2}$-equivalent depends on the time horizon chosen for methane.
- **Confusing permafrost carbon with methane hydrates**, which are a separate store held stable by pressure and cold.

Whether permafrost counts as a global threshold is debated: collapse is abrupt locally, while the total area responds gradually; see [climate tipping points](../observed-and-projected-change/climate-tipping-points.md). The terms of the wider balance are in the [global carbon budget](global-carbon-budget.md) and the [methane and nitrous oxide budgets](methane-and-nitrous-oxide-budgets.md).
