---
id: meteorology/observation-and-forecasting/forecast-verification
title: "Forecast verification"
summary: "Measuring forecast quality with bias, root mean square error, anomaly correlation, Brier score and reliability diagrams."
prerequisites: [meteorology/observation-and-forecasting/ensemble-forecasting]
tags: [meteorology, forecast-verification, skill-score, brier-score, reliability-diagram]
aliases: ["verifica delle previsioni", "punteggio di Brier", "diagramma di affidabilità"]
references:
  - title: "Forecast verification"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Forecast_verification
    license: CC-BY-SA-4.0
    note: "Checked: persistence and climatology as baseline forecasts, and the removal of the climatological cycle before scoring."
  - title: "Forecast skill"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Forecast_skill
    license: CC-BY-SA-4.0
    note: "Checked: skill as superiority over a reference, the mean-square-error skill score and its values 1, 0 and negative, the need for large samples."
  - title: "Brier score"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Brier_score
    license: CC-BY-SA-4.0
    note: "Checked: definition, Brier 1950 and the factor of two in his original form, Murphy's 1973 decomposition, the Brier skill score."
  - title: "Receiver operating characteristic"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Receiver_operating_characteristic
    license: CC-BY-SA-4.0
    note: "Checked: axes and diagonal of the curve and its use in verifying meteorological forecasts."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A forecaster in a desert says "no rain tomorrow" every day and is right 98 times in 100. Another, in a rainy country, says "70% chance of rain", and it stays dry. Which of them is any good? The numbers given do not tell. The first forecaster may only be repeating what the climate does, and a single dry day cannot prove a probability of 70% wrong. **Forecast verification** is the systematic comparison of many forecasts with what then happened. It rests on two ideas: a forecast must be judged against a cheap alternative, and different kinds of forecast need different scores.

## Skill means beating a baseline

Two baselines cost almost nothing. **Persistence** says that tomorrow will be like today. **Climatology** says that tomorrow will be like the long-term average for this time of year. Persistence is hard to beat a few hours ahead, climatology at long range.

Let $S$ be a score that is $0$ for a perfect forecast and grows with the error. The **skill score** compares it with the value $S_\text{ref}$ of the baseline on the same cases:

$$
SS = 1 - \frac{S}{S_\text{ref}} .
$$

It is $1$ for a perfect forecast, $0$ for one no better than the baseline, and negative for one that is worse.

## Forecasts of a number

Let $f_i$ be the forecasts and $o_i$ the observations of a quantity such as temperature, for cases $i = 1,\dots,N$, and let $c_i$ be the climatological mean for each date and place. The usual scores are

$$
\text{bias} = \frac1N\sum_i(f_i - o_i), \qquad \text{MSE} = \frac1N\sum_i(f_i - o_i)^2, \qquad \text{RMSE} = \sqrt{\text{MSE}} .
$$

The bias is the average error, with its sign. The root mean square error has the units of the quantity and weighs large errors heavily. Writing each error as the bias plus a departure from it, the cross terms sum to zero, so

$$
\text{MSE} = \text{bias}^2 + \text{variance of the errors} .
$$

The first part can be removed by subtracting a constant, if it stays the same in future. The second cannot.

The **anomaly correlation** asks whether the forecast has the right pattern. It uses the departures from climatology, $f_i' = f_i - c_i$ and $o_i' = o_i - c_i$:

$$
r = \frac{\sum_i f_i'o_i'}{\sqrt{\sum_i f_i'^2\,\sum_i o_i'^2}} .
$$

Subtracting $c_i$ matters. Raw temperatures in January and July correlate well even in a useless forecast, because everyone knows the seasons. (Some centres also subtract the mean anomaly over the map before correlating.)

The two scores are linked. Let $A$ be the ratio of the forecast to the observed root mean square anomaly. Expanding $(f_i' - o_i')^2$ and dividing by the error of climatology, $\frac1N\sum o_i'^2$, gives

$$
SS = 1 - (1 + A^2 - 2Ar) = 2Ar - A^2 .
$$

A forecast with anomalies of realistic size, $A = 1$, beats climatology only if $r > 0.5$. For a given $r$ the skill is greatest at $A = r$, where it equals $r^2$. Smoothing a forecast towards climatology therefore improves its mean square error whenever $A > r$. This is one reason why the mean of an [ensemble](ensemble-forecasting.md) scores well although it looks blander than real weather.

**Example.** Eight invented forecasts of temperature, in $\mathrm{^\circ C}$, for days when the climatological mean is $12$:

| Forecast | 12 | 15 | 9 | 18 | 14 | 11 | 16 | 13 |
|---|---|---|---|---|---|---|---|---|
| Observed | 11 | 13 | 10 | 15 | 13 | 11 | 13 | 12 |

The bias is $+1.25\unit{K}$, the MSE is $3.25\unit{K^2}$ and the RMSE is $1.80\unit{K}$. Always saying $12$ would have given an MSE of $2.25\unit{K^2}$, so $SS = 1 - 3.25/2.25 = -0.44$. Yet the anomaly correlation is excellent: $r = 34/\sqrt{76\times18} = 0.92$. The forecast knows which days are warm, but its anomalies are $A = \sqrt{76/18} = 2.05$ times too large. Indeed $2\times2.05\times0.92 - 2.05^2 = -0.44$. Removing the bias alone lowers the MSE to $1.69\unit{K^2}$ and makes the skill positive, $+0.25$. One score would have hidden this diagnosis.

## Forecasts of a probability

For a yes-or-no event let $f_i$ be the forecast probability, and $o_i = 1$ if the event happens, $0$ if not. The **Brier score**, proposed by Glenn Brier in 1950, is the mean square error of the probabilities:

$$
BS = \frac1N\sum_i(f_i - o_i)^2 .
$$

(Brier's own version summed over both outcomes, which doubles it.) It lies between $0$ and $1$, and lower is better. It is a *proper* score: if you believe that the probability is $p$, announcing $f$ gives an expected score $p(1-f)^2 + (1-p)f^2 = (f-p)^2 + p(1-p)$, which is smallest at $f = p$. Honesty pays.

Now group the cases by forecast value: $n_k$ cases with probability $f_k$, among which the event occurs with frequency $\bar o_k$. By the same algebra the mean score within a group is $(f_k - \bar o_k)^2 + \bar o_k(1 - \bar o_k)$. The variance of a yes-or-no variable splits into parts within and between groups, so with $\bar o$ the overall frequency

$$
BS = \underbrace{\frac1N\sum_kn_k(f_k - \bar o_k)^2}_{\text{reliability}} - \underbrace{\frac1N\sum_kn_k(\bar o_k - \bar o)^2}_{\text{resolution}} + \underbrace{\bar o(1 - \bar o)}_{\text{uncertainty}} .
$$

This is Murphy's decomposition of 1973. The *reliability* term is a penalty, zero when it rains on 30% of the days given 30%. The *resolution* rewards sorting days into groups that really differ. The *uncertainty* belongs to the climate and not to the forecaster.

**Example.** The figure uses 200 invented rain forecasts:

| Forecast probability $f_k$ | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| Number of days $n_k$ | 80 | 40 | 30 | 30 | 20 |
| Days with rain | 4 | 8 | 12 | 18 | 18 |

It rains on 60 days, so $\bar o = 0.30$ and the uncertainty is $0.21$. The reliability term is $0.006$ and the resolution $0.078$, so $BS = 0.006 - 0.078 + 0.21 = 0.138$. Always forecasting 30% scores $0.21$; the Brier skill score is $1 - 0.138/0.21 = 0.34$.

![Two views of the same 200 invented forecasts. Left: reliability diagram, with the number of cases beside each point; points below the diagonal mean that rain was forecast with too high a probability. Right: ROC curve, obtained by issuing a warning at or above each probability; the area under it is 0.85](../../../figures/meteorology/observation-and-forecasting/reliability-and-roc.svg)

## Reading the diagrams

A **reliability diagram** plots $\bar o_k$ against $f_k$. A reliable system lies on the diagonal. Here all points but the last lie below it: rain came less often than announced. Relabelling each group with its observed frequency would remove the reliability term and lower the score to $0.132$. A forecast that always gives the climatological 30% also sits on the diagonal, as a single point: reliable, but with no resolution.

The **ROC curve** measures *discrimination*, a close relative of resolution: how well the forecasts separate events from non-events. Suppose a warning is issued whenever the probability reaches 0.5. It covers $48$ of the $60$ rainy days, a hit rate $H = 0.80$, and $32$ of the $140$ dry ones, a false alarm rate $F = 0.23$. Repeating this for each threshold traces the curve. The page on [ROC curves](../../epidemiology-and-public-health/diagnostic-tests-and-screening/roc-curves.md) shows that the area is the probability of ranking a random event above a random non-event. Relabelling the probabilities in the same order leaves the curve unchanged, so it says nothing about reliability.

## Common mistakes and limits

- **Judging a probability by one case.** A statement of 70% is tested only by many such statements.
- **Trusting small samples.** With 30 cases, a frequency of $0.6$ has a standard error of $\sqrt{0.6\times0.4/30} = 0.09$. The point at $0.7$ in the figure misses the diagonal by hardly more than that.
- **Counting correct answers for rare events.** "Never" is a very accurate tornado forecast. Hit rates and false alarms expose it.
- **Confusing two false alarm measures.** The *rate* $F$ divides by the dry days ($32/140 = 0.23$); the *ratio* divides by the warnings ($32/80 = 0.40$).
- **Comparing skill between places.** The baseline is easier to beat in some climates and seasons than in others.
- **Forgetting the observations.** They have errors too, and a rain gauge does not measure the average over a model grid box.

## Connections

Verification closes the loop of [numerical weather prediction](numerical-weather-prediction.md): systematic errors found here are corrected by statistical post-processing or by improving the model. How fast the scores worsen with forecast time is the practical face of [predictability](predictability-and-chaos.md). Reliability is the property that makes [ensemble](ensemble-forecasting.md) probabilities usable in decisions, such as closing a road or protecting a crop.
