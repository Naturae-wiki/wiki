---
id: climate-science/feedbacks-and-sensitivity/equilibrium-climate-sensitivity
title: "Equilibrium climate sensitivity"
summary: "The warming for doubled carbon dioxide, estimates from process understanding, observations and paleoclimate, and its likely range."
prerequisites: [climate-science/feedbacks-and-sensitivity/water-vapour-feedback, climate-science/feedbacks-and-sensitivity/ice-albedo-feedback, climate-science/feedbacks-and-sensitivity/cloud-feedbacks]
tags: [climate, climate-sensitivity, feedback, energy-balance, uncertainty]
aliases: [sensibilità climatica di equilibrio, sensibilità climatica all'equilibrio]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climate sensitivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_sensitivity"
    license: "CC-BY-SA-4.0"
    note: "Definitions, 3.7 W/m2, energy-budget estimate with 2011 data (1.8 C), Charney and IPCC ranges, 27 CMIP6 models, state dependence, paleoclimate methods."
  - title: "Climate change feedback"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_change_feedback"
    license: "CC-BY-SA-4.0"
    note: "Best estimate 3 C and range 2.5 to 4 C of the IPCC report of 2021, sign and size of the feedbacks, forcing-feedback equation."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Pre-industrial level of 280 ppm and glacial level of about 180 ppm."
---

Suppose that the carbon dioxide in the air were doubled and then held at the new level. The planet would absorb more energy than it emits and would warm, quickly at first and then slowly, as the deep ocean caught up. When the balance was restored, after many centuries, by how much would the mean surface temperature have risen? That number is the **equilibrium climate sensitivity** (ECS). It is not a forecast for any date. It is a property of the climate system, a single number that sums up how strongly it reacts.

## Definition and the basic formula

The ECS is the change of global mean surface temperature, in kelvin, between two equilibrium climates that differ by a doubling of $\mathrm{CO_2}$ from its pre-industrial level. The usual definition lets water vapour, clouds, snow and sea ice respond, and keeps the great ice sheets fixed. If ice sheets and vegetation are also allowed to adjust over millennia, one speaks of *Earth system sensitivity*.

Let $F$ be the [radiative forcing](../climate-system-and-forcing/radiative-forcing.md), $\Delta T$ the warming and $N$ the net energy flow into the planet, all global means. If the extra loss of energy to space is proportional to the warming,

$$
N=F-\lambda\,\Delta T,
$$

with $\lambda>0$ in $\mathrm{W\,m^{-2}\,K^{-1}}$. This is the convention of the page on [climate models](../../geophysics/climate-and-energy/climate-models.md). The pages on single feedbacks give the total the opposite sign, so that amplifying terms are positive: there $\lambda_\text{total}=-\lambda$.

At equilibrium $N=0$. With $F=F_{2\times}\approx3.7\unit{W/m^2}$ for a doubling,

$$
S=\frac{F_{2\times}}{\lambda}.
$$

The relation assumes that $\lambda$ is constant and that the response is linear. Without feedbacks, $\lambda$ would be about $3.3$ to $3.8\unit{W\,m^{-2}\,K^{-1}}$ and $S$ about $1.0$ to $1.1\unit{K}$. A central value of $3\unit{K}$ means $\lambda=1.2$: the feedbacks together cancel roughly two thirds of the basic radiative restoring effect.

## First line of evidence: adding up the processes

The first method estimates each feedback separately, from theory, satellite data and detailed simulations, and adds them. [Water vapour](water-vapour-feedback.md), with its partial compensation by the change of the temperature profile, is the largest amplifier. The [ice-albedo feedback](ice-albedo-feedback.md) contributes about $0.35\unit{W\,m^{-2}\,K^{-1}}$. [Clouds](cloud-feedbacks.md) contribute about $0.42$, with a range from $-0.10$ to $0.94$, the widest of all.

The error in $S$ is not symmetric. If $\lambda$ has a small uncertainty $\delta\lambda$,

$$
\delta S=-\frac{F_{2\times}}{\lambda^2}\,\delta\lambda=-\frac{S^2}{F_{2\times}}\,\delta\lambda .
$$

The same $\delta\lambda$ matters more when $S$ is large. A symmetric distribution of $\lambda$ becomes, for $S$, a distribution with a long tail towards high values. This is why very high sensitivities have been hard to exclude by process studies alone.

![The relation $S=F_{2\times}/\lambda$ with $F_{2\times}=3.71$ watts per square metre. The shaded bands mark the likely range from 2.5 to 4 K and the values of $\lambda$ that correspond to it: nearly symmetric in $\lambda$ around 1.2, but not in $S$ around 3](../../../figures/climate-science/feedbacks-and-sensitivity/sensitivity-against-feedback-parameter.svg)

## Second line: the observed warming

The real planet is not in equilibrium, but the balance can be used with $N\neq0$. Solving it for $\lambda$ and inserting the result in $S$,

$$
\lambda=\frac{F-N}{\Delta T}\quad\Longrightarrow\quad S=\frac{F_{2\times}\,\Delta T}{F-N}.
$$

**Example with data to 2011.** The Fifth Assessment Report of the IPCC gave, for the period since 1750, a warming of $0.85\unit{K}$, a forcing of $2.2\unit{W/m^2}$ and an ocean heat uptake of $0.42\unit{W/m^2}$. Hence

$$
S=\frac{3.7\times0.85}{2.2-0.42}\approx1.8\unit{K}.
$$

**Example with later data.** The report of 2021 ([Summary for Policymakers](https://www.ipcc.ch/report/ar6/wg1/chapter/summary-for-policymakers/)) gives $\Delta T=1.09\unit{K}$ for 2011–2020, $F=2.72\unit{W/m^2}$ in 2019, with a range from $1.96$ to $3.48$, and a heating rate $N=0.79\unit{W/m^2}$ for 2006–2018. The formula returns $S\approx2.1\unit{K}$. With the ends of the forcing range alone it returns $1.5$ and $3.5\unit{K}$. The periods do not coincide exactly, so this is an estimate of size, not an assessment.

Two lessons follow. The forcing, uncertain mainly because of [aerosols](../climate-system-and-forcing/aerosols-and-climate.md), dominates the error. And the result tends to be lower than those of the other methods. One reason is that the formula takes $\lambda$ from a period of adjustment. In many models the feedbacks become more amplifying as the slow regions of the ocean warm, so this *effective* sensitivity is lower than the true one.

## Third line: past climates

Past climates changed far more than the present one has so far, and lasted long enough to approach equilibrium. The Last Glacial Maximum, about 21 000 years ago, is a favourite case, because its $\mathrm{CO_2}$ is known from [ice cores](../paleoclimate/ice-cores.md). The Pliocene and other [warm periods](../paleoclimate/past-warm-climates.md) test the warm side.

The forcing has to be counted completely. Glacial $\mathrm{CO_2}$ was about $180\unit{ppm}$ against $280$ before industry. With the logarithmic law its forcing was

$$
F=3.7\,\log_2\frac{180}{280}\approx-2.4\unit{W/m^2}.
$$

For $S=3\unit{K}$ this explains a cooling of $3\times2.4/3.7\approx1.9\unit{K}$. The large ice sheets, dust and other gases added their own forcing. Someone who attributed the whole glacial cooling to $\mathrm{CO_2}$ would overestimate $S$.

A second difficulty is that sensitivity depends on the state of the climate. Studies of the last 800 000 years found it greater in glacial than in interglacial periods, so a value from a cold world cannot be transferred unchanged.

## Climate models and the assessed range

A model can be run with doubled or quadrupled $\mathrm{CO_2}$. Since full equilibrium takes thousands of simulated years, one often plots $N$ against $\Delta T$ during the warming and extends the line to $N=0$. The intercept on the temperature axis is the effective sensitivity. In 27 models prepared for the 2021 report the values ran from $1.8$ to $5.6\unit{K}$, and ten exceeded $4.5\unit{K}$. Models at the high end reproduce past changes poorly, and the report did not take its range directly from the model spread.

| Assessment | Range (°C) | Central value (°C) |
|---|---|---|
| Charney report, 1979 | 1.5–4.5 | 3 |
| IPCC, 1990 | 1.5–4.5 | 2.5 |
| IPCC, 2007 | 2–4.5 (likely) | about 3 |
| IPCC, 2013 | 1.5–4.5 (likely) | none given |
| IPCC, 2021 | 2.5–4 (likely) | 3 |

The 2021 report adds a *very likely* range from 2 to 5 °C, with high confidence in the lower end and medium confidence in the upper one. The narrowing came from combining the lines of evidence, which have largely different sources of error.

**Why combination helps.** Take two independent estimates of $\lambda$ with Gaussian errors, $1.2\pm0.3$ and $1.5\pm0.4$ (illustrative values). Weighting each by the inverse of its variance gives $\lambda=1.31\pm0.24$, tighter than either. The one-sigma interval in $S$ is $2.4$ to $3.5\unit{K}$. If the two shared a hidden error, the gain would be smaller, and testing that independence is a large part of an assessment.

## Checks

- **Range of $\lambda$.** The limits $2.5$ and $4\unit{K}$ correspond to $\lambda=1.48$ and $0.93$, centred on $1.21$. The centre gives $S=3.1\unit{K}$, as it should.
- **Limit $N\to0$.** The formula for the observed warming returns $S=F_{2\times}\Delta T/F$, simple proportion.

## Common mistakes

- **Reading the ECS as the warming at the moment of doubling.** That is the smaller [transient response](transient-climate-response.md).
- **Treating a range as a uniform probability.** Values near 3 °C are more probable than those near the ends.
- **Averaging models and calling it the evidence.** Models are one source, and they share some errors.
- **Mixing definitions.** Results with changing ice sheets answer another question.

## Where it leads

The ECS fixes the end point; the speed depends on [ocean heat uptake](../carbon-ocean-and-cryosphere/ocean-heat-uptake.md). For the coming decades the transient response is the more useful quantity, and it is the subject of the next page.
