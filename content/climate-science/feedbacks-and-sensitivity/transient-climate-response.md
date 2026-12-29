---
id: climate-science/feedbacks-and-sensitivity/transient-climate-response
title: "Transient climate response and TCRE"
summary: "Warming at the time of doubling, the near-linear relation between cumulative emissions and warming, and why it holds."
prerequisites: [climate-science/feedbacks-and-sensitivity/equilibrium-climate-sensitivity, climate-science/carbon-ocean-and-cryosphere/ocean-heat-uptake]
tags: [climate, climate-sensitivity, cumulative-emissions, tcre, ocean-heat-uptake]
aliases: [risposta climatica transitoria, risposta climatica transitoria alle emissioni cumulative]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climate sensitivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_sensitivity"
    license: "CC-BY-SA-4.0"
    note: "Definition of the TCR with 1% per year and a 20-year mean, older range 1 to 2.5 C, model means 1.8 and 2.0 C, forcing 3.7 W/m2, volcanic and solar constraints."
  - title: "Transient climate response to cumulative carbon emissions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Transient_climate_response_to_cumulative_carbon_emissions"
    license: "CC-BY-SA-4.0"
    note: "Definition and factorisation of the TCRE, likely range 1.0 to 2.3 C per 1000 PgC (2021), 0.8 to 2.5 (2013), regional pattern."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Fraction of emitted CO2 left in the air as a sum of exponentials, used for the small model of this page."
---

The equilibrium warming for doubled carbon dioxide arrives only after many centuries. For the course of a century two other numbers are more useful. The **transient climate response** (TCR) says how warm it is at the moment when the concentration has doubled, while the ocean is still absorbing heat. The **transient climate response to cumulative emissions** (TCRE) goes a step further back in the chain and links the warming to the total amount of carbon dioxide emitted. The first contains the physics of heat, the second also that of the carbon cycle. The surprise is that the second relation is almost a straight line.

## The transient climate response

The TCR is defined by a standard experiment. In a climate model the $\mathrm{CO_2}$ concentration grows by $1\,\%$ a year from its pre-industrial value. It doubles after

$$
t_{2\times}=\frac{\ln2}{\ln1.01}\approx70\ \text{years}.
$$

The TCR is the global mean surface warming averaged over the 20 years centred on that moment. Since the forcing is logarithmic in the concentration, it grows in a straight line, by $3.71/70=0.053\unit{W/m^2}$ per year.

Let $N$ be the heat flowing into the planet, $F$ the forcing, $T$ the warming and $\lambda$ the feedback parameter, positive as on the page on [equilibrium climate sensitivity](equilibrium-climate-sensitivity.md):

$$
F=\lambda T+N .
$$

During a steady increase of the forcing, the [ocean heat uptake](../carbon-ocean-and-cryosphere/ocean-heat-uptake.md) is roughly proportional to the surface warming, because the deep water has hardly changed and the difference that drives the flow is nearly $T$ itself. Write $N=\kappa T$, where $\kappa$ is the *ocean heat uptake efficiency*. Then

$$
T=\frac{F}{\lambda+\kappa},\qquad
\mathrm{TCR}=\frac{F_{2\times}}{\lambda+\kappa},\qquad
\frac{\mathrm{TCR}}{\mathrm{ECS}}=\frac{\lambda}{\lambda+\kappa}<1 .
$$

The proportionality is an approximation for a few decades of growing forcing. After the forcing stops rising, the deep ocean warms and $\kappa$ falls towards zero.

**Example.** The two-layer ocean of [climate models](../../geophysics/climate-and-energy/climate-models.md), with $\lambda=1.2$ and exchange $0.7\unit{W\,m^{-2}\,K^{-1}}$, gives in year 70 a warming of $2.0\unit{K}$ and an uptake of $1.33\unit{W/m^2}$. So $\kappa=1.33/2.0=0.67$, and

$$
\mathrm{TCR}=\frac{3.71}{1.2+0.67}=2.0\unit{K},\qquad \mathrm{ECS}=\frac{3.71}{1.2}=3.1\unit{K}.
$$

About $64\,\%$ of the final warming has been realised. In year 20 the same model has $\kappa=1.05$, and in year 140 only $0.51$: the brake weakens.

The mean TCR of large models was $1.8\unit{K}$ in the generation used for the IPCC report of 2013 and $2.0\unit{K}$ in the next. The assessed ranges rest on several lines of evidence, not on the spread of the models. The likely range was $1$ to $2.5\unit{K}$ before the 2021 report, which narrowed it to $1.4$ to $2.2\unit{K}$, with a central value of about $1.8\unit{K}$ ([Massoud et al., 2023](https://doi.org/10.1038/s43247-023-01009-8)), and a *very likely* range from $1.2$ to $2.4\unit{K}$ (quoted by [Li and Tung, 2023](https://doi.org/10.1038/s41467-023-43583-7)).

## Why the TCR is better known than the ECS

Divide the relative error of the two quantities. With $\lambda$ uncertain by $\delta\lambda$,

$$
\left|\frac{\delta\,\mathrm{ECS}}{\mathrm{ECS}}\right|=\frac{\delta\lambda}{\lambda},\qquad
\left|\frac{\delta\,\mathrm{TCR}}{\mathrm{TCR}}\right|=\frac{\delta\lambda}{\lambda+\kappa}.
$$

For $\delta\lambda=0.3$ and the values above these are $25\,\%$ and $16\,\%$. The uptake of heat dilutes the uncertainty of the feedbacks. In addition, the observed warming of the last century is itself a transient response, so that it constrains the TCR more directly. What limits this constraint is the poorly known cooling by [aerosols](../climate-system-and-forcing/aerosols-and-climate.md).

## From emissions to warming

The TCRE is the warming per unit of cumulative $\mathrm{CO_2}$ emission $E$. With $\Delta C_A$ the increase of carbon in the atmosphere,

$$
\mathrm{TCRE}=\frac{T}{E}=\frac{T}{\Delta C_A}\times\frac{\Delta C_A}{E}=\frac{T}{\Delta C_A}\times a ,
$$

where $a$ is the cumulative [airborne fraction](../carbon-ocean-and-cryosphere/airborne-fraction-and-carbon-sinks.md). The first factor follows from the TCR. A doubling from $280\unit{ppm}$ adds $280\times2.124=595\unit{GtC}$, so

$$
\mathrm{TCRE}\approx\frac{\mathrm{TCR}}{595\unit{GtC}}\,a .
$$

With $\mathrm{TCR}=1.8\unit{K}$ and an illustrative $a=0.5$ this is $1.5\unit{K}$ per $1000\unit{GtC}$. The IPCC report of 2021 assessed a likely range from $1.0$ to $2.3\unit{K}$, narrower than the $0.8$ to $2.5$ of 2013. Per $1000\unit{Gt}$ of $\mathrm{CO_2}$ (divide by $3.664$), the range is $0.27$ to $0.63\unit{K}$.

## Why the relation is nearly linear

Inserting the logarithmic forcing gives

$$
T(E)=\frac{F_{2\times}}{\ln2\,(\lambda+\kappa)}\ln\!\left(1+\frac{aE}{C_0}\right),
$$

where $C_0=595\unit{GtC}$ is the pre-industrial content. If $a$ and $\kappa$ were constant, the curve would bend downwards. Between $500$ and $2000\unit{GtC}$, with $a=0.5$, the warming per tonne would fall by $30\,\%$.

Two effects act against the logarithm. As emissions go on, $\kappa$ falls, because the deep ocean warms. And the sinks lose efficiency, because surface water that already holds much carbon takes up less, and warming releases carbon from soils; this raises $a$. In comprehensive models these changes compensate the logarithm approximately. No law of physics requires it, and the balance differs from model to model.

**A test with a small model.** Couple the two-layer ocean to a formula fitted to a carbon-cycle model, in which a fraction

$$
f(t)=0.217+0.259\,e^{-t/172.9}+0.338\,e^{-t/18.51}+0.186\,e^{-t/1.186}
$$

of an emission is still in the air after $t$ years. Emit $1000\unit{GtC}$ at three constant rates:

| Rate (GtC/yr) | Duration (yr) | $a$ at the end | $\kappa$ at the end | Warming (K) |
|---|---|---|---|---|
| 5 | 200 | 0.40 | 0.37 | 1.76 |
| 10 | 100 | 0.48 | 0.53 | 1.83 |
| 20 | 50 | 0.56 | 0.67 | 1.91 |

The duration changes by a factor of four, the warming by $8\,\%$. Slow emission leaves less gas in the air but lets the ocean come closer to equilibrium, and the two effects nearly cancel. This is the **path independence** of the relation.

The same model shows its limit. From $500$ to $2000\unit{GtC}$ at $10\unit{GtC}$ a year, the warming per $1000\unit{GtC}$ drops from $2.2$ to $1.5\unit{K}$. The fractions $f(t)$ are fixed, so the sinks do not weaken, and the line bends more than in full models, where they do.

![(a) Warming in the two-layer model when carbon dioxide grows by 1 per cent a year (solid), and the equilibrium warming for the same forcing (dashed); the dot in year 70 is the TCR. (b) Warming against cumulative emissions in the small model of the text for three emission rates in GtC per year; the grey lines show the likely range of the TCRE, 1.0 and 2.3 K per 1000 GtC](../../../figures/climate-science/feedbacks-and-sensitivity/tcr-and-cumulative-emissions.svg)

## Check against the observed record

Between 1850 and 2019 about $2390\pm240\unit{GtCO_2}$ were emitted ([IPCC, 2021](https://www.ipcc.ch/report/ar6/wg1/chapter/summary-for-policymakers/), D.1.2), that is $652\unit{GtC}$. With the best estimate of $0.45\unit{K}$ per $1000\unit{GtCO_2}$ the warming due to $\mathrm{CO_2}$ is $1.08\unit{K}$. The observed warming in 2011–2020 was $1.09\unit{K}$. The agreement is partly fortuitous: other greenhouse gases added warming and aerosols removed some.

## Common mistakes

- **Confusing TCR and TCRE.** The first is in kelvin, for a doubling. The second is in kelvin per unit of mass.
- **Mixing carbon and carbon dioxide.** The masses differ by a factor of $3.664$.
- **Applying the TCRE to methane.** A gas with a life of about a decade does not accumulate in the same way: its effect follows the emission rate more than the total.
- **Reading the global number as local.** Land and the Arctic warm more than the mean, the tropical oceans less.
- **Extending the line at will.** It is supported for the range of emissions that models have explored.

## Where it leads

Turned around, the relation gives the [remaining carbon budget](../mitigation-physics/remaining-carbon-budget.md) for a chosen temperature. What happens once emissions reach zero is the question of [committed warming](../mitigation-physics/committed-warming.md).
