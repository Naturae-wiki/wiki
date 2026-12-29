---
id: climate-science/carbon-ocean-and-cryosphere/airborne-fraction-and-carbon-sinks
title: "Airborne fraction and carbon sinks"
summary: "Why about half of emitted carbon dioxide stays in the air, the behaviour of ocean and land sinks, and carbon-climate feedbacks."
prerequisites: [climate-science/carbon-ocean-and-cryosphere/global-carbon-budget, oceanography/ocean-chemistry-and-life/ocean-carbon-pumps]
tags: [climate, carbon-cycle, carbon-sinks, airborne-fraction, feedback]
aliases: [frazione atmosferica della CO2, frazione aerodispersa, pozzi di carbonio]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Airborne fraction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Airborne_fraction"
    license: "CC-BY-SA-4.0"
    note: "Definitions with and without land use, about 45% over six decades, debate on the trend (0.2% per year), role of ENSO and land-use data."
  - title: "Global Carbon Budget 2025"
    author: "Friedlingstein P. et al., Earth System Science Data 18, 3211 (2026)"
    url: "https://essd.copernicus.org/articles/18/3211/2026/essd-18-3211-2026.html"
    license: "CC-BY-4.0"
    note: "Fluxes for 2015-2024 and 2024, 422.8 ppm in 2024, sinks reduced by climate by 25% (land) and 7.1% (ocean), stagnation of both sinks."
  - title: "Revelle factor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Revelle_factor"
    license: "CC-BY-SA-4.0"
    note: "Definition of the buffer factor and usual range from 8 to 13."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Fossil emissions 6.15 GtC in 1990 and 9.14 GtC in 2010; sum of exponentials for the fraction left in the air."
---

Of every two tonnes of carbon dioxide that human activity puts into the air, about one is still there and the other has gone into the sea or into plants and soils. Emissions have multiplied over the past sixty years, and yet this proportion has changed little. It looks like a constant of nature, but it is not one. It results from sinks that respond to the amount of gas already in the air and from emissions that have grown at a fairly regular rate. Change either, and the fraction changes.

## Definition and observed values

The **airborne fraction** is the yearly growth of carbon in the atmosphere divided by the emissions of the same year. With the symbols of the [global carbon budget](global-carbon-budget.md),

$$
A=\frac{G_\text{ATM}}{E},\qquad E=E_\text{FOS}+E_\text{LUC}.
$$

Some older studies divide by fossil emissions alone and get higher values. A *cumulative* airborne fraction uses the sums since a starting date.

Averaged over the past six decades, $A$ is about $0.45$. For 2015–2024 the growth was $5.6\unit{GtC}$ a year, about $50\,\%$ of the emissions. The cumulative value for 1850–2019 is $41\,\%$, since land and ocean had taken up $59\,\%$ ([IPCC, 2021](https://www.ipcc.ch/report/ar6/wg1/chapter/summary-for-policymakers/)).

Single years scatter widely. In 2024 it was $7.9/11.6=0.68$. Most of this variation comes from the land, which takes up less during an [El Niño](../../oceanography/circulation/el-nino-and-la-nina.md), when much tropical land is hot and dry.

## Why it has been nearly constant

Let $C$ be the *excess* carbon in the air above the pre-industrial level. The simplest assumption is that the sinks together are proportional to the excess, with a rate $k$:

$$
\frac{\dd C}{\dd t}=E-kC .
$$

Let emissions grow exponentially, $E=E_0e^{rt}$. After the initial transient $C$ grows at the same rate, $\dd C/\dd t=rC$. Then $rC=E-kC$, so $C=E/(r+k)$ and

$$
A=\frac{rC}{E}=\frac{r}{r+k}.
$$

The fraction is constant because the growth is exponential, and its value is fixed by a competition between two rates.

**Numbers.** The excess in 2024 was $(422.8-278)\times2.124\approx308\unit{GtC}$; at the middle of the decade it was about $280$. The sinks took $3.2+2.4=5.6\unit{GtC}$ a year, so $k=5.6/280=0.020$ per year. Fossil emissions rose from $6.15\unit{GtC}$ in 1990 to $9.14$ in 2010, a rate $r=\ln(9.14/6.15)/20=0.020$ per year. Hence $A=0.020/0.040=0.50$, in line with observation.

## What happens when the growth stops

Differentiate $A=1-kC/E$, now with a growth rate $r$ that may change:

$$
\frac{\dd A}{\dd t}=-\frac kE\frac{\dd C}{\dd t}+\frac{kC}{E}\,r=-kA+r(1-A)=r-(r+k)A .
$$

- **Constant emissions**, $r=0$: $A$ decays as $e^{-kt}$, from $0.50$ to $0.41$ in ten years and $0.18$ in fifty.
- **Emissions falling by 2 % a year**, $r=-k$: $\dd A/\dd t=-k$, and $A$ reaches zero in 25 years. From then on the concentration falls although emissions continue.

So the statement "half stays in the air" cannot be carried over to a future with a different course of emissions. The model is linear and has a single constant $k$. The real sinks are slower and weaker in the long run, as the next section shows.

There is also a warning in the data. Between 2015 and 2024 emissions grew by only $0.3\,\%$ a year. With $k$ fixed, the fraction should have dropped from $0.50$ to about $0.42$ by the end of the decade, but the mean was still about $0.50$. The sinks grew less than the excess. The budget of 2025 reports that the ocean sink has been stagnant since 2016 and the land sink relatively so since 2000, and attributes this largely to climate variability and, on land, also to climate change. The single decade includes a strong El Niño near its end, so it does not prove a lasting change.

![(a) Airborne fraction in the one-box model with a sink rate of 0.02 per year, starting from 0.50, if emissions keep growing by 2 per cent a year, stay constant, or fall by 2 per cent a year. (b) Destination of the emissions in the decade 2015-2024 and in the year 2024, in per cent of the estimated emissions; the sum for 2024 exceeds 100 because the budget of a single year does not close exactly](../../../figures/climate-science/carbon-ocean-and-cryosphere/airborne-fraction-model-and-shares.svg)

## The ocean sink: chemistry and mixing

Carbon dioxide does not stay in water as a dissolved gas. Most of it reacts with carbonate ions to form bicarbonate. As carbonate is used up, the water resists further uptake. This is measured by the **Revelle factor**

$$
R=\frac{\delta p/p}{\delta D/D},
$$

where $p$ is the partial pressure of $\mathrm{CO_2}$ and $D$ the total dissolved inorganic carbon. It lies between about 8 and 13 and is lowest in warm waters. With $R\approx10$, raising $p$ by $10\,\%$ raises $D$ by only $1\,\%$.

**How much could the sea take?** Let the air contain $C_0=595\unit{GtC}$ (at $280\unit{ppm}$) and a body of water $D_0$. At equilibrium the relative increase in the water is $1/R$ of that in the air, so the share of a small addition left in the air is

$$
f=\frac{1}{1+D_0/(RC_0)} .
$$

Take $D\approx2\unit{mol/m^3}$, a round value, over an ocean of $3.6\times10^{14}\unit{m^2}$. A mixed layer of $75\unit{m}$ holds $650\unit{GtC}$ and gives $f=0.90$: the surface alone can remove just a tenth. The whole ocean, $3700\unit{m}$ deep, holds $32\,000\unit{GtC}$ and gives $f=0.16$. The final capacity is great, but it is reached only as fast as water is exchanged with the depths, over many centuries.

A formula fitted to a carbon-cycle model says the same. It leaves in the air $56\,\%$ of a pulse after 20 years, $36\,\%$ after a century, and a constant $22\,\%$ at the end. That last part is not eternal: over many thousands of years reactions with carbonate sediments and the weathering of rocks remove it, as described in the [long-term carbon cycle](../paleoclimate/long-term-carbon-cycle.md).

## The land sink: growth against decay

Several causes act together. More $\mathrm{CO_2}$ raises photosynthesis (*fertilisation*), nitrogen deposited from polluted air feeds plants, and warmer springs lengthen the growing season at high latitudes. Uptake alone does not make a sink. If plants fix more carbon but it returns by decay after a residence time $\tau$, the store settles at a new level, flux times $\tau$. The land is a net sink only while the input keeps growing, or until decay catches up. Lack of nutrients and water, fire and pests set further limits, and how strongly they will act is debated.

## Carbon–climate feedbacks

The response of the sinks is commonly divided into two parts:

$$
\Delta C_\text{sinks}=\beta\,\Delta C_A+\gamma\,\Delta T .
$$

The first term, with $\beta>0$, is the uptake driven by the concentration: it restrains the rise. The second, with $\gamma<0$, is the loss due to warming: warm water dissolves less gas and is more strongly stratified, and warm soils respire faster. It amplifies the change, and [permafrost carbon](permafrost-carbon.md) adds to it. The split is an approximation, because the two effects interact.

Models give the size of the second effect today. Over 2015–2024 climate change and variability reduced the land sink by about $25\,\%$ and the ocean sink by about $7\,\%$. Without them the two sinks would have been $2.4/0.75=3.2$ and $3.2/0.929=3.4\unit{GtC}$ a year, about $1\unit{GtC}$ a year more in all.

The assessed expectation is that under high emissions the sinks absorb more carbon in absolute terms but a smaller share, so that $A$ rises. Under strongly falling emissions the share taken up rises.

## Is the fraction already increasing?

Some studies find a rise of about $0.2\,\%$ a year in relative terms since 1959, others no significant trend. The difficulty is twofold: the variations due to El Niño and volcanoes are large, and land-use emissions of past decades are poorly known. The question is open.

## Common mistakes

- **"Half of each molecule's batch leaves at once and the rest stays."** The fraction compares flows of the same year; the fate of one pulse is given by the decay formula.
- **"A constant fraction shows that the sinks are healthy."** With slower growth a constant fraction means weakening sinks.
- **"The sinks compensate, so no harm is done."** Carbon in the sea lowers its pH.

## Where it leads

The airborne fraction is one of the two factors in the relation between [cumulative emissions and warming](../feedbacks-and-sensitivity/transient-climate-response.md). Its decline after emissions cease enters [committed warming](../mitigation-physics/committed-warming.md).
