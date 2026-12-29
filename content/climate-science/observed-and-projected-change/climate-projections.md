---
id: climate-science/observed-and-projected-change/climate-projections
title: "Climate projections"
summary: "Projected warming and other changes under different scenarios, model spread, scenario and internal uncertainty."
prerequisites: [climate-science/observed-and-projected-change/emission-scenarios, climate-science/feedbacks-and-sensitivity/equilibrium-climate-sensitivity, geophysics/climate-and-energy/climate-models]
tags: [climate, projections, uncertainty, model-ensembles]
aliases: [proiezioni climatiche, scenari climatici futuri]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Shared Socioeconomic Pathways"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Shared_Socioeconomic_Pathways"
    license: "CC-BY-SA-4.0"
    note: "Best estimates of warming for 2041-2060 and 2081-2100 and the very likely ranges of the five AR6 scenarios."
  - title: "Representative Concentration Pathway"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Representative_Concentration_Pathway"
    license: "CC-BY-SA-4.0"
    note: "AR5 projections of sea level for 2081-2100 relative to 1986-2005, RCP2.6 and RCP8.5."
  - title: "Climate sensitivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_sensitivity"
    license: "CC-BY-SA-4.0"
    note: "Transient and equilibrium sensitivity, single-model and multi-model ensembles, a fifth of the recent models running hot."
  - title: "Coupled Model Intercomparison Project"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coupled_Model_Intercomparison_Project"
    license: "CC-BY-SA-4.0"
    note: "Organised in 1995, successive phases supporting the IPCC reports."
---
A weather forecast says what will happen; a climate projection says what would happen *if*. Give a model a future path of greenhouse gases and aerosols, let it run to 2100, and look at the statistics of the simulated weather. The result depends on the path, on the model, and on the particular sequence of warm and cold years that the simulated ocean and atmosphere happen to produce. A projection is therefore a range, and most of the work lies in finding out where the width of that range comes from.

## What is projected

The table gives the global mean surface warming assessed in the Sixth Assessment Report of the IPCC (2021), relative to 1850-1900, for five [emission scenarios](emission-scenarios.md). The range in the last column is *very likely*, meaning a probability of at least $90\,\%$ given the scenario.

| Scenario | 2041-2060 (K) | 2081-2100 (K) | Very likely range, 2081-2100 (K) |
|---|---|---|---|
| SSP1-1.9 | 1.6 | 1.4 | 1.0 to 1.8 |
| SSP1-2.6 | 1.7 | 1.8 | 1.3 to 2.4 |
| SSP2-4.5 | 2.0 | 2.7 | 2.1 to 3.5 |
| SSP3-7.0 | 2.1 | 3.6 | 2.8 to 4.6 |
| SSP5-8.5 | 2.4 | 4.4 | 3.3 to 5.7 |

Two features stand out. Around 2050 the best estimates differ by only $0.8\unit{K}$, and by the end of the century they differ by $3\unit{K}$. And in the lowest scenario the temperature passes a maximum and declines slightly.

Other quantities follow with less certainty. The Fifth Report (2013) projected a global mean sea level rise in 2081-2100, relative to 1986-2005, of $0.40\unit{m}$ (likely range $0.26$ to $0.55$) for RCP2.6 and $0.63\unit{m}$ ($0.45$ to $0.82$) for RCP8.5. The Sixth projects that average precipitation over land in 2081-2100 will change by $0$ to $5\,\%$ for SSP1-1.9 and by $1$ to $13\,\%$ for SSP5-8.5, relative to 1995-2014 (likely ranges, [Summary for Policymakers](https://www.ipcc.ch/report/ar6/wg1/chapter/summary-for-policymakers/), B.3.1). The spread is wider in proportion than for temperature, and at a given place even the sign may be uncertain.

## A projection by hand

The numbers can be understood with the two-layer model of the page on [climate models](../../geophysics/climate-and-energy/climate-models.md). The surface layer, of warming $T$, receives a forcing $F$, loses $\lambda T$ to space (here $\lambda>0$ means a stabilising response) and passes $\gamma(T-T_d)$ to the deep ocean, whose warming is $T_d$:

$$
C\frac{\dd T}{\dd t}=F-\lambda T-\gamma(T-T_d).
$$

Assume that the forcing changes over decades. The surface layer adjusts in a few years, so the left side is small compared with the terms on the right. Assume also, more crudely, that the warming of the deep ocean can be neglected, $T_d\ll T$. Then

$$
T\approx\frac{F}{\lambda+\gamma}.
$$

With the illustrative values of that page, $\lambda=1.2$ and $\gamma=0.7\unit{W\,m^{-2}\,K^{-1}}$, a forcing of $7.0\unit{W/m^2}$ gives $7.0/1.9=3.7\unit{K}$ and one of $8.5$ gives $4.5\unit{K}$. The assessed values are $3.6$ and $4.4$. Part of this agreement is luck: neglecting $T_d$ makes the result too low, while using the forcing of 2100 for the mean of 2081-2100 makes it too high.

For the low scenarios the same formula gives $1.4\unit{K}$ at $2.6\unit{W/m^2}$ and $1.0\unit{K}$ at $1.9$, less than the assessed $1.8$ and $1.4$. The failure is instructive. In these scenarios the forcing stops growing or falls during the century, so the second error is absent, and the neglected warming of the deep ocean shows. Keeping $T_d$, the surface temperature is $(F+\gamma T_d)/(\lambda+\gamma)$. An excess of $0.4\unit{K}$ requires $T_d=0.4\times1.9/0.7\approx1.1\unit{K}$. This is a large fraction of the surface warming, so the deep ocean may not explain the whole gap. The formula has another limit: labels such as $2.6$ are only approximate values of the forcing in 2100.

The ratio $F_{2\times}/(\lambda+\gamma)=3.71/1.9=2.0\unit{K}$ is the approximate [transient climate response](../feedbacks-and-sensitivity/transient-climate-response.md) of this model. Projections for this century depend more directly on it than on the [equilibrium climate sensitivity](../feedbacks-and-sensitivity/equilibrium-climate-sensitivity.md), $3.71/1.2=3.1\unit{K}$, which applies once the deep ocean has caught up.

## Three sources of uncertainty

- **Scenario uncertainty**: human choices, represented by the set of scenarios.
- **Model uncertainty**: different models give different responses to the same forcing, mainly because clouds and other small-scale processes are represented in different ways.
- **[Internal variability](../variability-and-natural-forcing/internal-climate-variability.md)**: the natural fluctuations of the coupled ocean and atmosphere, present even with constant forcing.

Write the change projected with scenario $s$, model $m$ and initial state $i$ as

$$
X_{smi}=\mu+a_s+b_{sm}+c_{smi},
$$

where $\mu$ is the overall mean, $a_s$ has mean zero over the scenarios, $b_{sm}$ mean zero over the models for each scenario, and $c_{smi}$ mean zero over the initial states for each model. The cross terms then vanish: averaging $a_sb_{sm}$ over models at fixed $s$ gives zero, and so on for the others. What remains is a sum of variances,

$$
\sigma^2=\sigma_S^2+\sigma_M^2+\sigma_I^2.
$$

The shares are measured by experiments: several scenarios with one model, several models with one scenario, several runs of one model started from slightly different states.

**Worked example.** Give the five scenarios equal weight, an arbitrary choice that only makes the spread computable. The standard deviation of the best estimates in the table is $\sigma_S=0.29\unit{K}$ for 2041-2060 and $1.11\unit{K}$ for 2081-2100.

For the model part, treat a very likely range as a Gaussian interval of $\pm1.645\sigma$. For SSP2-4.5 this gives $\sigma_M=(3.5-2.1)/3.29=0.43\unit{K}$, or $16\,\%$ of the warming. The five scenarios give between $15$ and $19\,\%$. Assume the average, $17\,\%$, at mid-century too: the root mean square is then $\sigma_M=0.33\unit{K}$, against $0.49\unit{K}$ at the end.

For internal variability, the Sixth Report assesses a contribution between $-0.2$ and $+0.2\unit{K}$ to the warming of 2010-2019. We take $\sigma_I\approx0.12\unit{K}$ for a multi-decade mean, probably an overestimate.

The shares of the variance are therefore

- 2041-2060: scenarios $40\,\%$, models $53\,\%$, internal $7\,\%$;
- 2081-2100: scenarios $83\,\%$, models $16\,\%$, internal $1\,\%$.

In the next decades the choice of scenario matters less than the choice of model; by 2100 it dominates. The very likely ranges already contain a little internal variability, so the separation is approximate. For a single region or a single decade the internal share is much larger.

![(a) Assessed global warming in 2041-2060 (open circles) and 2081-2100 (dots, with very likely ranges) for the five scenarios. (b) Shares of the variance computed in the worked example, with equal weights for the scenarios.](../../../figures/climate-science/observed-and-projected-change/projection-uncertainty.svg)

## From an ensemble to an assessment

Modelling groups run agreed experiments and share the output in the Coupled Model Intercomparison Project (CMIP), active since 1995. The multi-model mean usually agrees with observations better than most single models, because independent errors partly cancel. Errors shared by all models do not cancel. Models also exchange ideas and code, so thirty models are not thirty independent samples.

For this reason the ranges in the table are not the raw spread. About a fifth of the most recent generation of models "run hot": their sensitivity is higher than other evidence supports. The Sixth Report combined the simulations with observed past warming and with the independent assessment of climate sensitivity. The probability attached to the range is thus an expert judgement based on several lines of evidence, not a frequency.

## Common mistakes

- **Calling a projection a prediction.** The range $2.1$ to $3.5\unit{K}$ holds *if* the forcing follows SSP2-4.5.
- **Mixing reference periods.** Numbers relative to 1986-2005 are about $0.6\unit{K}$ smaller than numbers relative to 1850-1900.
- **Expecting a smooth rise.** The model mean is smooth because variability has been averaged out. A single run, like the real world, can show a decade with little warming.
- **Taking agreement as proof.** Agreement among models is evidence only as far as their errors are independent.

## Where it leads

The global numbers become useful once translated into [changes in the water cycle](changes-in-the-water-cycle.md), [extreme events](extreme-events-in-a-warming-climate.md) and [regional change](regional-climate-and-downscaling.md). Processes that models represent poorly, with possible abrupt change, are discussed under [climate tipping points](climate-tipping-points.md).
