---
id: hydrology/surface-water/flood-frequency-analysis
title: "Flood frequency analysis"
summary: "Annual maxima, return periods, extreme value distributions such as Gumbel, and fitting and extrapolating flood records."
prerequisites: [hydrology/surface-water/river-discharge-measurement, probability-and-statistics/stochastic-processes/poisson-process]
tags: [hydrology, floods, extreme-values, statistics]
aliases: [analisi di frequenza delle piene, tempo di ritorno, distribuzione di Gumbel]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "100-year flood"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/100-year_flood"
    license: "CC-BY-SA-4.0"
    note: "Chances over many years, statistical assumptions, length of US records (2014), intervals at Passau 1501-2013."
  - title: "Gumbel distribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gumbel_distribution"
    license: "CC-BY-SA-4.0"
    note: "Distribution function, mean, standard deviation, quantile, plotting position r/(n+1), probability paper, use in hydrology."
  - title: "Return period"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Return_period"
    license: "CC-BY-SA-4.0"
    note: "Definition, Weibull formula (n+1)/m, Poisson and binomial interpretations."
---

How high should a bridge be? The engineer wants a flood so large that it is seldom exceeded, but the river has been gauged for only a few decades, and the flood that matters has probably not been seen. Flood frequency analysis takes the largest discharge of each year, treats these numbers as draws from a probability distribution, fits the distribution, and reads off its upper tail. The first steps are safe. The last one is an extrapolation, and much of the skill lies in knowing how little it can be trusted.

## Annual maxima and return periods

From a continuous [discharge record](river-discharge-measurement.md) take the highest instantaneous discharge $X$ of each year, in $\mathrm{m^3/s}$. The year often starts in the dry season, so that one flood is not counted in two years. The method assumes that the maxima are independent, and that they all follow the same distribution function $F(x) = P(X \le x)$, which does not change with time (*stationarity*).

The **return period** of the discharge $x$ is the inverse of its annual probability of exceedance:

$$
T(x) = \frac{1}{1 - F(x)} .
$$

If years are independent with exceedance probability $p = 1/T$, the waiting time to the first exceedance has a geometric distribution with mean $1/p = T$ years. Hence the name. The probability of at least one exceedance in $n$ years is the complement of $n$ years without any:

$$
P_n = 1 - \left(1 - \frac1T\right)^n .
$$

For $T = 100$ years this gives $26\,\%$ in $30$ years and $63\,\%$ in $100$ years. The 100-year flood is not a flood that comes once a century: the chance of none in a given century is $37\,\%$, and the chance of two or more is $26\,\%$. On the Danube at Passau the actual intervals between such floods from 1501 to 2013 ranged from $37$ to $192$ years.

## Where the Gumbel distribution comes from

Suppose that independent flood peaks above a base discharge $x_0$ arrive as a [Poisson process](../../probability-and-statistics/stochastic-processes/poisson-process.md) with $\lambda$ peaks per year on average, and that the excess of a peak over $x_0$ is exponentially distributed with mean $\beta$. A peak exceeds $x \ge x_0$ with probability $e^{-(x - x_0)/\beta}$. Keeping only those peaks thins the process, and the result is again a Poisson process, with yearly rate

$$
\Lambda(x) = \lambda\,e^{-(x - x_0)/\beta} .
$$

The annual maximum is at most $x$ exactly when no such peak occurs in the year, which has probability $e^{-\Lambda(x)}$. Put $\mu = x_0 + \beta\ln\lambda$. Then, for $x \ge x_0$,

$$
F(x) = \exp\left[-e^{-(x - \mu)/\beta}\right] .
$$

This is the **Gumbel distribution**, with location $\mu$ and scale $\beta$, both in $\mathrm{m^3/s}$. Its mean is $\mu + \gamma\beta$, where $\gamma = 0.5772$ is Euler's constant, and its standard deviation is $\pi\beta/\sqrt6$.

The assumption that matters is the exponential tail. If large peaks are more common than that, with excess probability $[1 + \xi(x - x_0)/\sigma]^{-1/\xi}$ and $\xi > 0$, the same argument gives the **generalised extreme value** distribution

$$
F(x) = \exp\left\{-\left[1 + \xi\,\frac{x - \mu}{\beta}\right]^{-1/\xi}\right\} ,
$$

with $\beta = \sigma\lambda^{\xi}$ and $\mu = x_0 + (\beta - \sigma)/\xi$. It becomes the Gumbel law as $\xi \to 0$. A negative $\xi$ means that there is an upper bound. The shape $\xi$ governs the tail, and it is the parameter that a short record determines worst. Other families, such as the log-normal and the log-Pearson type III, are also in use, and records of ordinary length seldom tell them apart.

## Fitting and reading off a flood

Setting $F = 1 - 1/T$ in the Gumbel law and solving for $x$ gives the $T$-year flood:

$$
x_T = \mu + \beta y_T, \qquad y_T = -\ln\left[-\ln\left(1 - \frac1T\right)\right] .
$$

The *reduced variate* $y_T$ depends on $T$ alone: $y_{10} = 2.25$, $y_{100} = 4.60$ and $y_{1000} = 6.91$. For large $T$, $y_T \approx \ln T$, so each tenfold increase of the return period adds the same $2.3\,\beta$ to the flood. Against $y$, a Gumbel distribution is a straight line, and this is the basis of probability paper.

To plot the data, rank the $n$ maxima from the largest ($m = 1$) downwards and assign to the $m$-th the *plotting position* $T_m = (n + 1)/m$. The largest of $40$ values is placed at $41$ years, whatever its true rarity.

The simplest fit is the **method of moments**: equate the sample mean $\bar x$ and standard deviation $s$ to those of the distribution, so that

$$
\beta = \frac{\sqrt6}{\pi}\,s = 0.780\,s, \qquad \mu = \bar x - 0.5772\,\beta .
$$

[Maximum likelihood](../../experimental-methods/statistics-for-physics/maximum-likelihood-estimation.md) and L-moments, which are less sensitive to single outliers than ordinary moments, are common alternatives.

## Worked example: a record whose truth is known

The figure uses a record *simulated* on a computer, so that the answer can be checked: $40$ annual maxima drawn from a Gumbel law with $\mu = 300$ and $\beta = 90\unit{m^3/s}$. The sample has $\bar x = 342.5$ and $s = 88.6\unit{m^3/s}$, so $\beta = 69.0$ and $\mu = 302.6\unit{m^3/s}$. The estimated 100-year flood is

$$
x_{100} = 302.6 + 4.60\times69.0 = 620\unit{m^3/s} .
$$

The true value is $300 + 4.60\times90 = 714\unit{m^3/s}$. The fit is $13\,\%$ too low, although the points follow the line well. Read the other way, a discharge of $714\unit{m^3/s}$ would be labelled a 390-year flood.

Could we have known? For this method the standard error of $x_T$ is approximately

$$
\text{SE} = \frac{s}{\sqrt n}\sqrt{1 + 1.14\,K + 1.10\,K^2}, \qquad K = \frac{\sqrt6}{\pi}\,(y_T - \gamma) .
$$

With $K = 3.14$ it is $55\unit{m^3/s}$, so an approximate $90\,\%$ interval is $620 \pm 1.645\times55$, that is $530$ to $711\unit{m^3/s}$. The truth is just outside, as should happen about once in ten times. Repeating the experiment $100\,000$ times gives a scatter of $70\unit{m^3/s}$ in $x_{100}$, in agreement with the formula evaluated at the true $\beta$ ($72\unit{m^3/s}$).

![Forty simulated annual maxima on Gumbel axes, with the line fitted by moments, its approximate 90 percent confidence band and the law from which the data were drawn. The band widens in the region of extrapolation, beyond the last point at 41 years](../../../figures/hydrology/surface-water/flood-frequency-gumbel-plot.svg)

This interval covers sampling error only. It takes the Gumbel form for granted.

## What limits the method

**Short records.** In the United States, as of 2014, fewer than 500 sites had records of peak flow of at least 90 years, and only 11 had at least 120 years. For a site with few data, estimates are pooled from hydrologically similar basins (*regional analysis*). Flood marks and written chronicles can extend a record backwards, with care for changes in the channel.

**Errors in the largest values.** Extreme floods are rarely gauged directly. Their discharge comes from an extrapolated rating curve, and these are the points with most weight in the tail.

**Mixed populations.** Where some floods come from snowmelt and others from thunderstorms or hurricanes, one distribution does not describe both. Each type can be fitted separately.

**A changing river or climate.** Dams, urban growth and changes in heavy rainfall can alter $F$ with time. Trends are hard to detect at one site, because the scatter is so large. A common response is to let $\mu$ or $\beta$ depend on time or on another variable, at the price of more parameters to estimate.

## Common mistakes

- **Thinking that a flood makes the next one less likely.** Under the assumptions of the method, the probability next year is still $1/T$.
- **Confusing the return period of the rain with that of the flood.** The same storm produces different floods on dry and on wet soil.
- **Quoting one return period for a whole river system.** Two branches in moderate flood together can produce a rarer flood below their junction.
- **Giving $x_{1000}$ from $40$ years of data without an interval.**

The probabilities obtained here are the hazard part of [flood risk](floods-and-flood-risk.md). The same mathematics is applied to rainfall in [design storms](../water-cycle/areal-precipitation-and-design-storms.md), to sea levels and to wind.
