---
id: climate-science/observed-and-projected-change/climate-tipping-points
title: "Climate tipping points"
summary: "Thresholds beyond which parts of the system change abruptly or irreversibly, such as ice sheets, the AMOC and forests, and evidence for them."
prerequisites: [climate-science/paleoclimate/abrupt-climate-change, climate-science/carbon-ocean-and-cryosphere/ice-sheet-dynamics]
tags: [climate, tipping-points, bifurcation, hysteresis, early-warning-signals]
aliases: [punti di non ritorno del clima, punti critici del sistema climatico, tipping point climatici]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Tipping points in the climate system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tipping_points_in_the_climate_system"
    license: "CC-BY-SA-4.0"
    note: "IPCC definition, 2022 table of thresholds and time scales, AMOC and Amazon sections, three types of tipping, early warning signals and their limits."
  - title: "Greenland ice sheet"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Greenland_ice_sheet"
    license: "CC-BY-SA-4.0"
    note: "Sea level equivalent 7.4 m, threshold estimates of 2012, 2022 and 2023, duration of the loss, surface-elevation feedback, possible recovery after a brief overshoot."
  - title: "Sea level rise"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_level_rise"
    license: "CC-BY-SA-4.0"
    note: "Greenland contribution to sea level of 0.68 mm per year between 2012 and 2017; marine ice sheet instability."
---
Push a chair back a little and it returns to its place. Push it past a certain angle and it falls over, and it stays on the floor when you let go. Most of the climate responds like the first push: a little more forcing gives a little more warming. Some parts of it may respond like the second. An ice sheet, an ocean circulation or a rain forest can hold itself in its present state by its own feedbacks, until the conditions that make this possible are gone.

The Sixth Assessment Report of the IPCC (2021) defines a **tipping point** as a critical threshold beyond which a system reorganises, often abruptly and/or irreversibly. The part of the climate that has such a threshold is a **tipping element**. The definition does not say that the change is fast on a human scale. What makes such a change hard to stop is usually that, once started, it is driven from inside.

## A threshold from two feedbacks

Let $x$ describe the state of the element, for example the volume of an ice sheet, and let $\mu$ be the forcing, both scaled to be dimensionless. Time is measured in units of the element's own response time. The simplest equation in which a restoring process competes with a self-reinforcing one is

$$
\frac{\dd x}{\dd t}=x-x^3-\mu .
$$

The term $+x$ amplifies departures, the term $-x^3$ limits them, and $\mu$ pushes towards low $x$. This is a *normal form*: a generic shape shared by many systems near a threshold, not a model of any particular ice sheet.

Steady states satisfy $\mu=x-x^3$. To see whether one of them, $x_*$, is stable, put $x=x_*+\delta$ and keep the first order in $\delta$:

$$
\frac{\dd\delta}{\dd t}=(1-3x_*^2)\,\delta=-\lambda\,\delta,\qquad \lambda=3x_*^2-1 .
$$

A small disturbance decays if $\lambda>0$, that is if $|x_*|>1/\sqrt3$. For $\mu=0$ the states are $x=1$ and $x=-1$, both stable, and $x=0$, unstable. As $\mu$ grows, the upper stable state and the unstable one approach each other. They merge where $\lambda=0$, at

$$
x_c=\frac1{\sqrt3}\approx0.577,\qquad \mu_c=x_c-x_c^3=\frac{2}{3\sqrt3}\approx0.385 .
$$

This is a **fold bifurcation**. Beyond $\mu_c$ there is no upper state left, and the system falls to the lower branch.

To come back, reducing $\mu$ slightly below $\mu_c$ is useless, because the lower state is still stable there. By symmetry it disappears only at $\mu=-\mu_c$. The state at a given forcing therefore depends on the past, which is called **hysteresis** (panel a). It is the precise meaning of "irreversible": the change is not undone by undoing its cause, unless one goes much further back.

![(a) Steady states of the normal form: stable branches solid, unstable branch dashed. Beyond the fold at $\mu_c$ the system drops to the lower branch, and it returns only at $-\mu_c$. (b) A temporary overshoot to $\mu=0.45$, starting at time 10: after 5 time units the system recovers, after 8 it tips although the forcing returns to zero in both cases. Computed from the equation of the text.](../../../figures/climate-science/observed-and-projected-change/fold-and-overshoot.svg)

## Three ways to tip

- **Bifurcation-induced:** the forcing slowly passes $\mu_c$, as above.
- **Noise-induced:** random variability kicks the system over the unstable state while $\mu<\mu_c$. The Dansgaard-Oeschger events of the last ice age, treated under [abrupt climate change](../paleoclimate/abrupt-climate-change.md), have been proposed as an example.
- **Rate-induced:** the forcing changes faster than the system can follow. Models suggest that peat soils, and perhaps the Atlantic circulation, can tip in this way without reaching the slow threshold.

A related point is the *overshoot*. Crossing $\mu_c$ is not an instant sentence, because the state needs time to fall. In panel b the forcing is raised to $0.45$, which is 17 % above the threshold. If it is withdrawn after 5 time units, the system recovers. After 8 it does not. Slow elements such as ice sheets leave a longer margin than fast ones.

## Which elements, and at what warming

A review published in 2022 gave the following central estimates and ranges for the global warming above the pre-industrial level at which an element tips, and for the duration of the change.

| Element | Threshold (°C) | Duration (years) |
|---|---|---|
| Greenland ice sheet | 1.5 (0.8–3.0) | 10 000 (1000–15 000) |
| West Antarctic ice sheet | 1.5 (1.0–3.0) | 2000 (500–13 000) |
| Low-latitude coral reefs | 1.5 (1.0–2.0) | 10 |
| Labrador Sea convection | 1.8 (1.1–3.8) | 10 (5–50) |
| Amazon forest (dieback) | 3.5 (2.0–6.0) | 100 (50–200) |
| Atlantic overturning (AMOC) | 4.0 (1.4–8.0) | 50 (15–300) |

The ranges matter more than the central values. They combine models, past climates and expert judgement, and they are revised: modelling published in 2023 placed Greenland's threshold between 1.7 and 2.3 °C.

**Greenland.** The feedback is geometric. As the ice melts, its surface sinks into lower and warmer air, and melts more. For a typical lapse rate of $6.5\unit{K/km}$, lowering the surface by $300\unit{m}$ warms it by about $2\unit{K}$ with no further change of climate.

**West Antarctica.** Much of the ice rests on a bed below sea level that deepens inland. There, retreat exposes thicker ice, which flows out faster; the mechanism is derived in [ice sheet dynamics](../carbon-ocean-and-cryosphere/ice-sheet-dynamics.md). It is widely accepted, while the possible collapse of tall ice cliffs is debated.

**AMOC.** The circulation carries salt northwards, and the salt keeps the water dense enough to sink. Warming of the surface, and fresh water from rain and melting ice, weaken the sinking, and with it the supply of salt. The estimates collected by the source for the weakening expected without tipping run from 24 to 39 %, depending on emissions, and a collapse within the 21st century is judged unlikely. How unlikely is disputed: some recent studies argue that the risk has been underestimated, and others that models overestimate it.

**Amazon.** The forest recycles its own rain, producing about half of it. Deforestation and warming act together, so that a single temperature does not describe the threshold.

Not everything that changes quickly belongs in the list. Arctic summer sea ice and El Niño were candidates in 2008, but were left out of the 2022 list.

## Worked example: how slow is a tipping?

Greenland holds ice equivalent to $7.4\unit{m}$ of global sea level. Lost over $10\,000$ years, it adds on average

$$
\frac{7400\unit{mm}}{10\,000\unit{yr}}=0.74\unit{mm/yr},
$$

and $7.4\unit{mm/yr}$ if everything melts in the fastest estimate, $1000$ years. As a check, the observed contribution of Greenland between 2012 and 2017 was $0.68\unit{mm/yr}$, comparable to the slow case. Hence the present rate alone cannot tell us whether the threshold has been passed. The difference lies in what happens if the warming stops: a stable ice sheet settles at a new size, one beyond its threshold continues to shrink.

## Looking for warnings

Near the fold, put $x=x_c+\delta$ in the equation. The linear terms cancel, and $-3x_c\delta^2=-\sqrt3\,\delta^2$ remains, so a steady state requires $\sqrt3\,\delta^2=\mu_c-\mu$. The recovery rate is then

$$
\lambda=3x_*^2-1\approx6x_c\delta=2\sqrt3\,\delta=2\cdot3^{1/4}\sqrt{\mu_c-\mu}.
$$

It goes to zero at the threshold: the system recovers ever more slowly. This **critical slowing down** can be sought in data. If random weather of constant strength $\sigma$ disturbs the state, $\delta$ fluctuates with variance $\sigma^2/(2\lambda)$ and with a correlation $e^{-\lambda\Delta t}$ between values separated by $\Delta t$ (quoted results for linear noise-driven relaxation). Both rise as $\lambda$ falls. From $\mu=0$ to $\mu=0.36$, the exact $\lambda$ drops from $2$ to $0.44$, so the variance grows $4.5$ times.

Signals of this kind have been reported for Greenland, the AMOC and the Amazon. They are suggestive and not decisive: a change in the noise itself, or in the instruments, also changes the variance; noise-induced tipping gives no warning; and a forcing as fast as the present one may outrun a slow system before any signal emerges.

## Common mistakes

- **Treating "tipping" as "sudden".** For ice sheets it means many centuries to millennia.
- **Speaking of one threshold for the whole planet.** Each element has its own. Tipping one can favour or hinder another, but a runaway of the global climate does not follow from the table: the estimated effects of single elements on global temperature are a few tenths of a degree or less for most of them, and some are negative.
- **Taking the central value as a cliff.** At 1.4 °C the risk is not zero, and at 1.6 °C it is not certainty.
- **Inferring a tipping point from an accelerating curve.** One needs the self-sustaining feedback, or the hysteresis.

## Where it leads

Since most of these processes are missing from, or uncertain in, the standard [climate projections](climate-projections.md), they are normally reported as low-likelihood or poorly quantified outcomes with large effects. The consequences of lost ice are followed in [sea level rise](../carbon-ocean-and-cryosphere/sea-level-rise.md), those of thawing soils in [permafrost carbon](../carbon-ocean-and-cryosphere/permafrost-carbon.md), and the simplest climatic fold, that of an ice-covered planet, in the [ice-albedo feedback](../feedbacks-and-sensitivity/ice-albedo-feedback.md).
