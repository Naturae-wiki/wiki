---
id: climate-science/observed-and-projected-change/emission-scenarios
title: "Emission scenarios and shared socioeconomic pathways"
summary: "How scenarios such as RCPs and SSPs describe future emissions and forcing, and how they are used to drive models."
prerequisites: [climate-science/carbon-ocean-and-cryosphere/global-carbon-budget]
tags: [climate, emission-scenarios, radiative-forcing, projections]
aliases: [scenari di emissione, percorsi socioeconomici condivisi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Shared Socioeconomic Pathways"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Shared_Socioeconomic_Pathways"
    license: "CC-BY-SA-4.0"
    note: "The five narratives, the naming rule, the CO2 course of the five AR6 scenarios, their warming in 2081-2100 with very likely ranges, and the remarks on likelihood."
  - title: "Representative Concentration Pathway"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Representative_Concentration_Pathway"
    license: "CC-BY-SA-4.0"
    note: "Meaning of the RCP labels, concentrations rather than emissions, 670 ppm in 2100 for RCP6, negative emissions in RCP2.6, debate on RCP8.5."
  - title: "Carbon budget"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_budget"
    license: "CC-BY-SA-4.0"
    note: "About 2390 Gt of CO2 emitted from 1750 to 2019; 420 Gt equal to 11 years of emissions at the 2021 level."
  - title: "Transient climate response to cumulative carbon emissions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Transient_climate_response_to_cumulative_carbon_emissions"
    license: "CC-BY-SA-4.0"
    note: "Near-linear relation between warming and cumulative emissions, likely range 1.0 to 2.3 C per 1000 GtC (0.27 to 0.63 K per 1000 Gt of CO2)."
---
Nobody can compute how much carbon dioxide people will emit in 2070: it depends on population, technology, prices and decisions not yet taken. Climate science handles this by separating two questions. *What if* emissions follow this path? And *what does the climate do* in that case? An **emission scenario** is a careful answer to the first question, a coherent story about the future turned into yearly numbers for gases, aerosols and land use. It is not a forecast. A set of scenarios spans a range of possible futures, so that the climate response can be studied across that range.

## From the story to the model input

The path from society to climate has several links:

1. a narrative and its numbers: population, urbanisation, income, technology;
2. emissions of greenhouse gases and aerosols, usually computed with an *integrated assessment model*, which couples energy, economy and land use;
3. concentrations, obtained from emissions with a model of the carbon cycle and of atmospheric chemistry;
4. [radiative forcing](../climate-system-and-forcing/radiative-forcing.md) $F$, in $\mathrm{W/m^2}$, the change in the planet's energy balance relative to a reference year, here 1750;
5. the climate response, computed with a [climate model](../../geophysics/climate-and-energy/climate-models.md).

Most model runs start from step 3, with prescribed concentrations. Others start from step 2 and compute the concentrations themselves. The second choice includes the uncertainty of the carbon sinks described in the [global carbon budget](../carbon-ocean-and-cryosphere/global-carbon-budget.md); the first makes models easier to compare.

## Two generations: RCP and SSP

The **Representative Concentration Pathways** (RCPs) were used in the Fifth Assessment Report of the IPCC (2013-2014). The four original ones, RCP2.6, RCP4.5, RCP6 and RCP8.5, are labelled by the approximate forcing in 2100, in $\mathrm{W/m^2}$. They prescribe concentrations and say little about the society behind them.

The **Shared Socioeconomic Pathways** (SSPs), used in the Sixth Report (2021), supply that society. There are five narratives:

- **SSP1**, sustainability: lower inequality and lower use of materials and energy;
- **SSP2**, middle of the road: trends continue roughly as in the past;
- **SSP3**, regional rivalry: slow growth, inward-looking countries, low priority for the environment;
- **SSP4**, inequality: a widening gap within and between countries;
- **SSP5**, fossil-fuelled development: rapid growth with intensive energy use.

A narrative does not fix the climate outcome, because the same society can adopt weak or strong mitigation. A climate scenario therefore carries two labels: SSP2-4.5 means the second narrative together with a forcing of about $4.5\unit{W/m^2}$ in 2100. The Sixth Report highlights five:

- **SSP1-1.9**: $\mathrm{CO_2}$ emissions reach net zero around 2050;
- **SSP1-2.6**: net zero around 2075;
- **SSP2-4.5**: roughly constant until 2050, then falling, without reaching net zero by 2100;
- **SSP3-7.0**: doubled by 2100;
- **SSP5-8.5**: tripled by 2075.

*Net zero* means that removals balance the remaining emissions, not that every source has stopped.

## What the forcing label means

The forcing of carbon dioxide alone depends on the logarithm of its concentration $C$, because the centre of its absorption band is already saturated and extra gas acts mainly on the flanks. If a doubling gives $F_{2\times}=3.71\unit{W/m^2}$, then

$$
F=F_{2\times}\,\frac{\ln(C/C_0)}{\ln2}=5.35\,\ln\frac{C}{C_0}\unit{W/m^2}.
$$

Solving for $C$ defines a **$\mathrm{CO_2}$-equivalent concentration**, the amount of carbon dioxide that would by itself produce the total forcing:

$$
C_\text{eq}=C_0\,e^{F/5.35}.
$$

With $C_0=278\unit{ppm}$, the concentration in 1750, a forcing of $4.5\unit{W/m^2}$ corresponds to $278\,e^{0.841}=645\unit{ppm}$ and one of $8.5$ to about $1360\unit{ppm}$. These are not the concentrations of $\mathrm{CO_2}$ itself. In RCP6, for instance, $\mathrm{CO_2}$ reaches $670\unit{ppm}$ in 2100, which gives $5.35\ln(670/278)=4.7\unit{W/m^2}$. The other $1.3$ come from methane, nitrous oxide and other agents, net of the cooling by aerosols.

## Worked example: from emissions to warming

A useful shortcut skips steps 3 and 4. Models and observations show that the warming caused by carbon dioxide is nearly proportional to the total emitted since pre-industrial times:

$$
\Delta T_{\mathrm{CO_2}}(t)\approx k\,G(t),\qquad G(t)=\int_{t_0}^{t}E(t')\,\dd t',
$$

where $E$ is the emission rate. Two effects nearly cancel: each added tonne has less forcing at a higher concentration, but a larger share of it stays in the air as sinks weaken. The Sixth Report assesses $k=0.45\unit{K}$ per $1000\unit{Gt}$ of $\mathrm{CO_2}$, with a likely range of $0.27$ to $0.63$ ([Summary for Policymakers](https://www.ipcc.ch/report/ar6/wg1/chapter/summary-for-policymakers/), D.1.1).

By 2019 about $2390\unit{Gt}$ had been emitted, so $\Delta T_{\mathrm{CO_2}}\approx1.1\unit{K}$. The rate in 2021 was about $420/11=38\unit{Gt}$ per year. Replace the scenarios by straight lines that start from $38\unit{Gt}$ per year in 2020, and add up to 2090, the middle of the period 2081-2100.

**SSP1-2.6.** A line to zero in 2075 encloses a triangle, $G=\tfrac12\times38\times55=1045\unit{Gt}$. The added warming is $0.47\unit{K}$ and the total $1.5\unit{K}$.

**SSP2-4.5.** Constant for 30 years gives $1140\unit{Gt}$. If the rate then falls linearly to one half in 2100, it is $22.8\unit{Gt}$ per year in 2090 and this part adds $\tfrac12(38+22.8)\times40=1216\unit{Gt}$. The sum, $2356\unit{Gt}$, adds $1.06\unit{K}$, for a total of $2.1\unit{K}$. The halving is our assumption; the source says only that emissions fall.

**SSP3-7.0.** A line that doubles by 2100 gives $3824\unit{Gt}$ and a total of $2.8\unit{K}$.

**Check.** The best estimates of the report for 2081-2100 are $1.8$, $2.7$ and $3.6\unit{K}$ above 1850-1900. Our totals are lower by $0.3$, $0.6$ and $0.8\unit{K}$. The sign is as expected, since the estimate leaves out methane and the other gases, and the loss of cooling aerosols. The order of the scenarios and about $70\,\%$ of the spread between these three come from cumulative $\mathrm{CO_2}$ alone.

![(a) Emission paths of carbon dioxide idealised as straight lines from the descriptions in the text; a schematic, not the official scenario data. (b) Warming computed from them for 2090 with $0.45\unit{K}$ per $1000\unit{Gt}$ (squares, carbon dioxide only) and the assessed warming in 2081-2100 with its very likely range (dots and bars, all agents).](../../../figures/climate-science/observed-and-projected-change/scenario-emissions-and-warming.svg)

## How likely are they?

The scenarios carry no official probabilities, and the Sixth Report did not assess their likelihood. This has not stopped the discussion. Several researchers consider the highest pathway implausible, because it needs an expansion of coal that recent trends in renewable costs and policy do not support. A commentary of 2020 called SSP5-8.5 highly unlikely and SSP2-4.5 likely. Others reply that uncertain carbon-cycle feedbacks could lead to high concentrations from lower emissions. The high scenario also has a technical use: a strong signal stands out clearly from natural variability. A result obtained with it should be reported as such, not as the expected future.

## Common mistakes

- **"SSP2-4.5 means a warming of 4.5 degrees."** The number is a forcing in $\mathrm{W/m^2}$; the best estimate of the warming is $2.7\unit{K}$.
- **Reading the set as a probability distribution.** The average of the five scenarios has no statistical meaning.
- **Confusing emissions with concentrations.** With constant emissions the concentration keeps rising, because the sinks take up only a part.
- **Treating RCP4.5 and SSP2-4.5 as the same run.** The forcing in 2100 is similar, but the mix of gases, the aerosols and the path differ.
- **Confusing the policy content with the physics.** The scenarios state consequences of assumptions; they do not recommend one.

## Where it leads

Models driven by these scenarios give the [climate projections](climate-projections.md). Inverting the linear relation, by fixing the warming and asking for the emissions, gives the [remaining carbon budget](../mitigation-physics/remaining-carbon-budget.md). What happens after emissions stop is the subject of [committed warming](../mitigation-physics/committed-warming.md).
