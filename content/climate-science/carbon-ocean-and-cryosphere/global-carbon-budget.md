---
id: climate-science/carbon-ocean-and-cryosphere/global-carbon-budget
title: "The global carbon budget"
summary: "Fossil and land-use emissions, the atmospheric increase and the ocean and land sinks, and how each term is estimated."
prerequisites: [environmental-chemistry/water-and-carbon/carbon-cycle]
tags: [climate, carbon-cycle, carbon-dioxide, emissions, carbon-sinks]
aliases: [bilancio globale del carbonio, bilancio del carbonio]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Global Carbon Budget 2025"
    author: "Friedlingstein P. et al., Earth System Science Data 18, 3211 (2026)"
    url: "https://essd.copernicus.org/articles/18/3211/2026/essd-18-3211-2026.html"
    license: "CC-BY-4.0"
    note: "Budget equation, 2.124 GtC per ppm, all terms for 2024, sinks, growth and land use for 2015-2024, methods for each term, imbalance."
  - title: "Global Carbon Budget 2024"
    author: "Friedlingstein P. et al., Earth System Science Data 17, 965 (2025)"
    url: "https://essd.copernicus.org/articles/17/965/2025/essd-17-965-2025.html"
    license: "CC-BY-4.0"
    note: "Ocean and land sinks for 2014-2023 (2.9 and 3.2 GtC/yr), used to show the revision between editions."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Natural land fluxes of 119 and 123 GtC per year, seasonal cycle, volcanic emission of 130 to 230 Mt CO2 per year."
  - title: "Global Carbon Project"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Global_Carbon_Project"
    license: "CC-BY-SA-4.0"
    note: "Mean concentration of about 407 ppm for 2018."
---

Every year human activity moves about eleven billion tonnes of carbon into the air. Carbon is not created or destroyed, so each tonne must be somewhere: still in the atmosphere, dissolved in the sea, or stored in plants and soils. The **global carbon budget** is the account of these flows, kept like the books of a company. Its strength lies in the fact that the entries are estimated by independent methods. If the two sides do not match, something has been measured badly or not understood.

The word "budget" is also used for the emissions still allowed below a temperature limit. That is a different quantity, treated under [remaining carbon budget](../mitigation-physics/remaining-carbon-budget.md).

## The equation and its units

Consider the carbon in the atmosphere, $C_A$. Natural exchanges are large: plants take up about $123\unit{GtC}$ a year, and respiration, decay and fire on land return about $119$. The budget does not try to follow these gross flows. It accounts for the *perturbation*, meaning the net changes since the industrial era began. Conservation of mass gives

$$
G_\text{ATM}=E_\text{FOS}+E_\text{LUC}-S_\text{OCEAN}-S_\text{LAND},
$$

where $E_\text{FOS}$ is the emission from fossil fuels and cement, $E_\text{LUC}$ the net emission from land-use change such as deforestation, $G_\text{ATM}=\dd C_A/\dd t$ the growth in the atmosphere, and the two $S$ are the net sinks. Since each term is estimated separately, the equation is not satisfied exactly, and the difference is reported as the **budget imbalance**:

$$
B_\text{IM}=E_\text{FOS}+E_\text{LUC}-(G_\text{ATM}+S_\text{OCEAN}+S_\text{LAND}).
$$

The unit is the gigatonne of carbon per year, $1\unit{GtC}=1\unit{PgC}=10^{15}\unit{g}$. Masses of $\mathrm{CO_2}$ are larger by the ratio of molar masses, $44.01/12.01=3.664$.

**From ppm to gigatonnes.** The atmosphere has a mass of about $5.1\times10^{18}\unit{kg}$ and a mean molar mass of $0.0290\unit{kg/mol}$, so it contains $1.76\times10^{20}\unit{mol}$ of air. One part per million is $1.76\times10^{14}\unit{mol}$ of $\mathrm{CO_2}$, each with $12.01\unit{g}$ of carbon:

$$
1\unit{ppm}\ \to\ 1.76\times10^{14}\times12.01=2.11\times10^{15}\unit{g}=2.11\unit{GtC}.
$$

The published budgets use $2.124\unit{GtC}$ per ppm.

## The numbers

The table gives the means for 2015–2024 and the single year 2024, in $\mathrm{GtC}$ per year, from the edition of the budget prepared in 2025. Uncertainties are one standard deviation.

| Term | 2015–2024 | 2024 |
|---|---|---|
| Fossil, less uptake by cement | 9.8 (from the balance) | $10.3\pm0.5$ |
| Land-use change | $1.4\pm0.7$ | $1.3\pm0.7$ |
| Atmospheric growth | $5.6\pm0.02$ | $7.9\pm0.2$ |
| Ocean sink | $3.2\pm0.4$ | $3.4\pm0.4$ |
| Land sink | $2.4\pm0.8$ | $1.9\pm1.1$ |

The fossil value for the decade is not taken from the publication: it is what the other four terms require if the imbalance is zero, $5.6+3.2+2.4-1.4=9.8$.

Over the decade the air kept about $50\,\%$ of the emissions, the ocean took $29\,\%$ and the land $21\,\%$. In 2024 the share in the air was much larger. The growth rate of $3.7\unit{ppm}$ was a record, attributed mainly to the [El Niño](../../oceanography/circulation/el-nino-and-la-nina.md) of 2023/24, which brings heat and drought to tropical land and weakens its uptake.

![Terms of the carbon budget in GtC per year, mean of 2015-2024 and year 2024: emissions on the left of each pair, their destination on the right. The fossil term of the decade is obtained from the balance. In 2024 the destinations exceed the emissions, which is the budget imbalance](../../../figures/climate-science/carbon-ocean-and-cryosphere/carbon-budget-sources-and-sinks.svg)

## How each term is estimated

**Fossil emissions** come from energy statistics: the mass of each fuel burned times its carbon content, plus the $\mathrm{CO_2}$ released when limestone is turned into cement. Cement slowly reabsorbs some of it from the air, about $0.2\unit{GtC}$ a year, and this is subtracted. The uncertainty is about $5\,\%$, the smallest in relative terms among the fluxes that cannot be measured in the air.

**Land-use emissions** are the result of *bookkeeping models*. They follow the area cleared, the carbon lost over the years as wood and soils decay, and the carbon regained where forest returns. The net figure of $1.4$ is the small difference of larger flows, and its error is half its value.

**Atmospheric growth** is measured. Carbon dioxide mixes through the lower atmosphere within a year or so, so a network of stations far from local sources gives the global mean. It is by far the best known term.

**The ocean sink** is estimated in two ways: with models of ocean circulation and biogeochemistry, and with maps built from ship and buoy measurements of the partial pressure of $\mathrm{CO_2}$ in surface water. The published value averages the two groups after corrections. The processes are described under [ocean carbon pumps](../../oceanography/ocean-chemistry-and-life/ocean-carbon-pumps.md).

**The land sink** is the hardest to observe, because forests and soils vary from one hectare to the next. It is taken from a set of 22 global vegetation models driven by the observed climate and $\mathrm{CO_2}$. Independent checks come from *atmospheric inversions*, which deduce the surface fluxes from the pattern of concentrations and winds, and from atmospheric oxygen: burning and plant growth change the oxygen of the air, whereas $\mathrm{CO_2}$ dissolving in the sea does not.

## Worked example: does 2024 close?

Total emissions were $10.3+1.3=11.6\unit{GtC}$. The other side is $7.9+3.4+1.9=13.2\unit{GtC}$. The imbalance is therefore

$$
B_\text{IM}=11.6-13.2=-1.6\unit{GtC},
$$

published as $-1.7$ from unrounded figures. Is this a failure? If the errors are independent,

$$
\sigma=\sqrt{0.5^2+0.7^2+0.2^2+0.4^2+1.1^2}\approx1.5\unit{GtC}.
$$

The imbalance is about $1.1\,\sigma$, so the account closes within its uncertainty, but the uncertainty is large. A negative value means that emissions were underestimated or sinks overestimated; the budget alone cannot say which.

**The older method.** Before the vegetation models were used, the land sink was obtained as a residual: $S_\text{LAND}=11.6-7.9-3.4=0.3\pm1.0\unit{GtC}$. This hides the error of the other terms in the land sink. Estimating it independently makes the ignorance visible.

**Check with the concentration.** A growth of $7.9\unit{GtC}$ corresponds to $7.9/2.124=3.7\unit{ppm}$, the reported value.

## The account since 1850

From 1850 to 2019 human activity emitted about $2390\pm240\unit{GtCO_2}$, of which land and ocean took up $1430$ ([IPCC, 2021](https://www.ipcc.ch/report/ar6/wg1/chapter/summary-for-policymakers/)). The remaining $960\unit{GtCO_2}$ are $262\unit{GtC}$, or $123\unit{ppm}$. Added to a level of about $285\unit{ppm}$ in the mid-nineteenth century, this gives $408\unit{ppm}$, close to the level of about $407\unit{ppm}$ reported for 2018. This simple sum is among the strongest arguments that the rise is of human origin: the atmosphere has gained *less* than was emitted, so the natural world as a whole has been a net sink.

Volcanoes do not change the conclusion. They release $130$ to $230\unit{Mt}$ of $\mathrm{CO_2}$ a year, less than $1\,\%$ of human emissions.

## Limits and common mistakes

- **The books are revised.** The edition of 2024 gave, for 2014–2023, an ocean sink of $2.9$ and a land sink of $3.2\unit{GtC}$ a year. The next one raised the first and lowered the second to $2.4$ for a decade shifted by one year. Most of this is a change of method, not of nature: a [study by the authors of the budget](https://doi.org/10.1038/s41586-025-09802-5), correcting known biases, moved the values for 2014–2023 themselves to $3.1$ and $2.7$.
- **Comparing human with gross natural flows.** The gross flows nearly cancel; the net change is what counts.
- **Confusing carbon with carbon dioxide.** $11.6\unit{GtC}$ are about $42\unit{GtCO_2}$.
- **Adding net land-use emissions and land sink without care.** The first is the direct effect of human management, the second the response of vegetation to $\mathrm{CO_2}$, nitrogen and climate. National inventories often draw the line elsewhere.
- **Reading one year as a trend.** The land sink can change by more than $1\unit{GtC}$ from year to year.

## Where it leads

Why the share left in the air has stayed near one half is the subject of [airborne fraction and carbon sinks](airborne-fraction-and-carbon-sinks.md). The same method applied to other gases gives the [methane and nitrous oxide budgets](methane-and-nitrous-oxide-budgets.md). The background on the natural reservoirs is in the page on the [carbon cycle](../../environmental-chemistry/water-and-carbon/carbon-cycle.md).
