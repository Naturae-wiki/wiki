---
id: climate-science/carbon-ocean-and-cryosphere/methane-and-nitrous-oxide-budgets
title: "Methane and nitrous oxide budgets"
summary: "Natural and human sources of methane and nitrous oxide, atmospheric sinks and the recent rise in methane."
prerequisites: [climate-science/carbon-ocean-and-cryosphere/global-carbon-budget, climate-science/climate-system-and-forcing/greenhouse-gases-and-absorption-bands]
tags: [climate, methane, nitrous-oxide, greenhouse-gases, atmospheric-chemistry]
aliases: [bilancio globale del metano, bilancio del protossido di azoto]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Global Methane Budget 2000-2020"
    author: "Saunois M. et al., Earth System Science Data 17, 1873 (2025)"
    url: "https://essd.copernicus.org/articles/17/1873/2025/essd-17-1873-2025.html"
    license: "CC-BY-4.0"
    note: "Top-down and bottom-up sources and sinks for 2010-2019 and 2020, 2.75 Tg per ppb, lifetime about 9 years, 1912 ppb in 2022."
  - title: "Global nitrous oxide budget (1980-2020)"
    author: "Tian H. et al., Earth System Science Data 16, 2543 (2024)"
    url: "https://essd.copernicus.org/articles/16/2543/2024/essd-16-2543-2024.html"
    license: "CC-BY-4.0"
    note: "Sources by sector, stratospheric sink, 4.79 Tg N per ppb, lifetime 117 years in the 2010s, concentrations in 1750 and 2022, growth rate for 2010-2019."
  - title: "Atmospheric methane"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atmospheric_methane"
    license: "CC-BY-SA-4.0"
    note: "722 ppb in 1750, 1803 in 2011, 1866 in 2019, plateau and renewed growth, isotope debate, lifetimes 9.6 and 12 years, OH sink."
---

Carbon dioxide accumulates: part of what is emitted today will still be in the air in a thousand years. Methane and nitrous oxide are different, because chemical reactions destroy them. The air therefore works like a bath with the plug out. The level depends on how fast the water comes in and on how fast it drains. For methane the drain empties the bath in about a decade, for nitrous oxide in more than a century, and this difference explains most of their behaviour.

## Burden, lifetime and balance

Let $B$ be the **burden**, the total mass of a gas in the atmosphere, $E$ its emission and $L$ its loss, both in mass per year. If the loss is proportional to the burden, one defines the **lifetime** $\tau=B/L$, and

$$
\frac{\dd B}{\dd t}=E-\frac B\tau .
$$

For constant $E$ and $\tau$ the solution tends to $B_\text{eq}=E\tau$ as $e^{-t/\tau}$. Constant emissions thus lead to a constant concentration, unlike in the [carbon dioxide budget](global-carbon-budget.md).

Observers measure mole fractions, in parts per billion (ppb). The conversion is $2.75\unit{Tg}$ of $\mathrm{CH_4}$ per ppb, with $1\unit{Tg}=10^{12}\unit{g}$, one million tonnes. For nitrous oxide the literature counts the mass of nitrogen, $4.79\unit{Tg\,N}$ per ppb; the mass of $\mathrm{N_2O}$ is larger by $44/28=1.57$.

There are two ways to estimate sources. **Bottom-up** studies add up inventories and models of wetlands, livestock, pipelines and so on. **Top-down** studies, or *inversions*, start from measured concentrations and winds and look for the emissions that explain them. The second are tied to the observed total but separate the sectors less well.

## Sources and sinks of methane

Most methane is made by microbes that live without oxygen, in flooded soils, in the stomachs of ruminants and in landfills. A second part is fossil gas that escapes from coal, oil and gas operations or from natural seeps. A third comes from incomplete burning. Mean top-down values for 2010–2019, with ranges, are:

| Source | Tg CH₄ per year |
|---|---|
| Agriculture and waste | 228 (213–242) |
| Fossil fuels | 115 (100–124) |
| Biomass and biofuel burning | 27 (26–27) |
| Wetlands and other natural sources (by difference) | about 205 |
| **Total** | **575 (553–586)** |
| **Sinks** | **554 (550–567)** |

About $65\,\%$ of the total is of direct human origin. The bottom-up total is higher, $669\unit{Tg}$, with a range from $512$ to $849$. The gap of $94\unit{Tg}$ lies mainly in the natural sources. Some wet areas risk being counted both as wetlands and as lakes or rivers; the authors estimate this possible double count at about $23\unit{Tg}$. In the bottom-up budget wetlands and inland waters are the most uncertain item, $159$ to $369\unit{Tg}$.

About $90\,\%$ of the removal is due to the hydroxyl radical OH, formed in the lower atmosphere by sunlight, ozone and water vapour:

$$
\mathrm{CH_4+OH\ \longrightarrow\ CH_3+H_2O}.
$$

Bacteria in dry soils, reactions in the stratosphere and chlorine atoms do the rest. OH is very short-lived and variable, and the global loss cannot be measured directly, so its amount is inferred from gases with known emissions. This is a main weakness of the budget.

## Worked example: does the methane budget agree with the air?

**Lifetime.** The concentration was $1866\unit{ppb}$ in 2019, a burden of $1866\times2.75=5130\unit{Tg}$. Dividing by the sink, $\tau=5130/554=9.3$ years, consistent with the published value of about 9.

**Growth.** Sources less sinks are $575-554=21\unit{Tg}$ a year, or $21/2.75=7.6\unit{ppb}$ a year. The concentration rose from $1803\unit{ppb}$ in 2011 to $1866$ in 2019, that is by $7.9\unit{ppb}$ a year. The two agree. This is partly by construction, because inversions are fitted to such data, but it shows how small the imbalance is: $4\,\%$ of the sources. An error of a few per cent in the sink would change the sign of the result.

**Before industry.** At $722\unit{ppb}$ the burden was $1990\unit{Tg}$. With the same lifetime the sources would have been about $215\unit{Tg}$ a year, comparable with the natural part of the table.

## The feedback of methane on itself

Methane consumes OH. If there is more of it, OH becomes scarcer and the lifetime grows. Write $\tau\propto B^{s}$ with a small $s$. In equilibrium $B=E\tau\propto EB^{s}$, so $B\propto E^{1/(1-s)}$, and a small change obeys

$$
\frac{\delta B}{B}=\frac{1}{1-s}\,\frac{\delta E}{E}.
$$

A disturbance also fades more slowly than single molecules do. Linearising the loss $B/\tau\propto B^{1-s}$ gives

$$
\frac{\dd\,\delta B}{\dd t}=-(1-s)\frac{\delta B}{\tau}\quad\Longrightarrow\quad \tau_p=\frac{\tau}{1-s}.
$$

With the quoted lifetimes, $9.6$ years for a molecule and about $12$ for a perturbation, $s=1-9.6/12=0.2$: raising emissions by $10\,\%$ finally raises the concentration by about $12$ to $13\,\%$. The [global warming potential](../climate-system-and-forcing/global-warming-potential.md) of methane uses the perturbation lifetime.

![(a) Mean methane sources in 2010-2019 from top-down estimates, in Tg per year; the natural part is obtained by difference. (b) Fraction of the final change of concentration reached after a step in emissions, for methane with a perturbation lifetime of 12 years and nitrous oxide with 117 years](../../../figures/climate-science/carbon-ocean-and-cryosphere/methane-sources-and-response-times.svg)

## The recent rise in methane

Methane more than doubled after 1750. Then its growth slowed, and in the first years of this century it almost stopped. Since 2007 it has been rising again. The rise quickened around 2020, and the increase of 2021 was the largest since regular measurements began. The mean reached $1912\unit{ppb}$ in 2022, $15\unit{ppb}$ a year more than in 2019. Estimated emissions in 2020 were $608\unit{Tg}$ (581–627), the highest of the period studied.

The evidence for the cause comes partly from isotopes. Microbes prefer the light isotope $^{12}\mathrm{C}$, so their methane has less $^{13}\mathrm{C}$ than fossil gas has. Since the renewed growth the proportion of $^{13}\mathrm{C}$ in the air has been *falling*. This points to microbial sources, such as wetlands, livestock and waste. It does not exclude a rise of fossil emissions at the same time, because source signatures overlap and because OH, which reacts slightly faster with the light isotope, may also have changed. The size of each contribution is still debated.

A plateau, by the way, does not require that emissions stop. After a stretch of constant emission the concentration levels off within a few times $\tau_p$.

## Nitrous oxide

Nitrous oxide is a by-product of bacteria that process nitrogen in soils and water: *nitrification* turns ammonium into nitrate, *denitrification* turns nitrate into $\mathrm{N_2}$. Both leak some $\mathrm{N_2O}$, and more nitrogen means more leakage. For 2010–2019 the bottom-up estimate, in $\mathrm{Tg\,N}$ a year, is:

| Source | Mean | Range |
|---|---|---|
| Natural soils, ocean and others | 11.8 | 7.3–15.9 |
| Direct emissions of agriculture | 3.6 | 2.7–4.8 |
| Other human sources, net (by difference) | 2.9 | |
| **Total** | **18.2** | 10.6–25.9 |

The parts do not add up exactly because of rounding. Human activity accounts for $6.5$, about $35\,\%$, and fertilisers and manure for the largest part of it. The top-down total is $17.4$ (15.8–19.2).

There is hardly any sink in the lower atmosphere. The gas is destroyed in the stratosphere by ultraviolet light and by excited oxygen atoms, and one of the products, NO, takes part in the loss of [stratospheric ozone](../../environmental-chemistry/atmosphere-and-climate/stratospheric-ozone.md). The air reaches those heights slowly, hence a lifetime of about 117 years.

**Check.** Top-down sources less a sink of $12.6$ leave $4.8\unit{Tg\,N}$ a year, or $1.0\unit{ppb}$; the observed growth was $0.96$. The concentration was $270\unit{ppb}$ in 1750 and $336$ in 2022. If emissions stayed at $17.4$, it would drift towards $17.4\times117/4.79\approx425\unit{ppb}$, over several centuries. Unlike methane, nitrous oxide is far from balance with its present sources.

## Common mistakes

- **Confusing the two lifetimes of methane.** The balance uses about 9 years, the response to a change about 12.
- **Saying that a steady methane concentration has no effect.** It maintains its [forcing](../climate-system-and-forcing/radiative-forcing.md); what it does not do is add to it.
- **Mixing $\mathrm{Tg\,N}$ with $\mathrm{Tg\,N_2O}$.**
- **Reading the budget imbalance as accurate.** It is a small difference of large, uncertain numbers. The growth rate is known much better from direct measurement.
