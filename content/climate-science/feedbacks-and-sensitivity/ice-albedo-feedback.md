---
id: climate-science/feedbacks-and-sensitivity/ice-albedo-feedback
title: "Ice-albedo feedback"
summary: "Loss of snow and ice exposing darker surfaces, Arctic amplification, and simple models with multiple equilibria."
prerequisites: [climate-science/feedbacks-and-sensitivity/climate-feedbacks, climate-science/climate-system-and-forcing/planetary-albedo]
tags: [climate, feedback, albedo, sea-ice, bistability]
aliases: [retroazione ghiaccio-albedo, feedback ghiaccio-albedo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ice–albedo feedback"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice%E2%80%93albedo_feedback"
    license: "CC-BY-SA-4.0"
    note: "0.21 W/m2 from Arctic sea ice loss 1979-2011, Arctic warming nearly four times the global mean since 1979, Budyko and Sellers 1969, Snowball Earth dates."
  - title: "Climate change feedbacks"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_change_feedbacks"
    license: "CC-BY-SA-4.0"
    note: "Surface albedo feedback 0.35 [0.10 to 0.60] W/m2/K (2021); 0.19 °C (0.16-0.21) for loss of Arctic sea ice from June to September; sign convention."
  - title: "Albedo"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Albedo"
    license: "CC-BY-SA-4.0"
    note: "Albedo of open ocean 0.06, sea ice 0.50-0.70, fresh snow 0.80, melting snow about 0.4, mean albedo of the Earth about 0.3."
---

Snow and ice are bright: they send most of the sunlight back to space. The sea and bare ground under them are dark and absorb it. If the climate warms and some ice melts, the uncovered surface absorbs more sunlight, warms further, and melts more ice. If the climate cools, ice spreads, reflects more, and the cooling grows. The change is reinforced in both directions, so this is a *positive* feedback, whatever its direction.

In today's climate the effect on the global mean is modest, because ice covers a small part of the planet, mostly where sunlight is weak. Its regional effect is large. In a much colder climate the same loop can become strong enough to have two stable climates under the same Sun.

## The contrast in albedo

The **albedo** $\alpha$ of a surface is the fraction of the incoming solar energy that it reflects. Typical values are $0.06$ for open ocean, $0.50$ to $0.70$ for sea ice, $0.80$ for fresh snow and about $0.4$ for melting snow. Replacing sea ice by water multiplies the absorbed fraction, $1-\alpha$, by about two to three; replacing fresh snow by water, by almost five.

What counts for the energy balance of the planet is the *planetary* albedo, about $0.30$, which includes the atmosphere (see [planetary albedo](../climate-system-and-forcing/planetary-albedo.md)). Clouds above the ice reflect sunlight before it arrives, and would do so over water too. They therefore hide part of the contrast: a given surface change has a smaller effect at the top of the atmosphere.

Melting begins to darken the surface before the ice disappears. Old snow, wet snow and melt ponds are all darker than fresh snow, so the feedback also acts through the state of the ice, not just its area.

## The feedback parameter

Let $S$ be the solar constant. The mean absorbed flux is $\frac S4(1-\alpha)$, with $\alpha$ now the planetary albedo. If $\alpha$ depends on the mean surface temperature $T$, a change $\Delta T$ alters the absorbed flux by

$$
\Delta\left[\frac S4(1-\alpha)\right]=-\frac S4\,\frac{\dd\alpha}{\dd T}\,\Delta T
\quad\Longrightarrow\quad
\lambda_\alpha=-\frac S4\,\frac{\dd\alpha}{\dd T}.
$$

Since the albedo decreases with warming, $\lambda_\alpha>0$, which is amplifying in the convention of [climate feedbacks](climate-feedbacks.md), where $\lambda$ multiplies $\Delta T$ in the net downward flux.

The assessed value in 2021 was $\lambda_\alpha=0.35\unit{W\,m^{-2}\,K^{-1}}$, with a range from $0.10$ to $0.60$. With $S/4=340\unit{W/m^2}$ this means that the planetary albedo falls by $0.35/340\approx0.001$ per kelvin, for example from $0.300$ to $0.299$. A change so small is not easy to separate from the variations caused by clouds.

What does it do to the warming? For a doubling of carbon dioxide the forcing is about $3.7\unit{W/m^2}$ and a central estimate of the equilibrium warming is $3\unit{K}$, so the net feedback is about $-3.7/3\approx-1.23\unit{W\,m^{-2}\,K^{-1}}$. Without the albedo term it would be $-1.58$, and the warming $3.7/1.58\approx2.3\unit{K}$. A weak feedback can add more than half a degree, because it acts on a system that other feedbacks have already made sensitive.

## Worked example: a million square kilometres of sea ice

Suppose that $10^6\unit{km^2}$ of sea ice near latitude $75^\circ$ is replaced by water throughout the year. A common approximation for the annual mean sunlight at the top of the atmosphere at latitude $\varphi$ is $\frac S4\,(1.241-0.723\sin^2\varphi)$, which gives about $0.57\times340\approx190\unit{W/m^2}$. Take a drop of surface albedo from $0.60$ to $0.06$, and assume that clouds and air let half of this contrast appear at the top of the atmosphere. The extra absorbed power is

$$
10^{12}\unit{m^2}\times190\unit{W/m^2}\times0.54\times0.5\approx5.1\times10^{13}\unit{W}.
$$

Divided by the Earth's area, $5.1\times10^{14}\unit{m^2}$, it is a global mean of $0.10\unit{W/m^2}$.

**Comparison.** The decline of Arctic sea ice between 1979 and 2011 has been estimated to add $0.21\unit{W/m^2}$ to the energy absorbed by the planet. In this rough model that corresponds to a year-round loss of about two million square kilometres. The estimate depends directly on the assumed factor of one half and on the season: ice lost in June matters far more than ice lost in December, when the high Arctic is dark.

## Arctic amplification

Since 1979 the Arctic has warmed nearly four times as fast as the globe. The loss of ice is a main reason, though not the only one. Models show strong amplification in the months and places where much sea ice is lost, and little when the ice cover is held fixed.

The timing deserves attention. Sunlight is absorbed in summer, but then the surface temperature is held close to the melting point by the remaining ice, and the energy goes into melting and into the upper ocean. It returns to the air in autumn and winter, when open water and thin ice let heat escape to a much colder atmosphere. That heat stays near the ground under a stable layer, which brings in the [lapse rate feedback](lapse-rate-feedback.md). Transport of heat and moisture from lower latitudes also contributes.

If Arctic sea ice vanished every year from June to September, models indicate an additional global warming of about $0.19\unit{K}$ (range $0.16$ to $0.21$). This is already included in projections. The Antarctic behaves differently: its thick ice sheet, up to nearly $4\unit{km}$ above sea level, stays white in a slightly warmer climate.

## Two climates under one Sun

For large changes the albedo cannot be treated as a straight line. A simple model lets the planet have $\alpha=0.62$ when its mean temperature is below $250\unit{K}$ (ice everywhere), $\alpha=0.30$ above $280\unit{K}$, and a linear variation between. These thresholds are illustrative. The outgoing flux is $0.61\,\sigma T^4$, where $0.61$ is an effective emissivity that accounts for the greenhouse effect. Equilibrium requires

$$
\frac S4\left[1-\alpha(T)\right]=0.61\,\sigma T^4 .
$$

With $S=1361\unit{W/m^2}$ there are *three* solutions: $288\unit{K}$, $254\unit{K}$ and $247\unit{K}$.

Stability follows from the slopes. If $T$ is slightly above an equilibrium, the planet cools back when the outgoing flux has grown more than the absorbed one:

$$
4\times0.61\,\sigma T^3>-\frac S4\frac{\dd\alpha}{\dd T}=\lambda_\alpha .
$$

At $288\unit{K}$ and $247\unit{K}$ the albedo is constant and the condition holds. At $254\unit{K}$ the left side is $2.3$ and the right side $340\times0.32/30\approx3.6\unit{W\,m^{-2}\,K^{-1}}$, so any small departure grows. The middle state is a watershed between a temperate and a frozen planet.

![Absorbed sunlight (red) and outgoing infrared (blue) against mean temperature, in the simple model of the text. The curves cross three times: filled dots are stable equilibria and the open dot is unstable.](../../../figures/climate-science/feedbacks-and-sensitivity/three-equilibria.svg)

Reducing $S$ slowly lowers the red curve. The warm state disappears when $S$ has fallen by about $11\,\%$, and the planet jumps to the frozen one. To return, $S$ must rise to about $4.5\,\%$ above its present value. The jump and the return occur at different points: this is hysteresis, produced by two folds (here at the corners of the red curve), the simplest kind of [bifurcation](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md), where a stable and an unstable state meet and vanish. The percentages belong to the model, not to the Earth. Models that resolve latitude are treated in [energy balance models](energy-balance-models.md), a line of work opened by Budyko and by Sellers in 1969.

Geological evidence of glaciers near the equator, between about 717 and 634 million years ago, suggests that something similar happened at least twice, in the episodes called [Snowball Earth](../../geology/earth-history/snowball-earth.md). Whether the oceans froze completely is debated.

## Common mistakes

- **Reading "positive" as "warming".** Positive means self-reinforcing; the feedback also amplifies cooling.
- **Expecting a runaway loss of Arctic ice.** Thin ice loses heat and regrows quickly in winter, a stabilizing effect that acts against the albedo loop.
- **Using surface albedos in the planetary balance.** The atmosphere masks part of the contrast.
- **Assuming a constant $\lambda_\alpha$.** The feedback depends on how much ice is left at sunlit latitudes, and weakens when that ice is gone.
