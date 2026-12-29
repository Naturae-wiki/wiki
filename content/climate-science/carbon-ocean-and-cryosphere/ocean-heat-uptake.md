---
id: climate-science/carbon-ocean-and-cryosphere/ocean-heat-uptake
title: "Ocean heat uptake"
summary: "Where the excess energy goes, the rise in ocean heat content, mixing into the deep ocean and the efficacy of heat uptake."
prerequisites: [oceanography/observing-and-climate/ocean-in-the-climate-system]
tags: [climate, ocean-heat-content, energy-imbalance, ocean-mixing, efficacy]
aliases: [assorbimento di calore oceanico, contenuto di calore degli oceani]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ocean heat content"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_heat_content"
    license: "CC-BY-SA-4.0"
    note: "Definition integral; over 90% of excess energy 1971-2018; one third below 700 m; 0.58 W/m2 or 9.3 ZJ/yr in 2003-2018; 0.43 W/m2 trend 1961-2022; Argo; 2024 and 2025 changes."
  - title: "Earth's energy budget"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Earth%27s_energy_budget"
    license: "CC-BY-SA-4.0"
    note: "Imbalance 0.90 +- 0.15 W/m2 (460 TW) in 2005-2019; intervals for 1971-2018 and 2006-2018; absolute value obtained from the energy inventory."
  - title: "Sea level rise"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_level_rise"
    license: "CC-BY-SA-4.0"
    note: "Southern Ocean share of uptake about 40 +- 5%; the heat that warms the ocean by 0.01 degrees would warm the atmosphere by about 10 degrees."
---

When the Earth absorbs more sunlight than the infrared it sends back to space, the surplus energy has to be stored somewhere. The air has too little heat capacity to hold much of it, and rock and ice conduct heat too slowly. The sea holds a great deal of heat for a small change of temperature, and its currents and turbulence carry that heat away from the surface. **Ocean heat uptake** is the net flow of energy into the sea. It is the main reason why the surface warms more slowly than the forcing alone would suggest, and measuring it is the most direct way to know how far the planet is from energy balance.

## Where the excess energy goes

The [ocean in the climate system](../../oceanography/observing-and-climate/ocean-in-the-climate-system.md) acts as the great store of heat. Let $N$ be the energy imbalance at the top of the atmosphere, in watts per square metre of the whole Earth's surface $A=5.1\times10^{14}\unit{m^2}$; it is the difference between the two streams discussed in [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md). Over 2005-2019 it averaged $0.90\pm0.15\unit{W/m^2}$, or about $460\unit{TW}$. Between 1971 and 2018 more than $90\,\%$ of the accumulated energy went into the ocean; the rest warmed the land and the air and melted ice.

The reason is heat capacity. The ocean has a mass of about $1.4\times10^{21}\unit{kg}$ and a specific heat near $3990\unit{J\,kg^{-1}\,K^{-1}}$, so warming all of it by one kelvin takes $5.6\times10^{24}\unit{J}$. For the atmosphere, $5.1\times10^{18}\unit{kg}$ at $1004\unit{J\,kg^{-1}\,K^{-1}}$, the figure is $5.1\times10^{21}\unit{J}$, about a thousand times less. The heat that warms the whole ocean by $0.01\unit{K}$ would warm the air by roughly $10\unit{K}$.

Capacity alone would not be enough. Land also has a large mass, but seasonal warmth enters it by conduction to a depth of only tens of metres. The sea moves, so a much thicker layer takes part.

## Ocean heat content and its rise

The **ocean heat content** per unit area between the surface and a depth $h$ is

$$
H=c_p\int_0^h\rho(z)\,\Theta(z)\,\dd z ,
$$

in $\mathrm{J/m^2}$, where $z$ is depth, $\rho$ the density, $c_p$ a constant reference specific heat and $\Theta$ the conservative temperature, a variable defined so that it follows heat better than ordinary temperature does under changes of pressure. The value of $H$ depends on the zero of the temperature scale, so only its *change* with respect to a reference period has a meaning.

**Worked example.** From 2003 to 2018 the upper $2000\unit{m}$ gained heat at $0.58\pm0.08\unit{W/m^2}$, referred to the whole Earth's surface. In a year of $3.156\times10^7\unit{s}$ this is

$$
0.58\times5.1\times10^{14}\times3.156\times10^{7}=9.3\times10^{21}\unit{J}=9.3\unit{ZJ},
$$

in agreement with the published annual gain. A layer of $2000\unit{m}$ over an ocean area of $3.6\times10^{14}\unit{m^2}$, with density $1025\unit{kg/m^3}$, has a heat capacity of $2.9\times10^{24}\unit{J/K}$ (a little too much, because parts of the sea are shallower). The mean warming is therefore only about $0.003\unit{K}$ per year. A huge energy hides behind a temperature change that a single thermometer could not detect against the weather of the sea.

The rate is not constant. An analysis published in 2024 gives a mean of $0.43\pm0.08\unit{W/m^2}$ over 1961-2022, with an acceleration of $0.15\pm0.04\unit{W/m^2}$ per decade. Single years scatter: the estimated gain was $16\pm8\unit{ZJ}$ in 2024 and $23\pm8\unit{ZJ}$ in 2025.

## How the heat goes down

The wind keeps an upper mixed layer stirred, and this layer warms within years. Below it, warm light water lies on cold dense water, and moving heat downwards requires either work against that stratification or a path along which dense water sinks.

The simplest description is [ocean mixing](../../oceanography/circulation/ocean-mixing.md) treated as a diffusion with constant eddy diffusivity $\kappa$, far larger than the molecular one. Suppose that the surface is suddenly warmed by $\Delta T$ and then held there, over a deep ocean initially undisturbed. The anomaly $\theta(z,t)$ obeys

$$
\frac{\partial\theta}{\partial t}=\kappa\frac{\partial^2\theta}{\partial z^2},\qquad
\theta=\Delta T\,\operatorname{erfc}\!\left(\frac{z}{2\sqrt{\kappa t}}\right).
$$

Since $\int_0^\infty\operatorname{erfc}(s)\,\dd s=1/\sqrt\pi$, the stored heat and the flux through the surface are

$$
\Delta H=\frac{2}{\sqrt\pi}\,\rho c_p\,\Delta T\sqrt{\kappa t},\qquad
Q=\frac{\dd\,\Delta H}{\dd t}=\rho c_p\,\Delta T\sqrt{\frac{\kappa}{\pi t}} .
$$

The warm layer thickens as $\sqrt t$, and the uptake at fixed surface temperature falls as $1/\sqrt t$. With an illustrative $\kappa=10^{-4}\unit{m^2/s}$, $\Delta T=1\unit{K}$ and $t=50$ years, $\sqrt{\kappa t}\approx400\unit{m}$ and $Q=0.58\unit{W/m^2}$ of sea, or $0.41$ averaged over the globe: the right order of magnitude.

The model also shows its limits. It puts $13\,\%$ of the heat below $700\unit{m}$ after fifty years and $26\,\%$ after a hundred, while about one third of the added energy had passed that depth by 2020. Heat also travels with the water: it sinks in the regions of [deep water formation](../../oceanography/circulation/deep-water-formation.md) and slides along sloping density surfaces, which reach the surface in the far south. The Southern Ocean alone accounts for about $40\pm5\,\%$ of the uptake.

![(a) Warming profiles of the diffusion model with a diffusivity of $10^{-4}$ square metres per second. (b) Heat uptake against surface warming after a sudden forcing of $3.71\,\mathrm{W/m^2}$ in the two-layer model, with efficacy 1 and 1.3: both paths end at the same equilibrium](../../../figures/climate-science/carbon-ocean-and-cryosphere/heat-uptake-diffusion-and-efficacy.svg)

## The efficacy of heat uptake

If every watt had the same effect on surface temperature wherever it entered or left, the warming $T$ would follow $\lambda T=F-N$, with $F$ the forcing and $\lambda$ the feedback parameter. A watt taken up by the ocean would cancel a watt of forcing. In most climate models it does more than that. Uptake is concentrated in the subpolar seas, whereas the forcing of carbon dioxide is spread more evenly, and cooling at high latitudes excites feedbacks, those of clouds in particular, that are less stabilising than the global mean.

This is described by an **efficacy** $\varepsilon$, the effect of one watt of uptake relative to one watt of forcing:

$$
\lambda T=F-\varepsilon N .
$$

This holds once the upper layer is close to balance. Winton, Takahashi and Held (*Journal of Climate*, [2010](https://collaborate.princeton.edu/en/publications/importance-of-ocean-heat-uptake-efficacy-to-transient-climate-cha/)) found a model average between $1.3$ and $1.4$, with a wide spread. This is a model result, not a measurement.

An observer who ignores efficacy calculates an effective parameter

$$
\lambda_\text{eff}=\frac{F-N}{T}=\lambda+(\varepsilon-1)\frac{N}{T},
$$

larger than $\lambda$ as long as heat is flowing in, and so underestimates the final warming. Take the two-layer model of [climate models](../../geophysics/climate-and-energy/climate-models.md), with $\lambda=1.2\unit{W\,m^{-2}\,K^{-1}}$ and $F=3.71\unit{W/m^2}$. A numerical solution with $\varepsilon=1.3$ gives $T=2.17\unit{K}$ and $N=0.86\unit{W/m^2}$ after a century. Then $\lambda_\text{eff}=1.32\unit{W\,m^{-2}\,K^{-1}}$ and the apparent sensitivity is $3.71/1.32=2.8\unit{K}$ instead of the true $3.1\unit{K}$. At equilibrium $N=0$ and the efficacy no longer matters, as panel (b) shows. This matters for the [transient climate response](../feedbacks-and-sensitivity/transient-climate-response.md).

## Measuring it, and common mistakes

Before 2000 temperature profiles came from ships, along few routes and rarely in the southern winter. Since then the [Argo floats](../../oceanography/observing-and-climate/argo-and-autonomous-platforms.md), nearly 4000 by 2020, have profiled the upper $2000\unit{m}$ every ten days. The water below is sampled much less. Two independent checks exist: satellites record *changes* of the radiation budget well, although its absolute value has to be anchored to the ocean inventory, and altimetry combined with gravimetry isolates the expansion of the water.

- **Confusing reference areas.** $0.58\unit{W/m^2}$ of the Earth's surface is $0.82\unit{W/m^2}$ of sea.
- **Thinking that uptake removes the warming.** It delays it. While $N>0$ the surface has still to warm if the forcing stays constant.
- **Taking a surface pause for a pause in heating.** Surface temperature varies with El Niño and with the depth at which heat is stored; the heat content varies much less in proportion to its trend.

The same heat makes the water expand, which is the first term in the budget of [sea level rise](sea-level-rise.md).
