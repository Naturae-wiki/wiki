---
id: meteorology/observation-and-forecasting/predictability-and-chaos
title: "Predictability and chaos in the atmosphere"
summary: "Sensitivity to initial conditions, Lorenz's discovery, error growth and the limit of about two weeks for weather forecasts."
prerequisites: [meteorology/observation-and-forecasting/numerical-weather-prediction, mechanics/nonlinear-dynamics-and-chaos/lorenz-system]
tags: [meteorology, chaos, predictability, butterfly-effect, error-growth]
aliases: ["prevedibilità atmosferica", "effetto farfalla", "caos deterministico in meteorologia"]
references:
  - title: "Butterfly effect"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Butterfly_effect
    license: CC-BY-SA-4.0
    note: "Checked: the 1961 rerun with 0.506 for 0.506127, doubling every four days, the 1972 title, the 1969 model, the five-day doubling behind two weeks, current debates."
  - title: "Lyapunov time"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lyapunov_time
    license: CC-BY-SA-4.0
    note: "Checked: definition as the inverse of the largest Lyapunov exponent and the convention of growth by a factor e."
  - title: "Chaos theory"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Chaos_theory
    license: CC-BY-SA-4.0
    note: "Checked: what sets the prediction time, a Lyapunov time of a few days for weather marked as unproven, sensitivity alone is not chaos."
  - title: "Numerical weather prediction"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Numerical_weather_prediction
    license: CC-BY-SA-4.0
    note: "Checked: error doubling in about five days, the limit of about 14 days with a flawless model, and shorter useful ranges in practice."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An eclipse can be predicted centuries ahead, a rainy Saturday three weeks ahead cannot. Both the planets and the air obey deterministic laws, in which the present fixes the future. The difference lies in what happens to a small mistake. In the atmosphere two states that look identical on any weather map drift apart, slowly at first and then completely, until they have no more in common than two maps picked at random from the same season. Since the present is never known exactly, detailed forecasts have a horizon. The question of this page is how far away it is, and why.

## Lorenz's coffee break

In 1961 Edward Lorenz was running a small computer model of the weather and wanted to look again at part of a run. He stopped the machine, typed in a line of numbers from an earlier printout, and went for coffee. When he returned about an hour later, some two months of simulated weather had gone by, and they had nothing in common with the original. The computer was not broken. The printout gave three decimals, $0.506$, where the memory held $0.506127$. By Lorenz's account the difference doubled roughly every four days until all resemblance was lost in the second month.

These numbers fit together. The rounding error is $\varepsilon_0 = 1.27\times10^{-4}$. If the variables range over about one unit, the error becomes total after $\log_2(1/\varepsilon_0) = 12.9$ doublings, which at four days each is $52$ days: the second month indeed.

Lorenz published a study of the effect in 1963, using the three equations of the [Lorenz system](../../mechanics/nonlinear-dynamics-and-chaos/lorenz-system.md). The left panel below repeats his accident with them: two runs, one started from values rounded to three decimals, agree for about nine time units and then part for good.

![Left: one variable of the Lorenz system in two runs that differ only by rounding the starting values to three decimals; they separate after about nine time units. Right: error relative to its saturation value from the logistic law with a doubling time of five days; halving the initial error shifts the curve by a little over five days](../../../figures/meteorology/observation-and-forecasting/error-growth-and-forecast-horizon.svg)

## What sensitivity means

A system has **sensitive dependence on initial conditions** if states that are arbitrarily close separate, on average, exponentially. A small error $E$ then grows as

$$
E(t) = E_0\,e^{\lambda t}, \qquad T_2 = \frac{\ln 2}{\lambda},
$$

where $\lambda > 0$ is the largest [Lyapunov exponent](../../mechanics/nonlinear-dynamics-and-chaos/lyapunov-exponents.md), $1/\lambda$ the *Lyapunov time* and $T_2$ the doubling time. Growth alone is not chaos: money at compound interest grows exponentially too, but quite predictably. Chaos also needs the motion to stay bounded and to keep mixing its states. The atmosphere is bounded, since temperatures and winds stay within familiar limits, and so its errors cannot grow for ever.

In the air the growth has concrete causes. A slightly misplaced low meets the jet stream at a slightly different point and deepens more, or less, than forecast; this is [baroclinic instability](../weather-systems/baroclinic-instability.md) at work on the error itself. A thunderstorm breaks out in one run and not in the other, and the heat it releases disturbs the flow around it.

## Error growth and the two-week estimate

The simplest law that starts exponentially and stops at a maximum $E_\infty$ is the logistic one:

$$
\frac{\dd E}{\dd t} = \lambda E\left(1 - \frac{E}{E_\infty}\right).
$$

The combination $y = E/(E_\infty - E)$ obeys $\dot y = \lambda y$. (Differentiate: $\dot y = E_\infty\dot E/(E_\infty - E)^2$, and insert the law.) So $y = y_0e^{\lambda t}$, and with $\epsilon_0 = E_0/E_\infty$ the error reaches half its saturation value, $y = 1$, at

$$
t_{1/2} = \frac1\lambda\ln\frac{1 - \epsilon_0}{\epsilon_0} .
$$

**Example.** Global models of the 1960s gave a doubling time of about five days, so $\lambda = \ln 2/5 = 0.139\unit{d^{-1}}$ and the Lyapunov time is $7.2$ days. If the analysis has an error equal to, say, $10\%$ of saturation, then $t_{1/2} = 7.2\times\ln 9 = 15.8$ days. A doubling time of five days is also what lay behind the famous **limit of about two weeks**, in the work reported by Charney and others in 1966.

Now improve the observations. With half the initial error, $5\%$, the horizon is $21.2$ days; with $2.5\%$, $26.4$ days. Each halving buys only about one doubling time more. Dividing the error by ten, from $10\%$ to $1\%$, does not multiply the horizon by ten; it roughly doubles it, to $33$ days.

## A limit that better data cannot remove

In this picture there is no final barrier: with ever better data the horizon recedes, though slowly. In 1969 Lorenz proposed something stronger. Small eddies turn over faster than large ones, so errors on small scales grow faster, and then contaminate the next larger scale.

Follow the error up a ladder of sizes, each twice the one below. Suppose that crossing the scale $L$ takes about one turnover time $\tau(L)$. In turbulence with Kolmogorov's spectrum eddy speeds vary as $L^{1/3}$, so $\tau \propto L/L^{1/3} = L^{2/3}$, and each step down multiplies the time by $2^{-2/3} = 0.63$. Starting from an infinitely small scale, the total time to reach the largest one is a geometric series with a *finite* sum:

$$
t_\text{max} = \tau_0\left(1 + 2^{-2/3} + 2^{-4/3} + \dots\right) = \frac{\tau_0}{1 - 2^{-2/3}} = 2.7\,\tau_0 .
$$

For $L = 4000\unit{km}$ and a speed of $10\unit{m/s}$, $\tau_0 = 4.6$ days and $t_\text{max} = 12.5$ days. Making the network finer removes only the last, tiny terms: knowing also every eddy smaller than $1\unit{km}$, instead of none of them, gains about an hour. The system is deterministic, and yet beyond this time it is as unpredictable as if it were not.

The number should be read as an order of magnitude. The real atmosphere does not follow the $L^{1/3}$ law at the scales of large weather systems, where turnover times change much less with size. Whether such series give a valid estimate of the limit is still debated.

## What is settled and what is not

- **Settled.** Weather models are sensitive to initial conditions, as anyone can test by running one twice with a tiny change. This *identical twin* experiment is also how error growth is measured.
- **Approximate.** Two weeks is an estimate based on the models of its day, not a theorem. Lorenz's three equations illustrate a limit but do not give its value for the atmosphere.
- **Disputed.** Some researchers hold that errors of the models themselves matter more than initial errors in present forecasts. The literal butterfly, in Lorenz's talk of 1972 "Does the flap of a butterfly's wings in Brazil set off a tornado in Texas?", has never been demonstrated in a realistic weather model, and recent articles consider it unlikely.

In practice useful skill for daily weather ends earlier than the theoretical horizon, commonly after a week or so. It depends on what is asked: a shower is lost within hours, a large blocking high may be foreseen for many days.

## Common mistakes

- **"Chaotic means random."** The same initial state gives the same forecast. What fails is our knowledge of the state.
- **"The butterfly causes the tornado."** It is one of countless influences, and may just as well prevent one. The energy comes from the storm's surroundings.
- **"If we cannot predict next month's weather, we cannot predict climate."** These are different questions. Weather is one path; climate is the statistics of all paths, set by sunlight, oceans and the composition of the air. Nobody can name the hottest day of next year, yet summer will be warmer than winter.
- **"The error doubles every five days, always."** Growth depends on the flow of the day and on the scale: some situations are far more predictable than others.

## Connections

If the growth of errors varies from day to day, it should itself be forecast. That is the purpose of [ensemble forecasting](ensemble-forecasting.md), which runs many slightly different initial states. [Data assimilation](data-assimilation.md) works at the other end, reducing $E_0$, and [forecast verification](forecast-verification.md) measures the skill that remains. The stretching and folding behind it all is described in [strange attractors](../../mechanics/nonlinear-dynamics-and-chaos/strange-attractors.md).
