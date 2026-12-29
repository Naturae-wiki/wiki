---
id: climate-science/mitigation-physics/committed-warming
title: "Committed warming and the zero emissions commitment"
summary: "What happens to temperature after emissions stop, the balance of ocean heat uptake and carbon uptake, and long-term sea level commitment."
prerequisites: [climate-science/mitigation-physics/remaining-carbon-budget]
tags: [climate, committed-warming, zero-emissions, ocean-heat-uptake, sea-level]
aliases: [riscaldamento già impegnato, impegno climatico a emissioni zero, inerzia climatica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Is there warming in the pipeline? A multi-model analysis of the Zero Emissions Commitment from CO2"
    author: "MacDougall A. H. et al., Biogeosciences 17, 2987-3016 (2020)"
    url: "https://bg.copernicus.org/articles/17/2987/2020/"
    license: "CC-BY-4.0"
    note: "Definition of the zero emissions commitment, 18 models, 1000 PgC experiment, 50-year range -0.36 to 0.29 C, mean -0.07 C, sd 0.19 C, role of heat and carbon uptake."
  - title: "Climate commitment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_commitment"
    license: "CC-BY-SA-4.0"
    note: "Types of commitment (constant composition, constant emissions, zero emissions) and their dependence on ocean thermal inertia."
  - title: "Sea level rise"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_level_rise"
    license: "CC-BY-SA-4.0"
    note: "IPCC 2021 estimates of sea level after 2000 and 10 000 years for warming peaks of 1.5, 2 and 5 C; thermal expansion after 500 years."
---
Turn off the heating in a house and it cools. Turn off the emission of carbon dioxide and the planet does not, or hardly does: the gas already in the air stays there for a very long time. Does the warming then go on by itself, because the ocean has not yet caught up? It is often said that a sizeable extra warming is "in the pipeline". The answer depends on what exactly is supposed to stop, and the two cases must be kept apart.

## Two different questions

**Constant composition commitment.** The *concentrations* of greenhouse gases are frozen at today's values. The forcing stays, the ocean continues to warm, and the temperature rises towards equilibrium. But constant concentrations require continuing emissions, to replace what the sinks remove.

**Zero emissions commitment** (ZEC). The net *emissions* of carbon dioxide are set to zero. The ocean and the land continue to absorb the gas, the concentration falls, and the forcing with it. The ZEC is the change of global mean temperature after that moment. $\mathrm{ZEC}_{50}$, for example, is the change after 50 years, and it can be positive or negative.

The second question is the one that matters for the [remaining carbon budget](remaining-carbon-budget.md): it says whether warming at the time of net zero is also the final warming.

## The balance of two declines

Take the energy balance per unit area of the Earth. With $F$ the forcing, $\lambda$ the feedback parameter, $T$ the warming and $N$ the heat flowing into the ocean and the other stores,

$$
N=F-\lambda T\quad\Longrightarrow\quad T=\frac{F-N}{\lambda}.
$$

The uptake $N$ acts as a brake: the ocean absorbs energy that would otherwise warm the surface. Write this at the moment $t_0$ when emissions cease and at a later time $t$, and subtract:

$$
\mathrm{ZEC}(t)=T(t)-T(t_0)=\frac{\big[F(t)-F(t_0)\big]-\big[N(t)-N(t_0)\big]}{\lambda}.
$$

Here $\lambda$ is taken as constant, an approximation. Both brackets are negative after $t_0$:

- the forcing falls because carbon leaves the air. This cools;
- the heat uptake falls because the deep ocean slowly warms and the difference that drives the flow shrinks. This warms.

The ZEC is the small difference between two larger terms. If the composition is frozen instead, the first bracket is zero, and only the warming term is left.

The two declines are similar in speed because the same slow mixing of the ocean carries both heat and carbon downwards. The match is not exact: in the models of the intercomparison described below, the uptake of carbon by the ocean alone does not make up for the decline of the heat uptake, and the sink on land largely decides the sign of the result. There is therefore no principle that makes the ZEC vanish. It is an approximate cancellation, whose quality has to be checked with models.

## Worked example: a small model

Use the two-layer ocean of [climate models](../../geophysics/climate-and-energy/climate-models.md), with the same illustrative values: $\lambda=1.2$ and exchange $\gamma=0.7\unit{W\,m^{-2}\,K^{-1}}$, layers of $70$ and $1100\unit{m}$. To this add a simple rule for carbon. Of each emission, a share $0.40$ leaves the air with a time constant of $20$ years, $0.35$ with $300$ years, and $0.25$ remains over the times considered. These shares are chosen here for illustration. One part per million of $\mathrm{CO_2}$ corresponds to $2.13\unit{PgC}$, and the forcing is $F=3.71\log_2(C/280)\unit{W/m^2}$, with $C$ in ppm.

Emit $10\unit{PgC}$ a year for $100$ years, $1000\unit{PgC}$ in all, then stop. The numerical solution gives:

| | year 100 | year 150, zero emissions | year 150, constant composition |
|---|---|---|---|
| excess $\mathrm{CO_2}$ (ppm) | 294 | 239 | 294 |
| $F$ ($\mathrm{W/m^2}$) | 3.85 | 3.30 | 3.85 |
| $N$ ($\mathrm{W/m^2}$) | 1.18 | 0.72 | 0.91 |
| $T$ (K) | 2.23 | 2.15 | 2.45 |

With zero emissions the forcing drops by $0.55$ and the uptake by $0.46\unit{W/m^2}$. The formula gives

$$
\mathrm{ZEC}_{50}=\frac{-0.55+0.46}{1.2}\approx-0.07\unit{K}.
$$

With constant composition it is $(0+0.27)/1.2\approx+0.22\unit{K}$ after 50 years. In the same model it grows to $0.6\unit{K}$ after two centuries, about 60 % of the final value, $3.85/1.2-2.23\approx1.0\unit{K}$.

**Check against large models.** An intercomparison published in 2020 made 18 Earth system models, of full and of intermediate complexity, emit $1000\unit{PgC}$ and then stop. The $\mathrm{ZEC}_{50}$ ranged from $-0.36$ to $0.29\unit{K}$, with a mean of $-0.07\unit{K}$ and a standard deviation of $0.19\unit{K}$. The coincidence of our value with the mean is due to the choice of constants. What the small model does explain is the sign of each term and why the result is small. The authors conclude that on time scales of decades the most likely value is close to zero.

![(a) Warming in the small model of the text: emissions of 10 PgC a year until year 100, then zero emissions or constant composition. (b) Forcing and ocean heat uptake after emissions stop at year 100: they decline together, so that their difference, which sets the temperature, changes little.](../../../figures/climate-science/mitigation-physics/zero-emissions-model.svg)

## What the average hides

The zero is a statement about the mean of an uncertain quantity. A standard deviation of $0.19\unit{K}$ is not negligible when the distance to a temperature limit is a few tenths of a degree. The spread between models comes from both sides of the balance. In particular, the carbon taken up by land after emissions stop differs strongly between them, and so does the uptake by the ocean.

Three more qualifications are needed.

- **Other agents.** If *all* human emissions stopped, not only carbon dioxide, aerosols would be washed out of the lower atmosphere within weeks. Their cooling would vanish and the surface would warm quickly. Methane would then decline over a few decades, and cool. The net path differs from the ZEC, which concerns carbon dioxide alone.
- **Centuries and beyond.** The cancellation was studied mainly over decades to a century or so. Slow [permafrost](../carbon-ocean-and-cryosphere/permafrost-carbon.md) emissions and changes of ice and vegetation may add to it later. Models disagree more as time goes on.
- **Regions.** A stable mean does not mean that every place is stable. Land and ocean, and the two hemispheres, continue to adjust.

There is also a commitment that is not physical. Existing power plants, vehicles and buildings will go on emitting during their life unless they are retired or altered. This *infrastructure commitment* depends on decisions, not on the inertia of the ocean.

## Sea level does not stop

The surface temperature responds to the *rate* at which heat enters the ocean. Sea level responds to the *total* that has entered, and to the ice that has melted. As long as $N>0$ the water expands, even at a constant surface temperature.

An estimate of the end point: a column of depth $H$ that warms uniformly by $\Delta T$ becomes higher by $\alpha H\Delta T$, where $\alpha$ is the coefficient of thermal expansion. Take a depth of $3700\unit{m}$ and, as an indicative average for sea water, $\alpha=1.6\times10^{-4}\unit{K^{-1}}$. If in the end the whole column follows a warming of $1.5\unit{K}$,

$$
\Delta h=1.6\times10^{-4}\times3700\times1.5\approx0.9\unit{m}.
$$

This is reached only after the many centuries that the deep ocean needs. The published range for thermal expansion after 500 years, by which time it may be only about half complete, is $0.5$–$2\unit{m}$ over a range of scenarios, so the order of magnitude is right.

Ice adds more. The IPCC report of 2021 gives, for the total rise of sea level after 2000 years, $2$–$3\unit{m}$ if warming peaks at 1.5 °C, $2$–$6\unit{m}$ at 2 °C and $19$–$22\unit{m}$ at 5 °C. After 10 000 years the first two become $6$–$7$ and $8$–$13\unit{m}$. Confidence in such figures is limited, because they rest on models of ice sheets and on a few warm periods of the past. That the rise continues for centuries to millennia is, instead, well established. The processes are described in [sea level rise](../carbon-ocean-and-cryosphere/sea-level-rise.md).

## Common mistakes

- **"Half a degree more is inevitable whatever we do."** This is the constant composition case quoted as if it were zero emissions.
- **"The ZEC is zero, so the climate recovers when emissions stop."** The temperature stays near its peak; it does not go back. In the small model it is still $1.9\unit{K}$ five centuries after the end of emissions.
- **"Zero warming commitment means zero sea level commitment."** The two follow different quantities, a flux and its accumulated sum.
- **Calling the cancellation a law.** It depends on the emitted total, on the path and on the model.

## Where it leads

Lowering the temperature on a human time scale, rather than holding it, takes net negative emissions, the subject of [carbon dioxide removal](carbon-dioxide-removal.md). The slow partner in the balance is described in [ocean heat uptake](../carbon-ocean-and-cryosphere/ocean-heat-uptake.md), and the other in the [airborne fraction and the carbon sinks](../carbon-ocean-and-cryosphere/airborne-fraction-and-carbon-sinks.md).
