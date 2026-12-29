---
id: meteorology/observation-and-forecasting/ensemble-forecasting
title: "Ensemble forecasting"
summary: "Running many perturbed forecasts to estimate uncertainty, spread and skill, and probabilistic weather forecasts."
prerequisites: [meteorology/observation-and-forecasting/predictability-and-chaos]
tags: [ensemble-forecasting, uncertainty, probabilistic-forecasts, weather-forecasting]
aliases: ["previsioni d'insieme", "previsione di ensemble", "previsione probabilistica"]
references:
  - title: "Ensemble forecasting"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ensemble_forecasting
    license: CC-BY-SA-4.0
    note: "Checked: two sources of error, history (1969, 1974, 1985, 1992), singular vectors and breeding, stochastic schemes, multi-model sets, spread too small, 30 of 50 members example, calibration."
  - title: "Numerical weather prediction"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Numerical_weather_prediction
    license: CC-BY-SA-4.0
    note: "Checked: limit of about 14 days, the Met Office system with 24 members, spread too small especially near ten days, dates of Epstein's and Leith's work."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Drop a leaf into a stream above a rock. It will pass on the left or on the right, and a millimetre at the start can decide which. A single careful calculation gives one answer and hides the doubt. Drop fifty leaves instead, each a little to the side of the others, and look: if they stay together, the prediction is safe; if they split thirty to twenty, you have learned both what can happen and how likely it is. **Ensemble forecasting** does this with the weather. A model is run many times for the same days, from slightly different starting states and often with slightly different physics, and the set of results is read as a sample of possible futures.

## Two sources of doubt

A forecast goes wrong for two reasons.

1. **Initial error.** The [analysis](data-assimilation.md) from which the model starts is a good estimate, not the truth, and small errors grow because the atmosphere is [chaotic](predictability-and-chaos.md).
2. **Model error.** Grids are finite, and clouds, turbulence and showers are represented by simplified rules, the *parameterisations* of [numerical weather prediction](numerical-weather-prediction.md).

The growth of error is not the same every day. Some weather situations are robust and others stand on a knife edge. An average error, taken from past forecasts, cannot tell the two apart. An ensemble can, because its members feel today's instabilities.

In principle one could compute the evolution of the full probability distribution of the state with an equation of its own, the Liouville equation. With millions of variables that is out of reach. An ensemble is the practical substitute: a [Monte Carlo method](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) with a small sample.

## Building an ensemble

Usually one run, the **control**, starts from the best analysis. The other **members** start from perturbed states. Random noise at each grid point works badly, because most of it is out of balance and decays. Better perturbations have the size of the analysis error and a structure that grows.

- **Singular vectors** are the perturbations that grow most over a chosen time, usually a day or two, under the linearised model.
- **Bred vectors** come from running the model with a perturbation, scaling the difference back to a small size every few hours and repeating. What survives is what grows.
- **Ensembles of data assimilations** repeat the analysis several times with perturbed observations.

The European centre (ECMWF) combines the first and third methods. The American centre (NCEP) has used breeding.

Model error is represented by *stochastic parameterisations*, which add random numbers to the tendencies of unresolved processes, by varying uncertain parameters between members, or by **multi-model** ensembles that join different models. Without this second ingredient the members usually agree with each other too well.

## Spread and skill

Consider one variable, such as the temperature in a town in five days. The $N$ members give $x_1,\dots,x_N$. Their mean $\bar x$ is the **ensemble mean**, and the standard deviation $s$, computed with $N - 1$, is the **spread**.

What should the spread tell us? Call the ensemble **reliable** (or calibrated) if the truth $x_t$ behaves like one more member: an independent draw from the same distribution, with mean $\mu$ and variance $\sigma^2$. Then

$$
\left\langle(\bar x - x_t)^2\right\rangle = \left\langle(\bar x - \mu)^2\right\rangle + \left\langle(x_t - \mu)^2\right\rangle = \frac{\sigma^2}{N} + \sigma^2 = \sigma^2\left(1 + \frac1N\right),
$$

because the two deviations are independent and their product averages to zero. A single member instead has

$$
\left\langle(x_k - x_t)^2\right\rangle = 2\sigma^2 .
$$

Two conclusions follow. First, averaged over many cases, the root-mean-square error of the ensemble mean should be close to the spread. For $N = 50$ the factor $\sqrt{1 + 1/N}$ is $1.01$. Second, at the same quality the ensemble mean beats any one member, by a factor that approaches $\sqrt2 = 1.41$. It gains because averaging removes the details on which the members disagree.

![Ensembles for the variable x of the Lorenz system. Left and centre: six members (thin lines) and the truth (dashed) from two starting states. In one the members stay together, in the other they split at about time 1. Right: averages over 2000 cases with 20 members. The error of the ensemble mean (solid line) nearly equals the spread (dots) and stays below the error of a single member (dash-dotted line). Time is dimensionless](../../../figures/meteorology/observation-and-forecasting/ensemble-spread-and-error.svg)

The figure tests this on the [Lorenz system](../../mechanics/nonlinear-dynamics-and-chaos/lorenz-system.md), where model and truth obey the same equations. The initial errors have standard deviation $0.5$. At time $2$ the error of the mean is $5.9$, the spread $5.8$ and the error of one member $8.0$. At time $1.5$, the quarter of the cases with the smallest spread has an error of $0.8$, and the quarter with the largest has $8.4$: the ensemble knows in advance which forecasts to trust.

At long lead times the curves level off. The members have then become unrelated states of the model's climate, with standard deviation $\sigma_c = 8.1$. The error of the mean tends to about $\sigma_c$, no better than quoting the climatological average, and that of one member to $\sqrt2\,\sigma_c$, which is worse. For daily weather this limit is reached after roughly two weeks.

## From members to probabilities

Suppose $30$ of $50$ members give more than $10\unit{mm}$ of rain tomorrow. The simplest estimate of the probability is $p = 30/50 = 60\%$. With independent members its sampling error is

$$
\sqrt{\frac{p(1 - p)}{N}} = \sqrt{\frac{0.6\times0.4}{50}} = 0.07 ,
$$

so $60\%$ and $65\%$ are not really different statements. Rare events are harder. If the true chance of a damaging storm is $1\%$, the probability that no member shows it is $0.99^{50} = 0.61$. An empty ensemble does not prove safety.

**Using the number.** Let protection against the event cost $C$ and prevent a loss $\mathcal L$. Protecting always costs $C$; not protecting costs $p\mathcal L$ on average. It pays to act when $p > C/\mathcal L$. If covering a building site costs $1000$ euros and rain would do $5000$ euros of damage, the threshold is $20\%$. At $p = 60\%$ the expected loss without cover is $3000$ euros, so one covers it. Someone whose protection costs $4000$ euros should not. The same forecast leads two users to different and equally rational decisions, which a plain "rain" or "no rain" could not do.

**Is a 60% forecast right?** One case cannot decide it. Collect all the days with a $60\%$ forecast: it should rain on about $60\%$ of them. Reliability alone is not enough, because a forecast that always quotes the climatological frequency is also reliable. A good one is in addition **sharp**, with probabilities near $0$ or $100\%$ when the situation allows. The page on [forecast verification](forecast-verification.md) turns both ideas into scores.

Real ensembles are often **underdispersive**: the spread is too small and the truth falls outside the members too often, especially about ten days ahead. Forecasts are therefore **calibrated** on past cases, by a regression that corrects the mean and rescales the spread.

## History, common mistakes and limits

Edward Lorenz showed in 1963 why single long-range forecasts must fail. Edward Epstein proposed in 1969 to forecast means and variances, and in 1974 Cecil Leith showed that small Monte Carlo ensembles work if they sample the real uncertainty. Routine medium-range ensembles began in 1992 at ECMWF and NCEP. Today most major centres run them; one Met Office system, for example, had $24$ members.

- **"The ensemble mean is the most likely weather."** If half the members put a storm in the west and half in the east, the mean shows a weak storm in the middle, which no member predicts. The mean also smooths extremes.
- **"60% means rain over 60% of the area, or for 60% of the day."** It is the chance of the stated event at the stated place and period.
- **"Small spread guarantees a good forecast."** The spread is a statistical guide, and members that share a model share its faults.
- **"One member is best, so follow it."** Which member turns out best is known only afterwards.
- **"More members extend predictability."** They sample the uncertainty better. They do not reduce the error growth.

The same ensembles also supply the covariances used in the ensemble Kalman filter, described under [data assimilation](data-assimilation.md).
