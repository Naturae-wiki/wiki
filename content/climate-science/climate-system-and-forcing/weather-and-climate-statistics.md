---
id: climate-science/climate-system-and-forcing/weather-and-climate-statistics
title: "Weather, climate and climate statistics"
summary: "Climate as the statistics of weather over decades, climate normals, anomalies, trends and the difference between variability and change."
prerequisites: []
tags: [climate, statistics, climate-normals, anomalies, trends]
aliases: ["Tempo e clima", "Statistica climatica", "Normale climatologica"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climatological normal"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climatological_normal"
    license: "CC-BY-SA-4.0"
    note: "Definition of the 30-year normal, overlapping periods updated each decade, 1935 start with 1901-1930, criticism under non-stationary climate."
  - title: "Global surface temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Instrumental_temperature_record"
    license: "CC-BY-SA-4.0"
    note: "Anomalies and baselines, correlation over about 1000 km, 1961-1990 mean of 14 C within 0.5 C, trend 0.18-0.20 C per decade for 1980-2020, warming of 1.09 C."
  - title: "Climate variability and change"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_variability_and_change"
    license: "CC-BY-SA-4.0"
    note: "Definition of climate variability, internal variability and red noise."
---

Tomorrow's temperature in Rome is a question about weather. How warm a July day in Rome usually is, how often it passes a given threshold, and how unusual last July was are questions about climate. **Weather** is the state of the atmosphere at a given place and time. **Climate** is the statistical description of that state over a long period: the averages, but also the spread, the extremes and the way values follow one another.

A useful picture is a die. Weather is one throw; climate is the set of probabilities of the faces. One throw says little about whether the die is loaded, and many throws are needed to see it. The analogy also shows what climate science has to do in practice: estimate a distribution from a limited record, while the distribution itself may be changing.

## Climate as a distribution

Let $x$ be a weather variable, such as the mean July temperature at a station, with one value $x_i$ for each year $i$. We treat the values as draws from a probability distribution with mean $\mu$ and standard deviation $\sigma$, both in the unit of $x$. Knowing the climate of $x$ means knowing this distribution, not $\mu$ alone. Two places with the same annual mean can have very different climates if one has mild winters and the other severe ones.

The [descriptive statistics](../../probability-and-statistics/statistics/descriptive-statistics.md) used depend on the variable. Monthly mean temperatures are often close to a [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md). Daily rainfall is not: it has many zeros and a long tail, so percentiles describe it better than a mean and a standard deviation.

## Normals and anomalies

A **climatological normal** is a 30-year average of a weather variable for a given time of year, usually a month. The standard periods overlap and are updated every decade: 1981–2010, 1991–2020 and so on. The 30-year length was adopted in 1935, with 1901–1930 as the first period. It is a convention. A longer window reduces the random error, a shorter one follows a changing climate more closely.

An **anomaly** is the departure from a reference mean, often a 30-year one:

$$
x'_i = x_i-\overline{x}_\text{ref}.
$$

If the mean over 1951–1980 is $15\,^\circ\mathrm{C}$ and this year's value is $17\,^\circ\mathrm{C}$, the anomaly is $+2\,^\circ\mathrm{C}$. Changing the baseline adds the same constant to every anomaly, and leaves trends and differences unchanged. An anomaly quoted without its baseline is therefore incomplete.

Anomalies are preferred for a physical reason. A mountain station and one in the valley below have quite different temperatures, but a warm month is usually warm at both. Temperature anomalies remain highly correlated over distances of the order of $1000\unit{km}$, so a modest number of stations can represent a region, and opening or closing a station does little harm. The global mean shows the benefit. Its absolute value for 1961–1990 is estimated as $14\,^\circ\mathrm{C}$, probably within $0.5\,^\circ\mathrm{C}$. Changes are known better: the warming from 1850–1900 to 2011–2020 is assessed as $1.09\,^\circ\mathrm{C}$, with a range of $0.95$ to $1.20\,^\circ\mathrm{C}$. The [instrumental temperature record](../observed-and-projected-change/instrumental-temperature-record.md) explains how these averages are built.

## How well do 30 years fix the mean?

Assume first that the climate is **stationary**: $\mu$ and $\sigma$ do not change during the $N$ years. The mean is $\overline x=\frac1N\sum_i x_i$, and its variance is the sum of all the covariances:

$$
\operatorname{Var}(\overline x)=\frac1{N^2}\sum_{i=1}^N\sum_{j=1}^N\operatorname{Cov}(x_i,x_j)
=\frac{\sigma^2}{N}\left[1+2\sum_{k=1}^{N-1}\left(1-\frac kN\right)\rho_k\right].
$$

Here $\rho_k$ is the correlation between years $k$ apart, and there are $N-k$ pairs at that distance on each side of the diagonal. If the years are independent, the bracket is 1 and we recover the familiar $\sigma/\sqrt N$. If anomalies persist, with $\rho_k=\phi^k$ and $0<\phi<1$, and $N$ is much longer than the memory, the sum becomes a geometric series $\phi/(1-\phi)$, so

$$
\operatorname{Var}(\overline x)\approx\frac{\sigma^2}{N}\,\frac{1+\phi}{1-\phi}.
$$

Persistence reduces the amount of independent information. With $\sigma=1.0\unit{K}$ and $N=30$, the standard error is $0.18\unit{K}$ for independent years and about $0.32\unit{K}$ for $\phi=0.5$. In the second case thirty years are worth only ten independent ones. The physical origin of such memory, mostly in the ocean, is described in [internal climate variability](../variability-and-natural-forcing/internal-climate-variability.md).

## Finding a trend

Suppose now that the mean drifts: $x_i=a+b\,t_i+\varepsilon_i$, where $t_i$ is the year, $b$ the trend in $\mathrm{K/yr}$, and $\varepsilon_i$ independent noise with zero mean and standard deviation $\sigma$. Least squares gives

$$
\hat b=\frac{\sum_i(t_i-\overline t)\,x_i}{\sum_i(t_i-\overline t)^2}.
$$

The estimate is a linear combination of the $x_i$, so its variance is $\sigma^2\sum(t_i-\overline t)^2/[\sum(t_i-\overline t)^2]^2=\sigma^2/\sum(t_i-\overline t)^2$. For $N$ consecutive years the sum of squares is $N(N^2-1)/12\approx N^3/12$, hence

$$
\sigma_b\approx\sqrt{\frac{12}{N^3}}\;\sigma .
$$

The uncertainty falls as $N^{-3/2}$: doubling the record cuts it by a factor of 2.8. A trend stands out at about twice its standard error, $b=2\sigma_b$, when

$$
N\approx\left(\frac{48\,\sigma^2}{b^2}\right)^{1/3}.
$$

**Worked example.** For 1980–2020 the global mean warmed by $0.18$ to $0.20\,^\circ\mathrm{C}$ per decade, depending on the dataset. Take $b=0.019\unit{K/yr}$ and, as an illustrative value for year-to-year scatter, $\sigma=0.1\unit{K}$. Then $N\approx(48\times0.01/0.000361)^{1/3}\approx11$ years. With $\phi=0.5$, $\sigma^2$ is multiplied by about 3, and $N$ becomes about 16 years. For one station with the same trend but $\sigma=1\unit{K}$, $N\approx51$ years.

**Check.** Over the 41 years from 1980 to 2020 the formula gives $\sigma_b\approx0.0013\unit{K/yr}$, or $0.0023$ with persistence. The observed trend is about eight times larger or more, so it is clear in the global mean. A decade is too short, and a single station needs much longer than the globe, because averaging over the planet removes most of the local noise.

## Variability and change

**Climate variability** means fluctuations beyond individual weather events, on any scale of time and space. Some of it is internal, such as El Niño; some follows natural causes such as eruptions. **Climate change**, in the statistical sense, is a lasting change in the distribution itself. The definition does not say what caused it. Establishing the cause is a separate step, [detection and attribution](../observed-and-projected-change/detection-and-attribution.md), which needs physical models as well as statistics.

A small shift in the mean matters most in the tails. For a Gaussian variable, the probability of exceeding $\mu+2\sigma$ is $2.3\,\%$, about one year in 44. If the mean rises by one $\sigma$ and the spread stays the same, the old threshold lies only one $\sigma$ above the new mean and is passed with probability $15.9\,\%$, about one year in six. The frequency has grown sevenfold (right panel). This is an idealised calculation. In real climates the spread and the shape can change too, as discussed for [extreme events](../observed-and-projected-change/extreme-events-in-a-warming-climate.md).

![Left: a simulated series of yearly anomalies with a trend of 0.019 K per year and random scatter of 0.1 K; the horizontal bars are 30-year normals, updated every decade. Right: a Gaussian distribution before and after a shift of the mean by one standard deviation; the shaded areas are the probabilities of exceeding the same threshold. Both panels are computed illustrations, not observations.](../../../figures/climate-science/climate-system-and-forcing/normals-trend-and-shifted-distribution.svg)

Change also affects the meaning of "normal". The 1991–2020 normal represents the climate at the middle of its window, around 2005–2006. If the global trend of $0.019\unit{K/yr}$ continued unchanged, by 2026 it would lag the current mean by about $20.5\times0.019\approx0.4\unit{K}$. This is one reason why alternatives to the plain 30-year average have been proposed.

## Common mistakes

- **Judging climate from one event.** A cold week neither proves nor disproves a trend. It is one draw from the distribution.
- **Fitting a trend to a short, chosen interval.** With few years $\sigma_b$ is large, and starting from an exceptional year biases the result.
- **Ignoring persistence.** Treating correlated years as independent makes error bars too small.
- **Comparing anomalies with different baselines.** Convert them to a common period first.
- **Reading "normal" as "natural" or "expected".** It is an average over a stated period.

## Where it leads

The error of a mean is treated in general in [sampling distributions](../../probability-and-statistics/statistics/sampling-distributions.md). The physical system whose statistics these are is presented in [components of the climate system](components-of-the-climate-system.md). [Climate projections](../observed-and-projected-change/climate-projections.md) then ask how the distributions would change under stated assumptions about future forcing.
