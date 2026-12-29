---
id: climate-science/mitigation-physics/remaining-carbon-budget
title: "Remaining carbon budget"
summary: "How the near-linear warming-emissions relation gives a finite budget for a temperature target, and its uncertainties."
prerequisites: [climate-science/feedbacks-and-sensitivity/transient-climate-response]
tags: [climate, carbon-budget, cumulative-emissions, tcre, uncertainty]
aliases: [bilancio di carbonio residuo, budget di carbonio rimanente]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Carbon budget"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_budget"
    license: "CC-BY-SA-4.0"
    note: "Definition, about 2390 GtCO2 emitted to 2019, table of budgets from 2020 by likelihood, non-CO2 variation of 220 GtCO2, updates of 2022 and 2023."
  - title: "Transient climate response to cumulative carbon emissions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Transient_climate_response_to_cumulative_carbon_emissions"
    license: "CC-BY-SA-4.0"
    note: "Definition and factorisation of the TCRE, path independence, likely range 1.0 to 2.3 C per 1000 PgC in the IPCC report of 2021."
---
Carbon dioxide behaves less like the heat under a pot and more like water filling a bath. What matters for the temperature is, to a good approximation, not how fast it is being emitted now but how much has been emitted in all. If each tonne adds nearly the same warming, whenever it is released, then a limit on temperature is a limit on a total. Subtract what has already been used, and the rest is the **remaining carbon budget**.

More precisely, it is the net amount of carbon dioxide that can still be emitted by human activity, from a stated date, while keeping global warming below a stated level with a stated probability, taking into account the other forcing agents. A figure quoted without its date, level and probability has no meaning.

## Units first

Masses are given either as carbon or as carbon dioxide. The ratio of the molar masses is $44.01/12.01=3.664$, so $1\unit{GtC}=1\unit{PgC}=3.664\unit{GtCO_2}$. Mixing the two gives errors by a factor of almost four.

## Why warming follows the total

Let $E$ be the cumulative emissions and $\Delta T$ the warming they cause. The **transient climate response to cumulative emissions** (TCRE) is the ratio $\Delta T/E$. It can be factorised with the increase $\Delta C_A$ of carbon in the atmosphere:

$$
\mathrm{TCRE}=\frac{\Delta T}{E}=\frac{\Delta T}{\Delta C_A}\times\frac{\Delta C_A}{E}.
$$

The second factor is the *cumulative airborne fraction*, the share of the emissions that is still in the air. The first is the warming per unit of added carbon. Neither is constant, and that their product nearly is requires an explanation.

Use the balance of energy per unit area of the page on [climate models](../../geophysics/climate-and-energy/climate-models.md), with forcing $F$, feedback parameter $\lambda$ and heat uptake $N$ (mainly by the ocean): $F=\lambda\Delta T+N$. While the forcing increases steadily, $N$ is nearly proportional to the warming, $N=\kappa\Delta T$. The forcing is logarithmic in the concentration, $F=(F_{2\times}/\ln2)\ln(1+\Delta C_A/C_0)$, where $C_0$ is the pre-industrial content and $F_{2\times}$ the forcing of a doubling. With an airborne fraction $a$,

$$
\Delta T=\frac{F_{2\times}}{\ln2\,(\lambda+\kappa)}\,\ln\!\left(1+\frac{aE}{C_0}\right).
$$

For a small $E$ this is a straight line. For a large one the logarithm bends it down: extra gas has less effect. Two changes bend it up. The sinks take a smaller share as they fill and warm, so $a$ grows, and the uptake of heat becomes less efficient as the deep ocean warms, so $\kappa$ falls. In models these tendencies nearly cancel over the range of emissions of interest. The proportionality is thus an emergent result, supported by models of different complexity and by the historical record, not a law of nature. It would not hold for arbitrarily large emissions, nor for a gas with a short life in the air such as methane.

Path independence has the same origin. After an emission, the slow decline of the airborne carbon tends to cool, the slow warming of the deep ocean tends to warm, and they roughly offset each other. This is discussed in [committed warming](committed-warming.md).

The IPCC report of 2021 assessed the TCRE as likely between $1.0$ and $2.3\unit{K}$ per $1000\unit{GtC}$. The midpoint, $1.65\unit{K}$, corresponds to

$$
\frac{1.65\unit{K}}{3664\unit{GtCO_2}}=0.45\unit{K}\ \text{per}\ 1000\unit{GtCO_2}.
$$

## The budget equation

Let $T_\text{lim}$ be the limit, $T_\text{hist}$ the warming due to human activity up to the starting date, $T_\text{nonCO2}$ the further warming expected from other gases and aerosols up to the time when carbon dioxide emissions reach zero, $T_\text{ZEC}$ the change after that time (the *zero emissions commitment*), and $E_\text{fb}$ a correction for feedbacks missing from the TCRE, such as some of the emission from thawing ground. The available warming is shared as

$$
T_\text{lim}=T_\text{hist}+T_\text{nonCO2}+T_\text{ZEC}+\mathrm{TCRE}\,(B+E_\text{fb}),
$$

and solving for the budget $B$,

$$
B=\frac{T_\text{lim}-T_\text{hist}-T_\text{nonCO2}-T_\text{ZEC}}{\mathrm{TCRE}}-E_\text{fb}.
$$

The numerator is a difference between numbers of similar size. When the limit is close, a small error in any of them is a large relative error in $B$.

## Worked example

**A check on the past.** About $2390\unit{GtCO_2}$ were emitted from the pre-industrial period to 2019. Multiplying by the central TCRE gives $2.39\times0.45=1.08\unit{K}$. That is close to the observed warming of just over $1\unit{K}$, although it must not be read as proof: the observed value also contains the warming by other gases and the cooling by aerosols, which partly cancel.

**What the published budgets imply.** The IPCC report of 2021 gave these budgets, in $\mathrm{GtCO_2}$ from the beginning of 2020:

| Warming limit | 17 % | 33 % | 50 % | 66 % | 83 % |
|---|---|---|---|---|---|
| 1.5 °C | 900 | 650 | 500 | 400 | 300 |
| 1.7 °C | 1450 | 1050 | 850 | 700 | 550 |
| 2.0 °C | 2300 | 1700 | 1350 | 1150 | 900 |

The percentage is the probability of staying below the limit. In the 50 % column, raising the limit by $0.5\unit{K}$ adds $850\unit{GtCO_2}$, that is $0.59\unit{K}$ per $1000\unit{GtCO_2}$. This is steeper than the $0.45$ found above. The reason is that more emissions of carbon dioxide come with more warming from other agents in the scenarios used, so part of each extra tenth of a degree is not available to carbon dioxide.

**Time left.** Take the estimate published in 2023 for a 50 % chance of 1.5 °C, $250\unit{GtCO_2}$ from January 2023, given as about six years of emissions at the rate of that time, or $250/6\approx42\unit{GtCO_2}$ per year. At a constant rate it lasts six years. If instead emissions fell in a straight line to zero, the total would be the area of a triangle, $\tfrac12\times42\times t$, and the same budget would last $t=2\times250/42\approx12$ years. The source is consistent with this: it states that emissions would have to reach zero by 2034.

![(a) Warming by carbon dioxide against cumulative emissions, for the TCRE at the ends and at the middle of the likely range; the dot marks the emissions to 2019 on the central line. (b) Budgets from the start of 2020 against the probability of staying below each limit, IPCC values of 2021 from the source.](../../../figures/climate-science/mitigation-physics/tcre-and-budgets.svg)

## Where the uncertainty comes from

- **The TCRE itself.** Its spread produces the columns of the table. For 1.5 °C, going from 50 % to 83 % reduces the budget from 500 to 300, by 40 %.
- **Non-CO₂ emissions.** Depending on how much they are reduced, the budget changes by about $220\unit{GtCO_2}$ in either direction. This is not ignorance of physics but an open choice of the future.
- **Warming to date.** An error of $0.1\unit{K}$ in $T_\text{hist}$ shifts the budget by $0.1/0.45\times1000\approx220\unit{GtCO_2}$. Hence the need for a careful [attribution of the observed warming](../observed-and-projected-change/detection-and-attribution.md).
- **The zero emissions commitment and missing feedbacks.** The first is close to zero in the mean, but with an uncertainty of either sign.

Published values also change because the starting date moves. The 50 % budget for 1.5 °C was $500\unit{GtCO_2}$ from 2020, $420$ from 2022 according to one group, and $250$ from 2023 according to another. About $40\unit{GtCO_2}$ a year accounts for part of the fall. The rest comes from revised estimates, especially of the role of aerosols.

## Common mistakes

- **Reading "six years left" as a date of catastrophe.** The budget says when a chosen average level would be reached with given odds. Risks grow gradually with warming, and nothing special happens on the day the budget reaches zero.
- **Assuming it means emissions may stay constant and then stop.** The number of years is only a way of expressing a mass.
- **Counting methane as if it were carbon dioxide.** Short-lived gases enter through $T_\text{nonCO2}$. The comparison between gases is the subject of the [global warming potential](../climate-system-and-forcing/global-warming-potential.md).
- **Confusing it with the global carbon budget**, which is the [accounting of sources and sinks](../carbon-ocean-and-cryosphere/global-carbon-budget.md) year by year.
- **Treating the split between countries as physics.** The global number rests on measurements and models; its division depends on criteria of equity.

## Where it leads

A finite budget implies that, to hold any level of warming, *net* emissions of carbon dioxide must reach about zero. If the budget is exceeded, returning to the level requires [carbon dioxide removal](carbon-dioxide-removal.md). The TCRE builds on the [transient climate response](../feedbacks-and-sensitivity/transient-climate-response.md), which measures the warming per doubling rather than per tonne.
