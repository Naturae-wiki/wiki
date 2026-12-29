---
id: climate-science/feedbacks-and-sensitivity/lapse-rate-feedback
title: "Lapse rate feedback"
summary: "How the vertical temperature profile changes with warming, negative in the tropics and positive at high latitudes."
prerequisites: [climate-science/feedbacks-and-sensitivity/water-vapour-feedback, geophysics/atmosphere-and-ocean/atmospheric-thermodynamics]
tags: [climate, feedback, lapse-rate, moist-adiabat, arctic-amplification]
aliases: [retroazione del gradiente termico verticale, feedback del lapse rate]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climate change feedbacks"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_change_feedbacks"
    license: "CC-BY-SA-4.0"
    note: "Sign of the lapse rate feedback globally and in polar regions, role of inversions, water vapour feedback 1.85 W/m2/K, sign convention for the sum of feedbacks."
  - title: "Constraints on simulated past Arctic amplification and lapse rate feedback from observations"
    author: "Olivia Linke, Johannes Quaas et al."
    url: "https://acp.copernicus.org/articles/23/9963/2023/"
    license: "CC-BY-4.0"
    note: "Definition with radiative kernels, negative in tropics and positive in the Arctic, bottom-heavy warming under inversions, correlation 0.87 with Arctic amplification across CMIP6 models."
---

The Earth loses heat to space mostly from the air several kilometres up, not from the ground. What matters for that loss is therefore how much the *upper* air warms when the surface warms by one degree. If the air aloft warms more than the surface, the planet sheds heat more easily and the surface needs to warm less to restore balance: a stabilizing, or negative, feedback. If the warming stays close to the ground, the planet sheds heat less easily, and the feedback is positive.

Both cases occur on Earth. In the tropics, thunderstorms carry the warming upwards and amplify it with height. In the Arctic, a lid of cold, dense air keeps it near the surface. Averaged over the globe, the tropical effect wins and the **lapse rate feedback** is negative.

## Definition

The **lapse rate** $\Gamma=-\dd T/\dd z$ is the rate at which temperature falls with height, in $\mathrm{K/km}$. Let $\Delta T_s$ be the warming of the surface and $\Delta T(z)$ that of the air at height $z$. Split the second into a uniform part and a remainder:

$$
\Delta T(z)=\Delta T_s+\left[\Delta T(z)-\Delta T_s\right].
$$

The response of the outgoing radiation to the first term is the **Planck response**. The response to the bracket is the lapse rate feedback. If $K(z)\,\dd z$ is the increase in outgoing infrared, in $\mathrm{W\,m^{-2}\,K^{-1}}$, produced by warming only the layer between $z$ and $z+\dd z$ by one kelvin, then

$$
\lambda_{LR}=-\int_0^{z_t}K(z)\left[\frac{\Delta T(z)}{\Delta T_s}-1\right]\dd z ,
$$

with $z_t$ the height of the tropopause. The function $K$ is called a *radiative kernel* and is computed with a detailed radiation code. As in [climate feedbacks](climate-feedbacks.md), $\lambda$ multiplies $\Delta T_s$ in the balance of the *net downward* flux, so a negative $\lambda_{LR}$ damps a warming.

A one-level estimate replaces the integral by the value at the mean emission level. Let $x$ be the ratio of the warming there to the warming at the surface, and $\lambda_0\approx3.3\unit{W\,m^{-2}\,K^{-1}}$ the size of the Planck response. Then

$$
\lambda_{LR}\approx-\lambda_0\,(x-1).
$$

The sign depends only on whether $x$ is larger or smaller than one.

## The tropics: warming amplified aloft

Where deep convection is frequent, the temperature profile stays near the saturated adiabat of [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md),

$$
\Gamma_s=g\,\frac{1+\dfrac{L_vr_s}{R_dT}}{c_p+\dfrac{L_v^2r_s\varepsilon}{R_dT^2}},
$$

where $r_s$ is the saturation mixing ratio, $\varepsilon=0.622$, $R_d=287\unit{J\,kg^{-1}\,K^{-1}}$ and $c_p=1005\unit{J\,kg^{-1}\,K^{-1}}$. By the Clausius–Clapeyron equation $r_s$ grows by $6$ to $7\,\%$ per kelvin. A warmer parcel starts with more vapour, releases more latent heat on its way up, and cools more slowly. At $1000\unit{hPa}$ the formula gives $3.65\unit{K/km}$ at $300\unit{K}$ and $3.51\unit{K/km}$ at $302\unit{K}$.

A small difference per kilometre accumulates over the depth of the troposphere. The warm air does not remain above the storms: the Coriolis force is weak near the equator, so horizontal temperature differences in the free troposphere are quickly smoothed out, and the whole tropical belt is affected.

## Worked example: how much more the upper air warms

Lift a parcel with relative humidity $0.80$ from a surface at $300\unit{K}$ and $1010\unit{hPa}$. It cools at the dry rate to its condensation level and at $\Gamma_s$ above it. Repeat with the surface at $301\unit{K}$ and the same relative humidity. Integrating both ascents in steps of $10\unit{m}$ gives

| Height | Temperature, first case | Warming per kelvin at the surface |
|---|---|---|
| $2\unit{km}$ | $289.2\unit{K}$ | $1.14\unit{K}$ |
| $5\unit{km}$ | $275.6\unit{K}$ | $1.56\unit{K}$ |
| $6\unit{km}$ | $270.4\unit{K}$ | $1.76\unit{K}$ |
| $10\unit{km}$ | $244.0\unit{K}$ | $2.98\unit{K}$ |

With $x\approx1.6$, a value typical of $5$ to $6\unit{km}$, the one-level estimate gives $\lambda_{LR}\approx-3.3\times0.6\approx-2.0\unit{W\,m^{-2}\,K^{-1}}$. This is a rough value for a strong case, a column that follows the undiluted adiabat exactly.

**Check against the global mean.** Goosse's [climate dynamics textbook](https://www.elic.ucl.ac.be/textbook/chapter4_node7.html), citing Soden and Held (2006), reports about $-0.8\unit{W\,m^{-2}\,K^{-1}}$ for the average of climate models. This corresponds to $x\approx1.24$. It is weaker than the tropical estimate, as expected, since the global mean includes regions where the adiabat does not hold and others where the sign is reversed.

![Warming of the air at each height for one kelvin of warming at the surface. Solid red: computed for the saturated ascent of the example. Dashed: uniform warming, the Planck case. Blue: schematic profile for the Arctic, with the warming concentrated near the ground.](../../../figures/climate-science/feedbacks-and-sensitivity/warming-with-height.svg)

## High latitudes: warming trapped below

In the Arctic winter the surface loses heat by radiation and the air just above it is often colder than the air higher up. This **temperature inversion** is very stable. Air near the ground hardly mixes with the rest of the column, so the extra heat from retreating sea ice or from added greenhouse gases stays in the lowest layers. The free troposphere warms less than the surface, $x<1$, and $\lambda_{LR}$ is positive. For example, $x=0.7$ would give about $+1.0\unit{W\,m^{-2}\,K^{-1}}$ locally.

This contributes to **Arctic amplification**, the faster warming of the Arctic than of the globe. Analysing climate model simulations, [Pithan and Mauritsen (2014)](https://www.nature.com/articles/ngeo2071) found that temperature feedbacks, the lapse rate feedback among them, contribute most to the contrast, with the surface albedo feedback second. Across the CMIP6 models, the simulated Arctic amplification between 1951–1980 and 1985–2014 is strongly correlated with the strength of the Arctic lapse rate feedback ($r=0.87$).

Correlation is not a separate cause, however. The trapped warming is partly heat released where [sea ice has gone](ice-albedo-feedback.md), so the two feedbacks are not independent.

## The partnership with water vapour

The lapse rate and water vapour feedbacks are usually quoted together, because errors in one are offset by the other. A model that warms the upper troposphere more has a stronger negative lapse rate feedback. At constant relative humidity it also puts more vapour there, and so has a stronger positive [water vapour feedback](water-vapour-feedback.md). In the bands that vapour makes opaque, the emission comes from a nearly fixed temperature whatever the profile does, and the two effects almost cancel.

With $\lambda_{wv}\approx1.8$ and $\lambda_{LR}\approx-0.8$, the sum is about $+1.0\unit{W\,m^{-2}\,K^{-1}}$. The same textbook gives an uncertainty of only about $0.1$ for this sum, less than for either term. For a forcing of $3.7\unit{W/m^2}$ the warming with both feedbacks, and no others, is $3.7/(3.3-1.0)\approx1.6\unit{K}$, against $1.1\unit{K}$ for the Planck response and $2.5\unit{K}$ if the vapour feedback acted without the change of lapse rate.

An alternative accounting avoids the cancellation. It takes warming at constant *relative* humidity as the reference, so that only changes of relative humidity count as a humidity feedback. The total does not change; the names of the parts do.

## Evidence and open points

The signs, negative in the tropics and positive in the Arctic, follow from simple physics and appear consistently in models. The strength is less easily observed: radiosondes and satellites must detect differences of a fraction of a degree between layers over decades, and changes of instrument can imitate them. The strength also depends on *where* the surface warms. Warming in regions of deep convection reaches the upper troposphere, while warming under an inversion does not, so the feedback can differ between decades with the same global warming.

## Common mistakes

- **Reading "smaller lapse rate" as "less warming aloft".** A smaller $\Gamma$ means that temperature falls more slowly with height, so the upper air has warmed *more*.
- **Applying the tropical mechanism everywhere.** It requires deep moist convection.
- **Adding the feedback to a warming computed for the surface alone.** The Planck response already includes a uniform warming of the air; only the departure from it counts here.
- **Treating the regional sign as a regional temperature forecast.** Heat carried by winds and ocean currents also shapes the pattern.

The combined value enters [equilibrium climate sensitivity](equilibrium-climate-sensitivity.md), and the surface side of the Arctic story continues in [ice-albedo feedback](ice-albedo-feedback.md).
