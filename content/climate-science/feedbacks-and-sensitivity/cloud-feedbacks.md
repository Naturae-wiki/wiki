---
id: climate-science/feedbacks-and-sensitivity/cloud-feedbacks
title: "Cloud feedbacks"
summary: "How changes in low and high clouds alter reflected sunlight and outgoing infrared, and why cloud feedback is the largest uncertainty."
prerequisites: [climate-science/feedbacks-and-sensitivity/climate-feedbacks, climate-science/climate-system-and-forcing/aerosol-cloud-interactions]
tags: [climate, feedback, clouds, radiation, climate-sensitivity]
aliases: [retroazione delle nubi, feedback delle nuvole]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Cloud feedback"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cloud_feedback"
    license: "CC-BY-SA-4.0"
    note: "AR6 value 0.42 [-0.10 to 0.94] W/m2/K, table of components with confidence, anvil-temperature hypotheses 0.27 and 0.20, sensitivities 3.2, 3.7 and 3 °C."
  - title: "Cloud Radiative Effect"
    author: "NOAA Geophysical Fluid Dynamics Laboratory"
    url: "https://www.gfdl.noaa.gov/cloud-radiative-effect/"
    license: "public-domain"
    note: "Global means about -50 (shortwave), +30 (longwave) and -20 W/m2 (net), CERES EBAF data for 2001-2011."
  - title: "On the climate sensitivity and historical warming evolution in recent coupled model ensembles"
    author: "Clare Marie Flynn and Thorsten Mauritsen"
    url: "https://acp.copernicus.org/articles/20/7829/2020/acp-20-7829-2020.html"
    license: "CC-BY-4.0"
    note: "Mean total feedback -1.13 (CMIP5) and -1.02 W/m2/K (CMIP6), sensitivity 3.2 and 3.7 K; shift driven mainly by the shortwave feedback, suggesting a role of clouds."
---

Clouds do two opposite things to the energy balance of the Earth. They reflect sunlight, which cools the planet, and they absorb infrared from below while emitting less of it to space, because their tops are cold; this warms the planet. Today the cooling wins. The question of **cloud feedback** is a different one: when the climate warms, do clouds *change* in a way that adds to the warming or reduces it?

The present answer is that they very probably add to it, by an amount known only roughly. That amount is the main reason why climate models disagree on how much the Earth warms when carbon dioxide doubles.

## The effect of clouds today

The **cloud radiative effect** is the net downward flux at the top of the atmosphere under real skies, minus the flux that would be found with the same temperature and humidity but transparent clouds:

$$
\mathrm{CRE}=N_\text{all-sky}-N_\text{clear-sky}.
$$

Satellite radiometers measure both, the second from cloud-free scenes. For 2001–2011 the global means were about $-50\unit{W/m^2}$ for sunlight and $+30\unit{W/m^2}$ for infrared, hence $-20\unit{W/m^2}$ in total. Several times the $3.7\unit{W/m^2}$ caused by a doubling of carbon dioxide, this is why small relative changes in clouds matter.

The balance depends on the height of the cloud. A **low cloud**, such as marine stratocumulus, is bright and nearly as warm as the surface: it reflects much sunlight and hardly alters the infrared, so it cools. A **high thin cloud**, such as cirrus, lets much of the sunlight through but emits at a very low temperature: it warms. Thick storm clouds do both, and the two effects largely cancel.

## From effect to feedback

A negative effect today does not imply a negative feedback. Let $x_i$ be the properties of the cloud field that matter: amount, height and optical thickness of each type. In the convention of [climate feedbacks](climate-feedbacks.md), where a positive value amplifies,

$$
\lambda_c=\sum_i\frac{\partial N}{\partial x_i}\,\frac{\dd x_i}{\dd T},
$$

with $N$ the net downward flux and $T$ the global mean surface temperature. The first factor is radiation physics and is fairly well known. The second is the response of clouds to warming, and it is the difficult one.

Note that $\lambda_c$ is not the change of CRE per kelvin. When water vapour, surface albedo or carbon dioxide change, the clear-sky flux changes too, and clouds mask part of that change. The CRE can then vary even if no cloud does. Methods based on radiative kernels correct for it.

## High clouds rise

The best understood part concerns the anvils at the top of tropical storms. Rising air spreads out where the clear air around it can no longer sink efficiently, and that sinking is limited by how fast clear air loses heat, mostly through emission by water vapour. Vapour becomes too scarce to radiate where the air is colder than a certain temperature, whatever the height. As the climate warms, the level with that temperature moves up, and so do the cloud tops. This is the *fixed anvil temperature* hypothesis.

A cloud top that stays at temperature $T_c$ emits the same flux $\sigma T_c^4$ while the surface warms. Compare it with a cloud top that warmed with the surface: over the covered fraction $f$ of the Earth, the planet forgoes an increase of emission

$$
\lambda_\text{alt}\approx f\,4\sigma T_c^3 .
$$

For illustration, take $f=0.10$ and $T_c=220\unit{K}$. Then $4\sigma T_c^3=2.4$ and $\lambda_\text{alt}\approx0.24\unit{W\,m^{-2}\,K^{-1}}$. Detailed estimates give $0.27$ for an exactly fixed temperature and $0.20$ if cloud tops warm slightly, which agrees better with observations. The sign, positive, is held with high confidence.

## Low clouds thin out

Over the cool subtropical oceans, decks of low cloud lie under a temperature inversion. Several processes compete as the climate warms. The contrast in humidity between the moist air near the sea and the dry air above grows, so mixing across the cloud top dries the layer more effectively. More carbon dioxide and vapour overhead weaken the infrared cooling of the cloud top that keeps the deck stirred. Against this, a stronger inversion favours cloud. Observations of natural variations, high-resolution simulations and climate models agree that the net result is less cloud, a positive feedback.

**How much cloud would be needed?** Suppose that a scene with low cloud reflects a fraction $0.28$ more of the sunlight than the same scene without it, an illustrative value. With a mean insolation of $340\unit{W/m^2}$, losing cloud over one per cent of the Earth's surface adds

$$
340\times0.28\times0.01\approx0.95\unit{W/m^2},
$$

a quarter of the forcing from doubled carbon dioxide. A feedback of $0.42\unit{W\,m^{-2}\,K^{-1}}$ would follow from a loss of only $0.44$ percentage points of cover per kelvin. Changes of this size are hard to detect among the natural variations of a few decades, and hard to compute in a model whose cells are tens of kilometres wide or more, while the relevant eddies measure tens of metres.

## What has been assessed

The IPCC's Sixth Assessment Report (2021) combined theory, observations and models:

| Component | Sign | Confidence |
|---|---|---|
| High-cloud altitude | positive | high |
| Tropical high-cloud amount | negative | low |
| Subtropical marine low cloud | positive | high |
| Cloud over land | positive | low |
| Mid-latitude cloud amount | positive | medium |
| Extratropical optical depth | small negative | medium |
| Arctic cloud | small positive | low |
| **Net** | **positive** | **high** |

The net value is $+0.42\unit{W\,m^{-2}\,K^{-1}}$, with a range from $-0.10$ to $+0.94$. A net negative feedback was judged to have a probability below $10\,\%$. The range had halved since the previous report, thanks mostly to better understanding of subtropical low clouds.

One of the negative terms, the optical depth of clouds outside the tropics, is commonly explained by the replacement of ice by liquid in clouds that warm. For the same mass of water, liquid droplets are smaller and more numerous than ice crystals, and reflect more.

## Worked example: from cloud uncertainty to warming

For doubled carbon dioxide the forcing is $\Delta F\approx3.7\unit{W/m^2}$, and the equilibrium warming is $\Delta T=-\Delta F/\lambda$, with $\lambda$ the sum of all feedbacks. A best estimate of $3\unit{K}$ corresponds to $\lambda\approx-1.23$. Removing $0.42$ for clouds leaves $\lambda_\text{other}\approx-1.65\unit{W\,m^{-2}\,K^{-1}}$. Keep it fixed and vary the cloud term alone:

| $\lambda_c$ ($\mathrm{W\,m^{-2}\,K^{-1}}$) | $\lambda$ | Warming |
|---|---|---|
| $-0.10$ | $-1.75$ | $2.1\unit{K}$ |
| $0$ | $-1.65$ | $2.2\unit{K}$ |
| $0.42$ | $-1.23$ | $3.0\unit{K}$ |
| $0.94$ | $-0.71$ | $5.2\unit{K}$ |

![Equilibrium warming for doubled carbon dioxide against the cloud feedback, all other feedbacks held fixed as in the worked example. The shaded band is the assessed range and the dot the central value. Equal steps in the feedback give larger and larger steps in warming.](../../../figures/climate-science/feedbacks-and-sensitivity/warming-against-cloud-feedback.svg)

The range of $\lambda_c$ is symmetric, but the warming is not: the upper part stretches much further, because $\Delta T$ varies as $1/\lambda$. This is not an estimate of the sensitivity, which also uses the observed warming and past climates, and these make the highest values unlikely.

**Comparison with models.** Between the model generations CMIP5 and CMIP6 the mean total feedback changed from $-1.13$ to $-1.02\unit{W\,m^{-2}\,K^{-1}}$ and the mean sensitivity from $3.2$ to $3.7\unit{K}$. The change came mainly from the shortwave feedback, which points to clouds. A few of the newer models had cloud feedbacks so strong that their results disagree with observed warming and with past climates.

## Why it is hard

- **Scale.** Clouds depend on motions and on [droplet processes](../../geophysics/atmosphere-and-ocean/cloud-physics.md) far smaller than a model cell, so they are represented by approximate formulas.
- **Cancellation.** Large shortwave and longwave changes of opposite sign leave a small remainder.
- **Aerosols.** Particles from pollution also brighten clouds. This is a forcing, not a response to temperature, but in the record of the past century the two are mixed; see [aerosol-cloud interactions](../climate-system-and-forcing/aerosol-cloud-interactions.md).

## Common mistakes

- **"Clouds cool the Earth, so more warming means more clouds and less warming."** Warmer air has more vapour, but cloud depends on *relative* humidity and on motion. The assessed response of low clouds is a decrease.
- **"The uncertainty means that the effect is as likely to be negative as positive."** The range is centred well above zero.
- **Confusing effect and feedback.** The first describes clouds as they are, the second how they change.

The result feeds into [equilibrium climate sensitivity](equilibrium-climate-sensitivity.md).
