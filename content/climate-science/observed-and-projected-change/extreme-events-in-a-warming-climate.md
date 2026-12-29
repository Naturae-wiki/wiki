---
id: climate-science/observed-and-projected-change/extreme-events-in-a-warming-climate
title: "Extreme events in a warming climate"
summary: "Heatwaves, heavy precipitation, droughts and tropical cyclones in a warmer world, and event attribution methods."
prerequisites: [climate-science/observed-and-projected-change/detection-and-attribution, climate-science/observed-and-projected-change/climate-projections]
tags: [climate, extremes, attribution, heatwaves]
aliases: [eventi estremi, attribuzione degli eventi estremi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Extreme event attribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Extreme_event_attribution"
    license: "CC-BY-SA-4.0"
    note: "Factual and counterfactual worlds, framing, 2004 study of the 2003 heatwave, review of November 2024, Russia 2010, reliability by type of event."
  - title: "Heat wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Heat_wave"
    license: "CC-BY-SA-4.0"
    note: "Pre-industrial 1-in-10-year heat now about 2.8 times as frequent, every other year at 2 C; role of persistent highs and dry soil."
  - title: "Tropical cyclones and climate change"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tropical_cyclones_and_climate_change"
    license: "CC-BY-SA-4.0"
    note: "No consensus on total number, 13 % larger share of category 4-5 at 2 C, rainfall and surge, poleward shift of peak intensity."
  - title: "Extreme weather"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Extreme_weather"
    license: "CC-BY-SA-4.0"
    note: "IPCC definition by the 10th or 90th percentile, category 4-5 share at 2 C."
---
An extreme event is, by definition, rare: a day so hot, or a storm so wet, that it lies in the tail of the statistics. A small change of the average can multiply the frequency of such events, because the tail of a distribution is thin and steep. This is why a warming of one degree, hardly noticeable from one day to the next, is clearly visible in the count of heatwaves. The size of the effect depends on the type of event. It is large and well understood for heat, solid for heavy rain, and more uncertain for drought and storms.

## Defining an extreme

The IPCC calls an event extreme if it is as rare as, or rarer than, the 10th or 90th percentile of the distribution estimated from observations at that place and time of year. For rarer events one uses the **return period** $N$: an "$N$-year event" is a level reached or exceeded with probability $p=1/N$ in any year. It does not recur at regular intervals.

If the climate changes, $p$ changes too. Let $p_0$ be the probability in the climate without human influence and $p_1$ that in the present climate, for the same threshold. Two measures are in use, the **probability ratio** and the **fraction of attributable risk**:

$$
\mathrm{PR}=\frac{p_1}{p_0},\qquad \mathrm{FAR}=1-\frac{p_0}{p_1}=1-\frac1{\mathrm{PR}} .
$$

## Heat: a shifted distribution

Suppose that the highest temperature of the year is approximately Gaussian with standard deviation $\sigma$, and that warming moves the mean by $\delta\,\sigma$ without changing the shape. A threshold at $z$ standard deviations above the old mean is only $z-\delta$ above the new one. With $\Phi$ the cumulative distribution of the standard [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md),

$$
p_0=1-\Phi(z),\qquad p_1=1-\Phi(z-\delta).
$$

The ratio of the two densities at the threshold shows why the tail is so sensitive:

$$
\frac{e^{-(z-\delta)^2/2}}{e^{-z^2/2}}=e^{z\delta-\delta^2/2}.
$$

For a given $\delta$ it grows exponentially with $z$: the rarer the event, the larger the factor.

**Worked example.** Take the hot event that occurred once in ten years in the pre-industrial climate, $p_0=0.1$ and $z=1.28$. It is now assessed to occur about $2.8$ times as often, so $p_1=0.28$. The corresponding distance is $z-\delta=0.58$, and hence $\delta=0.70$. The assessment refers to a global warming of about $1\unit{K}$, so the shift is about $0.70$ standard deviations per kelvin.

Now extrapolate. At $2\unit{K}$, $\delta=1.40$ and $p_1=1-\Phi(-0.12)=0.55$: about every other year.

**Check.** The published assessment for $2\unit{K}$ is also about once every two years. The agreement supports the idea that, to a first approximation, hot extremes follow a shift of the mean.

For an event expected once in 50 years, $z=2.05$, the same shift of $0.70$ gives a ratio of $4.4$. A Gaussian is a poor description of the far tail, however. Real studies fit *extreme value distributions* to annual maxima.

![Distribution of annual maximum temperature in units of its standard deviation, before warming and shifted by $0.70$ standard deviations, as derived in the text. The shaded area beyond the threshold (dashed) grows from $10\,\%$ to $28\,\%$. The Gaussian shape is an assumption.](../../../figures/climate-science/observed-and-projected-change/shifted-tail.svg)

Dynamics and soil modify the result. Heatwaves occur under persistent [high pressure](../../meteorology/weather-systems/anticyclones-and-blocking.md), with sinking air and clear skies. When the soil dries, sunlight no longer evaporates water and heats the air instead, so hot and dry conditions reinforce each other.

## Heavy precipitation: a scaled distribution

Rain in an intense storm is limited by the vapour that converges into it, which grows by about $7\,\%$ per kelvin ([changes in the water cycle](changes-in-the-water-cycle.md)). To a first approximation all intense amounts are multiplied by a factor $s=1.07$ per kelvin, so that

$$
p_1(x)=p_0(x/s).
$$

**Example with assumed values.** Let the annual maximum of daily rain follow a Gumbel distribution, $p_0(x)=1-\exp\left[-e^{-(x-\mu)/b}\right]$, with $\mu=50\unit{mm}$ and $b=12\unit{mm}$. Solving $p_0=0.1$ gives a ten-year amount of $77\unit{mm}$. After $1\unit{K}$ the new probability of exceeding it is $p_0(72\unit{mm})=0.148$, a ratio of $1.5$. For the hundred-year amount, $105\unit{mm}$, the ratio is $1.8$. A change of only $7\,\%$ in intensity is thus a large change in frequency.

The Sixth Assessment Report of the IPCC (2021) projects this rate for extreme daily precipitation with high confidence at the global scale ([Summary for Policymakers](https://www.ipcc.ch/report/ar6/wg1/chapter/summary-for-policymakers/), B.2.4). Local values differ, because the vertical motion in storms also changes. More intense rain does not translate directly into larger river floods, which depend on soil moisture, snow and the size of the basin.

## Drought and tropical cyclones

**[Drought](../../hydrology/surface-water/droughts.md)** has several definitions, based on rain, soil moisture or river flow, and the trends differ. The clearest human contribution is through temperature: a warmer atmosphere demands more water from soils and plants. The Sixth Report finds that warming over land increases the severity of agricultural and ecological droughts. Projections are most robust in regions where rainfall also decreases, such as the Mediterranean.

**[Tropical cyclones](../../meteorology/weather-systems/tropical-cyclones.md)** draw their energy from evaporation over a warm sea.

- *Number*: there is no consensus on how the total will change; most models project a decrease or little change.
- *Intensity*: the share of storms that reach categories 4 and 5 is projected to increase, by about $13\,\%$ for a warming of $2\unit{K}$.
- *Rain*: rain rates increase, in line with the growth of vapour.
- *Surge*: a higher sea level raises [storm surges](../../oceanography/waves-and-tides/storm-surges.md) even if the storms do not change.

Observed trends are harder to establish, since cyclones are few and records before satellites are incomplete.

## Attributing a single event

Asking whether climate change "caused" a particular heatwave has no useful answer: weather always has several causes. The question becomes well posed in the form *how much did human influence change the probability, or the intensity, of an event of this kind?* The fraction of attributable risk was first applied in 2004 to the European heatwave of 2003. That study found it very likely that human influence had at least doubled the risk, that is, $\mathrm{PR}\ge2$ and $\mathrm{FAR}\ge0.5$.

The usual steps are

1. define the event: variable, region, duration, threshold;
2. estimate its present return period from observations;
3. check that the models reproduce the statistics of such events;
4. simulate the *factual* world and the *counterfactual* one, without human forcings, many times;
5. compare probabilities and intensities, and combine models and observations.

**Sampling error.** Suppose that the threshold is exceeded in $280$ of $1000$ factual years and in $100$ of $1000$ counterfactual ones. For independent years, the relative error of a proportion $p$ from $n$ trials is $\sqrt{(1-p)/(np)}$, and the errors add in quadrature:

$$
\sigma_{\ln\mathrm{PR}}\approx\sqrt{\frac{0.72}{280}+\frac{0.90}{100}}=0.11 .
$$

The ratio is $2.8$ with a $95\,\%$ interval of about $2.3$ to $3.5$. For very rare events $p_0$ may rest on a few cases, or on none, and only a lower bound can be given. This is one reason why published ratios for the same event can differ by orders of magnitude.

A review of November 2024 counted more than 600 studies of almost 750 events and trends. About $74\,\%$ were found to be more likely or more severe because of climate change, and about $9\,\%$ less. The studied events are not a random sample, so these are not frequencies for extremes in general.

## Common mistakes

- **Confusing probability with intensity.** The Russian heatwave of 2010 was judged much more likely but not appreciably more intense. The two results answer different questions.
- **Reading "no signal found" as "no influence".** Short records and poor models can hide an effect. Confidence is highest for heat and cold, lower for drought, storms and fires.
- **"A hundred-year event cannot happen twice in a decade."** With $p=0.01$ per year the probability of at least two in ten years is $0.4\,\%$ at one place, and there are many places.
- **Taking damage as a measure of climate.** Losses also depend on what is exposed and how well it is protected.

General methods are treated under [detection and attribution](detection-and-attribution.md), and the local scale under [regional climate change](regional-climate-and-downscaling.md).
