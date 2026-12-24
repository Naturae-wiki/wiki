---
id: geophysics/climate-and-energy/earths-radiative-balance
title: Earth's radiative balance
summary: Balance between absorbed solar radiation and emitted infrared that sets Earth's mean temperature and the greenhouse effect.
prerequisites: []
tags: [climate, radiation, greenhouse-effect, energy-balance, geophysics]
aliases: [bilancio radiativo della Terra, bilancio energetico terrestre, effetto serra]
references:
  - title: "Earth's energy budget"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Earth%27s_energy_budget"
    license: "CC-BY-SA-4.0"
    note: "About 340 W/m2 incoming at the top of the atmosphere, about 100 reflected, about 240 absorbed; imbalance about 0.9 W/m2 (460 TW) over 2005-2019."
  - title: "Idealized greenhouse model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Idealized_greenhouse_model"
    license: "CC-BY-SA-4.0"
    note: "S0 = 1366 W/m2, albedo 0.30, Te = 254.8 K; one-layer model with eps = 0.78 gives 288.3 K; CO2 doubling forcing 3.71 W/m2 and the matching change of eps."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The Earth is heated by the Sun and has nothing to lose heat to except space, where the only way out is radiation. Its mean temperature is therefore set by a balance of two radiation streams: the sunlight it absorbs, mostly visible and near-infrared, and the thermal infrared it emits, which grows steeply with temperature. If the planet absorbs more than it emits, it warms until its emission catches up; if less, it cools. This **radiative balance** fixes a temperature for the planet as seen from space, about $255\unit{K}$. The surface is about $33\unit{K}$ warmer than that, because the atmosphere is nearly transparent to sunlight but absorbs and re-emits much of the outgoing infrared: that difference is the **greenhouse effect**. The two streams barely overlap in wavelength (panel a of the figure), which is what lets them be treated separately as "shortwave in" and "longwave out".

## The balance

Let $S$ be the **solar constant**, the solar power per unit area crossing a surface perpendicular to the sunlight at the Earth's mean distance; this page uses the older standard value $S=1366\unit{W/m^2}$ (recent satellite measurements give about $1361\unit{W/m^2}$, which lowers the temperatures below by only about $0.2\unit{K}$). The Earth, of radius $R$, intercepts the sunlight falling on its cross-section $\pi R^2$, and a fraction $\alpha$, the planetary **albedo** (about $0.30$), is reflected straight back by clouds, air and the surface. The absorbed power is $(1-\alpha)S\pi R^2$.

The Earth emits from its whole surface $4\pi R^2$. Writing the emitted power per unit area as $\sigma T_\text{e}^4$, with $\sigma=5.670\times10^{-8}\unit{W\,m^{-2}\,K^{-4}}$ the Stefan-Boltzmann constant from [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md), defines the **effective (emission) temperature** $T_\text{e}$. Equilibrium means absorbed power equals emitted power:

$$
(1-\alpha)\,S\,\pi R^2=4\pi R^2\,\sigma T_\text{e}^4
\quad\Longrightarrow\quad
T_\text{e}=\left[\frac{(1-\alpha)S}{4\sigma}\right]^{1/4}.
$$

The factor 4 is the ratio of the sphere's area to its cross-section: averaged over day and night and all latitudes, each square metre at the top of the atmosphere receives $S/4=341.5\unit{W/m^2}$. With $\alpha=0.30$, the absorbed flux is $0.70\times341.5\approx239\unit{W/m^2}$, and

$$
T_\text{e}=\left(\frac{239}{5.670\times10^{-8}}\right)^{1/4}\approx254.8\unit{K}\approx-18\,^\circ\mathrm{C}.
$$

This is the temperature of a body that would emit what the Earth emits. The measured global mean surface temperature is about $288\unit{K}$ ($15\,^\circ\mathrm{C}$).

## The greenhouse effect in a one-layer model

The simplest model that explains the difference puts a single atmospheric layer above the surface. The layer lets sunlight through, absorbs a fraction $\varepsilon$ of the infrared coming up from the surface, and, by Kirchhoff's law, emits with the same emissivity $\varepsilon$: an amount $\varepsilon\sigma T_\text{a}^4$ per unit area both upwards and downwards, where $T_\text{a}$ is the layer's temperature. In equilibrium every part must balance, per unit area and averaged over the globe:

- **Top of the atmosphere:** what leaves must equal the absorbed sunlight, $(1-\varepsilon)\sigma T_\text{s}^4+\varepsilon\sigma T_\text{a}^4=\sigma T_\text{e}^4$, where the first term is the surface infrared that passes through the layer.
- **The layer:** it absorbs $\varepsilon\sigma T_\text{s}^4$ and emits $2\varepsilon\sigma T_\text{a}^4$, so $T_\text{a}^4=T_\text{s}^4/2$.

Substituting the second into the first, $(1-\varepsilon)T_\text{s}^4+\tfrac12\varepsilon T_\text{s}^4=T_\text{e}^4$, so

$$
T_\text{s}=T_\text{e}\left(\frac{2}{2-\varepsilon}\right)^{1/4}.
$$

The surface is warmer than $T_\text{e}$ because it receives both sunlight and the layer's downward infrared. With $\varepsilon=0.78$, $T_\text{s}=254.8\times(2/1.22)^{1/4}\approx288.3\unit{K}$, close to the observed mean, and the layer is at $T_\text{s}/2^{1/4}\approx242\unit{K}$. A fully absorbing layer, $\varepsilon=1$, gives the upper limit $2^{1/4}T_\text{e}\approx303\unit{K}$ (panel b).

![(a) Scaled blackbody spectra of the Sun at 5772 K and of the Earth's emission at 255 K against wavelength: sunlight and outgoing infrared barely overlap, on either side of about 4 micrometres. (b) Surface temperature of the one-layer model against the infrared absorptivity of the layer, with the observed mean of about 288 K dashed](../../../figures/geophysics/climate-and-energy/radiative-balance-spectra-and-layer-model.svg)

## Worked example: forcing and response

Adding carbon dioxide makes the layer more absorbing. A doubling of $\mathrm{CO_2}$ is estimated to reduce the outgoing infrared by $\Delta F\approx3.71\unit{W/m^2}$ before temperatures adjust; this is its **radiative forcing**. In the model, raising $\varepsilon$ by $\Delta\varepsilon$ at fixed temperatures cuts the outgoing flux by $\Delta\varepsilon(\sigma T_\text{s}^4-\sigma T_\text{a}^4)=\Delta\varepsilon\,\sigma T_\text{s}^4/2$. With $\sigma T_\text{s}^4=392\unit{W/m^2}$ at $288.3\unit{K}$, $\Delta\varepsilon=3.71/196\approx0.019$. The new equilibrium, from the same formula with $\varepsilon=0.799$, is about $1.1\unit{K}$ warmer. If the warming also adds water vapour, itself a greenhouse gas, and $\varepsilon$ rises by $0.04$ in total, the warming is about $2.4\unit{K}$: feedbacks roughly double the direct response.

The present imbalance is about $0.9\unit{W/m^2}$, meaning the Earth absorbs that much more than it emits. Over the whole surface, $5.1\times10^{14}\unit{m^2}$, that is $4.6\times10^{14}\unit{W}$, or $1.4\times10^{22}\unit{J}$ per year. Most of it goes into the oceans: spread through the top $700\unit{m}$ of an ocean area of $3.6\times10^{14}\unit{m^2}$ (mass $2.6\times10^{20}\unit{kg}$, specific heat $3990\unit{J\,kg^{-1}\,K^{-1}}$), it would warm that water by about $0.014\unit{K}$ per year.

## Checks

- **Dimensions.** $(1-\alpha)S/(4\sigma)$ has units $\mathrm{(W/m^2)/(W\,m^{-2}\,K^{-4})}=\mathrm{K^4}$, so its fourth root is a temperature. In the forcing calculation both $\Delta F$ and $\Delta\varepsilon\,\sigma T_\text{s}^4/2$ are in $\mathrm{W/m^2}$.
- **Limits of the layer model.** $\varepsilon=0$ gives $T_\text{s}=T_\text{e}$, a planet without a greenhouse effect; $\varepsilon=1$ gives $2^{1/4}T_\text{e}$. As long as the layer emits as much downwards as upwards, no single layer can make the surface colder than $T_\text{e}$ or warmer than about $303\unit{K}$.
- **Sensitivity of the bare balance.** Differentiating $\sigma T_\text{e}^4$ gives $4\sigma T_\text{e}^3\approx3.75\unit{W\,m^{-2}\,K^{-1}}$: without feedbacks, each watt per square metre of forcing warms the emitting level by about $0.27\unit{K}$, and $3.71\unit{W/m^2}$ by about $1.0\unit{K}$, consistent with the layer model.

## Common mistakes

- **Dividing by 2 instead of 4.** The night side receives nothing, but the poles receive sunlight at a grazing angle; averaging over the sphere gives exactly $S/4$.
- **Thinking the greenhouse effect traps heat like a glass roof.** A greenhouse mostly stops convection; the atmosphere acts by absorbing and re-emitting infrared, so that the planet radiates to space from colder, higher layers.
- **Taking $T_\text{e}$ as a real temperature somewhere.** It is the temperature that would give the observed emission; in the real atmosphere it is reached at a height of about five kilometres on average.
- **Treating the model as a climate prediction.** One grey layer has no convection, no clouds and no spectral detail; it fixes ideas and orders of magnitude only.
- **Confusing forcing with temperature change.** Forcing is a flux in $\mathrm{W/m^2}$; the temperature response depends on feedbacks and on how long the oceans take to warm.

## Connections

The balance rests on the Stefan-Boltzmann law of [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md), and on the albedo of clouds, ice and land. [Atmospheric thermodynamics](../atmosphere-and-ocean/atmospheric-thermodynamics.md) explains how temperature falls with height, which is what lets added absorbers lower the planet's emission. *Climate models* replace the single layer by many layers and columns, resolve the spectrum, and add convection, clouds, oceans and ice, but they are built on the same requirement that absorbed and emitted energy balance in the long run.
